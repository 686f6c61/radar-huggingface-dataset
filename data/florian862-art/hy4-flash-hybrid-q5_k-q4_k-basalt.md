# florian862-art/Hy4-flash-Hybrid-Q5_K-Q4_K-Basalt

## Resumen

Hy4-flash Hybrid Q5_K/Q4_K es una cuantizacion comunitaria del modelo multimodal tencent/Hy4-flash, publicada por el usuario florian862-art y empaquetada para el motor de inferencia Basalt. Se trata de un modelo de arquitectura MoE (mixture of experts) con capacidad image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto. El paquete combina cuantizacion K-quant en dos configuraciones: capas de 25L en Q5_K y capas de 16L en Q4_K/Q5_K, lo que reduce el peso en disco a 159,7 GiB y la RAM cargada a unos 98,2 GiB, permitiendo ejecutarlo en estaciones de trabajo con 128 GB de RAM.

La relevancia de este paquete radica en que evita la dependencia de hardware NVFP4 (propio de Blackwell) y funciona de forma nativa en GPUs RTX 30/40/50 series mediante kernels AVX2 y CUDA de K-quant ya integrados en Basalt. Segun la model card, ofrece un KLD medio de 0,14435 frente a 0,209 del pack oficial NVFP4 (una reduccion del 30,9%), con un Top-1 del 88,86% en la evaluacion de 100 canales. El modelo base esta desarrollado por Tencent y se distribuye bajo la licencia Tencent Hy v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text); cuantizacion hibrida 25L-Q5_K / 16L-Q4_K-Q5_K |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K, Q4_K (hibrido por capas); el modelo base admite BF16 y NVFP4 |
| Idiomas soportados | en, zh |
| Licencia | tencent-hy-license (Tencent Hy v1.0) |
| Formato de pesos | Basalt (repo de 171,4 GB; 159,7 GiB en disco) |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4-flash emplea una arquitectura MoE multimodal con proyeccion descendente agrupada por expertos, segun se deduce de las notas tecnicas del paquete (soporte de Q5_K grouped MoE down-projection). El checkpoint original de Tencent esta en BF16 y consta de 148 shards; esta cuantizacion se genero directamente desde ese checkpoint mediante redondeo determinista y sin datos de calibracion.

El paquete incluye un componente Engram de 59,0 GiB en formato F8_E4M3_RAW sin perdida, que se mapea en memoria (mmap) desde SSD NVMe y no consume RAM. La cuantizacion hibrida aplica Q5_K a 25 capas y Q4_K/Q5_K a 16 capas, buscando un equilibrio entre tamano y fidelidad. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto a partir de imagenes y texto (pipeline image-text-to-text).
- Razonamiento multimodal: el modelo base Hy4-flash esta orientado a tareas que combinan vision y lenguaje.
- Capacidad de vision verificada con SigLIP2 segun la model card (77,2% de aceptacion en modo conversacional y 98,8% en modo estructurado).
- Decodificacion especulativa (DFly2) soportada por el motor Basalt, con 8 tokens especulativos configurados en las pruebas.
- Soporte multi-GPU con modo split y balanceo dinamico ponderado por enrutamiento (PR #938 de Basalt).
- Capacidades multilingues limitadas a ingles y chino.
- No se documentan en la informacion disponible capacidades de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Analisis de documentos con imagenes en estaciones de trabajo: el modelo puede procesar capturas, diagramas o paginas escaneadas junto con texto, ejecutandose en un equipo con 128 GB de RAM y GPU consumer sin necesidad de hardware Blackwell.
- Asistentes de vision para entornos de investigacion: con 242 slots de expertos en VRAM (154 + 88 en dos RTX 5070 Ti) y una tasa de acierto del 75,9-82,6%, es adecuado para prototipos de descripcion de imagenes y respuesta a preguntas visuales.
- Despliegue en servidores con GPUs Ampere o Ada (RTX 3090, 4090): al no depender de NVFP4, permite reutilizar hardware existente en lugar de adquirir GPUs Blackwell.
- Procesamiento por lotes de imagenes y texto en pipelines offline: el Engram mapeado desde NVMe y la carga en 25 segundos facilitan arranques rapidos en entornos de evaluacion repetida.
- Experimentacion con cuantizacion hibrida: investigadores que comparan fidelidad (KLD 0,14435) frente a tamano pueden usar este pack como referencia intermedia entre el pack Q6_K/NVFP4 y el compacto Q4_K/Q3_K.
- Generacion estructurada con decodificacion especulativa: los 78,6 t/s en modo estructurado y el 98,8% de aceptacion del draft lo hacen util para salidas con formato fijo en aplicaciones de extraccion de informacion visual.

## Benchmarks y rendimiento

Evaluacion KLD sobre 25.500 filas con `basalt-bench --kld 100 --kld-t 1 --kv fp8` (PPL base 18,4162):

| Pack | Tamano en disco | RAM cargada | KLD 100-ch | p99 KLD | Top-1 |
|---|---|---|---|---|---|
| 25L-Q6_K / 16L-NVFP4 | 169,6 GiB | 107,2 GiB | 0,13973 | 2,4752 | 89,29% |
| 25L-Q5_K / 16L-Q4_K-Q5_K (este pack) | 159,7 GiB | 98,2 GiB | 0,14435 | 2,4083 | 88,86% |
| Hy4-flash-NVFP4 oficial | 147,8 GiB | 85,4 GiB | 0,209 | ~3,21 | 86,14% |
| 25L-Q4_K / 16L-Q3_K (compacto) | 139,7 GiB | 78,2 GiB | 0,23735 | 3,7949 | 85,08% |

Rendimiento medido en 2x RTX 5070 Ti 16 GB + Intel Core Ultra 7 270K Plus + 192 GB DDR5 (`--gpu 1,0 --gpu-mode split --kv fp8 --spec 8`):

| Metrica | Valor |
|---|---|
| Tiempo de carga | 25 s (98,2 GiB residentes, 0,0% lecturas de fichero) |
| Slots de expertos en VRAM | 154 + 88 = 242 (75,9-82,6% de acierto) |
| Prompt processing (pp16384) | 1.627 t/s |
| Generacion conversacional | 54,1 t/s |
| Generacion estructurada | 78,6 t/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- RAM: 98,2 GiB cargados (91,0 GiB residentes + ~7,2 GiB en GPU); recomendado 128-192 GB. El Engram de 59,0 GiB se mapea desde SSD NVMe sin ocupar RAM.
- VRAM: ~7,2 GiB minimos en GPU para el pack completo; en la configuracion medida se usaron dos RTX 5070 Ti de 16 GB con 242 slots de expertos.
- GPUs compatibles: RTX 30 series (Ampere), RTX 40 series (Ada) y RTX 50 series (Blackwell), sin dependencia de NVFP4. No se especifican requisitos para A100 o H100.
- Cabe en GPU consumer: si, con configuracion multi-GPU o spill a RAM/NVMe; el pack compacto (Q4_K/Q3_K) llega a 96 GB de RAM y funciona en 64 GB con spill a NVMe.
- Motor de despliegue: Basalt (version > v0.6.2, con PR #1239 y #955 mergeados). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 1.627 t/s en prompt processing, 54,1 t/s en generacion conversacional y 78,6 t/s en estructurada.

## Comparativa con modelos similares

| Modelo | Tamano en disco | RAM cargada | KLD | Top-1 | Compatibilidad | Licencia |
|---|---|---|---|---|---|---|
| Este pack (Q5_K/Q4_K) | 159,7 GiB | 98,2 GiB | 0,14435 | 88,86% | Basalt > v0.6.2 | Tencent Hy v1.0 |
| Hy4-flash-Hybrid-Q6_K-NVFP4 | 169,6 GiB | 107,2 GiB | 0,13973 | 89,29% | Basalt out of the box | Tencent Hy v1.0 |
| Hy4-flash-NVFP4 oficial (jesdga) | 147,8 GiB | 85,4 GiB | 0,209 | 86,14% | Requiere Blackwell | Tencent Hy v1.0 |
| Hy4-flash-Hybrid-Q4_K-Q3_K | 139,7 GiB | 78,2 GiB | 0,23735 | 85,08% | Basalt out of the box | Tencent Hy v1.0 |

Frente al pack oficial NVFP4, este pack sacrifica 11,9 GiB de disco y 12,8 GiB de RAM a cambio de un KLD un 30,9% menor y compatibilidad con GPUs no Blackwell. Frente al pack Q6_K/NVFP4, pierde 0,42 puntos de Top-1 y 0,0046 de KLD pero ahorra 9,0 GiB de RAM y gana 37 slots de expertos en VRAM.

## Limitaciones y advertencias

- Solo soporta ingles y chino; no hay soporte documentado de castellano.
- La licencia tencent-hy-license (Tencent Hy v1.0) es una licencia "other" con condiciones propias; es necesario revisar el texto completo antes de uso comercial.
- La cuantizacion se realizo sin datos de calibracion (redondeo determinista), lo que puede introducir degradaciones no medidas en tareas fuera del conjunto de evaluacion KLD.
- El pack depende del motor Basalt en version > v0.6.2; no es utilizable directamente con vLLM, llama.cpp u otros runtimes sin conversion.
- La tasa de acierto de slots de expertos en VRAM (75,9-82,6%) implica que entre un 17% y un 24% de las activaciones recurren a memoria externa, con impacto en latencia bajo cargas variables.
- El componente Engram requiere almacenamiento NVMe rapido; un SSD lento degradaria el rendimiento.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base.
- El modelo es una cuantizacion comunitaria no oficial de Tencent; no cuenta con soporte ni garantias del desarrollador original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q5_K-Q4_K-Basalt
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Motor Basalt: https://github.com/jesdga95/basalt
- Documentacion Hy4-flash en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/hy4-flash.md#community-hybrid-packs
- Informe de precision: https://github.com/jesdga95/basalt/blob/main/docs/precision/hy4-flash.md#hybrid-k-quant-packs
- PR #1239 (soporte Q5_K down-projection): https://github.com/jesdga95/basalt/pull/1239
- PR #955 (kernels AVX2 K-quant): https://github.com/jesdga95/basalt/pull/955
- PR #938 (multi-GPU split): https://github.com/jesdga95/basalt/pull/938
- PR #1225 (fix spill SSD): https://github.com/jesdga95/basalt/pull/1225
- Contribuciones del autor: https://github.com/jesdga95/basalt/pulls?q=is%3Apr+is%3Amerged+author%3Aflorian862-art
- Pack Q6_K/NVFP4: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q6_K-NVFP4-Basalt
- Pack Q4_K/Q3_K: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q4_K-Q3_K-Basalt
- Pack oficial NVFP4: https://huggingface.co/jesdga/Hy4-flash-Basalt
- Perfil del autor: https://huggingface.co/florian862-art
- Apoyo al autor: https://ko-fi.com/florian862art
