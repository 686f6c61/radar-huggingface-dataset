# baa-ai/Kimi-K2.6-RAM-344GB-GGUF

## Resumen

Kimi-K2.6-RAM-344GB-GGUF es una cuantización GGUF de precisión mixta del modelo moonshotai/Kimi-K2.6, producida por baa.ai (usuario baa-ai) mediante su pipeline RAM (Resource-Aware Mixed-precision). El modelo base es un transformer decoder de tipo DeepSeek-V3 con arquitectura MoE (Mixture of Experts) de 1,03 billones de parámetros totales, 61 capas y 384 expertos enrutados con 8 activos por token, con atención MLA (Multi-head Latent Attention) y hidden_size de 7168. Esta variante reduce el peso a 344 GB asignando Q2_K uniforme a los tensores de expertos y Q5_K–Q8_0 a los tensores de atención según un sondeo de sensibilidad.

El interés de esta ficha reside en que permite ejecutar un modelo de escala frontera en hardware relativamente asequible (2 GPUs de 192 GB o una de 512 GB) mediante llama.cpp, a costa de una cuantización muy agresiva de los expertos. Es una variante de "menor huella" frente a la versión de 447 GB del mismo autor, pensada para entornos donde la VRAM es el cuello de botella.

La relevancia actual es doble: por un lado, demuestra técnicas de cuantización mixta guiada por sensibilidad (sin importance matrix) para modelos MoE masivos; por otro, ilustra el coste de comprimir un modelo de 1 T de parámetros a 2 bits por peso en los expertos, con las implicaciones de calidad que ello conlleva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder tipo DeepSeek-V3 (kimi_k2), MoE con atención MLA, 61 capas |
| Parametros totales | 1.026.408.232.448 (1,03 T) |
| Parametros activos | 8 expertos enrutados de 384 por token (número exacto de parámetros activos no disponible) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `-c 8192`) |
| Tipos de cuantizacion | GGUF mixta: Q2_K en expertos, Q5_K–Q8_0 en atención (asignación por sondeo) |
| Idiomas soportados | no disponible |
| Licencia | modified-mit (etiquetada como `other` en la model card) |
| Formato de pesos | GGUF (fichero `kimi-k2.6-ram-344gb.gguf`, 344 GB) |

## Arquitectura y entrenamiento

El modelo base Kimi-K2.6 emplea una arquitectura decoder de tipo DeepSeek-V3 con 61 capas, hidden_size de 7168, 384 expertos enrutados y 8 activos por token, y atención MLA (Multi-head Latent Attention), que comprime las claves y valores en un espacio latente para reducir el coste de memoria del KV cache. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

La innovación de esta variante es el pipeline RAM de cuantización mixta: en lugar de aplicar un esquema uniforme, cada tensor de atención recibe una profundidad de bits proporcional a cuánto diverge su salida bajo ruido de cuantización, medido sobre 8 sondas aleatorias. Los tensores de expertos se cuantizan uniformemente a Q2_K. No se utilizó importance matrix (imatrix) porque el intermedio Q8_0 de 1,1 TB necesario excede la RAM disponible en la máquina de conversión. Los pesos originales del modelo base usan compressed-tensors INT4 de Neural Magic para los expertos, que se de-cuantizan y re-cuantizan a GGUF durante la conversión.

## Capacidades

- Generación de texto conversacional y de propósito general (pipeline `text-generation`).
- Razonamiento multi-paso y capacidad de agente, heredadas del modelo base (no verificadas en esta cuantización).
- Generación de código y matemáticas, presumiblemente a partir de las capacidades del modelo base (no documentadas en la información disponible).
- Soporte de tool calling / function calling: no documentado en esta variante.
- Capacidades multilingües: no disponibles.
- Modo thinking: no documentado en esta variante.
- Visión y audio: no documentados.

## Casos de uso

- Inferencia local de un modelo de escala frontera en infraestructura propia: con 2 GPUs de 192 GB o una de 512 GB, el modelo cabe en memoria y puede servirse con llama.cpp para tareas de generación de texto sin depender de APIs externas.
- Despliegue en entornos air-gapped: al ser un fichero GGUF único ejecutable con llama.cpp, encaja en instalaciones sin conectividad, alineado con la propuesta de Bounded AI Architecture del autor.
- Prototipado de agentes conversacionales multi-turno: el modelo base soporta razonamiento de varios pasos; esta variante permite probar flujos de agente en hardware controlado antes de migrar a la versión de mayor calidad (447 GB) o al modelo original.
- Evaluación comparativa de cuantizaciones: útil para medir la degradación de calidad de Q2_K en expertos frente a la variante de 447 GB, informando decisiones de compromiso memoria/calidad.
- Generación de texto por lotes en pipelines internos: con llama.cpp y contexto de 8192 tokens, puede procesar documentación o resúmenes en servidores con VRAM agregada.
- Investigación sobre cuantización mixta: sirve como referencia reproducible del método RAM (sondeo de sensibilidad sin imatrix) para estudiar asignación de bits en modelos MoE masivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 344 GB solo para los pesos; hay que añadir el KV cache según la longitud de contexto y los buffers de llama.cpp.
- Hardware objetivo declarado: 2 GPUs de 192 GB o 1 GPU de 512 GB.
- GPU consumer: no cabe en ninguna GPU consumer actual (24 GB o menos); requiere agregación de memoria en varios dispositivos o hardware de centro de datos.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server); compatibilidad con endpoints según tags, pero no verificada.
- Latencia y throughput: no disponibles. La decodificación con 8 expertos activos por token y Q2_K en expertos será sensible al ancho de banda de memoria; se espera throughput bajo en configuraciones multi-GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-K2.6-RAM-344GB-GGUF (esta ficha) | 1,03 T (MoE) | no disponible | Q2_K expertos / Q5_K–Q8_0 atencion | modified-mit | GGUF, 344 GB |
| Kimi-K2.6-RAM-447GB-GGUF (mismo autor) | 1,03 T (MoE) | no disponible | mixta de mayor precision | modified-mit | GGUF, 447 GB |
| moonshotai/Kimi-K2.6 (base) | 1,03 T (MoE) | no disponible | pesos originales (INT4 compressed-tensors en expertos) | no disponible | Hugging Face |

## Limitaciones y advertencias

- La cuantización Q2_K uniforme en los 384 expertos de 60 capas MoE es muy agresiva; es probable una degradación notable de calidad frente al modelo base y frente a la variante de 447 GB, aunque no se han publicado métricas que lo cuantifiquen.
- No se usó importance matrix (imatrix), por lo que la asignación de bits se basa únicamente en el sondeo de sensibilidad; el autor lo reconoce como limitación del método.
- Los sesgos conocidos del modelo base no están documentados en la información disponible; al ser un modelo entrenado con datos web a gran escala, es esperable riesgo de sesgos y alucinaciones, pero no se aportan datos concretos.
- Idiomas soportados no disponibles; no se puede garantizar calidad en castellano sin evaluación.
- Licencia `modified-mit` (etiquetada como `other`): es una licencia modificada, no MIT estándar; es imprescindible revisar los términos exactos antes de uso comercial, ya que pueden incluir restricciones adicionales.
- El tamaño de 344 GB exige hardware especializado; no es desplegable en estaciones de trabajo convencionales.
- El contexto de ejemplo es de 8192 tokens; la longitud máxima real no está confirmada en la información disponible.
- La conversión de INT4 compressed-tensors a GGUF implica de-cuantización y re-cuantización, con posible pérdida acumulada de precisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/baa-ai/Kimi-K2.6-RAM-344GB-GGUF
- Modelo base: https://huggingface.co/moonshotai/Kimi-K2.6
- Variante de mayor calidad (447 GB): https://huggingface.co/baa-ai/Kimi-K2.6-RAM-447GB-GGUF
- Sitio del autor (baa.ai): https://baa.ai
- Pipeline RAM: https://baa.ai/compression.html
- Paddock (Knowledge Plane): https://baa.ai/paddock.html
- Watchman (GRC Layer): https://baa.ai/watchman.html
- Shepherd: https://baa.ai/shepherd.html
