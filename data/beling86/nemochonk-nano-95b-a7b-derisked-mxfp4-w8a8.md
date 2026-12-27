# Beling86/NemoChonk-Nano-95B-A7B-Derisked-MXFP4-W8A8

## Resumen

NemoChonk-Nano-95B-A7B-Derisked-MXFP4-W8A8 es una cuantizacion "Option A1 (v2-H256)" del modelo Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked, publicada por el usuario Beling86. Se trata de un checkpoint de 53,089 GiB (12 shards de hasta 4,50 GiB) diseñado especificamente para servir en una unica GPU de 64 GiB Ampere SM80 (NVIDIA CMP 170HX), y es 5,91 GiB mas pequeño que el original multimodal de 59,00 GiB tras eliminar la torre de vision.

El modelo mantiene intactos y bit-exactos los 59.392 pesos de expertos enrutados en formato MXFP4 nativo (46,22 GiB, 28 capas MoE de backbone mas 1 capa MoE MTP), ejecutados via Humming en SM80, y cuantiza las 258 lineales del tronco a W8A8 INT8 aplicando una rotacion ortogonal Hadamard por bloques H_256 junto con GPTQ secuencial con Cholesky en Triton. El resultado reduce el KL medio un 36,9 % y el p99.9 un 52,9 % respecto a la receta v1 SmoothQuant + GPTQ al mismo tamaño.

Es relevante ahora porque demuestra una via practica para desplegar un modelo MoE de 95B parametros totales y 7B activos en hardware Ampere de gama profesional con 64 GiB, un perfil de VRAM historicamente problematico para checkpoints MoE de esta envergadura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con tronco hibrido (GDP con `causal_conv1d` + `chunk_gated_delta_rule` con `num_householder=3`, DSA NoPE MQA, RMSNormGated `group_size=64`) y 29 capas MoE (28 backbone + 1 MTP) |
| Parametros totales | 95B (segun nomenclatura del modelo) |
| Parametros activos | 7B (segun nomenclatura del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 nativo (QAT) en expertos enrutados; W8A8 INT8 en 258 lineales del tronco; BF16 en embeddings, LM head, routers, indexadores DSA, `w_beta`, `w_decay`, `conv1d`, normas, `shared_experts.w2`, `ffn.ffn.w2` y `routed_expert_down_proj` |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | Safetensors (12 shards, checkpoint de 53,089 GiB) |
| Vocabulario | 262.144 tokens |
| Tamano del repositorio | 57,0 GB |
| Modelo base | Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked |
| Descargas / likes (a fecha del registro) | 0 / 0 |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del modelo base, que combina un tronco con bloques GDP (causal_conv1d, chunk_gated_delta_rule con `num_householder=3` y RMSNormGated con `group_size=64`), atencion DSA NoPE MQA, y un componente MoE con 29 capas (28 de backbone mas 1 de MTP de 3 tokens). Los 59.392 pesos de expertos enrutados se conservan en su cuantizacion MXFP4 QAT original sin modificar (KL = 0,000 en expertos enrutados), y se ejecutan de forma nativa en SM80 mediante el backend Humming.

La cuantizacion se aplico sobre las 258 lineales del tronco en W8A8 INT8. La calibracion empleo 48 x 512 = 24.576 tokens en modo S block-sequential con conexion residual de tres flujos (`WideResidualConnection`), activando los tres componentes (GDP, DSA y ejecucion MXFP4 de expertos en GPU). Antes del redondeo se aplico una rotacion ortogonal Hadamard por bloques de tamaño 256 (`hadamard_block_size: 256` en `params.json`, `alpha=0.0`, sin distorsion SmoothQuant), lo que divide de forma exacta todas las dimensiones de entrada del tronco (3072, 1536, 4096, 768, 12288) sin padding ni VRAM extra. El redondeo se hizo con GPTQ secuencial con Cholesky fusionado en Triton (`block_size=128`, `damp_frac=0.01`). Ademas, se elimino la torre de vision (3,11 GiB, 276 tensores), quedando un modelo solo-texto mas MTP de 3 tokens.

## Capacidades

- Generacion de texto en unica-modalidad (solo texto; la torre de vision fue eliminada).
- Razonamiento multi-paso y ejecucion por bloques MoE con 7B parametros activos.
- Prediccion multi-token (MTP) de 3 tokens, util para decodificacion especulativa.
- Soporte de decodificacion especulativa mediante la capa MTP integrada.
- Soporte de cuantizacion W8A8 INT8 en el tronco para aceleracion en SM80.
- Compatibilidad con vLLM (incluido parche para expertos MXFP4 enrutados en `vllm_patches/mxfp4_routed_experts.py`) y backend Humming para ejecucion nativa MXFP4 en SM80.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no documentado en la informacion disponible.

## Casos de uso

- Inferencia de un MoE 95B/7B en una unica GPU de 64 GiB SM80: el checkpoint de 53,089 GiB encaja en VRAM de una NVIDIA CMP 170HX, permitiendo servir un modelo de esta escala sin paralelismo tensorial ni pipelines multi-nodo.
- Despliegue econoomico en clústeres Ampere de segundo nivel (CMP 170HX, A100 40/80 GB con recortes): la cuantizacion INT8 del tronco junto con expertos MXFP4 reduce el peso aproximadamente un 42 % respecto al BF16 de 95B y encaja en placas de 64 GiB.
- Sustitucion directa del modelo base en texto: al haberse eliminado la torre de vision, el modelo se orienta a tareas solo-texto y libera 3,11 GiB de VRAM para el cache de atencion o para el propio tronco cuantizado.
- Evaluacion de recetas de cuantizacion hacia SM80: los archivos de calibracion, la receta GPTQ y el script `vllm_patches/mxfp4_routed_experts.py` sirven como plantilla reproducible para cuantizar otros MoE con dimensiones compatibles con `H_256`.
- Servicio de chat o generacion larga con MTP: la capa MTP de 3 tokens y la decodificacion especulativa asociada reducen la latencia por token cuando se integra con vLLM.
- Experimentacion en investigacion de cuantizacion: el checkpoint sirve como referencia para medir el efecto de la rotacion Hadamard por bloques H_256 frente a SmoothQuant clasico en un MoE real con expertos MXFP4 preentrenados por QAT.
- Aplicaciones internas con licencia restringida: al estar bajo mistral-5-ecosystem-open-weight-license, es aplicable en entornos que cumplan sus terminos (por ejemplo, uso interno o proyectos con la exencion comercial de la licencia Mistral).

## Benchmarks y rendimiento

La model card publica una comparativa de divergencia KL sobre vocabulario completo de 262.144 tokens en FP32, medida sobre 24 secuencias de 512 tokens (12.264 posiciones) disjuntas del conjunto de calibracion, con PPL de referencia 3,690.

| Metrica | v1 (SmoothQuant + GPTQ) | v2-H256 (esta version) | D vs v1 |
|---|---:|---:|---:|
| Tamano del checkpoint | 53,089 GiB | 53,089 GiB | 0,000 GiB |
| Mean KL (±SEM) | 0,003124 ± 0,000121 | 0,001973 ± 0,000069 | -36,9 % |
| Median KL | 0,000722 | 0,000397 | -45,0 % |
| p90 / p95 / p99 KL | 0,00728 / 0,01138 / 0,03005 | 0,00480 / 0,00755 / 0,02235 | -25,6 % (p99) |
| p99,9 / Max KL | 0,16028 / 0,97579 | 0,07548 / 0,43206 | -52,9 % / -55,7 % |
| Top-1 agreement | 98,06 % | 98,14 % | +0,08 pp |
| Perplejidad (Ref a Quant) | 3,690 a 3,694 | 3,690 a 3,694 | 0,000 |

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni similares).

## Requisitos de hardware

- VRAM para inferencia: el checkpoint ocupa 53,089 GiB en disco y esta pensado para una GPU de 64 GiB; el original multimodal ocupaba 59,00 GiB (diferencia de -5,91 GiB tras quitar la torre de vision). El cache KV y el estado de atencion requieren VRAM adicional.
- GPU recomendadas: NVIDIA CMP 170HX (SM80, 64 GiB) como objetivo principal; cualquier GPU Ampere con al menos 64 GiB de VRAM efectivos, o mayor. No se mencionan H100 ni placas Hopper en la model card.
- Compatibilidad con consumer GPU: no es viable en RTX 4090 (24 GiB) ni en tarjetas de 24 a 48 GiB sin reduccion adicional de la precision de los expertos MXFP4 o division multi-GPU.
- Opciones de despliegue: vLLM con el parche `vllm_patches/mxfp4_routed_experts.py` (que lee `hadamard_block_size: 256` de `params.json` y aplica H_256 cacheadamente en `_MistralW8A8Int8LinearMethod.apply`, no-op cuando el valor es 0, seguro con CUDA graphs); ejecucion nativa de expertos MXFP4 via Humming en SM80.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Hoja de instrucciones de servicio disponible en `how_to_serve.md` del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Derisked-MXFP4-W8A8 (este) | 95B totales / 7B activos, 53,089 GiB checkpoint | no disponible | KL medio 0,001973 frente al maestro; Top-1 98,14 % | mistral-5-ecosystem-open-weight-license | Hugging Face (Beling86) |
| Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked (modelo base) | 95B / 7B | no disponible | PPL 3,690 de referencia en la evaluacion | no disponible | Hugging Face |
| Version v1 del propio autor (SmoothQuant + GPTQ) | 95B / 7B, 53,089 GiB | no disponible | KL medio 0,003124; Top-1 98,06 % | mistral-5-ecosystem-open-weight-license | no disponible como enlace independiente |

No se dispone de comparativas frente a modelos de otras familias (Qwen, Llama, DeepSeek) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo solo-texto: la torre de vision fue eliminada deliberadamente (3,11 GiB, 276 tensores), por lo que no hay capacidades de imagen.
- La licencia `mistral-5-ecosystem-open-weight-license` no es una licencia abierta estandar; antes de uso comercial en produccion hay que revisar `LICENSE.md` del repositorio y verificar las obligaciones de atribucion y restricciones aplicables.
- La cuantizacion introduce una deriva medible frente al modelo BF16 de referencia: p99,9 KL de 0,07548 y KL maximo de 0,43206, con perplejidad que sube 0,004 (3,690 a 3,694); el impacto es bajo en texto general pero puede agravarse en tareas sensibles a tokens raros.
- La ejecucion de expertos MXFP4 en SM80 depende del backend Humming y del parche vLLM incluido; no se garantiza portabilidad a otros entornos (por ejemplo, TGI o llama.cpp) sin trabajo adicional.
- El checkpoint requiere GPU de 64 GiB; no cabe en GPU consumer habituales.
- Descargas y likes del repositorio son 0 en el momento del registro; el modelo no ha sido validado de forma independiente por la comunidad.
- No se documentan idiomas soportados ni resultados en benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que la evaluacion cualitativa queda limitada a la metrica de divergencia KL del autor.
- Se recomienda revisar `how_to_serve.md` y `vllm_patches/mxfp4_routed_experts.py` para asegurar la coherencia de `hadamard_block_size` en `params.json` con el patch desplegado; un valor incorrecto podria degradar la precision.

## Enlaces

- Hugging Face: https://huggingface.co/Beling86/NemoChonk-Nano-95B-A7B-Derisked-MXFP4-W8A8
- Modelo base: https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Fichero de servicio incluido en el repositorio: `how_to_serve.md` (ruta relativa en la raiz del repo)
- Parche vLLM incluido: `vllm_patches/mxfp4_routed_experts.py` (ruta relativa en la raiz del repo)
- Licencia: `LICENSE.md` (ruta relativa en la raiz del repo)
- Papers, blogs, repositorios adicionales o demos: no disponibles en la informacion proporcionada.
