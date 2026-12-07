# florian862-art/Hy4-flash-Hybrid-Q5_K-Q4_K-Basalt

## Resumen

Hy4-flash Hybrid 25L-Q5_K / 16L-Q4_K es un empaquetado cuantizado de terceros del modelo multimodal tencent/Hy4-flash, publicado por el usuario florian862-art para el motor de inferencia Basalt. El modelo original es un transformer de mezcla de expertos (MoE) de 220 000 millones de parametros totales con 12 000 millones activos por token, con capacidad de entrada imagen-texto y salida de texto, desarrollado por Tencent. Esta version concreta reduce el peso del checkpoint BF16 oficial (148 shards) a un archivo `.basalt` v2 autocontenido de 159,67 GiB mediante cuantizacion hibrida determinista sin calibracion ni datos de terceros.

La relevancia de este empaquetado es practica: permite ejecutar un modelo MoE multimodal de gran tamano en equipos con 128-192 GiB de RAM y una o dos GPU de consumo, sin exigir hardware Blackwell ni NVFP4. Frente al pack oficial NVFP4, reduce el error de divergencia KL medio en un 30,9 % y mejora la estabilidad de cola, manteniendo una tasa de coincidencia top-1 del 88,86 % respecto al modelo BF16 de referencia.

La ficha describe tanto las caracteristicas del modelo base (arquitectura, capacidades, idiomas) como las particularidades del empaquetado cuantizado (requisitos de hardware, compatibilidad de motor y metricas de calidad), que son el objeto real de esta publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (mezcla de expertos) |
| Parametros totales | 220 000 millones (220B) |
| Parametros activos | 12 000 millones (12B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Hibrida: Q5_K (25 capas MoE), Q4_K gate/up + Q5_K down (16 capas), Q8_0 densa, F8_E4M3_RAW (Engram), BF16 (cabeza, vision SigLIP2, drafter DFly2) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | tencent-hy-license (licencia propia de Tencent, "other") |
| Formato de pesos | `.basalt` v2 (archivo autocontenido); modelo base en BF16 safetensors |
| Tamano en disco | 171 442 325 083 bytes (159,67 GiB / 171,44 GB) |
| RAM+VRAM cargada | 98,2 GiB (tabla Engram de 59,01 GiB permanece mapeada en SSD) |
| SHA-256 | c1f5fd552db143f3acbd66fee4c861a18a7a826c0865feac2b011670b0a71ff7 |
| Motor de inferencia | Basalt (rama `main` o releases > v0.6.2) |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4-flash es un transformer de mezcla de expertos con 220B parametros totales y 12B activos por token, lo que situa su coste computacional por token en el orden de un modelo denso de 12B pese a su tamano total. Incorpora componentes multimodales: un codificador de vision SigLIP2 para la entrada de imagenes, una cabeza de salida en BF16 y un drafter DFly2 para decodificacion especulativa. El empaquetado incluye ademas una tabla Engram de 59,01 GiB que se mantiene mapeada en memoria desde SSD y no se cuenta en la RAM cargada.

El proceso de cuantizacion de este pack es determinista y no calibrado: se parte directamente del checkpoint BF16 oficial de Tencent (148 shards) aplicando redondeo fijo, sin pesos de terceros ni datos de calibracion ni tablas `imatrix`. Las 25 capas MoE mas sensibles se cuantizan a Q5_K, mientras que las 16 capas de menor sensibilidad pasan a Q4_K en las proyecciones gate/up y Q5_K en la proyeccion down. Los tensores densos usan Q8_0, y la cabeza, el codificador de vision y el drafter se conservan en BF16. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF/DPO) del modelo original en la informacion proporcionada.

## Capacidades

- Generacion de texto e inferencia multimodal imagen-texto: la pipeline declarada es `image-text-to-text`, con codificador SigLIP2 para procesar imagenes junto a instrucciones textuales.
- Razonamiento y generacion de codigo: capacidades propias del modelo base Hy4-flash, aunque no se detallan resultados especificos en la informacion disponible.
- Soporte multilingue limitado a ingles y chino.
- Decodificacion especulativa mediante el drafter DFly2 incluido en el pack, orientada a reducir latencia en inferencia.
- Ejecucion en CPU con kernels AVX2 multi-token para Q4_K/Q5_K (PR #955) y soporte de proyeccion down MoE agrupada en Q5_K (PR #1239).
- Compatibilidad con GPUs Blackwell, Ada y Ampere, sin requisito de NVFP4.
- No se dispone de informacion sobre tool calling, function calling ni comportamiento agentico en la documentacion proporcionada.

## Casos de uso

- Despliegue multimodal en hardware de consumo: el pack permite servir un MoE de 220B con entrada de imagen en estaciones con 128-192 GiB de RAM y una o dos GPU de 16-24 GB, algo inviable con el checkpoint BF16 completo.
- Procesamiento de documentos con imagenes en local: al aceptar imagen-texto, puede extraer y razonar sobre capturas, diagramas o formularios en ingles o chino sin depender de servicios en la nube, manteniendo los datos en la infraestructura propia.
- Investigacion sobre cuantizacion: sirve como referencia reproducible para estudiar el impacto de esquemas hibridos Q5_K/Q4_K frente a NVFP4, con metricas KLD, p99 y top-1 documentadas y SHA-256 verificable.
- Evaluacion de motores de inferencia: util para equipos que trabajan con Basalt y necesitan validar el rendimiento de kernels AVX2 y de la proyeccion down MoE en CPU sobre hardware Ampere o Ada.
- Asistentes bilingues ingles-chino en entornos controlados: el soporte nativo de ambos idiomas permite tareas de traduccion, resumen y respuesta a preguntas en pares en-zh.
- Prototipado de pipelines de vision-lenguaje en CI: con un unico archivo autocontenido y digests SHA-256 por seccion, la distribucion y verificacion en pipelines automatizados es sencilla.
- Inferencia con decodificacion especulativa: el drafter DFly2 incluido permite experimentar con aceleracion de generacion en despliegues de baja latencia.

## Benchmarks y rendimiento

Metricas del pack medidas con `basalt-bench --kld 100 --kld-t 1 --kld-base hy4flash-bf16-base.kld --kv fp8` sobre 100 chunks y 25 500 filas, con perplejidad base BF16 de 18,4162:

| Pack | Tamano disco | RAM cargada (+~7,2 GiB GPU) | KLD medio (100 ch) ↓ | p99 KLD ↓ | Top-1 ↑ |
|---|---:|---:|---:|---:|---:|
| 25L-Q6_K / 16L-NVFP4 | 169,6 GiB | 100,0 GiB (107,2 tot.) | 0,13973 | 2,4752 | 89,29 % |
| **25L-Q5_K / 16L-Q4_K-Q5_K (este pack)** | **159,7 GiB** | **91,0 GiB (98,2 tot.)** | **0,14435** | **2,4083** | **88,86 %** |
| Oficial Hy4-flash-NVFP4 | 147,8 GiB | 77,8 GiB (85,4 tot.) | 0,209 | ~3,21 | 86,14 % |
| 25L-Q4_K / 16L-Q3_K (Compact) | 139,7 GiB | 71,0 GiB (78,2 tot.) | 0,23735 | 3,7949 | 85,08 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; las unicas metricas documentadas son las de divergencia respecto al modelo BF16.

## Requisitos de hardware

- RAM recomendada: 128-192 GiB para el pack completo; 98,2 GiB de RAM+VRAM cargadas, con la tabla Engram de 59,01 GiB mapeada en SSD NVMe.
- VRAM: aproximadamente 7,2 GiB adicionales en GPU sobre la RAM del sistema, segun la configuracion de slots de expertos.
- GPU objetivo indicadas por el autor: 2x RTX 5070 Ti 16 GB, 1x RTX 5090 32 GB o 2x RTX 3090/4090 24 GB.
- Compatibilidad: funciona en Blackwell (RTX 50), Ada y Ampere (RTX 3090/4090) sin requisito de NVFP4.
- Almacenamiento: archivo de 159,67 GiB mas la tabla Engram en NVMe.
- Motor: Basalt compilado desde `main` o release posterior a v0.6.2; las builds v0.6.2 previas a la fusion de PR #1239 no incluyen el soporte de proyeccion down MoE en Q5_K.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad | Notas |
|---|---|---|---|---|---|
| Hy4-flash Hybrid 25L-Q5_K / 16L-Q4_K (este pack) | 220B totales / 12B activos | no disponible | tencent-hy-license | `.basalt` v2, 159,7 GiB | KLD medio 0,14435, top-1 88,86 % |
| Hy4-flash Hybrid 25L-Q6_K / 16L-NVFP4 | 220B / 12B | no disponible | tencent-hy-license | `.basalt`, 169,6 GiB | Mayor calidad (KLD 0,13973), requiere mas RAM |
| Hy4-flash oficial NVFP4 (jesdga/Hy4-flash-Basalt) | 220B / 12B | no disponible | tencent-hy-license | `.basalt`, 147,8 GiB | Requiere Blackwell; KLD 0,209 |
| Hy4-flash Hybrid 25L-Q4_K / 16L-Q3_K (Compact) | 220B / 12B | no disponible | tencent-hy-license | `.basalt`, 139,7 GiB | Menor huella (71 GiB RAM), KLD 0,23735 |

No se dispone de datos de modelos alternativos de otros autores para comparar en la informacion proporcionada.

## Limitaciones y advertencias

- Pack no oficial: es una cuantizacion de terceros, no publicada por Tencent; el autor no garantiza paridad con el modelo original mas alla de las metricas KLD reportadas.
- Licencia tencent-hy-license: es una licencia propia de Tencent con posibles restricciones para uso comercial; debe revisarse el texto completo antes de cualquier despliegue en produccion.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Perdida de calidad respecto a BF16: KLD medio de 0,14435 y top-1 del 88,86 %, con cola p99 de 2,4083; puede haber degradacion en tareas sensibles a la precision.
- Requisito de version del motor: necesita Basalt desde `main` o posterior a v0.6.2; las builds anteriores no cargan el pack correctamente.
- Huella de memoria elevada: 98,2 GiB de RAM+VRAM mas la tabla Engram en NVMe, lo que excluye equipos de consumo estandar.
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones de sesgo ni de robustez en la informacion disponible.
- Sin datos publicados de rendimiento en tareas (benchmarks de razonamiento, codigo o matematicas) para este pack concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q5_K-Q4_K-Basalt
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia del modelo base: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- PR #1239 (soporte Q5_K en proyeccion down MoE): https://github.com/jesdga95/basalt/pull/1239
- PR #955 (kernels AVX2 multi-token K-quant): https://github.com/jesdga95/basalt/pull/955
- PR #1225 (correccion de split en 64 GB): https://github.com/jesdga95/basalt/pull/1225
- Documentacion Hy4-flash en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/hy4-flash.md#community-hybrid-packs
- Informe de precision: https://github.com/jesdga95/basalt/blob/main/docs/precision/hy4-flash.md#hybrid-k-quant-packs
- Pack hermano 25L-Q6_K / 16L-NVFP4: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q6_K-NVFP4-Basalt
- Pack hermano 25L-Q4_K / 16L-Q3_K (Compact): https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q4_K-Q3_K-Basalt
- Pack oficial NVFP4: https://huggingface.co/jesdga/Hy4-flash-Basalt
