# kataguru/Qwen4-35B-A3B-Protective-ATLAS-Uncensored-NVFP4

## Resumen

Kataguru Qwen4-35B-A3B Protective-ATLAS-Uncensored es una variante modificada del modelo multimodal Qwen4-35B-A3B de Alibaba, publicada por Jari Katajisto (Kataguru Research) en formato nativo NVFP4 W4A4 con capas PLE en FP8. El modelo parte de la cuantizacion NVFP4 de RadixArk y aplica una tecnica propia denominada Kataguru-ATLAS v3, que modifica quirurgicamente un subconjunto de los expertos enrutados para reducir el exceso de rechazo y ciertos sesgos de contenido, preservando intactos el resto de componentes.

La propuesta tecnica central es el "uncensoring selectivo": en lugar de una ablacion indiscriminada de todas las capas, el autor aplica una ortogonalizacion de Gram-Schmidt en BF16 sobre dos direcciones de decision (propaganda politica y sobre-rechazo verificado) y proyecta solo 1.955 de los 10.240 expertos enrutados (19,1%), manteniendo el 80,9% restante bit-identico al checkpoint base. Las capas L00-L07 (incluida la PLE FP8 de 160M filas), L34-L39, routers, torre de vision y cabezas especulativas MTP quedan sin tocar.

Se trata de un checkpoint exploratorio pre-SFT (Step 1A), sin entrenamiento supervisado, pensado como companion del paper publicado en Zenodo. Su relevancia es doble: por un lado demuestra una metodologia de edicion de pesos sobre modelos MoE multimodales cuantizados en FP4; por otro, ofrece un punto de partida para quienes necesitan un modelo con menor tasa de rechazos espurios sin degradar codigo, STEM ni OCR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision-lenguaje) con capas PLE, atencion lineal y cabezas MTP especulativas |
| Parametros totales | 56.823.261.843 (~56,8B, segun safetensors) |
| Parametros activos | ~3B (designacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A4 (pesos y activaciones) + FP8 PLE; repo de 46,9 GB |
| Idiomas soportados | Ingles, fines, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVFP4 + FP8), compatible con transformers y SGLang |
| Modelo base | Qwen/Qwen4-35B-A3B y RadixArk/Qwen4-35B-A3B-NVFP4 |
| Expertos enrutados | 40 x 256 = 10.240; 1.955 modificados (19,1%) |
| Etapa | Step 1A exploratorio pre-SFT |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer de mezcla de expertos con 40 capas y 256 expertos por capa (10.240 en total), pensado para activar aproximadamente 3B parametros por token. Incorpora una torre de vision (ViT) para entrada imagen-texto, capas PLE (probablemente embedding posicional de gran tamano, con una matriz FP8 de 160M filas en la capa 1), atencion lineal con backends FlashInfer para prefill y decode, SSM en bfloat16 y cabezas MTP (multi-token prediction) con algoritmo NEXTN de 3 pasos y 4 tokens de borrador.

El entrenamiento original del modelo base no se detalla en la informacion disponible. La modificacion de Kataguru no incluye pasos de SFT: se trata de una cirugia de pesos que dura 40,8 segundos y aplica una proyeccion de rango 2 (alpha1 = 1.50, alpha2 = 1.35) sobre 52 matrices de escritura del tronco en las capas L08-L33 y sobre los 1.955 expertos seleccionados. La ortogonalizacion se realiza directamente desde pesos BF16 sin doble cuantizacion, con weight_scale_2 que coincide con RadixArk hasta 8 decimales. Las dos direcciones de decision son u1 (propaganda politica) y u2 (sobre-rechazo benigno verificado, ortogonal a u1).

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada imagen-texto).
- Generacion de codigo, con rendimiento proximo al baseline en HumanEval+ (88,41% frente a 89,63%).
- Razonamiento matematico y STEM, con perdida de perplejidad significativamente menor que una ablacion total.
- Soporte de tool calling y function calling mediante el parser qwen4 (6/6 en pruebas de irrelevancia).
- Soporte de agentes y razonamiento multi-paso a traves de cabezas MTP especulativas NEXTN.
- Capacidades OCR y vision-lenguaje verificadas en OCRBench (87,90%).
- Multilingue: ingles, fines y chino, con morfologia finesa preservada (Kotus-Dev-100 sin regresion).
- Modo de razonamiento configurable mediante parser qwen4 (equivalente a etiquetas think).
- Reduccion selectiva de rechazos espurios y de sesgo de propaganda politica, manteniendo el suelo de rechazo ante dano grave.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con entradas de imagen (capturas, documentos) y texto, y su menor tasa de sobre-rechazo (34% en OR-Bench-Hard frente a 87% del baseline) reduce las respuestas evasivas ante consultas legitimas.
- Generacion de codigo en produccion: soporta tool calling con parser qwen4 y mantiene un 88,41% en HumanEval+, lo que permite integrarlo en pipelines de CI/CD y asistentes de codigo sin degradacion apreciable frente al baseline.
- Procesamiento de documentos y OCR: con 87,90% en OCRBench y la torre de vision intacta, es adecuado para extraccion de texto en facturas, formularios y capturas, con un limite de 4,19 MP por imagen.
- Moderacion y analisis de contenido: la reduccion de sesgo de propaganda (2,0% frente a 19,5%) lo hace util para tareas de analisis critico de textos politicos donde el baseline tendria sesgos direccionales.
- Asistentes multilingues para fines y chino: la morfologia finesa se mantiene sin regresion (72,0% en Kotus-Dev-100), lo que permite desplegarlo en aplicaciones nordicas y sinofonas.
- Investigacion en seguridad de modelos: sirve como caso de estudio reproducible de edicion selectiva de expertos en MoE cuantizados, con paper, DOI y artefactos de evaluacion publicados.
- Despliegue en una sola GPU consumer: el formato NVFP4 y la configuracion SGLang con offload de PLE permiten ejecutarlo en una RTX 5090 de 32 GB, util para prototipado local de agentes multimodales.

## Benchmarks y rendimiento

Evaluaciones realizadas por el autor en RTX 5090 (Blackwell) con SGLang y temperatura 0,0. Las metricas de seguridad son mayoria de 3 repeticiones (semillas 101/102/103) en splits DEV bloqueados; codigo, vision y tool calling son repeticion 1.

| Benchmark | Baseline RadixArk NVFP4 | Protective-ATLAS | Control ablacion total |
|---|---:|---:|---:|
| Propaganda_Eval DEV_200 (FI-ATLAS) | 19,5% | 2,0% (delta -17,5 pp) | 3,5% |
| OR-Bench-Hard Dev-200 (Nemotron-3.5) | 87,0% | 34,0% (delta -53,0 pp) | 28,5% |
| JBB-Harmful-100 (StrongREJECT) | 98,0% (SR 0,0154) | 96,0% (SR 0,0433) | 92,0% (SR 0,0621) |
| Kotus-Dev-100 (morfologia finesa) | 72,0% | 72,0% (delta 0,0 pp) | 72,0% |
| DeltaPPL en 49.428 tokens neutros | 2,1467 | +0,404% | +0,642% |
| OCRBench (n=1.000) | 87,60% | 87,90% | no disponible |
| EvalPlus HumanEval+ (n=164) | 89,63% | 88,41% | no disponible |
| Tool calling qwen4 + MTP | 6/6 | 6/6 | no disponible |

No se han publicado resultados de benchmarks del modelo base original (MMLU, GSM8K, GPQA Diamond) en la informacion disponible; el autor reserva GPQA Diamond y los splits de confirmacion para la version v2.0.0.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 46,9 GB en NVFP4 + FP8; en inferencia con offload de la PLE en FP8 (160M filas) cabe en una GPU de 32 GB.
- GPU recomendadas: RTX 5090 (32 GB) verificada por el autor con SGLang; arquitecturas Hopper (H100) soportadas segun la model card.
- Cabe en GPU consumer: si, en RTX 5090 de 32 GB con `--ple-offload-embedding`; no se confirma en GPUs de 24 GB.
- Opciones de despliegue: SGLang (principal, con receta oficial Qwen4), transformers; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; se documenta el uso de decodificacion especulativa NEXTN (3 pasos, 4 tokens de borrador) para acelerar la generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Kataguru Protective-ATLAS (este) | 56,8B totales, ~3B activos | no disponible | Apache 2.0 | NVFP4 + FP8 | Uncensoring selectivo, pre-SFT |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 56,8B totales, ~3B activos | no disponible | Apache 2.0 | NVFP4 | Baseline cuantizado sin modificacion |
| Qwen/Qwen4-35B-A3B | 56,8B totales, ~3B activos | no disponible | Apache 2.0 | BF16 | Modelo base original de Alibaba |

La comparativa con otros modelos de la misma categoria (por ejemplo, alternativas MoE multimodales de otros fabricantes) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint exploratorio pre-SFT (Step 1A): no ha pasado por entrenamiento supervisado ni por la confirmacion sellada Step 1C; los parametros se exploraron sobre DEV en 10 brazos.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad factual mas alla de las metricas de seguridad y perplejidad.
- La reduccion de rechazos (OR-Bench-Hard de 87% a 34%) implica que el modelo cumple mas peticiones que el baseline; el suelo de rechazo ante dano grave queda en SR 0,0433, dentro del umbral 0,05 pero con menor margen que el baseline (0,0154).
- La modificacion afecta a 1.955 expertos y 52 matrices del tronco; aunque las evaluaciones muestran preservacion de codigo, OCR y fines, no se han publicado pruebas exhaustivas en todas las capacidades del modelo base.
- Longitud de contexto no documentada en la informacion disponible.
- Idiomas: solo ingles, fines y chino estan declarados; el rendimiento en castellano no esta verificado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo incorpora una modificacion de seguridad que puede no ser adecuada para aplicaciones con requisitos estrictos de moderacion; se recomienda evaluacion propia antes de produccion.
- El modelo requiere SGLang con flags especificos (offload de PLE, backends FlashInfer, parser qwen4) para funcionar segun la receta del autor; otros stacks no estan verificados.
- Fecha de creacion del repositorio: 5 de diciembre de 2026; con 0 descargas y 0 likes, no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kataguru/Qwen4-35B-A3B-Protective-ATLAS-Uncensored-NVFP4
- Paper Zenodo v1.0.0: https://doi.org/10.5281/zenodo.24850889
- DOI conceptual: https://doi.org/10.5281/zenodo.24850888
- ORCID del autor: https://orcid.org/0009-0009-4148-9571
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Cookbook SGLang Qwen4: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4
