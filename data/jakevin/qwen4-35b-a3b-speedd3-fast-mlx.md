# Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-MLX

## Resumen

Qwen4-35B-A3B-SpeedD3-Fast-MLX es una cuantización mixta de precisión del modelo Qwen4-35B-A3B (Qwen) realizada por el usuario Jakevin, empaquetada en formato MLX para su ejecución nativa en Apple Silicon. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 55.518.002.048 parámetros totales (aproximadamente 55,5 mil millones) y unos 3 mil millones de parámetros activos por token, de ahí la denominación A3B. Esta variante concreta aplica una receta de cuantización propia bautizada como Speed-D3, que reduce el peso en disco a 26,73 GB manteniendo una perplexity de 7,6974 frente a la referencia Q8_0 (7,2608).

El objetivo de esta ficha es servir como referencia técnica para desarrolladores que quieran desplegar el modelo en Macs con memoria unificada, ya que la librería mlx-lm permite cargarlo con un pico de memoria de 27,73 GB. La cuantización mixta asigna distinto número de bits a cada componente (expertos enrutados a 4 bits, lm_head a 6 bits, hyper-connections y embeddings a 8 bits, tabla PLE a 2 bits) para optimizar el ancho de banda de memoria, que es el cuello de botella real en inferencia MoE.

La relevancia actual radica en que permite ejecutar un modelo de 55,5 mil millones de parámetros en hardware de consumo Apple (M4 Pro y superiores) con velocidades de decodificación de 46,9 tok/s, algo impensable con pesos BF16 completos. La licencia Apache-2.0 del modelo base facilita su uso comercial, aunque conviene verificar las condiciones del modelo original Qwen4-35B-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con componentes Gated DeltaNet, QSA y Hyper-Connections |
| Parametros totales | 55.518.002.048 (aproximadamente 55,5 mil millones) |
| Parametros activos | Aproximadamente 3 mil millones por token (denominacion A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada (se menciona soporte QSA verificado en decodificacion de mas de 2048 tokens) |
| Tipos de cuantizacion | Mixta: 4 bits (expertos enrutados, compartidos, DeltaNet, QSA), 6 bits (lm_head), 8 bits (hyper-connections, in_proj_a/b, embed_tokens), 2 bits (tabla PLE n-gram de 20B), BF16/F32 (routers, norms, conv1d, indexer QSA) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer de mezcla de expertos con innovaciones estructurales que se reflejan en la receta de cuantizacion: capas Gated DeltaNet (con proyecciones in_proj_qkv, in_proj_z, out_proj), mecanismo QSA (q/k/v/o_proj e indexer), Hyper-Connections (hc_*) y una tabla PLE (probablemente positional learned embeddings o similar) de 20B parámetros con n-gramas. Los expertos enrutados y compartidos se cuantizan a 4 bits, mientras que los componentes mas sensibles (hyper-connections, embeddings, proyecciones DeltaNet auxiliares) se mantienen a 8 bits para preservar calidad. Los routers, normalizaciones, conv1d e indexer QSA permanecen en BF16/F32.

Esta variante Speed-D3-Fast se construye directamente a partir de los pesos oficiales BF16, sin torre de vision ni MTP (multi-token prediction), resultando en un modelo solo de texto. La receta usa group_size=64 y mode=affine. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si el modelo base uso RLHF o DPO, ya que la model card de esta cuantizacion no lo detalla y se remite al modelo original.

## Capacidades

- Generacion de texto conversacional y continuacion de texto en ingles y chino.
- Razonamiento y respuesta a instrucciones (heredado del modelo base Qwen4-35B-A3B).
- Generacion de codigo y matematicas (capacidad esperable del modelo base, no verificada de forma independiente en esta cuantizacion).
- Soporte de tool calling y function calling: no confirmado explicitamente en la model card de esta variante.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion disponible.
- Capacidades multilingues limitadas a ingles y chino segun los tags del repositorio.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision: no incluida en esta variante (existe una variante VL separada en la familia Speed-D3).

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno en ingles y chino con un pico de memoria de 27,73 GB, adecuado para Macs con 32 GB o mas de memoria unificada, sin depender de la nube.
- Generacion de texto en pipelines de investigacion: con 46,9 tok/s de decodificacion y 658,69 tok/s de prefill en M4 Pro, es viable para tareas de generacion por lotes en entornos de desarrollo con Apple Silicon.
- Prototipado de aplicaciones LLM en local: la licencia Apache-2.0 y el formato MLX permiten integrar el modelo en prototipos comerciales sin coste de licencia, usando mlx-lm como runtime.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para estudiar el impacto de la cuantizacion mixta en perplexity (7,6974 frente a 7,2608 de Q8_0) y en la coincidencia de top-1 (84,29%).
- Procesamiento de documentos en chino e ingles: el soporte bilingue permite tareas de resumen, extraccion y reescritura en ambos idiomas en entornos locales.
- Educacion e investigacion en eficiencia de modelos: la receta Speed-D3 documentada (bits por componente) es un caso de estudio reproducible para quienes investigan cuantizacion de MoE en Apple Silicon.
- Inferencia en entornos con restricciones de red: al ejecutarse localmente con mlx-lm, es apto para despliegues air-gapped en macOS.

## Benchmarks y rendimiento

La model card reporta mediciones en Apple M4 Pro con mlx-lm estandar, evaluadas sobre WikiText-2 (chunks 0-19, c=512, 5.100 tokens puntuados) frente a la referencia Q8_0 GGUF original (ppl_ref=7,2608):

| Metrica | Valor |
|---|---|
| Tamano en disco | 26,726 GB (26.726.497.768 bytes) |
| Bytes activos por token | 2232,6 MB |
| Pico de memoria MLX | 27,73 GB |
| Tiempo de primera carga | 7,74 s |
| Perplexity (PPL) | 7,6974 |
| KL medio frente a referencia | 0,176089 |
| Coincidencia top-1 | 84,29% |
| Prefill (512 tokens) | 658,69 tok/s |
| Decodificacion (128 tokens) | 46,90 tok/s |
| Prueba de contexto largo | Superada (decodificacion verificada con presupuesto QSA >2048) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: pico de 27,73 GB de memoria MLX en Apple M4 Pro; se recomienda un Mac con al menos 32 GB de memoria unificada.
- GPU recomendadas: Apple Silicon M4 Pro o superior (M4 Max, M3 Max, M2 Ultra) con memoria unificada suficiente; no es compatible de forma nativa con GPU NVIDIA en este formato MLX.
- Cabe en GPU de consumo: no aplica a GPU dedicadas; en el ecosistema Apple requiere equipos de gama alta con 32 GB o mas. Existen variantes GGUF de la misma familia para llama.cpp con requisitos de 12 GB a 19,52 GB segun cuantizacion.
- Opciones de despliegue: mlx-lm (runtime nativo); para otras plataformas, usar las variantes GGUF de la familia (llama.cpp).
- Latencia y throughput: 658,69 tok/s en prefill (512 tokens) y 46,90 tok/s en decodificacion (128 tokens) medidos en M4 Pro; tiempo de primera carga de 7,74 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-MLX (este) | 55,5B totales / ~3B activos | No disponible | MLX safetensors | Apache-2.0 | Solo texto, 26,73 GB, PPL 7,6974, 46,9 tok/s |
| Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-VL-MLX | 55,5B totales / ~3B activos | No disponible | MLX safetensors | Apache-2.0 | Igual mas codificador de vision BF16 (0,89 GB), 27,64 GB, PPL 7,70 |
| Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-MLX | 55,5B totales / ~3B activos | No disponible | MLX safetensors | Apache-2.0 | Edicion para Mac de 24 GB, 15,83 GB, PPL 7,49, 48,0 tok/s |
| Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF | 55,5B totales / ~3B activos | No disponible | GGUF | Apache-2.0 | 19,52 GB, con MTP, 55,8 tok/s, PPL 7,81 |

La comparativa se limita a variantes de la misma familia Speed-D3, ya que la informacion proporcionada no incluye datos de modelos de otros autores con los que contrastar.

## Limitaciones y advertencias

- Perdida de calidad por cuantizacion: la perplexity sube de 7,2608 (Q8_0) a 7,6974, y solo el 84,29% de los tokens coinciden en top-1 con la referencia, lo que puede afectar a tareas sensibles a la precision.
- Solo texto: esta variante no incluye torre de vision ni MTP; para vision hay que usar las variantes VL de la familia.
- Idiomas limitados: solo ingles y chino segun los tags; el rendimiento en castellano no esta documentado.
- Plataforma restringida: el formato MLX solo se ejecuta de forma nativa en Apple Silicon; en otros entornos hay que recurrir a las variantes GGUF.
- Riesgo de alucinacion: inherente al modelo base; no se han publicado evaluaciones especificas de fidelidad para esta cuantizacion.
- Sesgos: no documentados en la model card; se heredan del modelo base Qwen4-35B-A3B.
- Licencia: Apache-2.0 segun la model card, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B antes de uso comercial.
- Contexto: la longitud maxima de contexto no se especifica; la prueba de contexto largo solo verifica decodificacion con presupuesto QSA superior a 2048 tokens, no el limite real.
- Repositorio con 0 likes y 555 descargas: ecosistema de validacion limitado, sin garantias de mantenimiento por parte del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante VL (vision): https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-VL-MLX
- Coleccion de la familia Speed-D3: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
- Variante GGUF original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- Variante GGUF sin censura: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF
- Variante GGUF de menos de 16 GB: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-GGUF
- Variante GGUF de 12 GB: https://huggingface.co/Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF
- Variante MLX de menos de 16 GB: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-MLX
- Referencia Q8_0 GGUF: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-GGUF
