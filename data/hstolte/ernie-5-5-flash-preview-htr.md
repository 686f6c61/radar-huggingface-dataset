# hstolte/ERNIE-5.5-Flash-Preview-HTR

## Resumen

ERNIE-5.5-Flash-Preview-HTR es una cuantizacion de ERNIE-5.5-Flash-Preview, un modelo de lenguaje MoE (Mixture of Experts) de 280 000 millones de parametros totales y 14 000 millones activos, desarrollado originalmente por Baidu. Esta variante, publicada por el usuario hstolte, aplica el esquema de cuantizacion HTR (Halo Trellis) v3 sobre los pesos BF16 del modelo base, reduciendo el peso de 558,4 GiB a 101,87 GiB (3,13 bits por peso, 5,48x de compresion) para que pueda ejecutarse en una unica GPU AMD Strix Halo de 128 GB.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 280B con 1M de contexto en hardware de consumo profesional (Radeon 8060s / gfx1151) mediante ROCm y un runtime especifico (vLLM HTR v0.3.1), algo que normalmente requiere multiples aceleradores de datacenter. Incluye un drafter de decodificacion especulativa DSpark-5 de 3 capas (5,14 GiB) y mantiene una fidelidad al BF16 original medida en KL de 0,0143 a 2K y 0,0218 a 8K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) sobre transformer, con atencion de contexto largo; cuantizacion HTR v3 |
| Parametros totales | 280B |
| Parametros activos | 14B |
| Longitud de contexto | 1M tokens (1 069 855 tokens KV verificados) |
| Tipos de cuantizacion | HTR v3 (3,13 bpw, Halo Trellis), NVFP4 para KV cache |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizados HTR) + drafter DSpark-5 en `draft/` |

## Arquitectura y entrenamiento

El modelo base ERNIE-5.5-Flash-Preview es un MoE de 280B parametros totales con 14B activos por token, disenado por Baidu con una ventana de contexto de 1M tokens. Esta variante HTR no reentrena el modelo, sino que cuantiza los pesos BF16 con el esquema Halo Trellis v3, que combina calibracion Multi-Scale (2K, 4K y 8K) con BF16 Self-Gen, tecnicas MaCa, `softp_sq_blend` para Hessians de expertos enrutados y CurveTQ para reajuste de escalas por fila ponderado por curvatura. El resultado es un checkpoint de 101,87 GiB (3,13 bpw) que conserva una fidelidad alta al BF16 original.

El paquete incluye un drafter de decodificacion especulativa DSpark-5 de 3 capas y 5,14 GiB (K2) que acelera la generacion. La cuantizacion usa NVFP4 para la cache KV, permitiendo mantener los 1M tokens de contexto dentro de los ~112-113 GiB de VRAM/GTT disponibles en una GPU Strix Halo de 128 GB.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento de contexto largo (hasta 1M tokens) con atencion eficiente.
- Codigo y tareas STEM (evaluado en `code_4k` y `stem`).
- Tareas agenticas multi-turno y con llamadas a herramientas (evaluado en `agentic_4k` y `agentic_hermes`).
- Decodificacion especulativa integrada mediante el drafter DSpark-5.
- Muestreo con los valores nativos de Baidu (`temperature=1.0`, `top_p=0.95`, `do_sample=true`).
- No se documentan capacidades de vision, audio ni modo "thinking" explicito en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo mantiene conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite incluir historiales largos, documentacion de producto y politicas completas sin truncar.
- Generacion de codigo en produccion: su rendimiento en `code_4k` (KL 0,0526, 94,25% Top-1) y su ventana de 1M tokens lo hacen adecuado para asistencia sobre repositorios completos o pipelines de revision de codigo.
- Analisis de documentos extensos: informes financieros, expedientes legales o papers de decenas o cientos de miles de tokens pueden procesarse en una sola pasada sin chunking.
- Agentes autonomos multi-paso: el modelo muestra mejoras en tareas agenticas (`agentic_4k` PPL 1658,7, `agentic_hermes` Top-1 83,98%) y puede encadenar razonamiento y llamadas a herramientas.
- Despliegue en hardware de consumo profesional: al caber en una Strix Halo de 128 GB con ~5 GiB de RAM host libre, permite servir un 280B en una estacion de trabajo o mini-PC, sin necesidad de cluster.
- Investigacion en cuantizacion: los checkpoints v1, v2 y v3 archivados y las metricas de fidelidad KL permiten reproducir y comparar tecnicas de cuantizacion MoE.
- Evaluacion comparativa de modelos frontier: sirve como referencia para medir perdida de calidad al cuantizar un MoE de 280B a 3,13 bpw.

## Benchmarks y rendimiento

Los datos disponibles son metricas de fidelidad respecto al BF16 original, no benchmarks estandar (MMLU, HumanEval, GSM8K).

| Metrica | v1 | v2 | v3 |
|---|---|---|---|
| Error relativo proxy en expertos enrutados | 0,00829 | 0,00799 | 0,00654 |
| KL asistente 2K (held-out) | no disponible | no disponible | 0,01430 |
| KL asistente 8K | no disponible | no disponible | 0,02179 |
| Top-1 2K | no disponible | no disponible | 94,97% |
| Top-1 8K | no disponible | no disponible | 91,33% |
| KL 4K Codigo | no disponible | 0,0555 | 0,05257 |
| Top-1 4K Codigo | no disponible | no disponible | 94,25% |
| PPL agentic 4K | no disponible | 2096,5 | 1658,7 |
| Top-1 agentic hermes 2K | 83,43% | 83,76% | 83,98% |
| Top-1 gauntlet 131K, 8 dominios | no disponible | no disponible | 90,64% |

Rendimiento de decodificacion especulativa con DSpark-5: 39,58 tok/s en `baidu_math`, 27,85 tok/s en `baidu_prose`, 52,33 tok/s agregado con B=4 en runtime v0.3.1.

## Requisitos de hardware

- VRAM/GTT estimada: ~112-113 GiB en total (101,87 GiB de pesos + 3,75 GiB de cache KV NVFP4 + ~5 GiB del drafter), con ~5 GiB de RAM host libre en una maquina de 128 GB.
- GPU objetivo: AMD Strix Halo (Radeon 8060s, gfx1151) con 128 GB de memoria unificada, bajo ROCm.
- No cabe en GPUs de consumo convencionales (RTX 4090 de 24 GB, etc.); esta disenado especificamente para memoria unificada de gran capacidad.
- Opciones de despliegue: vLLM HTR v0.3.1 (runtime principal, imagen `ghcr.io/hawgauto/vllm-htr:v0.3.1`), HTR Loom Serve (experimental, C++ nativo, en pruebas).
- Throughput: ~27-52 tok/s segun carga y batch (ver benchmarks).
- La model card indica `inference: false`, por lo que no se puede servir con runtimes estandar sin el fork vLLM HTR.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview-HTR (este) | 280B MoE (14B activos) | 1M | Apache 2.0 | Hugging Face (cuantizado HTR) |
| ERNIE-5.5-Flash-Preview-BF16 | 280B MoE (14B activos) | 1M | Apache 2.0 | Hugging Face (modelo base) |
| Alternativas frontier MoE de 1M contexto | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos con otros modelos en la informacion proporcionada; la comparativa natural es frente al propio modelo base BF16, del que esta variante reduce el peso 5,48x con una fidelidad KL de 0,0143 a 2K.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad frente al BF16 (KL 0,0143 a 2K, 0,0218 a 8K), mayor en codigo y STEM a 4K (KL ~0,053-0,055).
- El modelo solo soporta ingles y chino; no hay datos de rendimiento en castellano.
- Requiere un runtime especifico (vLLM HTR v0.3.1) y hardware AMD Strix Halo; no es portable a GPUs NVIDIA ni a servidores estandar sin trabajo adicional.
- El servidor alternativo HTR Loom Serve esta en fase experimental y no es la ruta soportada.
- Riesgo de alucinacion inherente a modelos generativos de este tamano; no se documentan evaluaciones de seguridad o sesgos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base de Baidu antes de produccion.
- El repo ocupa 352,2 GB, lo que implica requisitos de almacenamiento considerables para descargar y almacenar los distintos tags (v1, v2, v3).

## Enlaces

- Hugging Face: https://huggingface.co/hstolte/ERNIE-5.5-Flash-Preview-HTR
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview-BF16
- Quantizer HTR v0.3.0: https://github.com/HawgAuto/HTR/releases/tag/v0.3.0
- Evidencia de ablacion: https://github.com/HawgAuto/HTR/blob/v0.3.0/docs/EVIDENCE.md
- Runtime vLLM HTR v0.3.1: https://github.com/HawgAuto/vllm-htr/releases/tag/htr-v0.3.1
- Runtime experimental HTR Loom Serve: https://github.com/HawgAuto/HTR-Loom-Serve
- Tag v3: https://huggingface.co/hstolte/ERNIE-5.5-Flash-Preview-HTR/tree/v3
- Tag v2: https://huggingface.co/hstolte/ERNIE-5.5-Flash-Preview-HTR/tree/v2
- Tag v1: https://huggingface.co/hstolte/ERNIE-5.5-Flash-Preview-HTR/tree/v1
- Paper referenciado: arxiv:2406.11235
