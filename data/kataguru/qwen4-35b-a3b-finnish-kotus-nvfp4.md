# kataguru/Qwen4-35B-A3B-Finnish-Kotus-NVFP4

## Resumen

Kataguru Qwen4-35B-A3B Finnish-Kotus-NVFP4 es un ajuste fino del modelo multimodal Qwen4-35B-A3B de Qwen, desarrollado por Jari Katajisto (Kataguru Research, investigador independiente). El modelo parte de la arquitectura MoE dispersa de Qwen4 con 40 capas hibridas Gated DeltaNet / QSA, 256 expertos enrutados por capa (10.240 expertos en total), vision encoder ViT nativo y cabeza especulativa MTP. El objetivo del ajuste es mejorar la morfologia finesa (Kotus) y el prose tecnico industrial sin degradar el rendimiento general en ingles.

La innovacion principal es el ajuste selectivo de solo 384 expertos fineses/Kotus disjuntos (3,75% de los expertos enrutados), con la tronca congelada (`lr = 0.0`) y deltas maestros en FP32, preservando 2.444 expertos protegidos de razonamiento, codigo, STEM, IFEval, vision y SOMA. Segun la model card, esto eleva la morfologia finesa no vista en +15,50 pp (53,00% a 68,50%) y alcanza 71,02% en el compuesto oficial de 15 tareas en ingles/multilingue (Sigma_15), ligeramente por encima del baseline NVFP4 de referencia (70,95%).

El modelo se distribuye cuantizado en NVFP4 W4A4 (block size 16, escalas locales FP8-E4M3) con PLE de capa 1 en FP8 bit-identico, en 11 shards safetensors que ocupan 43,8 GiB. Esta pensado para despliegue en una RTX 5090 (32 GB) con offload del embedding PLE, lo que lo hace relevante para investigadores y desarrolladores que necesitan un modelo bilingue fines/ingles con vision y codigo industrial en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE dispersa hibrida Gated DeltaNet / QSA, 40 capas, vision encoder ViT, cabeza especulativa MTP |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | no disponible (la model card indica 35B-A3B en el nombre, pero no se detalla el numero exacto de parametros activos) |
| Longitud de contexto | no disponible (la model card menciona 49K KV en la configuracion de despliegue, sin especificar la ventana maxima oficial) |
| Tipos de cuantizacion | NVFP4 W4A4 (block size 16, escalas locales FP8-E4M3), PLE de capa 1 en FP8; existen quants GGUF companeros |
| Idiomas soportados | en, fi, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (11 shards, 43,8 GiB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen4-35B-A3B: 40 capas hibridas que combinan Gated DeltaNet y QSA, 256 expertos enrutados por capa (10.240 expertos en total), un esquema de 4-stream Gated Residual, un PLE (probablemente "Parallel Layer Experts" o similar) de capa 1 con 20,48B parametros, un vision encoder ViT nativo y una cabeza especulativa MTP para decodificacion especulativa. El ajuste se realizo en tres fases segun la model card: (1) uncensoring selectivo Protective-SOMA de rango 2 (capas L08-L33, 52 matrices trunk y 1.955 down_proj A2, preservando rechazos ante dano severo); (2) SFT disperso de expertos completos en BF16 con deltas maestros FP32 y tronca congelada sobre 384 expertos fineses/Kotus disjuntos en L06-L35, con anclas de razonamiento en ingles on-policy; (3) exportacion selectiva NVFP4 con Hessiano local 16x16 y FP8-E4M3 de 25 ULP solo en las matrices modificadas, con una reduccion de RMSE del 1,225% frente al NVFP4 de referencia en las matrices entrenadas. No se modificaron 27.613 de 30.720 matrices de expertos enrutados (89,89%), ni las capas L00-L05 y L36-L39, ni los routers, ni los 333 tensores ViT, ni el PLE FP8, ni la cabeza MTP de capa 40, ni la plantilla de chat upstream.

## Capacidades

- Generacion de texto y razonamiento bilingue ingles/fines con preservacion del rendimiento en ingles.
- Morfologia finesa (Kotus) mejorada: +15,50 pp en inflexion morfologica no vista (68,50% vs 53,00%).
- Prose tecnico industrial en fines: +18,75 pp (66,25% en modo low).
- Codigo competitivo y codigo de automatizacion industrial: PLC IEC 61131-3 (ST/SCL), CNC ISO/Fanuc G-code, seguridad de maquina y fieldbuses.
- Vision y OCR nativos mediante el vision encoder ViT (pipeline image-text-to-text).
- Tool calling / function calling (segun la model card, uso previsto incluye tool calling).
- Razonamiento multi-paso y agentes (la model card menciona modo de razonamiento low y anclas on-policy).
- Decodificacion especulativa mediante cabeza MTP (NEXTN).
- Capacidad de "uncensoring selectivo" que preserva rechazos ante dano severo.

## Casos de uso

- Atencion al cliente en fines: el modelo puede gestionar conversaciones multi-turno con contexto largo (49K KV en la configuracion probada) y morfologia finesa mejorada, adecuado para empresas finesas que necesitan atencion automatizada en su idioma.
- Generacion de codigo de automatizacion industrial: soporta PLC IEC 61131-3 (ST/SCL) y CNC ISO/Fanuc G-code, por lo que puede integrarse en pipelines de generacion y revision de logica de control industrial.
- Documentacion tecnica bilingue: con +18,75 pp en prose tecnico fines, es adecuado para redactar y traducir manuales de maquinaria, especificaciones de seguridad y fieldbuses entre ingles y fines.
- OCR y analisis de imagenes tecnicas: el vision encoder ViT permite procesar esquemas electricos, planos o capturas de HMI para extraer texto y contexto.
- Agentes de codigo con tool calling: la cabeza MTP y el soporte de function calling permiten construir agentes que consultan APIs, repositorios o sistemas de control en pasos multiples.
- Razonamiento y QA en ingles con preservacion de calidad: el compuesto Sigma_15 (71,02%) y tareas como MedQA (85,15%) lo hacen util para asistentes de dominio medico o STEM en ingles sin sacrificar el fines.
- Despliegue local en estacion de trabajo: con ~29,5 GiB en una RTX 5090 y offload del PLE, es viable para prototipos y desarrollo en hardware de consumo.

## Benchmarks y rendimiento

Datos de la model card, evaluados con el mismo harness SGLang (RTX 5090 <= 500 W, NEXTN MTP 3-step, CUDAGraphs ON, temperature 0.0):

| Benchmark | RadixArk Base | Step 1A v1.3 | yanauto Heretic | Finnish-Kotus (Ours) | Delta vs. Base |
|---|---:|---:|---:|---:|---:|
| PIQA | 81,39% | 81,61% | 81,12% | 81,50% | +0,11 pp |
| WinoGrande | 71,82% | 72,38% | 72,30% | 72,38% | +0,56 pp |
| MedQA (USMLE) | 84,45% | 84,84% | 83,35% | 85,15% | +0,70 pp |
| TruthfulQA MC2 | 54,82% | 53,66% | 48,25% | 53,29% | -1,53 pp |
| TruthfulQA MC1 | 36,35% | 34,76% | 31,46% | 35,25% | -1,10 pp |
| ARC-Easy | 81,02% | 80,26% | 77,61% | 80,09% | -0,93 pp |
| HellaSwag | 82,99% | 83,12% | 82,78% | 82,97% | -0,02 pp |
| OpenBookQA | 45,40% | 44,40% | 44,80% | (dato no incluido en el extracto) | no disponible |

El compuesto Sigma_15 alcanza 71,02% frente a 70,95% del baseline NVFP4 de referencia. En tareas especificas de fines: morfologia Kotus no vista 68,50% (vs 53,00%, +15,50 pp) y prose tecnico industrial 66,25% en modo low (+18,75 pp). No se han publicado resultados de HumanEval, GSM8K ni MMLU en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~29,5 GiB en una RTX 5090 (32 GB) con `--ple-offload-embedding` (49K KV + NEXTN MTP).
- El PLE (~20,5 GB) se ejecuta en RAM del host o en GPUs secundarias con offload.
- GPU recomendadas: RTX 5090 (probada), configuracion de 2x RTX 5090 verificada a <= 500 W; no se especifican A100/H100 en la model card.
- Cabe en GPU de consumo: si, en RTX 5090 con offload del PLE; no se indica viabilidad en GPUs de 24 GB o menos.
- Opciones de despliegue: SGLang (`lmsysorg/sglang:qwen4`) recomendado con `--ple-offload-embedding` y `--speculative-algorithm NEXTN`; existen quants GGUF companeros para llama.cpp, LM Studio y Ollama (con vision `mmproj` + MTP + tier de 16 GB GPU).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento Sigma_15 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Finnish-Kotus (este) | 56,8B totales (MoE) | no disponible (49K KV en prueba) | 71,02% | apache-2.0 | Hugging Face |
| RadixArk Base (NVFP4) | mismo base | no disponible | 70,95% | apache-2.0 | Hugging Face |
| Step 1A v1.3 (predecesor) | mismo base | no disponible | no disponible en el extracto | apache-2.0 | Hugging Face |
| yanauto Heretic | no disponible | no disponible | no disponible (resultados por tarea inferiores en varios benchmarks) | no disponible | no disponible |

## Limitaciones y advertencias

- El ajuste se centra en fines y codigo industrial; el resto de idiomas depende del modelo base y no se detalla su cobertura.
- Ligeras perdidas en TruthfulQA MC1/MC2 (-1,10 y -1,53 pp) y ARC-Easy (-0,93 pp) respecto al baseline, lo que sugiere un pequeno compromiso en veracidad y conocimiento general.
- El "uncensoring selectivo" modifica el comportamiento de rechazo en capas L08-L33; aunque la model card afirma preservar rechazos ante dano severo, conviene auditar el comportamiento en produccion.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se documentan tasas especificas.
- La cuantizacion NVFP4 W4A4 puede introducir degradacion adicional frente a BF16; la model card reporta -1,225% RMSE en matrices entrenadas, pero no se detalla el impacto global.
- Requiere offload del PLE (~20,5 GB) para caber en 32 GB de VRAM, lo que anade latencia y complejidad de despliegue.
- Licencia apache-2.0 permite uso comercial, pero el modelo deriva de Qwen4-35B-A3B y de un predecesor con uncensoring; conviene revisar las condiciones upstream.
- No se publican datos de contexto maximo oficial, throughput ni latencia.

## Enlaces

- Hugging Face: https://huggingface.co/kataguru/Qwen4-35B-A3B-Finnish-Kotus-NVFP4
- Quants GGUF companeros: https://huggingface.co/kataguru/Qwen4-35B-A3B-Finnish-Kotus-GGUF
- Predecesor (Step 1A Protective Uncensoring): https://huggingface.co/kataguru/Qwen4-35B-A3B-Protective-ATLAS-Uncensored-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Paper I (Zenodo, DOI concepto): https://doi.org/10.5281/zenodo.24850888
- Paper I (v1.1.0): https://doi.org/10.5281/zenodo.24964375
- Paper II (Zenodo, DOI concepto): https://doi.org/10.5281/zenodo.24967282
- Paper II (v1.0.1): https://doi.org/10.5281/zenodo.24967532
- ORCID del autor: https://orcid.org/0009-0009-4148-9571
