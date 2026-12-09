# fbaldassarri/allenai_Llama-3.1-Tulu-3-8B-DPO-auto_round-int8-gs128-asym

## Resumen

Esta ficha describe una versión cuantizada a INT8 del modelo allenai/Llama-3.1-Tulu-3-8B-DPO, publicada por el usuario fbaldassarri. No se trata de un modelo nuevo, sino de un artefacto de cuantización de solo pesos (weights-only quantization, WoQ) generado con la herramienta Intel AutoRound v0.16.1, que aplica el algoritmo SignRound con 8 bits, tamaño de grupo 128 y esquema asimétrico. El objetivo es reducir la huella de memoria del modelo original para facilitar su inferencia en hardware Intel: CPU, iGPU Arc a través de intel-extension-for-pytorch y NPU (AI Boost en la serie Core Ultra) mediante OpenVINO.

El modelo base, Tulu 3 8B DPO de AI2 (Allen Institute for AI), es un ajuste fino de Llama 3.1 8B orientado a instrucciones y conversación, entrenado con un pipeline que combina supervisión, preferencias (DPO) y refuerzo. Esta cuantización conserva la arquitectura transformer densa y la ventana de contexto de 128 000 tokens del modelo original, pero reduce el peso de los parámetros a 8 bits enteros.

Es relevante ahora porque permite desplegar un modelo de 8B con calidad cercana al original en equipos sin GPU dedicada de gran capacidad, algo útil para prototipado, demos locales y entornos de borde con hardware Intel. La información disponible sobre el artefacto es limitada: la model card se centra en el proceso de cuantización y no aporta resultados de benchmarks ni detalles adicionales del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), densa |
| Parametros totales | 2.863.992.832 (según safetensors del repo cuantizado; el modelo base declara 8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 000 tokens (heredada del modelo base Llama 3.1; no confirmada en la model card de esta cuantización) |
| Tipos de cuantizacion | INT8, group size 128, asimétrica (AutoRound/SignRound, WoQ) |
| Idiomas soportados | en |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (formato auto_round), cargable con transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B: un transformer decoder-only denso con atención por grupos (GQA), normalización RMSNorm y activaciones SwiGLU, sobre el que AI2 construyó Tulu 3 mediante un pipeline de ajuste que incluye instrucciones supervisadas, preferencias con DPO y etapas de refuerzo con verificación. Esta publicación concreta no reentrena el modelo: solo cuantiza los pesos.

El proceso de cuantización usó Intel AutoRound 0.16.1 con carga en torch.bfloat16, calibración en CPU con 128 muestras, 200 iteraciones de ajuste SignSGD, longitud de secuencia 512 y batch de 4. La ejecución duró aproximadamente 24 007 segundos (unas 400 minutos) y se completó el 23 de noviembre de 2026. La model card incluye telemetría de pérdida de reconstrucción por bloque (32 bloques) con factores de mejora medios de 1,36× y máximos de 1,98×, aunque los valores de pérdida reportados aparecen como 0.00000, lo que limita su interpretación.

## Capacidades

- Generación de texto conversacional e instrucciones, con plantilla de chat integrada.
- Razonamiento general y respuesta a preguntas en inglés.
- Generación de código y matemáticas (capacidades heredadas de Llama 3.1 y del ajuste Tulu 3; no verificadas en esta cuantización).
- Soporte de tool calling y function calling (heredado del modelo base; no documentado en esta model card).
- Capacidades de agente y razonamiento multi-paso (heredadas del modelo base; no documentadas aquí).
- Multilingüe limitado: la model card declara únicamente inglés.
- Sin visión ni audio.

## Casos de uso

- Asistente conversacional local en equipos Intel sin GPU dedicada: el modelo puede mantener diálogos multi-turno usando la plantilla de chat y ejecutarse en CPU o iGPU Arc con intel-extension-for-pytorch, lo que permite prototipar asistentes en portátiles Core Ultra.
- Despliegue en el borde (edge) con NPU: gracias a la ruta OpenVINO para NPU AI Boost, encaja en escenarios de inferencia de baja latencia en dispositivos con restricciones de consumo.
- Generación de código asistida en entornos de desarrollo: al ser un modelo de 8B ajustado a instrucciones, puede integrarse en editores o pipelines de revisión, siempre que se valide la calidad tras la cuantización.
- Resumen y extracción de información de documentos largos: la ventana de 128 000 tokens del modelo base permitiría procesar documentos extensos, aunque conviene verificar el comportamiento tras la cuantización.
- Chatbot de soporte interno en inglés: adecuado para bases de conocimiento y FAQs en organizaciones que ya operan hardware Intel y quieren evitar dependencias de la nube.
- Evaluación y experimentación académica: sirve como punto de partida para estudiar el impacto de la cuantización INT8 de AutoRound en tareas de instrucciones, comparándolo con el modelo original.
- Pruebas de pipeline de cuantización reproducible: la model card documenta la receta exacta, lo que permite replicar el artefacto o generar variantes para otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye telemetría interna de pérdida de reconstrucción por bloque durante la cuantización, no métricas de tareas (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada: al estar en INT8 con pesos de aproximadamente 8 GB (los safetensors del repo suman 11,4 GB incluyendo metadatos y posible overhead), la inferencia requiere del orden de 9-12 GB de memoria, dependiendo de la longitud de contexto y del runtime.
- GPU recomendadas: el artefacto está pensado para CPU Intel, iGPU Arc (por ejemplo Core Ultra 185H) y NPU AI Boost; en GPU dedicadas podría ejecutarse vía transformers, pero no es el objetivo declarado.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más (por ejemplo RTX 3060 12 GB, RTX 4070), aunque la ruta óptima es hardware Intel.
- Opciones de despliegue: transformers (con device_map auto), intel-extension-for-pytorch, OpenVINO; la model card menciona text-generation-inference entre las etiquetas, pero no documenta su uso.
- Latencia y throughput: no disponibles; dependen del hardware y del runtime elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (Tulu 3 8B DPO INT8) | 8B (2,86B en safetensors) | 128k (heredado) | INT8 AutoRound | llama3.1 | Hugging Face |
| allenai/Llama-3.1-Tulu-3-8B-DPO (original) | 8B | 128k | bfloat16 | llama3.1 | Hugging Face |
| Llama 3.1 8B Instruct | 8B | 128k | bfloat16 / GGUF | llama3.1 | Hugging Face, Ollama |
| Mistral 7B Instruct | 7B | 32k | bfloat16 / GGUF | Apache 2.0 | Hugging Face, Ollama |

La comparación con el original y con Llama 3.1 Instruct es la más directa por linaje y licencia; Mistral 7B se incluye como alternativa de tamaño similar con licencia más permisiva. No hay datos de rendimiento comparado en la información disponible.

## Limitaciones y advertencias

- La model card no aporta evaluaciones de calidad tras la cuantización; el impacto real en precisión es desconocido.
- Los valores de pérdida por bloque aparecen como 0.00000, lo que impide interpretar la telemetría de calidad tal como se publica.
- El número de parámetros declarado en safetensors (2,86B) no coincide con los 8B del modelo base; conviene verificar la integridad del artefacto antes de usarlo en producción.
- Idioma limitado al inglés según la model card; el rendimiento en castellano no está garantizado.
- Licencia llama3.1: impone restricciones de uso comercial y obligaciones de atribución; revisar los términos de Meta antes de desplegar.
- Riesgo de alucinación y sesgos inherentes al modelo base Tulu 3, no mitigados por la cuantización.
- El modelo está marcado con `inference: false` en su metadata, lo que sugiere que el autor no garantiza su funcionamiento directo con la librería estándar sin ajustes.
- La ruta de despliegue recomendada es específica de hardware Intel; en otras plataformas el rendimiento puede degradarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fbaldassarri/allenai_Llama-3.1-Tulu-3-8B-DPO-auto_round-int8-gs128-asym
- Modelo base: https://huggingface.co/allenai/Llama-3.1-Tulu-3-8B-DPO
- Intel AutoRound: https://github.com/intel/auto-round
- Pipeline de cuantización: https://git.epicdynamic.com/auto-round-pipeline
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
