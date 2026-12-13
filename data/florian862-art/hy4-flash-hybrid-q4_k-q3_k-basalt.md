# florian862-art/Hy4-flash-Hybrid-Q4_K-Q3_K-Basalt

## Resumen

Hy4-flash Hybrid 25L-Q4_K / 16L-Q3_K (Compact) es una cuantizacion comunitaria del modelo multimodal tencent/Hy4-flash, un transformer de tipo mezcla de expertos (MoE) con 220.000 millones de parametros totales y 12.000 millones activos. El pack lo publica el usuario florian862-art para el motor de inferencia Basalt y esta construido directamente desde el checkpoint oficial BF16 de Tencent (148 shards), sin pesos de terceros ni datos de calibracion.

El modelo base resuelve tareas de imagen-texto-a-texto (image-text-to-text) en ingles y chino, y esta disenado para ejecutarse en hardware de consumo mediante una estrategia hibrida: las capas mas sensibles se mantienen en Q4_K y las 16 capas menos sensibles (L09-16 y L34-41) se comprimen a Q3_K. El resultado ocupa 139,70 GiB en disco y 78,2 GiB cargados en RAM+VRAM, lo que permite ejecutarlo en maquinas con 96 GB de RAM (o 64 GB con derrame a NVMe).

Es relevante ahora porque ofrece una alternativa sin dependencia de hardware Blackwell NVFP4, con compatibilidad nativa en GPUs Ada y Ampere (RTX 3090/4090) y una tasa de aciertos de cache de expertos en VRAM del 80,5-85,3% en dos GPUs de 16 GB, con velocidades de decodificacion de hasta 123,9 t/s en modo estructurado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) |
| Parametros totales | 220.000 millones (220B) |
| Parametros activos | 12.000 millones (12B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (type 12), Q3_K (type 11), Q8_0, BF16, F8_E4M3_RAW |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | tencent-hy-license (other) |
| Formato de pesos | Basalt (pack propietario del motor; incluye tensores K-quant y BF16/F8) |
| Tamano en disco | 139,70 GiB (150.001.043.051 bytes) |
| RAM+VRAM cargada | 78,2 GiB (~71,0 GiB host + ~7,2 GiB GPU) |
| RAM de sistema recomendada | 96 GB (completa en RAM); 64 GB con derrame a NVMe |
| Repo en Hugging Face | 150,0 GB |
| Descargas | 94.167 |
| Likes | 1 |

## Arquitectura y entrenamiento

El modelo base Hy4-flash es un transformer de mezcla de expertos con 220B parametros totales y 12B activos por token, lo que permite un coste de computo por token similar al de un modelo denso de 12B. La variante multimodal procesa entradas de imagen y texto y genera texto. El pack cuantizado conserva la tabla Engram de 59,0 GiB mapeada en memoria (mmap) sobre SSD NVMe, fuera del computo de RAM cargada.

El proceso de cuantizacion es determinista y sin calibracion: no se emplean datos de calibracion ni matrices imatrix, solo redondeo directo desde el checkpoint BF16 oficial de Tencent. La estrategia hibrida asigna Q4_K a 25 capas y Q3_K a 16 capas seleccionadas por menor sensibilidad (L09-16 y L34-41), lo que reduce el tamano sin degradar excesivamente la perplejidad. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de entradas de imagen y texto (pipeline image-text-to-text).
- Procesamiento de lenguaje natural en ingles y chino.
- Razonamiento multi-paso y generacion estructurada (modo `struct` con 123,9 t/s medidos).
- Generacion de prosa y conversacion (modos `prose` y `conv` con 70,9 y 72,4 t/s respectivamente).
- Prefill de alta velocidad: 1.842 t/s en `pp16384` (procesamiento de prompts de 16.384 tokens).
- Cache de expertos en VRAM con 305 slots en 2x16 GB (185 + 120), con tasa de aciertos del 80,5-85,3%.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo con 96 GB de RAM: el pack cabe completamente en RAM (71,0 GiB host) y permite inferencia sin lecturas de expertos desde SSD, con latencia estable para asistentes conversacionales multi-turno.
- Procesamiento de documentos con imagenes en ingles y chino: al ser un modelo image-text-to-text, puede extraer y razonar sobre contenido visual en flujos de digitalizacion y analisis documental bilingue.
- Servidores con dos GPUs de 16 GB (RTX 5070 Ti, 4080, 4090): los 305 slots de expertos en VRAM ofrecen una tasa de aciertos del 80,5-85,3%, adecuada para servicios de generacion de texto con throughput moderado (72,4 t/s en conversacion).
- Generacion estructurada de JSON y salidas tabulares: el modo `struct` alcanza 123,9 t/s, lo que lo hace adecuado para pipelines de extraccion de datos y rellenado de formularios.
- Procesamiento de prompts largos: con 1.842 t/s en prefill de 16.384 tokens, es viable para resumen y analisis de documentos extensos o contextos multi-imagen.
- Entornos sin hardware Blackwell: al no depender de NVFP4, funciona nativamente en GPUs Ada y Ampere (RTX 3090/4090), lo que permite reutilizar infraestructura existente.
- Experimentacion e investigacion en MoE multimodal: al ser un pack comunitario con metricas KLD y Top-1 publicadas, sirve para estudiar el impacto de la cuantizacion hibrida en modelos MoE de gran escala.

## Benchmarks y rendimiento

Metricas de calidad del pack (medidas con `basalt-bench --kld 100 --kld-t 1 --kld-base hy4flash-bf16-base.kld --kv fp8`, 25.500 filas, PPL base 18,4162):

| Metrica | Este pack (Q4_K/Q3_K) | Stock NVFP4 | Q5_K/Q4_K | Q6_K/NVFP4 |
|---|---:|---:|---:|---:|
| KLD medio (100-ch) ↓ | 0,23735 | 0,209 | 0,14435 | 0,13973 |
| KLD p99 ↓ | 3,7949 | ~3,21 | 2,4083 | 2,4752 |
| Top-1 ↑ | 85,08% | 86,14% | 88,86% | 89,29% |
| Tamano en disco | 139,7 GiB | 147,8 GiB | 159,7 GiB | 169,6 GiB |
| RAM+VRAM cargada | 78,2 GiB | 85,4 GiB | 98,2 GiB | 107,2 GiB |

Rendimiento de inferencia medido (2x RTX 5070 Ti 16 GB):

| Metrica | Valor |
|---|---:|
| Decodificacion `conv` | 72,4 t/s |
| Decodificacion `struct` | 123,9 t/s |
| Decodificacion `prose` | 70,9 t/s |
| Prefill `pp16384` | 1.842 t/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~7,2 GiB en GPU para componentes densos y drafter; el resto de expertos se reparte entre RAM y VRAM segun configuracion.
- RAM de sistema: 96 GB para residencia completa en RAM; 64 GB con derrame parcial a NVMe en una GPU o residencia casi completa con `--peer-exclusive` en dos GPUs.
- GPU recomendadas: 2x RTX 5070 Ti 16 GB (configuracion de referencia del autor), RTX 4090, RTX 3090 (compatibilidad Ada/Ampere nativa). No requiere Blackwell NVFP4.
- Cabe en GPU de consumo: si, en GPUs de 16 GB o superiores, siempre que se combine con RAM de sistema suficiente.
- Opciones de despliegue: motor Basalt (upstream `jesdga95/basalt`, releases > v0.6.2). Requiere los PR #955 (kernels AVX2 K-quant multi-token) y #1225 (fix de crash en split-mode con derrame a SSD en 64 GB), ambos fusionados en `main`.
- Latencia y throughput: 72,4 t/s en conversacion, 123,9 t/s en estructurado, 70,9 t/s en prosa, 1.842 t/s en prefill de 16.384 tokens.
- Almacenamiento: 139,70 GiB en disco; la tabla Engram de 59,0 GiB permanece en SSD via mmap.

## Comparativa con modelos similares

Comparativa dentro de la propia familia de packs Hy4-flash para Basalt:

| Pack | Parametros | Contexto | KLD medio | Top-1 | Licencia | RAM recomendada |
|---|---|---:|---:|---:|---|---|
| Este pack (Q4_K/Q3_K) | 220B / 12B activos | no disponible | 0,23735 | 85,08% | tencent-hy-license | 96 GB |
| Stock NVFP4 | 220B / 12B activos | no disponible | 0,209 | 86,14% | tencent-hy-license | 128 GB |
| Q5_K/Q4_K | 220B / 12B activos | no disponible | 0,14435 | 88,86% | tencent-hy-license | 128-192 GB |
| Q6_K/NVFP4 | 220B / 12B activos | no disponible | 0,13973 | 89,29% | tencent-hy-license | 192 GB |

No se dispone de datos de modelos alternativos de otros autores (mismo tamano o tarea) en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad respecto al stock NVFP4: +0,028 de KLD medio y -1,06 pp de Top-1, atribuibles a la cuantizacion Q3_K sin calibracion en 16 capas.
- La cuantizacion es determinista y sin calibracion (sin imatrix), lo que puede penalizar mas que una cuantizacion calibrada en tareas sensibles.
- Requiere el motor Basalt y versiones > v0.6.2 con los PR #955 y #1225 fusionados; en versiones anteriores puede fallar el split-mode con derrame a SSD.
- Con 64 GB de RAM hay lecturas de expertos desde NVMe, lo que incrementa la latencia de forma no cuantificada en la informacion disponible.
- Idiomas limitados a ingles y chino; no se garantiza un rendimiento adecuado en castellano.
- Licencia tencent-hy-license: es necesario revisar los terminos del modelo base antes de cualquier uso comercial; el pack es una redistribucion comunitaria no oficial.
- Riesgo de alucinacion y sesgos: no documentado en la informacion proporcionada; aplican los del modelo base Hy4-flash.
- Longitud de contexto no especificada; el rendimiento en prefill se ha medido a 16.384 tokens, pero no se confirma el maximo soportado.
- El pack tiene 1 like y procede de un autor comunitario; no es una publicacion oficial de Tencent.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q4_K-Q3_K-Basalt
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia del modelo base: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- PR #955 (kernels AVX2 K-quant): https://github.com/jesdga95/basalt/pull/955
- PR #1225 (fix split-mode en 64 GB): https://github.com/jesdga95/basalt/pull/1225
- Documentacion Hy4-flash en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/hy4-flash.md#community-hybrid-packs
- Informe de precision: https://github.com/jesdga95/basalt/blob/main/docs/precision/hy4-flash.md#hybrid-k-quant-packs
- Pack hermano Q5_K/Q4_K: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q5_K-Q4_K-Basalt
- Pack hermano Q6_K/NVFP4: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q6_K-NVFP4-Basalt
- Pack oficial NVFP4: https://huggingface.co/jesdga/Hy4-flash-Basalt
- Apoyo al autor: https://ko-fi.com/florian862art
