# elrashid/gemma-2-9b-it-GPTQ-3bit

## Resumen

gemma-2-9b-it-GPTQ-3bit es una cuantización de 3 bits del modelo google/gemma-2-9b-it, publicada por el usuario elrashid. Se trata de una conversión de pesos realizada con GPTQModel 7.12.2 sobre el checkpoint instructivo oficial de Gemma 2 de Google, con el objetivo de reducir el espacio en disco y los requisitos de memoria para inferencia. El resultado son aproximadamente 8.720 millones de parámetros almacenados en un repositorio de 5,2 GB, frente a los cerca de 18 GB que ocuparía el modelo original en bf16.

El modelo base, Gemma 2 9B, es un transformer decoder-only de Google con 9.000 millones de parámetros y una ventana de contexto de 8.192 tokens, entrenado sobre datos mayoritariamente en inglés y afinado para instrucciones. Esta versión cuantizada conserva la licencia Gemma del modelo original y está pensada para despliegues con recursos limitados de VRAM.

La relevancia de esta ficha es doble: por un lado, documenta una cuantización concreta y sus parámetros de calibración; por otro, sirve como referencia para evaluar si una conversión GPTQ de 3 bits es adecuada en producción, dado que la cuantización agresiva introduce degradación de calidad que conviene conocer antes de adoptarla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), cuantizado con GPTQ |
| Parametros totales | 8.721.481.216 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Gemma 2 9B soporta 8.192 tokens) |
| Tipos de cuantizacion | GPTQ de 3 bits, group size 128 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Gemma (heredada del modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento (PTQ) del checkpoint google/gemma-2-9b-it. La arquitectura subyacente es la de Gemma 2: un transformer decoder-only denso con atención multi-cabeza con consultas agrupadas (GQA), normalización RMSNorm y activaciones GeGLU, además de atención alternada entre local y global propia de la familia Gemma 2. El proceso de cuantización se realizó con GPTQModel 7.12.2, torch 2.13.0 y transformers 5.20.2, aplicando GPTQ con tamaño de grupo 128 (es decir, un conjunto de parámetros de escala por cada 128 pesos).

La calibración se llevó a cabo sobre el corpus allenai/c4 en la revisión 1588ec454efa1a09f29cd18ddd04fe05fc8653a2 con semilla 0, y el autor deja constancia del número de fragmentos de calibración y del momento de la cuantización en el archivo calibration_record.txt del repositorio. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre las etapas de RLHF o DPO aplicadas por Google, ya que la model card de esta conversión no las detalla.

## Capacidades

- Generación de texto instruccional en el modelo base Gemma 2 9B, incluyendo respuestas conversacionales multi-turno.
- Razonamiento de propósito general y resolución de problemas de nivel medio, heredado del checkpoint instructivo original.
- Generación de código y matemáticas básicas, aunque la cuantización de 3 bits puede degradar la precisión en tareas de razonamiento simbólico.
- Capacidad multilingüe limitada al comportamiento del modelo base, que está entrenado principalmente en inglés; no hay datos específicos de esta conversión.
- Soporte de tool calling y function calling: no confirmado en la información proporcionada para esta cuantización.
- Soporte de agentes y razonamiento multi-paso: no confirmado; el modelo base no está optimizado específicamente para agentes.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en esta conversión.

## Casos de uso

- Despliegue en GPU de consumo con VRAM limitada: al ocupar unos 5,2 GB en disco, permite cargar el modelo en tarjetas de 8 GB o 12 GB, algo inviable con el checkpoint bf16 original. Adecuado para prototipos locales y pruebas de concepto.
- Generación de texto asistida en entornos con restricciones de memoria: útil para resúmenes, redacción y reescritura de documentos cuando no se dispone de hardware de datacenter.
- Chatbot de atención al cliente de bajo coste: el modelo puede mantener conversaciones multi-turno, aunque la ventana de contexto efectiva y la calidad tras la cuantización deben validarse antes de producción.
- Clasificación y extracción de información: tareas de etiquetado, análisis de sentimiento o extracción de entidades sobre textos en inglés, donde la pérdida de precisión por 3 bits es menos crítica.
- Generación de código en entornos de desarrollo con recursos modestos: puede asistir en autocompletado o explicación de fragmentos, con verificación humana obligatoria por el riesgo de errores inducidos por la cuantización.
- Investigación sobre cuantización: sirve como caso de estudio para medir la degradación de calidad de GPTQ a 3 bits frente al modelo base, comparando salidas en tareas controladas.
- Fine-tuning ligero o adaptación con LoRA: el formato safetensors permite cargar los pesos cuantizados en frameworks compatibles, aunque la compatibilidad con PEFT sobre GPTQ debe comprobarse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB para los pesos en 3 bits, más overhead de activaciones y caché KV, lo que sitúa el consumo real en torno a 7-8 GB según la longitud de contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; en datacenter, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM, siempre que el backend soporte GPTQ de 3 bits.
- Opciones de despliegue: vLLM, TGI y GPTQModel/transformers con kernels GPTQ; llama.cpp y Ollama no cargan directamente pesos GPTQ safetensors, requerirían conversión a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elrashid/gemma-2-9b-it-GPTQ-3bit | 8,72 B | No disponible | GPTQ 3 bits | Gemma | Hugging Face |
| google/gemma-2-9b-it (original) | 9 B | 8.192 tokens | bf16 | Gemma | Hugging Face |
| Otras cuantizaciones de Gemma 2 9B (AWQ, GGUF) | 9 B | 8.192 tokens | 4-8 bits | Gemma | Hugging Face |

La comparación directa con el modelo original muestra que esta conversión reduce el peso a menos de un tercio, a costa de una pérdida de fidelidad numérica no cuantificada en la información disponible. Frente a cuantizaciones de 4 bits, la de 3 bits es más agresiva y suele presentar mayor degradación en tareas de razonamiento.

## Limitaciones y advertencias

- La cuantización GPTQ de 3 bits con group size 128 es agresiva y puede degradar la coherencia, el razonamiento matemático y la precisión en código respecto al modelo base.
- No se han publicado evaluaciones de calidad de esta conversión, por lo que no hay garantía de que el comportamiento sea equivalente al original.
- Riesgo de alucinación inherente al modelo base, potencialmente amplificado por la pérdida de precisión de los pesos cuantizados.
- Idiomas soportados no documentados en esta conversión; el modelo base está orientado principalmente al inglés.
- La licencia Gemma impone condiciones de uso comercial y restricciones de redistribución; es responsabilidad del usuario revisar los términos de Google antes de desplegar.
- El repositorio no registra descargas ni likes, y el autor no es el desarrollador original, lo que reduce la trazabilidad y el soporte.
- Compatibilidad de backends limitada: no todos los frameworks de inferencia soportan GPTQ de 3 bits de forma óptima.
- No se dispone de información sobre el pipeline declarado ni sobre los idiomas en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/elrashid/gemma-2-9b-it-GPTQ-3bit
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
- GPTQModel: https://github.com/ModelCloud/GPTQModel
- Dataset de calibración: https://huggingface.co/datasets/allenai/c4
- Licencia Gemma: https://ai.google.dev/gemma/terms
