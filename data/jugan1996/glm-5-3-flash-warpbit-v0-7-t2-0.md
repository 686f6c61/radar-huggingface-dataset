# Jugan1996/GLM-5.3-Flash-WarpBit-v0.7-T2.0

## Resumen

GLM-5.3-Flash-WarpBit-v0.7-T2.0 es un checkpoint cuantizado del modelo base zai-org/GLM-5.3-Flash, un transformer MoE de aproximadamente 328.000 millones de parametros totales con 288 expertos enrutados. Lo publica el usuario Jugan1996 en Hugging Face y aplica el formato propietario WarpBit v0.7 (variante warpbit_v7_moe_native), una cuantizacion data-free que no requiere conjunto de calibracion ni destilacion KL. El resultado es un peso de 77,917 GiB que comprime el original FP8 (305,8 GiB) por un factor de 3,92x y el BF16 (~611 GiB) por ~7,8x.

La relevancia practica del checkpoint es que permite ejecutar un modelo MoE de 328B en una unica GPU de 96 GB (RTX PRO 6000), en dos H100/A100 de 80 GB, en dos Hygon DCU de 64 GB o en una AMD MI300X de 192 GB, algo inviable en precision original en hardware de un solo nodo. La cuantizacion combina una rotacion ortogonal Rand-Sign H_128 de una sola pasada (FWHT, 2x mas rapida que el esquema F2-Chirp de v0.6) con TCQ de 1024 estados y escala FP16 por fila sin parametro s0, lo que reduce el bitrate efectivo de los expertos a 2,0039 b/w (K=4096) o 2,0104 b/w (K=1536). Las capas densas, atencion, expertos compartidos y embeddings usan WarpBit-H4 a 4,125 b/w.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (288 expertos enrutados, capas 3-45) con capas densas 0-2 y MTP |
| Parametros totales | ~328B (segun model card del checkpoint) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | WarpBit v0.7 (2,0 bits efectivos en expertos, 4,125 b/w en capas densas), FP8 y BF16 en el modelo base |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 83,7 GB) |

## Arquitectura y entrenamiento

El modelo base zai-org/GLM-5.3-Flash es un transformer de mezcla de expertos con 288 expertos enrutados en las capas 3 a 45, capas densas en las capas 0 a 2 y un modulo MTP (multi-token prediction). El checkpoint cuantizado conserva routers, normas, Conv1D, gates y MTP en BF16/FP32 sin perdida, mientras que aplica cuantizacion agresiva solo a las matrices de pesos de los expertos y a las capas densas/atencion/embeddings.

La innovacion tecnica del checkpoint es el esquema WarpBit v0.7: rotacion ortogonal Rand-Sign H_128 implementada con una FWHT de una sola pasada (soporte completo 128/128, 2x mas rapida que el F2-Chirp de v0.6), TCQ de 1024 estados con escala FP16 por fila y eliminacion del parametro s0, lo que ahorra 0,246 b/w de side-information. El SQNR medido es de 11,089 dB en los expertos enrutados y 19,875 dB en las capas densas con WarpBit-H4. La cuantizacion es data-free: no se uso conjunto de calibracion ni destilacion KL, y el cuantizador es de codigo cerrado. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en el modelo base GLM-5.3-Flash (capacidades heredadas, no detalladas en la model card del checkpoint).
- Soporte de MTP (multi-token prediction), preservado en BF16/FP32 en el checkpoint.
- Capacidades de codigo, matematicas y tool calling: no disponibles en la informacion proporcionada para este checkpoint concreto.
- Capacidades multilingues: no disponibles.
- Capacidades de vision o audio: no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Despliegue de un MoE de 328B en una unica GPU de 96 GB: el checkpoint cabe en una RTX PRO 6000 96 GB, lo que permite servir el modelo sin sharding entre nodos y simplifica la infraestructura de inferencia.
- Inferencia distribuida en 2x H100/A100 80 GB: con ~40 GiB por tarjeta, se puede tensor-parallel en dos GPUs de gama alta, util en entornos con nodos de 2x80 GB.
- Evaluacion en AMD MI300X 192 GB: el checkpoint cabe holgadamente en una MI300X, lo que permite probar el modelo en aceleradores AMD con ROCm.
- Experimentacion con cuantizacion extrema en investigacion: el formato WarpBit v0.7 a ~2 b/w efectivos sirve como referencia para estudiar el impacto de TCQ y rotaciones ortogonales en calidad de modelos MoE.
- Servido con vLLM: el tag vllm indica compatibilidad con el runtime, lo que permite integrar el modelo en pipelines de inferencia de produccion con batching continuo.
- Pruebas de concepto en entornos con 2x Hygon DCU 64 GB: el checkpoint cabe con ~40 GiB por tarjeta, habilitando evaluacion en hardware domestico chino.
- Reproduccion de la canalizacion WarpBit: el repositorio Lishu-Technologies/WarpBit permite reconstruir el checkpoint desde el modelo base y validar el procedimiento de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de cuantizacion:

| Metrica | Valor medido |
|---|---|
| Tamano original FP8 / BF16 | 305,8 GiB / ~611 GiB |
| Tamano WarpBit v0.7 (T2.0) | 77,917 GiB |
| Factor de compresion vs FP8 / BF16 | 3,92x / ~7,8x |
| Bitrate efectivo en expertos | 2,0039 b/w (K=4096) / 2,0104 b/w (K=1536) |
| SQNR expertos enrutados | 11,089 dB |
| SQNR capas densas (H4) | 19,875 dB |

## Requisitos de hardware

- VRAM estimada para inferencia: 77,917 GiB de pesos en GPU; con overhead de KV cache y activaciones se recomienda al menos 96 GB para contexto largo.
- GPU recomendadas: NVIDIA RTX PRO 6000 96 GB (una sola tarjeta), H200 141 GB, 2x H100/A100 80 GB, AMD MI300X 192 GB, 2x Hygon DCU 64 GB.
- Cabe en consumer GPU: no, el checkpoint de 77,917 GiB supera la VRAM de cualquier GPU de consumo (RTX 4090 24 GB, RTX 5090 32 GB).
- Opciones de despliegue: runtime WarpBit (repositorio Lishu-Technologies/WarpBit, con soporte CUDA y ROCm/HIP) y vLLM segun los tags del repositorio. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GLM-5.3-Flash-WarpBit-v0.7-T2.0 | ~328B MoE (2 b/w efectivos) | no disponible | MIT | Hugging Face (Jugan1996) |
| zai-org/GLM-5.3-Flash (base FP8) | ~328B MoE | no disponible | MIT | Hugging Face |
| zai-org/GLM-5.3-Flash (base BF16) | ~328B MoE | no disponible | MIT | Hugging Face |

No se dispone de datos de rendimiento del checkpoint cuantizado frente al modelo base ni frente a alternativas de otros fabricantes, por lo que la comparativa se limita a tamano, formato y licencia.

## Limitaciones y advertencias

- La cuantizacion a ~2 b/w en expertos con SQNR de 11,089 dB implica una perdida de calidad perceptible frente al modelo base; no hay evaluaciones publicadas que cuantifiquen esa degradacion en tareas reales.
- El cuantizador es de codigo cerrado y el checkpoint es data-free, por lo que no se puede reproducir el proceso de calibracion ni auditar el codebook.
- El binding VaultKey en warpbit/v6/f2_fastreg.py es ofuscacion determinista de codebook, no DRM criptografico; no debe tratarse como proteccion de propiedad intelectual.
- La licencia MIT del modelo base se aplica a los pesos derivados, pero el runtime WarpBit tiene su propio portal empresarial (github.lishudijun.com) cuyas condiciones no se detallan en la model card.
- El repositorio tiene 3 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni validacion independiente.
- No se dispone de informacion sobre sesgos, idiomas soportados, contexto maximo ni riesgo de alucinacion especifico del checkpoint.
- El checkpoint requiere el runtime WarpBit o una implementacion compatible con las kernels v0.7 (RandSign-H128 y zero-s0 MoE); no es un safetensors estandar cargable por transformers sin soporte especifico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jugan1996/GLM-5.3-Flash-WarpBit-v0.7-T2.0
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Repositorio del runtime WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Portal y licencias empresariales: https://github.lishudijun.com
- Contacto: founder@lishudijun.com
