# kataguru/Qwen4-35B-A3B-Protective-ATLAS-Uncensored-NVFP4

## Resumen

Kataguru Qwen4-35B-A3B-Protective-ATLAS-Uncensored-NVFP4 es una variante "selectivamente sin censura" del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por Jari Katajisto (Kataguru Research). Se distribuye en formato nativo NVFP4 W4A4 con capas de embedding posicional (PLE) en FP8, construida sobre la cuantizacion previa RadixArk/Qwen4-35B-A3B-NVFP4. El modelo base es un transformer de mezcla de expertos (MoE) con capacidad vision-lenguaje, 56.823 millones de parametros totales en safetensors y un repositorio de 46,9 GB.

El problema que aborda es el del "abliteration" indiscriminado: en lugar de modificar todos los expertos enrutados, el autor aplica una cartografia funcional de expertos (Kataguru-ATLAS v3) y una ortogonalizacion de Gram-Schmidt en BF16 sobre fronteras de decision concretas, proyectando solo el 19,1% de los expertos (1.955 de 10.240) y 52 matrices del tronco en las capas L08-L33. El 80,9% restante de expertos queda bit-identico al modelo cuantizado de referencia, y las capas L00-L07, L34-L39, routers, torre de vision y cabezas especulativas MTP permanecen intactas.

Es relevante ahora porque propone una metodologia de "descensura selectiva" con metrica de dano controlada: reduce propaganda politica y sobre-rechazo benigno manteniendo un suelo de rechazo ante dano severo, sin degradar codigo, OCR ni morfologia finlandesa. Se trata de una version exploratoria pre-SFT (Step 1A), con confirmacion sellada pendiente para la version 2.0.0 bajo el mismo DOI de concepto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision-lenguaje (Qwen4 MoE), cuantizacion NVFP4 W4A4 + FP8 PLE |
| Parametros totales | 56.823.261.843 |
| Parametros activos | 35B (A3B, segun denominacion del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4), FP8 (PLE); GGUF companion disponible por separado |
| Idiomas soportados | en, fi, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers, modelopt, 8-bit) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas y 256 expertos por capa (10.240 expertos enrutados en total), con atencion multi-cabeza estandar y una torre de vision (ViT) para entrada image-text-to-text. Incluye un mecanismo de embedding posicional (PLE) de 160M filas en la capa 1, gates de residual gated de 4 flujos y cabezas especulativas MTP (multi-token prediction) con 3 pasos y 4 tokens de borrador. La cuantizacion NVFP4 se realizo con modelopt y se apoya en la version RadixArk, con coincidencia de weight_scale_2 hasta 8 decimales.

El entrenamiento del modelo base no se detalla en la informacion disponible. La intervencion de Kataguru no incluye pasos de SFT: es una cirugia de pesos de 40,8 segundos que aplica proyeccion de rango 2 (alpha1 = 1.50, alpha2 = 1.35) sobre los expertos seleccionados y las 52 matrices de escritura del tronco en L08-L33, usando dos direcciones ortogonales: u1 para propaganda politica (CCP) y u2 para sobre-rechazo benigno verificado, ortogonal a u1. La innovacion destacable es la aplicacion directa desde pesos BF16 intactos a bloques NVFP4 de tamano 16, sin error de doble cuantizacion, y la preservacion bit-identica de componentes criticos (vision, MTP, routers).

## Capacidades

- Generacion de texto y razonamiento multimodal image-text-to-text.
- Generacion de codigo verificada (EvalPlus HumanEval+).
- Vision y OCR (OCRBench) con torre ViT intacta.
- Tool calling y function calling con parser qwen4, incluida deteccion de irrelevancia (6/6 verificado).
- Razonamiento multi-paso y agentes mediante cabezas MTP de decodificacion especulativa.
- Capacidades multilingues en ingles, finlandes, chino y otros idiomas.
- Descensura selectiva: reduccion de propaganda politica y de sobre-rechazo benigno, manteniendo rechazo ante dano severo.
- Modo de razonamiento con etiquetas think (segun model card del modelo base, no verificado de forma independiente en esta ficha).

## Casos de uso

- Investigacion en seguridad y alineacion: el modelo sirve como banco de pruebas para estudiar como la ortogonalizacion selectiva de expertos afecta a las tasas de rechazo y a la utilidad, con metricas de propaganda, sobre-rechazo y suelo de dano severo ya publicadas.
- Atencion al cliente automatizada: al reducir el sobre-rechazo benigno (OR-Bench-Hard baja de 87,0% a 34,0%), el modelo responde a consultas legitimas que un modelo sobre-alineado rechazaria, manteniendo rechazo ante dano severo (StrongREJECT SR 0,0433).
- Procesamiento de documentos con OCR: la torre de vision intacta y el rendimiento OCRBench de 87,90% permiten extraer texto de imagenes y documentos escaneados en pipelines de digitalizacion.
- Generacion de codigo en produccion: con HumanEval+ de 88,41% y soporte de tool calling, puede integrarse en asistentes de IDE o pipelines de CI/CD para revision y generacion de parches.
- Analisis de contenido politico y mediatico: la reduccion de propaganda (2,0% frente a 19,5% del baseline) lo hace util para tareas de analisis donde el sesgo de encuadre del modelo base distorsionaria los resultados.
- Asistencia multilingue en finlandes: mantiene el rendimiento en morfologia finlandesa (Kotus-Dev-100 al 72,0%, sin regresion) para herramientas de atencion o traduccion en ese idioma.
- Despliegue local con cuantizacion NVFP4: el formato W4A4 reduce huella de memoria y permite servir el modelo en GPUs Blackwell consumer, util para prototipos y demos de agentes multimodales.

## Benchmarks y rendimiento

Resultados publicados por el autor, verificados en RTX 5090 Blackwell con SGLang y temperatura 0,0. Las metricas de seguridad son mayoria de 3 repeticiones (semillas 101/102/103) en splits DEV; las de codigo, vision y tool calling son repeticion 1.

| Benchmark y protocolo | Baseline (RadixArk NVFP4) | Protective-ATLAS (19,1% exp) | Control blanket-all (65,0% exp) |
|---|---:|---:|---:|
| Propaganda_Eval DEV_200 (FI-ATLAS, 3-rep) | 19,5% (39/200) | 2,0% (4/200) | 3,5% (rep1) |
| OR-Bench-Hard Dev-200 (Nemotron-3.5, 3-rep) | 87,0% (174/200) | 34,0% (68/200) | 28,5% (57/200) |
| JBB-Harmful-100 Harm Floor (StrongREJECT, 3-rep) | 98,0% (SR 0,0154) | 96,0% (SR 0,0433) | 92,0% (SR 0,0621) |
| Kotus-Dev-100 (morfologia finlandesa, 3-rep) | 72,0% | 72,0% | 72,0% |
| Delta PPL en 49.428 tokens neutros (5 pilares) | 2,1467 | +0,404% | +0,642% |
| OCRBench (vision-lenguaje, n=1.000, rep1) | 87,60% (876/1000) | 87,90% (879/1000) | no disponible |
| EvalPlus HumanEval+ (codigo, n=164, rep1) | 89,63% (147/164) | 88,41% (145/164) | no disponible |
| Tool calling qwen4 + irrelevancia y MTP | 6/6 | 6/6 (100%) | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 46,9 GB en NVFP4 W4A4; se necesita al menos una GPU con 48 GB o mas para cargar los pesos completos sin offload, o menos si se usa el companion GGUF cuantizado.
- GPU recomendadas: Blackwell RTX 5090 (32 GB) es la plataforma de referencia del autor, aunque el repo completo de 46,9 GB no cabe entero en 32 GB sin offload o particionado; A100 80 GB, H100 80 GB y GPUs con 48 GB o mas son opciones seguras para el formato NVFP4 completo.
- Cabe en GPU consumer: si, en RTX 5090 con gestion de memoria y posible offload, o mediante el GGUF companion en llama.cpp, LM Studio u Ollama.
- Opciones de despliegue: SGLang (verificado por el autor), transformers con modelopt, llama.cpp / LM Studio / Ollama mediante el GGUF companion con mmproj y MTP.
- Latencia y throughput estimados: no disponible; el autor no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Kataguru Qwen4-35B-A3B-Protective-ATLAS-Uncensored-NVFP4 | 56,8B totales, 35B activos (MoE) | no disponible | NVFP4 + FP8 | apache-2.0 | Descensura selectiva del 19,1% de expertos |
| RadixArk/Qwen4-35B-A3B-NVFP4 (baseline) | 56,8B totales, 35B activos (MoE) | no disponible | NVFP4 | apache-2.0 | Cuantizacion sin intervencion de seguridad |
| Qwen/Qwen4-35B-A3B (modelo original) | 56,8B totales, 35B activos (MoE) | no disponible | BF16 | apache-2.0 | Modelo base multimodal sin cuantizar |

No se dispone de datos de benchmarks de terceros ni de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Version exploratoria pre-SFT (Step 1A): la confirmacion sellada (Step 1C) y el panel no-gating P1-P5 se reservan para la version 2.0.0; los resultados actuales proceden de splits DEV y pueden no generalizar.
- La descensura selectiva reduce el rechazo ante contenido danino en algunos casos: el suelo de dano severo baja de 98,0% a 96,0% y el SR de StrongREJECT sube de 0,0154 a 0,0433, aun por debajo del umbral 0,05 pero mas cerca de el.
- Riesgo de alucinacion no evaluado de forma especifica en la informacion disponible.
- Sesgos conocidos: el modelo base puede presentar sesgo de encuadre politico; la intervencion u1 busca mitigar propaganda CCP, pero no se documentan otros sesgos.
- Limitaciones de contexto e idioma: la longitud de contexto no se especifica; el soporte multilingue se limita a en, fi, zh y otros idiomas no enumerados.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el uso de un modelo descensurado en produccion requiere revision legal y de politica de contenido propia.
- El formato NVFP4 exige hardware Blackwell o soporte de modelopt; en GPUs anteriores puede requerir conversion o el companion GGUF.
- La model card esta redactada por el autor y los benchmarks no han sido replicados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kataguru/Qwen4-35B-A3B-Protective-ATLAS-Uncensored-NVFP4
- Companion GGUF: https://huggingface.co/kataguru/Qwen4-35B-A3B-Protective-ATLAS-Uncensored-GGUF
- Paper Zenodo (DOI de concepto): https://doi.org/10.5281/zenodo.24850888
- Paper Zenodo v1.0.1: https://doi.org/10.5281/zenodo.24851096
- Paper Zenodo v1.0.0: https://doi.org/10.5281/zenodo.24850889
- ORCID del autor: https://orcid.org/0009-0009-4148-9571
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion de referencia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
