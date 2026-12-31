# ardakshalkar/mini-duplex-kk

## Resumen

Mini-Duplex-KK es un adaptador experimental de conversión voz a voz en modo full-duplex para kazajo, desarrollado por el usuario ardakshalkar y publicado como vista previa de investigación. Se construye sobre el modelo de lenguaje Qwen2.5-0.5B-Instruct (congelado) y sobre el códec de audio kyutai/mimi, con el objetivo de resolver un problema concreto: la gestión neuronal del turno de palabra y la interrupción (barge-in) en conversaciones habladas, sin depender de un detector de actividad vocal (VAD) ni de un sistema de reconocimiento automático del habla (ASR) externos.

El modelo procesa el audio de forma incremental, cuadro a cuadro, a 80 ms por paso (frecuencia de 12,5 Hz), y predice simultáneamente el estado del turno (escuchar, hablar o ceder) y los tokens de audio Mimi del asistente. Incorpora 168 capas LoRA nativas sobre el backbone y una Depth Transformer causal de 4 capas para generar los códecs acústicos 1 a 7. El repositorio ocupa unos 0,1 GB y el adaptador entrenable suma 67,8 M de parámetros sobre un total de 561,8 M.

Es relevante ahora porque demuestra que un modelo de 0,5 B de parámetros puede lograr una gestión de turno fiable y de baja latencia (23,16 ms por cuadro, 3,5 veces tiempo real) en una lengua de bajos recursos como el kazajo, aunque el autor advierte explícitamente de que el contenido hablado generado todavía está en una fase temprana de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de décadas con adaptador LoRA sobre Qwen2.5-0.5B-Instruct, doble flujo de entrada (usuario y asistente) y Depth Transformer causal para códecs acústicos |
| Parametros totales | 561,8 M |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible; procesamiento en flujo a 80 ms por cuadro (12,5 Hz) |
| Tipos de cuantizacion | no disponible; pesos del adaptador en BF16 |
| Idiomas soportados | kazajo (kk) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, BF16, sin pickle) |

## Arquitectura y entrenamiento

El backbone es Qwen2.5-0.5B-Instruct en precisión bfloat16 y congelado, al que se añaden 168 capas LoRA nativas (r=16, alpha=32) que se fusionan en el lugar en inferencia mediante la función merge_lora_inplace. La entrada es de doble flujo: tablas de embeddings separadas de 8 códecs para el flujo del usuario y para el flujo desplazado del asistente, más un embedding del estado de turno anterior (LISTEN, SPEAK, YIELD, BOS) y una capa LayerNorm. La salida de gestión de turno se compone de una LayerNorm final (out_norm, que corrige valores atípicos de activación de Qwen2.5) y una cabeza lineal de 3 clases. La generación acústica combina una cabeza de códec 0 sobre el backbone con una Depth Transformer causal de 4 capas (d=512, 8 cabezas) que predice los códecs 1 a 7 en los cuadros marcados como SPEAK.

El ajuste fino se realizó sobre 190 diálogos sintéticos de kazajo con múltiples turnos y barge-in (unos 40,7 minutos en total, incluida la partición de validación), por lo que no hay información sobre volumen de tokens, composición del conjunto de datos ni uso de RLHF o DPO. El códec subyacente es kyutai/mimi, con tramas de 12,5 Hz (80 ms) y 8 libros de códigos. La inferencia es estrictamente cuadro a cuadro, sin teacher forcing y sin VAD ni ASR externos, con caché KV activada. El mejor punto de control corresponde a la época 2.

## Capacidades

- Gestión neuronal del turno de palabra en tiempo real, con tres estados (LISTEN, SPEAK y YIELD) a 80 ms por cuadro.
- Detección y cesión ante interrupciones (barge-in): 30 de 30 cesiones correctas en un plazo de 480 ms, con una latencia mediana de 160 ms.
- Generación de audio en el asistente mediante los 8 libros de códigos de Mimi, sin reconocimiento automático del habla intermedio.
- Procesamiento de doble flujo (audio del usuario y audio propio del asistente simplemente concatenados en el tiempo).
- Ajuste mediante LoRA en lugar de reentrenar el modelo base, lo que reduce el tamaño del adaptador (67,8 M de parámetros, unos 130 MB).
- No dispone de tool calling, function calling ni capacidades de agentes o razonamiento multi-paso según la información disponible.
- Cobertura lingüística limitada básicamente al kazajo; no se documentan otras lenguas.
- Modo de investigación experimental; no se documenta una capacidad de generación de contenido fiable en el momento actual (el propio autor la califica como balbuceo temprano).

## Casos de uso

- Sistemas de atención al cliente interactivos en kazajo: el modelo puede mantener diálogos por turnos y responder a interrupciones del usuario en menos de 480 ms, gracias a su gestión de turno neuronal y a su inferencia sin VAD externo.
- Prótesis conversacionales y asistentes de voz de baja latencia: el procesamiento de 80 ms por cuadro y las latencias medidas (23,16 ms de media) permiten integrarlo en pipelines de voz donde la respuesta rápida al barge-in es crítica, aunque la síntesis final del habla deba considerarse todavía experimental.
- Investigación en interacción dual-stream: sirve como banco de pruebas de control de turno y barge-in en lenguas de bajos recursos, con métricas públicas en eval_report.json (precisión global de estado del cuadro del 89,66 %).
- Generación de datos sintéticos y experimentos de ajuste: el código de inferencia en flujo y la estructura LoRA permiten reproducir el esquema con otras lenguas o conjuntos de diálogos propios.
- Evaluación comparativa de sistemas de dialogo hablado: ofrece métricas de referencia para comparar estrategias de VAD y ASR frente a la gestión de turno neuronal.
- Aplicaciones en tiempo real en dispositivos con GPU: al ocupar 0,1 GB el repositorio y ser un adaptador BF16, puede desplegarse como componente aislado del pipeline de voz en entornos de borde, siempre que se confirme la calidad experimental del contenido generado.

## Benchmarks y rendimiento

Se han publicado resultados en la información disponible, todos ellos correspondientes a la evaluación en flujo sobre 30 diálogos de kazajo con barge-in no vistos durante el entrenamiento (sin teacher forcing y sin VAD ni ASR externos):

| Metrica | Valor |
|---|---|
| Latencia por paso (media / p95) | 23,16 ms / 30,17 ms (presupuesto de 80 ms, 3,5× tiempo real) |
| Recall de cesión neuronal por barge-in (≤ 480 ms) | 30 / 30 (100,0 %) |
| Latencia de cesión por barge-in (mediana / media) | 160,0 ms / 149,3 ms |
| Recall de inicio de habla (≤ 480 ms) | 64 / 68 (94,12 %) |
| Precisión global de estado del cuadro | 89,66 % |
| Precisión de escucha (sin falsa interrupción) | 89,31 % (10,69 % de tasa de falsa interrupción) |
| Mejor época | 2 |

No se proporcionan resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni equivalentes) ni comparativas con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un backbone de 0,5 B en BF16 y un adaptador de 67,8 M de parámetros, la huella es reducida (el repositorio completo ocupa 0,1 GB), aunque no se publican cifras de GPU.
- GPU recomendadas: no se especifican modelos concretos; la evaluación se realizó con «una única GPU» según el autor.
- Cabe en GPU de consumo: no disponible como afirmación explícita del autor; por el tamaño del modelo sería susceptible de ejecutarse en GPU consumer, pero sin datos verificados.
- Opciones de despliegue: el repositorio incluye código autónomo en PyTorch (infer_streaming.py, model.py, lora.py, mimi_codec.py) y soporte de Hugging Face Hub para descargar Qwen2.5-0.5B-Instruct y kyutai/mimi. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 23,16 ms por cuadro de 80 ms en media (30,17 ms en el p95), lo que equivale a 3,5 veces tiempo real según la evaluación publicada.
- La ejecución requiere acceso a la descarga automática de Qwen/Qwen2.5-0.5B-Instruct y kyutai/mimi desde el Hub en el primer uso.

## Comparativa con modelos similares

No se han encontrado modelos comparables en la información disponible. La categoría (conversión voz a voz full-duplex en kazajo sobre Mimi y un LLM de 0,5 B) no cuenta con referencias documentadas en la información proporcionada; se puede señalar como referencia relacionada el modelo base Qwen2.5-0.5B-Instruct (0,5 B, licencia Apache-2.0), que únicamente aporta el backbone y no la funcionalidad de turno o audio, y el códec kyutai/mimi, que únicamente aporta la codificación y decodificación de audio a 12,5 Hz y 8 libros de códigos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mini-Duplex-KK | 561,8 M total / 67,8 M entrenables | no disponible | 23,16 ms/cuadro; 100 % de cesión por barge-in (≤ 480 ms) | Apache-2.0 | Hugging Face (0 descargas, 0 me gusta en el momento de la ficha) |
| Qwen2.5-0.5B-Instruct (backbone de referencial) | 0,5 B | no indicado en la información | no disponible | Apache-2.0 (modelo base) | Hugging Face |
| kyutai/mimi (códec acústico) | no disponible | no disponible | 12,5 Hz, 8 códecs | no indicada en la información | Hugging Face |

## Limitaciones y advertencias

- Es una vista previa de investigación, no un modelo listo para producción; el propio autor lo etiqueta como experimental.
- El contenido hablado de kazajo generado en el canal derecho del asistente está en una fase temprana («balbuceo»), y requiere escalar a 1.000 o más diálogos y un preentrenamiento acústico extensivo en kazajo para ser fluido.
- Entrenado con solo 190 diálogos sintéticos (unos 40,7 minutos), lo que implica un riesgo elevado de sobreajuste al dominio y a los patrones sintéticos.
- Tasa de falsa interrupción del 10,69 % en la evaluación de escucha; el modelo puede reaccionar cuando el usuario solo está hablando.
- Recall de inicio de habla del 94,12 %, lo que deja un margen de fallos en la detección del momento de comenzar a hablar.
- Riesgo de alucinación y generación no fiable en audio, dado el bajo volumen de datos y la limitación declarada por el autor.
- Cobertura lingüística restringida al kazajo; no se documenta soporte multilingüe.
- Restricciones de licencia: el adaptador y el código son Apache-2.0, pero el uso de los modelos base Qwen2.5-0.5B-Instruct y kyutai/mimi está sujeto a sus respectivas licencias.
- No se documentan sesgos específicos en la información proporcionada.
- La inferencia requiere acceso a Hugging Face Hub para descargar los modelos base y el códec, por lo que un entorno sin conexión necesita preparación previa.
- No se proporcionan datos de VRAM ni de GPU objetivo, lo que dificulta dimensionar el despliegue en entornos de producción.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/ardakshalkar/mini-duplex-kk
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Códec de audio Mimi: https://huggingface.co/kyutai/mimi
- Página de autoría y repositorio: https://huggingface.co/ardakshalkar
