# IteraCompute/Qwen4-35B-A3B-MXFP4

## Resumen

Qwen4-35B-A3B-MXFP4 es una cuantizacion de precision mixta del modelo Qwen4-35B-A3B de Alibaba, publicada por IteraCompute. El objetivo es reducir el peso en VRAM de la GPU lo suficiente como para que un modelo de 56.800 millones de parametros totales quepa en una unica GPU de consumo de 32 GB, en concreto una RTX 5090. El checkpoint original en BF16 ocupa 67,69 GiB solo en pesos residentes en GPU; esta version los reduce a 23,64 GiB, un 65,1% menos, y a 36,0% menos que la version oficial en FP8.

La arquitectura subyacente es un transformer MoE hibrido con atencion lineal Gated DeltaNet, capas de atencion dispersa QSA, hiperconexiones de cuatro flujos, un encoder de vision de 27 bloques y decodificacion especulativa MTP. La nomenclatura "35B-A3B" hace referencia a los 35.000 millones de parametros del MoE con 3.000 millones activos, pero el modelo incorpora ademas una tabla PLE de n-gramas de 20.000 millones de parametros y 2.000 millones adicionales de MTP, lo que eleva el total real a 56.823.261.843 parametros.

La relevancia de esta publicacion es de infraestructura: emplea el formato abierto OCP MXFP4 (W4A16, group_size 32, escalas E8M0) compatible con vLLM sobre NVIDIA Blackwell, Hopper y Ampere mediante Marlin, y con AMD ROCm. Mantiene en BF16 integro todas las capas de atencion, vision, MTP, routers y embeddings, y cuantiza la tabla PLE a FP8 de forma identica a la version oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: Gated DeltaNet (atencion lineal) + QSA (atencion dispersa) + vision encoder + MTP |
| Parametros totales | 56.823.261.843 (35B MoE + 20B tabla PLE + 2B MTP + encoder de vision) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 W4A16 (group_size 32, escalas E8M0) en expertos enrutados; FP8-E4M3 en tabla PLE; BF16 en atencion, vision, MTP, routers, embeddings y lm_head |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, mxfp4-pack-quantized) |

## Arquitectura y entrenamiento

El modelo base combina 30 capas de atencion lineal Gated DeltaNet con 10 capas de atencion dispersa QSA (mas un indexer), hiperconexiones de cuatro flujos y un encoder de vision de 27 bloques. El MoE consta de 40 capas con 30.720 matrices de expertos enrutados. Sobre el transformer se anade una tabla PLE de n-gramas de 20.000 millones de parametros repartida en 128 shards, que vLLM sirve desde RAM del host o SSD NVMe en lugar de la VRAM de la GPU, y 31 tensores MTP/NextN para decodificacion especulativa.

Esta publicacion no entrena el modelo: cuantiza el checkpoint de Qwen/Qwen4-35B-A3B fijado en el commit 849378c8db0d4537b7c6731738147378729d8920. La innovacion tecnica esta en la cuantizacion. Cada bloque de 32 elementos de las 30.720 matrices de expertos busca el exponente E8M0 potencia de dos que minimiza el error cuadratico de reconstruccion del peso, lo que produce un SQNR medio medido de 18,897 dB (RMSE relativo aproximado del 11,35%). La tabla PLE se cuantiza a FP8-E4M3 con weight_scale 0,005126953125 y global_amax 2,296875, bit a bit identica a la version oficial FP8. Todo el nucleo protegido (atencion, vision, MTP, routers, LayerNorms, embeddings, lm_head) permanece en BF16 byte a byte. El proceso es reproducible: se publican SHA256SUMS, quantization-run.json y los scripts en el repositorio qwen4-35b-a3b-quant.

## Capacidades

- Generacion de texto y razonamiento multilingue en ingles, chino y otros idiomas.
- Comprension de imagen y texto (pipeline image-text-to-text) mediante el encoder de vision de 27 bloques, que se mantiene en BF16.
- Razonamiento multi-paso y decodificacion especulativa mediante los tensores MTP/NextN, conservados en BF16.
- Capacidad de expertos Mixture-of-Experts con 3.000 millones de parametros activos por token.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible; depende del modelo base.
- Soporte de agentes: no confirmado en la informacion disponible.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en una unica GPU de consumo: con 23,64 GiB de pesos residentes, el modelo cabe en una RTX 5090 de 32 GB dejando unos 8,4 GiB para cache KV y concurrencia, lo que permite servir un MoE multimodal de 56.800 millones de parametros en hardware de estacion de trabajo.
- Inferencia multimodal de imagen y texto: el encoder de vision en BF16 permite tareas de descripcion de imagenes, respuesta a preguntas visuales y extraccion de informacion de documentos dentro de un pipeline image-text-to-text en vLLM.
- Servicio de chat multilingue: los idiomas en y zh con soporte multilingue lo hacen adecuado para atencion al cliente bilingue, aunque la longitud de contexto no esta documentada y debe validarse antes de fijar politicas de truncado.
- Procesamiento por lotes en servidores Hopper o Ampere: mediante vLLM con Marlin W4A16 puede ejecutarse en H100, A100 y L40S, lo que permite reutilizar infraestructura existente sin migrar a Blackwell.
- Despliegue en AMD: el formato MXFP4 es compatible con MI350X y MI355X sobre ROCm, lo que ofrece una alternativa de hardware para entornos que no usan NVIDIA.
- Prototipado e investigacion: al ser reproducible con SHA256SUMS y scripts abiertos, sirve para estudiar el impacto de la cuantizacion MXFP4 en calidad y latencia comparandolo con el checkpoint BF16 y el FP8 oficial.
- Razonamiento asistido con decodificacion especulativa: los tensores MTP en BF16 permiten activar la decodificacion especulativa nativa del modelo base para reducir latencia en generacion autoregresiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos medidos que aporta el autor son de fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| SQNR medio de reconstruccion de pesos (expertos enrutados) | 18,897 dB |
| RMSE relativo de pesos aproximado | 11,35% |
| Matrices de expertos cuantizadas | 30.720 / 30.720 (40 capas MoE) |
| Shards PLE cuantizados a FP8 | 128 / 128 |
| Pesos residentes en GPU | 23,64 GiB (15,95 expertos + 7,69 resto BF16) |
| Tabla PLE (RAM / SSD) | 19,07 GiB (FP8) |
| Reduccion de VRAM frente a BF16 | 65,1% |
| Reduccion de VRAM frente a FP8 oficial | 36,0% |

## Requisitos de hardware

- VRAM estimada para inferencia: 23,64 GiB de pesos en GPU; la tabla PLE de 19,07 GiB se sirve desde RAM del host o SSD NVMe. Con cache KV adicional, una GPU de 32 GB es el minimo practico.
- GPU recomendadas: RTX 5090 (32 GB), RTX PRO 6000, DGX Spark y B200 en Blackwell; H100, A100 y L40S en Hopper y Ampere mediante vLLM con Marlin W4A16; MI350X y MI355X en AMD con ROCm.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB, con aproximadamente 8,4 GiB libres para cache KV y concurrencia.
- Opciones de despliegue: vLLM es la libreria declarada (formato compressed-tensors mxfp4-pack-quantized). No se confirma soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Pesos en GPU | Tabla PLE | Formato | Licencia |
|---|---|---:|---:|---|---|
| Qwen4-35B-A3B (BF16) | 56,8B | 67,69 GiB | 38,15 GiB (BF16) | BF16 | Apache 2.0 |
| Qwen4-35B-A3B-FP8 (oficial) | 56,8B | 36,96 GiB | 19,07 GiB (FP8) | FP8 | Apache 2.0 |
| IteraCompute/Qwen4-35B-A3B-NVFP4 | 56,8B | 24,58 GiB | 19,07 GiB (FP8) | NVFP4 | Apache 2.0 |
| IteraCompute/Qwen4-35B-A3B-MXFP4 (este) | 56,8B | 23,64 GiB | 19,07 GiB (FP8) | MXFP4 W4A16 | Apache 2.0 |

Frente a la variante NVFP4 del mismo autor, esta version ocupa 0,94 GiB menos en GPU y esta pensada para maxima compatibilidad de hardware (Blackwell, Hopper, Ampere y ROCm), mientras que NVFP4 queda restringido al ecosistema Blackwell. No se dispone de datos de benchmarks de calidad para comparar el rendimiento de tareas entre estas variantes.

## Limitaciones y advertencias

- La cuantizacion introduce un error de reconstruccion de pesos con SQNR de 18,897 dB (RMSE relativo del 11,35%); la degradacion de calidad frente a BF16 no se ha medido con benchmarks de tareas en la informacion disponible.
- La tabla PLE de 20.000 millones de parametros debe servirse desde RAM del host o SSD NVMe; un aprovisionamiento insuficiente de RAM o un almacenamiento lento penalizara la latencia.
- La longitud de contexto no esta documentada, lo que impide dimensionar el cache KV y la concurrencia con precision; debe validarse empiricamente.
- El soporte de tool calling, agentes y modo thinking no esta confirmado en la informacion disponible y depende del modelo base.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; al derivar de un modelo base de Alibaba, hereda los sesgos de sus datos de entrenamiento, no detallados aqui.
- Licencia Apache 2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- El soporte esta declarado para vLLM con el formato compressed-tensors; otros motores de inferencia no estan confirmados y podrian no cargar los pesos MXFP4.
- El modelo tiene solo 44 descargas y 1 like en el momento de la consulta, por lo que la validacion por parte de la comunidad es todavia muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/Qwen4-35B-A3B-MXFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NVFP4 del mismo autor: https://huggingface.co/IteraCompute/Qwen4-35B-A3B-NVFP4
- Repositorio de scripts de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Coleccion de modelos FP4 del autor: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
