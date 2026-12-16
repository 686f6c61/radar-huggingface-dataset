# LuminaryAnalytics/DeepSeek-V4.1-Flash-1214-E8G2

## Resumen

DeepSeek-V4.1-Flash-1214-E8G2 es una cuantizacion experimental de 2 bits del modelo de mezcla de expertos (MoE) DeepSeek-V4.1-Flash-1214, publicado por el usuario LuminaryAnalytics. El modelo base, de 552.000 millones de parametros totales y 40 capas, se comprime de 288,8 GB en MXFP4 a 136,0 GB mediante el esquema propietario E8G2, que empaqueta cada 8 pesos en un entero de 16 bits (8 bits de signo y un indice de 8 bits sobre un unico codebook Lloyd-Max FP16 de 4 KB). El resultado completo ocupa 145,6 GB, o 153,6 GB si se incluye el drafter de decodificacion especulativa DSpark de 3 capas.

La relevancia de esta ficha radica en que propone una via para ejecutar un modelo MoE de 552B en hardware de consumo: con streaming desde SSD NVMe sin cache, el modelo completo se ejecuta en 15,4-23,4 GB de RAM total en Apple Silicon, a 3-6 tokens por segundo, y el autor ha medido kernels CUDA en una RTX 5090 de 32 GB. Es, por tanto, una propuesta de investigacion sobre compresion extrema y ejecucion fuera de VRAM, no un modelo nuevo ni un checkpoint de produccion.

La informacion disponible sobre el modelo base es escasa: la model card se centra en el esquema de compresion y en los benchmarks de ejecucion, y no documenta la arquitectura interna, los datos de entrenamiento ni el contexto del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, texto); el esquema de atencion del modelo base no se detalla en la informacion disponible |
| Parametros totales | 552B (543,6B en 15.360 expertos enrutados + 8,4B en backbone de precision completa) |
| Parametros activos | 6 expertos enrutados por paso (k=6); el numero exacto de parametros activos no se indica en la informacion disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | E8G2 a 2,000 bpw exactos en los expertos enrutados (DCT-II por bloques de 256 + codebook universal de 4 KB); backbone en FP8 (mxfp8), BF16 o FP32 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX); incluye `e8g2_basis_cb.safetensors` y `dspark_mtp.safetensors` |

## Arquitectura y entrenamiento

El modelo base es un MoE de 40 capas con 15.360 expertos enrutados que suman 543,6B de parametros, mas un backbone de 8,4B en precision completa (FP8/BF16/FP32). La cuantizacion E8G2 actua solo sobre las matrices de pesos de los expertos enrutados: cada matriz se rota dos veces mediante una DCT-II con signo por bloques de 256 (con una cache L1 de 256 KB, sin ocupar disco), y cada grupo de 8 pesos se empaqueta en un entero de 16 bits compuesto por 8 bits de signo y un indice de 8 bits sobre un unico codebook FP16 Lloyd-Max de 4 KB compartido por todos los expertos. No hay codebooks por experto, ni codificacion entropica de longitud variable, ni buffer descomprimido en VRAM.

El paquete incluye un drafter DSpark de 3 capas y 7,95 GB (`dspark_mtp.safetensors`) para decodificacion especulativa, con paridad greedy bit-exacta en 40 de 40 capas segun el autor. Se omiten las tablas Engram de n-gramas de 197 GB (capas 1 y 14) y el codificador de vision, siguiendo el modelo de texto nativo de `mlx_lm`. No se documentan en la informacion disponible los datos de entrenamiento, el proceso de alineacion (RLHF/DPO) ni innovaciones del modelo base distintas de las del esquema de compresion.

## Capacidades

- Generacion de texto y conversacion en modo texto (pipeline `text-generation`, tag `conversational`).
- Razonamiento y matematicas: el autor reporta 4,70 tokens por paso con DSpark en regimen SSD para tareas de matematicas, lo que sugiere soporte de razonamiento, aunque no se detallan capacidades especificas.
- Generacion de codigo: el benchmark de DSpark reporta 3,98 tokens por paso en regimen de codigo.
- Decodificacion especulativa nativa mediante el drafter DSpark de 3 capas (hasta 3,72-4,70 tokens por paso en streaming SSD).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling y uso de agentes: no documentados en la informacion disponible.
- Vision: el codificador de vision del modelo base se omite en este paquete, por lo que no hay soporte multimodal.

## Casos de uso

- Investigacion en compresion extrema de MoE: el paquete permite reproducir el esquema E8G2 sobre un MoE de 552B y medir el impacto de 2,000 bpw en calidad y velocidad, con scripts de ejecucion incluidos en `torus_compress/`.
- Ejecucion de un modelo de 552B en un Mac con 192 GiB o mas de RAM unificada: con el modelo completo en memoria y DSpark se alcanzan 23-27 tokens por segundo, util para experimentacion local sin GPU de datacenter.
- Streaming desde SSD NVMe en equipos de 16-24 GB de RAM: el modo `--stream-ssd` con cache LRU de 6 GB ejecuta el modelo completo a 3-6 tokens por segundo, adecuado para prototipos y pruebas de concepto en portatiles o equipos de gama media.
- Validacion de kernels CUDA para inferencia fuera de VRAM: el benchmark `bench_cuda_e8g2.cu` mide el kernel fusionado E8G2 (1.556,7 Gweights/s con k=6 en una RTX 5090) y el pipeline asincrono de PCIe de 40 capas con doble buffer, util para ingenieros que desarrollen tecnicas de offloading.
- Estudio de decodificacion especulativa con drafter acoplado: el DSpark de 3 capas permite comparar regimenes con y sin especulacion en el mismo checkpoint, con paridad greedy verificada.
- Evaluacion de cache de expertos: el autor reporta tasas de acierto del 53,5-62,1% cacheando solo 16 de 384 expertos (4,2%, 5,66 GB), un caso de estudio para diseno de politicas de cache en MoE.
- Base para portar el esquema a otros MoE: la combinacion de DCT-II por bloques y codebook universal de 4 KB es independiente del modelo y puede aplicarse a otros checkpoints con estructura de expertos.

## Benchmarks y rendimiento

El autor publica mediciones de ejecucion en vivo, no de calidad del modelo (no hay MMLU, HumanEval ni GSM8K en la informacion disponible).

Generacion de texto de 552B en Apple M3 Ultra (MLX):

| Regimen | RAM activa GPU | RAM total | k activo | Tokens/paso | Decode medio | Decode pico |
|---|---|---|---|---|---|---|
| E8G2 en RAM completa (k=6) | 145,6 GB | 145,6 GB | 6,00/6 | 1,00 | 17,51 tok/s | 17,76 tok/s |
| E8G2 en RAM + DSpark | 153,6 GB | 153,6 GB | 6,00/6 | 3,45 (3,98 codigo) | 23,13 tok/s | 26,68 tok/s |
| E8G2 en SSD NVMe (F_NOCACHE) | 9,73 GB | 15,4 GB | 6,00/6 | 1,00 | 3,06 tok/s | 3,07 tok/s |
| SSD NVMe + Nucleus (p=0,75) | 9,73 GB | 15,4 GB | 4,01/6 | 1,00 | 3,41 tok/s | 3,45 tok/s |
| SSD NVMe + DSpark | 17,68 GB | 23,4 GB | 6,00/6 | 3,72 (4,70 matematicas) | 4,65 tok/s | 5,99 tok/s |

Kernels CUDA en NVIDIA GeForce RTX 5090 (32 GB, sm_120, 170 SMs):

| Medicion | Valor observado |
|---|---|
| Paridad FP32 frente a referencia CPU (4608x5120) | max_abs_diff = 8,35e-7 |
| Kernel E8G2 fusionado en VRAM (k=1 experto, 35,4M pesos) | 0,0288 ms (1.229,9 Gweights/s) |
| Kernel E8G2 fusionado en VRAM (k=6 expertos, 212,3M pesos) | 0,1364 ms (1.556,7 Gweights/s = 3,113 TB/s BF16-eq) |
| PCIe asincrono con doble buffer, 40 capas (2 fallos/capa, B=1) | 49,60 ms (14,28 GB/s) |
| PCIe asincrono + DSpark (2 fallos/capa, B=6) | 50,16 ms (99% del computo de verificacion oculto; 78,7 tok/s MoE) |

El autor proyecta 60-100+ tok/s extremo a extremo en un escritorio con PCIe Gen5 x16 nativo, pero no hay medicion end-to-end publicada en RTX 5090: el runner PyTorch/CUDA completo desde SSD/DDR5 esta anunciado como siguiente lanzamiento.

## Requisitos de hardware

- VRAM/RAM para inferencia en RAM completa: 145,6 GB sin DSpark y 153,6 GB con DSpark; se recomiendan 192 GiB o mas de memoria unificada en Apple Silicon.
- Streaming desde SSD NVMe: 15,4 GB de RAM total sin DSpark y 23,4 GB con DSpark (con cache de 6 GB de expertos, 16 de 384).
- GPU recomendadas: Apple M3 Ultra con 192 GiB o mas para el modo RAM completa; NVIDIA RTX 5090 (32 GB) validada a nivel de kernel CUDA y pipeline PCIe, pero sin runner end-to-end publicado.
- Cabe en GPU de consumo: solo en regimen de streaming desde SSD/DDR5; en una RTX 5090 el modelo completo no cabe en VRAM (145,6 GB frente a 32 GB).
- Opciones de despliegue: MLX y `mlx-lm` (requiere `mlx >= 0.32` con soporte `deepseek_v41`) para Apple Silicon; kernels CUDA propios (`geotier_cuda.cu`, `bench_cuda_e8g2.cu`) para NVIDIA. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 17,51-26,68 tok/s en M3 Ultra con RAM completa; 3,06-5,99 tok/s en streaming SSD; 49,60-50,16 ms por paso de 40 capas en el pipeline PCIe de la RTX 5090.

## Comparativa con modelos similares

No hay datos de calidad del modelo base en la informacion disponible, por lo que la comparativa se limita a caracteristicas estructurales y de despliegue.

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-E8G2 (este) | 552B totales, MoE de 40 capas | No disponible | 2,000 bpw en expertos (E8G2), backbone FP8/BF16/FP32 | MIT | Hugging Face, 0 descargas, 0 likes |
| DeepSeek-V4.1-Flash-1214 (base) | 552B totales, MoE de 40 capas | No disponible | MXFP4 (288,8 GB) | MIT | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es una cuantizacion de 2 bits: la perdida de calidad frente al modelo base no esta cuantificada en la informacion disponible; no hay evaluaciones de perplejidad ni de benchmarks de calidad.
- El paquete omite las tablas Engram de n-gramas de 197 GB y el codificador de vision, por lo que no reproduce el comportamiento completo del modelo base.
- No hay runner end-to-end en CUDA/PyTorch para RTX 5090: las cifras de la GPU son de kernels y pipeline PCIe, no de generacion completa.
- El proyecto tiene 0 descargas y 0 likes, fue creado y actualizado el 16 de diciembre de 2026, y el autor es un usuario individual; no hay evidencia de validacion independiente.
- El esquema E8G2 y sus scripts son codigo propio del autor, no integrados en `mlx-lm` ni en otras librerias estandar.
- La licencia MIT del paquete no exime de verificar la licencia y las condiciones del modelo base DeepSeek-V4.1-Flash-1214 antes de uso comercial.
- El rendimiento en streaming SSD (3-6 tok/s) es bajo para uso interactivo en produccion.
- Riesgo de alucinacion y sesgos del modelo base: no documentados en la informacion disponible.
- Idiomas soportados y longitud de contexto: no disponibles, lo que impide evaluar el uso multilingue o con contextos largos.

## Enlaces

- Hugging Face: https://huggingface.co/LuminaryAnalytics/DeepSeek-V4.1-Flash-1214-E8G2
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Paper (Zenodo DOI): https://doi.org/10.5281/zenodo.25259531
- Repositorio de scripts: carpeta `torus_compress/` dentro del repositorio de Hugging Face (no se proporciona URL independiente)
