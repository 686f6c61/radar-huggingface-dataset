# gong0907/Qwen4-35B-A3B-ToolTrace-LoRA

## Resumen

Qwen4-35B-A3B-ToolTrace-LoRA es un adaptador LoRA de la comunidad, publicado por el usuario gong0907, que se aplica sobre el modelo base Qwen/Qwen4-35B-A3B. Su objetivo es especializar al modelo en la generación de marcos de acción de herramientas (tool actions) dentro de flujos de trabajo sintéticos con ficheros, es decir, en producir llamadas a funciones y el token de fin de secuencia (EOS) de forma más precisa, sin que el modelo aprenda a repetir volcados de ficheros o resúmenes de texto libre. El adaptador se entrenó únicamente sobre los marcos de acción del asistente, enmascarando el historial y los resúmenes, lo que lo convierte en un experimento acotado de salida estructurada.

El modelo base es un Qwen4 de 35B parámetros totales con arquitectura MoE (A3B indica aproximadamente 3B parámetros activos), aunque la información disponible no detalla la longitud de contexto ni la composición exacta del preentrenamiento. El adaptador tiene rango 16, alpha 32 y 4.005.888 parámetros entrenables en FP32, y se entrenó durante una sola época sobre 998 acciones procedentes de 303 tareas del dataset StructTrace-Qwen4-Repair.

La relevancia de esta ficha es doble: por un lado, documenta un caso de especialización muy concreta en tool calling sobre un modelo grande; por otro, es explícita sobre sus límites, ya que el propio autor advierte que no existe un conjunto de test independiente de herramientas ni una mejora medida en la tasa de éxito de tareas. Es, por tanto, un adaptador de inspección offline y no una solución lista para producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4 (modelo base Qwen/Qwen4-35B-A3B) |
| Parametros totales | 4.005.888 parámetros entrenables del adaptador (el modelo base no se modifica) |
| Parametros activos | no disponible (el modelo base es MoE A3B, pero no se detalla el reparto exacto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; el base se usa en BF16 en el ejemplo) |
| Idiomas soportados | zh (chino) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre el backbone congelado en BF16 del modelo Qwen4-35B-A3B. La innovación técnica principal es que la supervisión se limita a los marcos de acción del asistente y al token EOS: el historial de conversación y los resúmenes en texto libre quedan enmascarados. De este modo se evita que el modelo aprenda a reproducir volcados de ficheros o respuestas libres, y se concentra el aprendizaje en la estructura de las llamadas a herramientas. El entrenamiento optimiza entropía cruzada sobre todo el vocabulario en la proyección `W h + 2 B A h`, con AdamW a 0,00018, weight decay 0,01, 512 posiciones por actualización en bloques de 64, semilla 73519 y 200 pasos totales en una época, lo que suma 102.201 posiciones supervisadas.

Los datos provienen del split de tool_actions del dataset gong0907/StructTrace-Qwen4-Repair: 998 acciones de 303 tareas de una misma categoría. No se entrenaron muestras de tablas ni de aritmética. El entrenamiento se ejecutó en una única GPU MetaX C550 de 64 GB con offload a CPU (256 GiB de RAM de host) y extracción de estados de la última capa mediante vLLM-MetaX. El autor indica que no se actualizaron capas de atención, expertos ni visión, y que la verificación de recarga se hizo con PEFT sobre un esqueleto meta-device de Qwen4 con la capa de salida BF16 original en CPU. No se probaron generación completa con Transformers, ajuste de atención, transferencia a contexto largo ni cobertura amplia de regresión.

## Capacidades

- Generación de marcos de acción de herramientas (tool calling) en flujos sintéticos con ficheros, con supervisión específica sobre la estructura de las llamadas.
- Emisión controlada del token EOS al final de la secuencia de acciones.
- Salida estructurada orientada a JSON de llamadas (`calls_json`) emparejable con un historial (`history_json`) y un catálogo de herramientas (`tools_json`).
- Capacidad multilingüe limitada al chino (zh) según la model card.
- No se documentan capacidades de visión, audio, matemáticas, razonamiento multi-paso general ni agentes autónomos más allá del dominio de acciones entrenado.
- No se documenta soporte de modo thinking ni etiquetas think en la información disponible.

## Casos de uso

- Inspección offline de llamadas a herramientas: emparejar `history_json` con `tools_json`, decodificar una candidata y compararla con `calls_json` para auditar la calidad del adaptador antes de integrarlo en cualquier pipeline.
- Generación de borradores de llamadas a funciones en un sandbox: usar el adaptador para producir propuestas de acciones que un ejecutor valide contra una lista blanca estricta de herramientas, directorios y parámetros.
- Pruebas de regresión de salida estructurada: comparar las acciones generadas por el adaptador frente a las del modelo base en tareas nuevas para detectar desviaciones de formato.
- Prototipado de asistentes de gestión de ficheros: el adaptador está entrenado sobre flujos sintéticos de ficheros, por lo que sirve para experimentar con asistentes que lean, muevan o inspeccionen archivos siempre bajo validación del ejecutor.
- Investigación en especialización LoRA: sirve como caso de estudio de entrenamiento enmascarado que solo supervisa marcos de acción, útil para comparar estrategias de ajuste fino en tool calling.
- Evaluación de infraestructura MetaX/vLLM-MetaX: el autor documenta el uso de una C550 con offload a CPU y vLLM-MetaX, por lo que el adaptador puede emplearse como referencia para reproducir ese stack en entornos con hardware MetaX.

## Benchmarks y rendimiento

La model card solo publica métricas de entrenamiento sobre el propio conjunto de entrenamiento, sin conjunto de test independiente de herramientas. Se reproducen a continuación tal cual, advirtiendo que no permiten afirmar una mejora en la tasa de éxito de tareas.

| Metrica (train set) | Base | ToolTrace |
|---|---:|---:|
| Mean token NLL | 0,00809 | 0,00391 |
| Next token accuracy | 99,76% | 99,87% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 0,0 GB en el repositorio y contiene 4.005.888 parámetros entrenables, por lo que su huella es mínima; el requisito real lo impone el modelo base Qwen4-35B-A3B.
- El autor entrenó y ejecutó la extracción de estados en una única GPU MetaX C550 de 64 GB con offload a CPU y 256 GiB de RAM de host, en BF16.
- No se dispone de estimaciones de VRAM para inferencia del modelo base en la información proporcionada; al ser un MoE de 35B totales con unos 3B activos, el peso en BF16 rondaría decenas de GB, pero no se confirma el dato.
- GPU recomendadas: no disponibles de forma explícita; el único hardware documentado es la MetaX C550 de 64 GB. Para el base en BF16 se necesitaría hardware de gama alta con suficiente memoria o offload.
- No se confirma que quepa en GPU de consumo; el ejemplo de carga usa `device_map="auto"` y el autor menciona un Mac M4 de 32 GB solo para preparación de datos y publicación, no para inferencia del base.
- Opciones de despliegue: PEFT + Transformers para cargar el adaptador; vLLM-MetaX se usó para la extracción de estados. No se documentan pruebas con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre adaptadores comparables de tool calling sobre Qwen4 en la documentación proporcionada. Se compara únicamente contra su modelo base.

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ToolTrace-LoRA | 4.005.888 entrenables (adaptador) | no disponible | LoRA de tool actions sobre Qwen4-35B-A3B | apache-2.0 | Hugging Face (comunidad, 0 descargas) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, A3B activos | no disponible | Modelo base MoE multimodal | no disponible en esta ficha | Hugging Face (oficial) |

No disponible para el resto de alternativas de la misma categoría.

## Limitaciones y advertencias

- No existe un split de test independiente de herramientas: las métricas publicadas son sobre el propio conjunto de entrenamiento y no demuestran mejora en la tasa de éxito de tareas.
- El adaptador se entrenó con las 998 acciones en una sola época; no hay validación cruzada ni cobertura amplia de regresión.
- El autor advierte explícitamente de que nunca se deben ejecutar automáticamente las acciones generadas; deben validarse con un ejecutor y una lista blanca estricta en un sandbox.
- El alcance es muy acotado: solo tool actions de flujos sintéticos de ficheros; no se entrenaron tablas, aritmética ni otros dominios.
- Idioma limitado al chino (zh) según la model card; no se documenta soporte de castellano ni de otros idiomas.
- No se probaron generación completa con Transformers, ajuste de atención, transferencia a contexto largo ni cobertura amplia de regresión.
- Posible riesgo de alucinación en los argumentos de las herramientas y de desviación del formato esperado; requiere validación estructural.
- El adaptador no debe combinarse con otro adaptador ni con una primera ronda de ajuste, según las instrucciones del autor.
- Licencia apache-2.0 para el adaptador, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B antes de uso comercial.
- Es una publicación de comunidad con 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/gong0907/Qwen4-35B-A3B-ToolTrace-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/gong0907/StructTrace-Qwen4-Repair
- Colección del proyecto: https://huggingface.co/collections/gong0907/structtrace-qwen4-structured-output-6b1fd27671bfb89b0621f480
- Índice de entrenamiento: training_index.parquet (en el repositorio)
- Métricas: metrics.json (en el repositorio)
- Script de entrenamiento: trainlib.py (en el repositorio)
- Verificación de recarga: reload.json (en el repositorio)
- Sumas de comprobación: SHA256SUMS (en el repositorio)
- Licencia: LICENSE (en el repositorio)
