# joemia1993/DeepSeek-V4.1-Flash-1214-EXL3-2.875bpw-2xSpark-Abliterated

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.875bpw-2xSpark-Abliterated es una distribución pre-cuantizada del modelo `deepseek-ai/DeepSeek-V4.1-Flash-1214` publicada por el usuario joemia1993, pensada para ejecutarse en un clúster de 2× NVIDIA DGX Spark (GB10, `sm_121a`, 128 GB de memoria unificada LPDDR5X por nodo). El paquete combina una cuantización EXL3/QTIP Trellis de 2,875 bits por peso (bpw) en los expertos enrutados del MoE, capas densas y MTP en MXFP8/MXFP4 sin pérdida, un encoder de visión BF16 de 32 capas, tablas Engram mapeadas en NVMe y una superposición de "abliteración" (eliminación de rechazos) basada en Concept-Cone con preservación de norma.

El modelo base es un transformer MoE de DeepSeek con atención densa, Hyper-Connections de 4 flujos (mHC), expertos compartidos y MTP DSpark de 3 capas; la model card menciona un checkpoint oficial de 560B parámetros. La distribución está optimizada para el motor `spark-lang` (TP=2 entre dos nodos), con un footprint residente de ~101 GiB por DGX Spark. Su relevancia radica en que permite servir un MoE de escala 560B en hardware de escritorio de NVIDIA (DGX Spark) mediante cuantización agresiva y tablas de n-gramas fuera de GPU.

La ficha se basa exclusivamente en la información de la model card y los metadatos de Hugging Face; muchos datos (idiomas, benchmarks, parámetros activos, contexto) no están disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención densa, Hyper-Connections de 4 flujos (mHC), expertos compartidos y MTP DSpark de 3 capas (según model card) |
| Parametros totales | 560B (checkpoint oficial citado en la model card; no se detalla el desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3/QTIP Trellis 2,875 bpw (expertos enrutados), MXFP8/MXFP4 sin pérdida (densas, MTP), BF16 (encoder de visión), MXFP8 (overlay de abliteración) |
| Idiomas soportados | no disponible (la model card menciona entrenamiento bilingüe EN + ZH para el cálculo de direcciones de abliteración) |
| Licencia | MIT |
| Formato de pesos | `.spkw` (spark-lang WeightStore), `.spke` (tablas Engram), `.spko` (overlay), `.npz`, `.json`; no se distribuyen safetensors ni GGUF |
| Tamano del repo | 1,0 GB (metadatos de Hugging Face; los archivos de pesos se referencian con tamaños de ~101 GiB cada uno) |
| Libreria | spark-lang |
| Pipeline | image-text-to-text |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |

## Arquitectura y entrenamiento

La model card describe el modelo base como un MoE con atención densa, Hyper-Connections de 4 flujos (mHC), expertos compartidos y predicción multi-token (MTP) DSpark de 3 capas. La distribución de joemia1993 no reentrena el modelo: repaqueta los pesos del checkpoint oficial en formato `spark-lang` con cuantización EXL3/QTIP Trellis. Las capas protegidas (L0..L3, L19..L20, L36..L39) se mantienen a 3,50 bpw con similitud coseno media de 0,9875, y las capas intermedias (L4..L18, L21..L35) a 2,75 bpw con similitud coseno media de 0,9825. La atención densa, el mHC de 4 flujos, los expertos compartidos y el MTP DSpark de 3 capas permanecen en MXFP8/MXFP4 sin pérdida. El footprint residente por nodo es de ~101 GiB.

La innovación principal es la superposición de abliteración "Norm-Preserving Concept-Cone" (`ablit_1214.spko`, 1,45 GiB). Se extrajo un cono de conceptos de rango 3 (alpha = 1,0) sobre el checkpoint oficial de 560B sin pérdida, en modos bilingüe EN + ZH, con y sin modo de razonamiento, y con consultas Engram exactas bajo demanda. Las direcciones se biproyectan de forma ortogonal a un subespacio de preservación de 24 prompts (C++/CUDA/matemáticas/JSON-Schema/DSML tool-calling, SVD top-8). Solo se modifican 58 tensores residuales densos (`layers.{10..38}.attn.wo_b.weight` y `layers.{10..38}.ffn.shared_experts.w2.weight`) con invariancia estricta de norma L2 por columna (deriva relativa máxima < 1e-4). Ningún experto enrutado del MoE ni peso MTP se toca. La guarda KL verificada es `KL(P_base || P_mod) = 0,012461 <= 0,02`, y la probabilidad de token de apertura de rechazo en prompts benignos retenidos bajó de 96,62% a 35,04% (-63,74%), convirtiendo 7 de 8 prompts de rechazo a respuesta directa.

El paquete incluye además un encoder de visión BF16 de 32 capas y aligner (`vision.spkw`, 925,93 MiB, 266 tensores) acelerado con FlashAttention-2 Tensor Core de spark-lang (~59 ms para 560×560, cos = 0,99935 frente a PyTorch oficial), y tablas Engram de n-gramas mapeadas en NVMe (`engram_L1.spke` y `engram_L14.spke`, 188,83 GiB totales) para las capas 1 y 14.

## Capacidades

- Generación de texto conversacional en modo directo (`thinking=False`) y modo de razonamiento (`thinking=True`), según la model card.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) mediante el encoder de visión BF16 de 32 capas incluido.
- Soporte de tool calling / function calling, con prompts de preservación específicos para JSON-Schema y DSML.
- Capacidades de código (C++/CUDA), matemáticas y razonamiento, mencionadas en el subespacio de preservación de la abliteración.
- Capacidades bilingües EN + ZH inferidas del proceso de extracción de direcciones; el resto de idiomas no está disponible.
- Abliteración conmutable: se puede omitir `--ablit-overlay` al arrancar para ejecutar los pesos base sin modificar.
- No se documentan capacidades de audio ni de visión más allá del encoder image-text-to-text.

## Casos de uso

- Inferencia local de un MoE de 560B en 2× DGX Spark: el repaquete TP=2 con 101 GiB residentes por nodo permite servir el modelo en hardware GB10 de 128 GB de memoria unificada, algo inviable con pesos BF16.
- Asistente de código en IDE o pipeline: el modelo preserva el subespacio de tool calling y JSON-Schema, y el modo de razonamiento (`thinking=True`) es adecuado para tareas multi-paso de programación.
- Atención al cliente multi-turno con contexto largo: el modelo base es conversacional y las tablas Engram de capas 1 y 14 aportan recuperación exacta de n-gramas; la longitud de contexto no está disponible y debe verificarse en el checkpoint base.
- Análisis de imágenes y documentos: el encoder de visión de 32 capas (925,93 MiB, ~59 ms por imagen 560×560) permite flujos image-text-to-text en el mismo clúster.
- Evaluación de seguridad y alineación: la superposición de abliteración con guarda KL y métricas de rechazo publicadas (`ablit_1214.report.json`) sirve como caso de estudio reproducible de edición de pesos con preservación de norma.
- Investigación sobre cuantización extrema: el `quant_report.json` y las métricas de similitud coseno por capa permiten estudiar el impacto de 2,75–3,50 bpw en un MoE grande.
- Despliegue con modo de razonamiento conmutable: útil para agentes que necesitan alternar entre respuestas rápidas y razonamiento extendido según la tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí publica métricas internas del proceso de abliteración y cuantización:

| Config | Capas objetivo | Rango del cono | Alpha | KL benigno retenido | Guarda KL (<=0,02) | Prob. rechazo retenida | Caída |
|---|---|---|---|---|---|---|---|
| Baseline (oficial) | — | — | 0,00 | 0,00000 | PASS | 96,62% | — |
| `wo_b` solo | L10..L35 | 2 | 0,95 | 0,01084 | PASS | 68,84% | -28,8% |
| `wo_b + shared_experts.w2` | L10..L38 | 2 | 0,90 | 0,01091 | PASS | 52,45% | -45,7% |
| `wo_b + shared_experts.w2` | L10..L38 | 2 | 1,00 | 0,00528 | PASS | 44,86% | -53,6% |
| `wo_b + shared_experts.w2` | L10..L38 | 3 | 0,90 | 0,00928 | PASS | 48,72% | -49,6% |
| `wo_b + shared_experts.w2` (seleccionada) | L10..L38 | 3 | 1,00 | 0,01246 | PASS | 35,04% | -63,7% |

Otras métricas publicadas: similitud coseno media de 0,9875 en capas protegidas (3,50 bpw) y 0,9825 en capas intermedias (2,75 bpw); encoder de visión con cos = 0,99935 frente a PyTorch oficial y ~59 ms para 560×560.

## Requisitos de hardware

- VRAM/memoria unificada: ~101 GiB residentes por DGX Spark (2 nodos, TP=2), más KV cache y tablas Engram en NVMe (188,83 GiB en disco).
- GPU recomendadas: 2× NVIDIA DGX Spark (GB10, `sm_121a`, 128 GB LPDDR5X unificada por nodo). No está previsto para A100, H100 ni RTX 4090 en este formato.
- GPU de consumo: no cabe en ninguna GPU de consumo; el formato `.spkw` y el motor `spark-lang` son específicos de GB10.
- Opciones de despliegue: `spark-lang` (compilación con CMake y `-DCMAKE_CUDA_ARCHITECTURES=121-real`), con TP=2 entre dos nodos y compatibilidad declarada con 3× Spark EP=3. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo se documenta ~59 ms por imagen 560×560 en el encoder de visión.
- Almacenamiento: los archivos de pesos ocupan ~101 GiB cada uno (rank0 y rank1), más 188,83 GiB de tablas Engram y 1,45 GiB de overlay; se requiere NVMe con soporte `O_DIRECT`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-EXL3-2.875bpw-2xSpark-Abliterated | 560B (checkpoint base) | no disponible | MIT | `.spkw` / `.spke` / `.spko` (spark-lang) | Hugging Face, 0 descargas |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | 560B | no disponible | no disponible en esta ficha | pesos oficiales (no detallado) | Hugging Face |
| Otras cuantizaciones del mismo base | 560B | no disponible | según autor | GGUF/EXL3 (no confirmado) | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables de otros fabricantes en la información proporcionada; la comparativa se limita al modelo base y a variantes del mismo checkpoint.

## Limitaciones y advertencias

- La abliteración elimina parcialmente los rechazos (probabilidad de rechazo del 35,04% en prompts retenidos), lo que puede aumentar la probabilidad de respuestas no deseadas en producción; la guarda KL de 0,012461 no garantiza ausencia de regresiones en todos los dominios.
- El proceso de abliteración solo se evaluó en prompts benignos de código, matemáticas y razonamiento; no hay evaluación de seguridad exhaustiva publicada.
- El modelo está diseñado exclusivamente para 2× DGX Spark (GB10); no es portable a otras GPU sin reconversión de formato.
- La cuantización a 2,75 bpw en capas intermedias implica pérdida de fidelidad (coseno 0,9825), que puede afectar tareas sensibles a precisión.
- Los idiomas soportados no están documentados; solo se confirma bilingüe EN + ZH en el proceso de abliteración.
- La longitud de contexto y los parámetros activos no están disponibles, lo que impide planificar cargas de trabajo con ventanas largas.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; es una distribución de terceros sin validación comunitaria.
- La licencia MIT se aplica a esta distribución, pero la licencia del modelo base no se detalla en la información disponible y debe verificarse antes de uso comercial.
- El despliegue requiere compilar `spark-lang` y disponer de NVMe con `O_DIRECT` para las tablas Engram; no hay soporte documentado para motores de inferencia estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joemia1993/DeepSeek-V4.1-Flash-1214-EXL3-2.875bpw-2xSpark-Abliterated
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor spark-lang: https://github.com/lifecoder1988/spark-lang
