# Harsha001/flint-ROCmFPX

## Resumen

Flint ROCmFPX es una cuantización en formato GGUF del modelo Flint de RecursiveSI, un modelo de mezcla de expertos (MoE) de 39.785.323.896 parámetros orientado a agentes de programación, con aproximadamente 2.500 millones de parámetros activos por token. La cuantización la publica el usuario Harsha001 y utiliza los tipos de peso de baja precisión ROCmFPX, un fork de llama.cpp diseñado para GPUs AMD (Vulkan y HIP/ROCm), con especial atención al hardware Strix Halo.

El interés de esta ficha radica en que documenta una receta de cuantización de 4 bits poco convencional: en lugar de cuantizar todo el modelo, mantiene atención, experto compartido, capas densas iniciales y capa de salida en 8 bits, y solo aplica 4 bits a los 256 expertos enrutados por capa, que concentran cerca del 95 % de los pesos. Según las mediciones del autor, el archivo recomendado de 23,3 GB queda más cerca del modelo BF16 que un `Q4_K_M` estándar de 23 GB, con KLD de 0,1777 frente a 0,2449.

El modelo base es Flint, de RecursiveSI, con licencia Apache 2.0. Esta cuantización no es una publicación oficial de Recursive y, según advierte el autor, no se ha probado todavía en hardware AMD real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, 256 expertos pequeños por capa; detalles de capas y dimensión no disponibles |
| Parametros totales | 39.785.323.896 (39,8B) |
| Parametros activos | Aproximadamente 2,5B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ROCmFPX: `Q8_0_ROCMFPX`, `Q6_0_ROCMFPX` (etiquetado como `Q6_K_ROCMFPX`), `Q4_0_ROCMFP4` con atención en `Q8_0_ROCMFPX`, `Q4_0_ROCMFP4_FAST`; también existen `Q3_0_ROCMFPX` y `Q2_0_ROCMFPX` (no recomendados) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (requiere el fork HV3002/ROCmFPX en el commit `b130d4995` o posterior) |

Tamaños de archivo publicados: `Q8_0_ROCMFPX` 41,1 GB; `Q6_K_ROCMFPX` 32,9 GB; `Q4_0_ROCMFP4_Q8ATTN` 23,3 GB; `Q4_0_ROCMFP4_FAST_Q8ATTN` 22,1 GB. El repositorio completo ocupa 119,4 GB.

## Arquitectura y entrenamiento

Flint es un modelo de mezcla de expertos con 256 expertos pequeños por capa. Los expertos enrutados concentran alrededor del 95 % de los pesos, mientras que el resto del modelo (atención, experto compartido, las dos capas densas iniciales y la capa de salida) suma solo unos 2.000 millones de pesos. Los detalles sobre datos de entrenamiento, número de tokens, composición del dataset y si hubo RLHF o DPO no están disponibles en la información proporcionada.

La innovación técnica principal de esta publicación está en la cuantización. ROCmFPX almacena una escala pequeña por bloque de 32 pesos con un paso mínimo fijo, lo que en Flint provocaba una pérdida severa de precisión: un primer archivo de 8 bits daba KLD 3,9 y solo un 33 % de coincidencia en el token siguiente. La solución aplicada es una opción experimental de `llama-quantize` (`LLAMA_ROCMFPX_TENSOR_SCALE=1`) que multiplica cada tensor de pesos (cada experto en los tensores MoE) por una potencia de dos antes de cuantizar y guarda el factor inverso en un tensor `.scale` adicional que se aplica a la salida de la matmul. Como el factor es una potencia de dos, el escalado no introduce pérdida.

El proceso de generación fue: conversión a BF16 con `convert_hf_to_gguf.py`, cálculo de una matriz de importancia (imatrix) sobre el texto de calibración `calibration_datav3` en fragmentos de 512 tokens, y cuantización con `llama-quantize --imatrix` usando tipos específicos por tensor: atención, experto compartido y capas `blk.0`/`blk.1` en `q8_0_rocmfpx`, y expertos enrutados en `q4_0_rocmfp4` para el archivo recomendado. La evaluación se hizo expandiendo cada cuantización a F16 y midiendo perplejidad y divergencia KL frente a la referencia BF16 en WikiText-2.

## Capacidades

- Generación de texto conversacional, con etiqueta `conversational` en los metadatos del repositorio.
- Programación y tareas de agentes: el modelo base está descrito por el autor como un MoE para agentes de programación.
- Razonamiento multi-paso y flujos agénticos, según los tags `coding` y `agentic` del modelo base.
- Compatibilidad con endpoints de inferencia, según el tag `endpoints_compatible`.
- Capacidades multilingües: no disponibles.
- Soporte de tool calling o function calling: no disponible en la información proporcionada.
- Visión, audio o modo de pensamiento extendido: no disponibles.

## Casos de uso

- Asistente de programación en local sobre GPU AMD: el archivo `Q4_0_ROCMFP4_Q8ATTN` de 23,3 GB permite ejecutar un MoE de 39,8B con solo 2,5B activos por token en equipos con memoria unificada amplia, como plataformas Strix Halo, manteniendo una fidelidad al BF16 superior a la de un `Q4_K_M` estándar.
- Agentes de edición de código en pipelines de desarrollo: el modelo base está orientado a agentes de programación, por lo que encaja en tareas de generación y modificación de código con múltiples pasos, siempre que se valide el soporte real de tool calling en el modelo base.
- Evaluación de cuantizaciones de baja precisión: los datos de KLD y coincidencia en el token siguiente publicados por el autor sirven como referencia para comparar recetas de cuantización MoE en GPUs AMD frente a llama.cpp estándar.
- Despliegue en estaciones de trabajo con memoria limitada: el archivo `Q4_0_ROCMFP4_FAST_Q8ATTN` de 22,1 GB reduce el tamaño a costa de un KLD algo mayor (0,2071), útil cuando la prioridad es la velocidad y el espacio en memoria.
- Investigación sobre formatos de pesos para AMD: el repositorio documenta el problema de las escalas de bloque en modelos con pesos de magnitud pequeña y la solución mediante factores de potencia de dos, replicable en otros modelos.
- Servicio de chat conversacional autoalojado: con licencia Apache 2.0 y formato GGUF, puede integrarse en servidores de inferencia compatibles con GGUF para atención conversacional, sujeto a la disponibilidad de builds del fork ROCmFPX.

## Benchmarks y rendimiento

Mediciones publicadas por el autor contra el modelo BF16 (perplejidad 19,1433) en WikiText-2 test, 40 fragmentos de 512 tokens. KLD es la divergencia KL media de la distribución del siguiente token respecto a BF16 (menor es mejor); "same top" indica la frecuencia con la que la cuantización elige el mismo token siguiente que BF16.

| Archivo | Tamano | PPL | KLD | Same top |
|---|---:|---:|---:|---:|
| `flint-Q8_0_ROCMFPX.gguf` | 41,1 GB | 19,1675 | 0,0747 | 91,02 % |
| `flint-Q6_K_ROCMFPX.gguf` | 32,9 GB | 19,7449 | 0,0917 | 89,63 % |
| `flint-Q4_0_ROCMFP4_Q8ATTN.gguf` | 23,3 GB | 18,891 | 0,1777 | 84,96 % |
| `flint-Q4_0_ROCMFP4_FAST_Q8ATTN.gguf` | 22,1 GB | 18,722 | 0,2071 | 84,23 % |
| `Q4_K_M` estándar de llama.cpp (referencia) | 23 GB | 19,92 | 0,2449 | 82,94 % |

Las filas de 4 bits se midieron en una segunda ejecución con una referencia BF16 nueva (perplejidad 19,2141; el propio BF16 da KLD 0,0284 con este método, que es el suelo de la medición). Los archivos de 8 y 6 bits proceden de la primera ejecución. Los archivos 4-bit anteriores (`Q4_0_ROCMFP4_STRIX`, 21,3 GB, KLD 0,5360; `Q4_0_ROCMFP4_FAST`, 21,2 GB, KLD 0,5428) quedaron sustituidos. No se publican resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: entre 22,1 GB y 23,3 GB para los archivos de 4 bits recomendados; 32,9 GB para el de 6 bits; 41,1 GB para el de 8 bits. Hay que sumar la memoria del contexto KV y los búferes de ejecución.
- GPU objetivo: AMD con soporte ROCm/HIP o Vulkan, en particular plataformas Strix Halo con memoria unificada de 128 GB. El autor indica que los archivos no se han probado todavía en hardware AMD.
- GPU NVIDIA: no es el objetivo de estos archivos; la referencia BF16 se evaluó en una GPU NVIDIA con kernels BF16 estándar, pero los archivos ROCmFPX requieren el fork.
- Compatibilidad con GPU de consumo: no disponible de forma confirmada; los tamaños de 22-23 GB encajan en GPUs con 24 GB o más de VRAM o en sistemas con memoria unificada amplia, pero no hay pruebas publicadas.
- Despliegue: exclusivamente mediante el fork HV3002/ROCmFPX en el commit `b130d4995` o posterior. llama.cpp estándar, LM Studio, Ollama y otras builds de ROCmFPX no cargan estos archivos porque contienen tensores `.scale` adicionales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flint ROCmFPX `Q4_0_ROCMFP4_Q8ATTN` | 39,8B totales, 2,5B activos | No disponible | KLD 0,1777, same top 84,96 % frente a BF16 | Apache 2.0 | GGUF para fork ROCmFPX |
| Flint `Q4_K_M` estándar (llama.cpp) | 39,8B totales, 2,5B activos | No disponible | KLD 0,2449, same top 82,94 % | Apache 2.0 | GGUF para llama.cpp estándar |
| Flint BF16 (RecursiveSI/flint) | 39,8B totales, 2,5B activos | No disponible | Referencia, PPL 19,1433 | Apache 2.0 | Pesos originales en Hugging Face |

La comparativa con modelos de otros autores de la misma categoría (MoE de unos 40B orientados a código) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Los archivos no se han probado en hardware AMD; el autor pide expresamente feedback al respecto.
- Requieren una build concreta del fork HV3002/ROCmFPX (`b130d4995` o posterior). llama.cpp estándar, LM Studio y Ollama no los cargan, lo que limita su portabilidad.
- No es una publicación oficial de Recursive; todo el crédito del modelo corresponde a sus autores.
- El formato `Q2_0_ROCMFPX` no funciona con este modelo y `Q3_0_ROCMFPX` queda muy por detrás de los archivos de 4 bits (KLD 0,5523).
- Los archivos de 4 bits publicados antes del 24 de octubre de 2026 tienen una calidad mucho peor (KLD superior a 0,53) y deben sustituirse.
- La evaluación de calidad se limita a perplejidad y KLD en WikiText-2; no hay mediciones de tareas de código, razonamiento o agentes.
- Sesgos conocidos, riesgo de alucinación, idiomas soportados y longitud de contexto: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso; conviene revisar también las condiciones del modelo base y del fork ROCmFPX.
- El repositorio ocupa 119,4 GB, por lo que descargar todos los archivos exige espacio considerable.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/Harsha001/flint-ROCmFPX
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Fork ROCmFPX usado: https://github.com/HV3002/ROCmFPX (commit `b130d4995`)
- Proyecto ROCmFPX original: https://github.com/charlie12345/ROCmFPX
- Issue sobre precisión de escalas en Flint: https://github.com/charlie12345/ROCmFPX/issues/118
- Publicación relacionada del autor (DeepSeek-V4.1-Flash-1214 para Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
