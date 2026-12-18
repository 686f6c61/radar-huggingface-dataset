# BobClawblaw/DeepSeek-V4.1-Flash-1214-EXL3-2.5bpw-dense6bpw-mcg

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.5bpw-dense6bpw-mcg es una cuantizacion EXL3 de tercera generacion del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario BobClawblaw. Se trata de un modelo Mixture-of-Experts (MoE) con 384 expertos enrutados y top-6, cuantizado con codebook `mcg` y `halves=5` para los expertos enrutados (2,5 bpw) y `halves=12` para las proyecciones densas (6,0 bpw), con el objetivo de ejecutarse en Apple Silicon de 256 GB (M3 Ultra / M5 Ultra) manteniendo una ventana de contexto de 1.048.576 tokens.

El modelo base, DeepSeek-V4.1-Flash-1214, se distribuye nativamente con expertos enrutados en FP4 y proyecciones densas en FP8 (escalas UE8M0 32x32), con un checkpoint de 475,3 GiB. Esta cuantizacion reduce el checkpoint a 175,3 GiB (167,3 GiB de pesos en memoria fija) excluyendo las tablas Engram empaquetadas, que se transmiten sin modificar desde SSD NVMe. El resultado es una perdida de perplejidad del +1,953% respecto al modelo nativo en una evaluacion de vocabulario completo de 129.280 tokens.

Su relevancia radica en que permite ejecutar un modelo de este tamano con contexto de 1M en hardware de consumo de gama alta (Mac Studio / Mac Pro con memoria unificada), algo inviable con el checkpoint nativo. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture-of-Experts) con expertos enrutados y shared experts; incluye torre de vision y modulo DSpark (`mtp.0..2`) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible (top-6 de 384 expertos enrutados) |
| Longitud de contexto | 1.048.576 tokens (1M) con TensorFold `dsv41_metal` y pool CSA2 KV |
| Tipos de cuantizacion | EXL3: 2,5 bpw (`mcg_5`, `halves=5`) en expertos enrutados; 6,0 bpw (`mcg_12`, `halves=12`) en proyecciones densas; 8,0 bpw (`mul1_16`, `halves=16`) en `lm_head`; embeddings, normas, routers, torre de vision y DSpark sin modificar |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 384 expertos enrutados y seleccion top-6, proyecciones densas (`attn.*`, `shared_experts.*`, `engram.wkv`), una torre de vision nativa y un drafter DSpark hibrido FP8/FP4 (`mtp.0..2`) para decodificacion especulativa. El modelo nativo emplea FP8 con escalas UE8M0 32x32 para las capas densas y FP4 para los expertos enrutados, con embeddings, normas, routers y torre de vision en BF16. La arquitectura incorpora tablas Engram externas (`L1`, `L14`) empaquetadas en los shards `model-00047/00048` (~188 GiB), que en esta cuantizacion se mantienen sin modificar y se transmiten desde SSD NVMe sin ocupar RAM fija.

La cuantizacion EXL3 se realizo con Hessianos completos en cascada sobre 256 muestras mixtas de prosa, codigo, matematicas y razonamiento. El codebook `mcg` permite kernels MoE enrutados de Metal 4 NAX sin sobrecarga ALU (`mcg_5`). El checkpoint resultante ocupa 175,3 GiB (167,3 GiB en memoria fija) frente a los 475,3 GiB del nativo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think) activable y desactivable.
- Razonamiento matematico: 50/50 en GSM8K-50 y 10/10 en la prueba de logica de 10 preguntas tanto con pensamiento activado como desactivado.
- Generacion de codigo: evaluado en el split Code con perplejidad 2,244 y top-1 del 95,19%.
- Vision multimodal nativa: soporte multi-imagen, hasta 64 imagenes por prompt (`--vision --vision-max-images 64`).
- Contexto largo de hasta 1M tokens con pool KV CSA2 compartido (`TF_DSV41_POOL_TOKENS=1048576`).
- Decodificacion especulativa mediante drafter DSpark hibrido FP8/FP4 (~2,7-2,8 ms por pasada).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y agentes: no disponible explicitamente en la informacion proporcionada.

## Casos de uso

- Analisis de repositorios completos en local: con 1M de contexto, el modelo puede ingerir bases de codigo enteras o grandes conjuntos de documentacion tecnica en una sola pasada sobre un Mac Studio con 256 GB de memoria unificada, sin fragmentar el contexto.
- Asistencia de programacion en estaciones de trabajo Apple Silicon: la cuantizacion a 2,5 bpw en expertos permite ejecutar el modelo con calidad casi nativa (top-1 del 95,19% en codigo) en M3 Ultra / M5 Ultra, integrandolo en editores y flujos de CI/CD locales.
- Procesamiento de documentos extensos con vision: la torre de vision nativa y el limite de 64 imagenes por prompt permiten analizar informes, diagramas y capturas en conjunto con texto largo, util para auditoria documental.
- Razonamiento matematico y logico de precision: los resultados de 50/50 en GSM8K-50 y 10/10 en la prueba de logica lo hacen adecuado para tutoria o verificacion de calculos en entornos sin conexion.
- Investigacion sobre cuantizacion y kernels Metal: el codebook `mcg` y los kernels Metal 4 NAX sin sobrecarga ALU lo convierten en una referencia reproducible para estudiar el impacto de la cuantizacion EXL3 en modelos MoE.
- Despliegue con concurrencia en Macs de 512 GB: el modelo esta disenado para alto rendimiento concurrente (`--parallel 8`), adecuado para servir a varios usuarios internos en un laboratorio o equipo de desarrollo.
- Evaluacion de agentes con contexto largo: el pool KV de 1M tokens y el drafter DSpark permiten mantener sesiones multi-turno muy largas con latencia controlada (~60-80 tok/s medidos en M5 Ultra).

## Benchmarks y rendimiento

Evaluacion de logits en FP64 sobre 65.472 tokens y vocabulario completo de 129.280 tokens:

| Split | PPL nativo | PPL 2,5 bpw mcg | Delta PPL | KL FP64 | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| Overall | 7,191 | 7,331 | +1,953% | 0,0683 | 90,19% | 99,43% |
| Code | 2,222 | 2,244 | +0,984% | 0,0465 | 95,19% | 99,66% |
| Technical | 12,522 | 12,739 | +1,738% | 0,0666 | 88,60% | 99,45% |
| C4 | 13,492 | 13,785 | +2,175% | 0,0753 | 88,26% | 99,22% |
| Wiki | 7,123 | 7,331 | +2,926% | 0,0849 | 88,69% | 99,38% |

Pruebas de calidad y agenticas en 1x Apple M5 Ultra 256 GB con contexto de 1M:

| Prueba | Resultado | Notas |
|---|---|---|
| Logica 10 preguntas (pensamiento off) | 10/10 (100,0%) | `max_tokens=16.384`, 0 truncados, 80,7 tok/s (68,8 s) |
| Logica 10 preguntas (pensamiento on) | 10/10 (100,0%) | `max_tokens=50.176`, 0 truncados, 0 fugas de etiquetas think, 60,0 tok/s (51,2 s) |
| GSM8K-50 | 50/50 (100,0%) | 0 errores, 0 cortes, 76,3 tok/s (29 s) |
| MMLU-57 estratificado | 48/57 (dato parcial) | El dato aparece truncado en la informacion disponible |

## Requisitos de hardware

- VRAM / memoria unificada: 167,3 GiB de pesos en memoria fija mas el pool KV CSA2 de 1M tokens; objetivo minimo 256 GB de memoria unificada (Apple M3 Ultra / M5 Ultra). Las tablas Engram (~188 GiB) se transmiten desde SSD NVMe y no ocupan RAM fija.
- GPU objetivo: Apple Silicon M3 Ultra y M5 Ultra de 256 GB; Macs de 512 GB para concurrencia alta (`--parallel 8`).
- GPU consumer x86: no disponible; el modelo esta orientado a Metal 4 NAX, no a CUDA.
- Opciones de despliegue: TensorFold `dsv41_metal` (commit `e76b7e0f99`, PR #7717, Wave 5), con `recipe-harness` para calificacion; requiere el Engram packer de TensorFold y las variables `TF_DSV41_ENGRAM_DIR`, `TF_DSV41_ASSETS` y `TF_DSV41_POOL_TOKENS`.
- Latencia y throughput medidos en M5 Ultra 256 GB: 80,7 tok/s con pensamiento desactivado, 60,0 tok/s con pensamiento activado, 76,3 tok/s en GSM8K-50; drafter DSpark a ~2,7-2,8 ms por pasada.
- No se dispone de datos de despliegue en vLLM, llama.cpp, Ollama o TGI para este formato EXL3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (nativo FP8+FP4) | no disponible | 1M | PPL overall 7,191; top-1 90,19% | MIT (segun modelo base) | Hugging Face, 475,3 GiB |
| DeepSeek-V4.1-Flash-1214-EXL3-2.5bpw (esta ficha) | no disponible | 1M | PPL overall 7,331 (+1,953%); top-1 90,19% | MIT | Hugging Face, 175,3 GiB |
| DeepSeek-V4.1-Flash-1017 (version anterior) | no disponible | no disponible | no disponible | no disponible | Hugging Face, tablas Engram distintas |

No se dispone de datos de benchmarks de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad cuantificable: +1,953% de perplejidad global y hasta +2,926% en el split Wiki respecto al modelo nativo; el top-1 baja al 88,26% en C4 y 88,60% en Technical.
- Requiere hardware Apple Silicon con Metal 4 NAX y al menos 256 GB de memoria unificada; no es desplegable en GPUs NVIDIA ni en configuraciones consumer convencionales.
- Dependencia de tablas Engram externas: hay que empaquetar las tablas `1214` (shards `model-00047/00048`) con el Engram packer de TensorFold y configurar `TF_DSV41_ENGRAM_DIR` y `TF_DSV41_ASSETS`; las tablas de la version `1017` no son compatibles.
- Requiere un TensorFold concreto (commit `e76b7e0f99`, Wave 5, PR #7717); versiones anteriores pueden no soportar el codebook `mcg`.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse tamanos de pesos ni requisitos de VRAM a partir de el.
- Riesgo de alucinacion y sesgos: no se han publicado analisis especificos para esta cuantizacion; el modelo base no documenta sesgos conocidos en la informacion disponible.
- Idiomas soportados no documentados; no hay garantia de cobertura multilingue mas alla de lo que soporte el modelo base.
- La evaluacion MMLU-57 estratificada aparece truncada (48/57 como dato parcial), por lo que no puede confirmarse el resultado completo.
- Licencia MIT: permite uso comercial, pero el modelo base y las dependencias de TensorFold deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1214-EXL3-2.5bpw-dense6bpw-mcg
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Recipe hub: https://recipes.c21r.com/recipe/deepseek-v41-flash-1214-exl3-m5-ultra/
- Repositorio GitHub de la recipe: https://github.com/BobClawblaw/deepseek-v41-flash-1214-exl3-m5-ultra
- Telemetria en vivo: https://recipes.c21r.com/target/dsv41-1214-exl3-2p5bpw-mcg-m5/20261215-023439-quick/
- Prefill gate 128K: https://recipes.c21r.com/target/dsv41-1214-exl3-2p5bpw-mcg-m5/20261215-021639-prefill/
- Prueba de logica de 10 preguntas: https://recipes.c21r.com/logic/dsv41-1214-exl3-2p5bpw-mcg-m5/
- TensorFold PR #7717: https://github.com/ashhart/TensorFold/pull/7717
- TensorFold commit Wave 5: https://github.com/BobClawblaw/TensorFold/commit/e76b7e0f99ec620b3d6ab409a98d731b1652fb01
- Mirror de TensorFold: https://recipes.c21r.com/BobClawblaw/TensorFold/
- recipe-harness: https://github.com/BobClawblaw/recipe-harness
- Mirror de recipe-harness: https://recipes.c21r.com/BobClawblaw/recipe-harness/
- Mirror general: https://recipes.c21r.com/
