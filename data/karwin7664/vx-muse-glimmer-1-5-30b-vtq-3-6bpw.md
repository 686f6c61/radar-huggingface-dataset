# karwin7664/VX-Muse-Glimmer-1.5-30B-VTQ-3.6bpw

## Resumen

VX-Muse-Glimmer-1.5-30B-VTQ-3.6bpw es una cuantizacion GGUF ultracuanticada de un modelo vision-lenguaje de 30 000 millones de parametros (`Muse-Glimmer-1.5-30B`), publicada por el usuario de Hugging Face `karwin7664` dentro del ecosistema CUDAXceed/VoltaXceed del mismo autor. El objetivo es doble: reducir el peso del modelo a 3,625 bits por peso (bpw) y hacerlo ejecutable en una unica GPU NVIDIA Volta (Tesla V100 de 16 GB) usando kernels nativos `VTQ` para Tensor Cores `m8n8k4`.

La ficha se centra en el artefacto cuantizado, no en el modelo base: incluye el backbone de 30B en formato `VTQ_T3P5`, un borrador especulativo `DFlash-2` de 5 capas (`VTQ_T4` + `Q8_0`), dos variantes del torre de vision `mmproj` de 50 capas (`VTQ_T5` y `VTQ_T4`) y la licencia Apache 2.0. El pipeline declarado es `image-text-to-text`, por lo que el modelo acepta imagenes y texto como entrada.

Su relevancia ahora es practica: la model card afirma que el conjunto completo (30B de texto, `DFlash-2`, torre de vision de 50 capas y cache KV de 32K) cabe en una V100 de 16 GB con 651,5 MiB de VRAM libre, a 146,9 tok/s en preguntas y respuestas multimodales y 304,6 tok/s en modo estructurado. Es, por tanto, una opcion para reutilizar hardware Volta (2017) que no admite kernels modernos de `sm_80` en adelante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer denso (modelo base `meta-models/Muse-Glimmer-1.5-30B`) con torre de vision de 50 capas y borrador especulativo de 5 capas `DFlash-2`; cuantizacion vectorial `VTQ` nativa para Volta (`sm_70`) |
| Parametros totales | 2.772.159.744 segun metadatos del Hub (dato en conflicto: el nombre del repo y la model card declaran 30B); el backbone ocupa 11,77 GiB en `3.625 bpw` |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | no disponible como cifra oficial del modelo; la model card menciona una cache KV de 32K ejecutandose en 16 GB |
| Tipos de cuantizacion | `VTQ_T3P5` (backbone, 3,625 bpw), `VTQ_T4` (borrador `DFlash-2`), `VTQ_T5` y `VTQ_T4` (vision `mmproj`), `Q8_0` en el borrador; la card desaconseja `Q4_K` y `FITQ-128` en Volta |
| Idiomas soportados | no disponibles (no declarados en la model card ni en los metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (cuantizador `VTQ` 1.0); cuatro ficheros: backbone, borrador especulativo y dos `mmproj` |

Ficheros incluidos en el repo (16,4 GB totales):

| Fichero | Precision / rol | Tamano |
|---|---|---|
| `muse_glimmer_1_5_30b_vtq_t3p5.gguf` | Backbone 30B, `VTQ_T3P5`, 3,625 bpw, SQNR medio 18,93 dB | 11,77 GiB |
| `muse_glimmer_1_5_30b_dflash2_vtq_t4.gguf` | Borrador especulativo `DFlash-2` de 5 capas (`VTQ_T4` + `Q8_0`) | 1,39 GiB |
| `muse_glimmer_1_5_30b_mmproj_vtq_t5.gguf` | Torre de vision 50L `mmproj` (`VTQ_T5`, 28,36 dB SQNR, recomendada) | 1,15 GiB |
| `muse_glimmer_1_5_30b_mmproj_vtq_t4.gguf` | Torre de vision 50L `mmproj` (`VTQ_T4`, 22,30 dB SQNR, compacta) | 954 MiB |
| `LICENSE` | Apache 2.0 | — |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion, no un modelo entrenado: el backbone proviene de `meta-models/Muse-Glimmer-1.5-30B` y conserva su estructura densa de transformer, acompanada de una torre de vision de 50 capas (`mmproj`) para tareas `image-text-to-text`. La innovacion tecnica anadida es el formato `VTQ`, un cuantizador vectorial/lattice sin calibracion de tipo GGUF v3 que asigna 3,625 bits por peso al backbone y entre 4 y 5 bits a los modulos auxiliares, con SQNR medios reportados de 18,93 dB (backbone), 28,36 dB (`mmproj` `VTQ_T5`) y 22,30 dB (`mmproj` `VTQ_T4`). Segun la card, `VTQ` mapea directamente a los Tensor Cores FP16 `m8n8k4` de Volta (`sm_70`), lo que se traduce, segun sus medidas, en entre un 27 y un 55 % mas de velocidad de prefill, entre un 25 y un 35 % mas de velocidad de decode y mayor SQNR que `Q4_K` o `FITQ-128` en esa arquitectura.

El paquete se apoya ademas en `DFlash-2`, un borrador especulativo de 5 capas cuantizado en `VTQ_T4` con tensores `Q8_0`, que permite decodificacion especulativa para acelerar la generacion. No se dispone de datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si el modelo base empleo RLHF o DPO: toda esa informacion pertenece a `meta-models/Muse-Glimmer-1.5-30B` y no figura en la informacion proporcionada.

## Capacidades

- Generacion de texto en modo conversacional (el paquete declara modo `Structured` propio de la inferencia, con 304,6 tok/s reportados).
- Comprension de imagenes y texto (`pipeline_tag: image-text-to-text`) mediante la torre de vision de 50 capas.
- Respuesta multimodal de preguntas y respuestas con cache KV de 32K, a 146,9 tok/s segun la card.
- Decodificacion especulativa mediante el borrador `DFlash-2` de 5 capas.
- Inferencia en GPU Volta (`sm_70`) con kernels `VTQ` nativos; compatibilidad declarada con Turing, Ampere, Ada, Hopper y Blackwell mediante los forks `*Xceed-Dense`.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, multi-step reasoning, modo de razonamiento extenso (no hay mencion a etiquetas think), audio ni idiomas concretos.

## Casos de uso

- Despliegue de un modelo de 30B en infraestructura Volta heredada: equipos con Tesla V100 de 16 GB pueden ejecutar backbone, torre de vision, borrador especulativo y cache KV de 32K en una sola tarjeta, evitando sustituir hardware por GPUs Ampere o posteriores.
- Clasificacion y transcripcion de imagenes en lote: el pipeline `image-text-to-text` con `mmproj` permite enviar capturas, documentos escaneados o fotos y obtener descripciones o etiquetas en texto, con un coste de VRAM de 1,15 GiB adicionales para la torre de vision.
- Asistente de analisis documental con contexto largo: la cache KV de 32K permite mantener conversaciones multi-turno sobre documentos extensos, y la decodificacion especulativa con `DFlash-2` reduce la latencia percibida en respuestas largas.
- Generacion estructurada (JSON, plantillas, campos): la card reporta 304,6 tok/s en modo `Structured`, lo que resulta adecuado para rellenar formularios, extraer datos de imagenes o producir salidas con esquema fijo en lineas de proceso.
- Evaluacion de cuantizacion y comparativas de calidad: al publicar SQNR medios por modulo (18,93 dB backbone, 28,36 dB y 22,30 dB en vision) y dos variantes de `mmproj`, sirve como banco de pruebas para medir la perdida de calidad de `VTQ` frente a `Q4_K` o `FITQ-128`.
- Inferencia local de demostracion y prototipado: con binarios precompilados de `VoltaXceed-Dense v0.1.1` para Linux x86_64 (`sm_70`) y un repositorio de 16,4 GB, el despliegue no requiere conversion previa ni calibracion del cuantizador.
- Investigacion sobre decodificacion especulativa: el borrador de 5 capas incluido permite comparar throughput con y sin especulacion (146,9 frente a 304,6 tok/s segun el tipo de carga reportado).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. Los unicos datos de rendimiento que aparecen son mediciones del propio autor, recogidas en la model card:

| Metrica | Valor reportado |
|---|---|
| Bits por peso del backbone | 3,625 bpw (`VTQ_T3P5`) |
| SQNR medio del backbone | 18,93 dB |
| SQNR medio de `mmproj` `VTQ_T5` | 28,36 dB |
| SQNR medio de `mmproj` `VTQ_T4` | 22,30 dB |
| VRAM libre tras cargar todo en V100 16 GB | 651,5 MiB |
| Throughput en Q&A de VLM | 146,9 tok/s |
| Throughput en modo estructurado | 304,6 tok/s |
| Mejora de prefill con `VTQ` frente a `Q4_K`/`FITQ-128` en Volta | +27–55 % |
| Mejora de decode con `VTQ` frente a `Q4_K`/`FITQ-128` en Volta | +25–35 % |

## Requisitos de hardware

- VRAM estimada: aproximadamente 11,77 GiB (backbone) + 1,39 GiB (borrador) + 1,15 GiB (`mmproj` `VTQ_T5`) o 954 MiB (`VTQ_T4`) + cache KV de 32K; la card afirma un encaje completo en 16 GB con 651,5 MiB libres.
- GPU objetivo principal: NVIDIA Tesla V100 de 16 GB (Volta, `sm_70`), con kernels `VTQ` nativos.
- GPUs compatibles declaradas por los forks del ecosistema: Titan V (`sm_70`), Turing (`sm_75`: Quadro RTX 6000/8000, 2080 Ti, T4), Ampere (`sm_80/86`: A100, CMP 170HX, RTX 30), Ada (`sm_89`: RTX 40, L40S, RTX 6000 Ada), Hopper (`sm_90a`: H100, H200, GH200) y Blackwell (`sm_100a/103a/120a/121a`: B200, RTX PRO 6000, RTX 50, DGX Spark).
- En GPU de consumo: el volumen de 11,77 GiB del backbone lo situa fuera de tarjetas de 8 y 12 GB y justo dentro de una tarjeta de 16 GB solo si se prescinde de la torre de vision y del borrador; para el paquete completo con 32K de cache la card solo garantiza el encaje en V100 de 16 GB.
- Motores de despliegue: `VoltaXceed-Dense v0.1.1` (forks `TuringXceed-Dense`, `AmpereXceed-Dense`, `AdaXceed-Dense`, `HopperXceed-Dense`, `BlackwellXceed-Dense`) y el hub unificado `CUDAXceed`; los ficheros usan GGUF v3, pero no se proporciona informacion sobre compatibilidad con llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: 146,9 tok/s en Q&A multimodal y 304,6 tok/s en modo estructurado, medidos por el autor en V100 de 16 GB; no se ofrecen cifras de latencia de prefill en milisegundos.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Hardware objetivo | Licencia | Estado |
|---|---|---|---|---|---|---|
| VX-Muse-Glimmer-1.5-30B-VTQ-3.6bpw | 30B (2.772.159.744 en metadatos) | `VTQ_T3P5`, 3,625 bpw | 32K de cache KV mencionada | Volta V100 16 GB (y forks de otras arquitecturas) | Apache 2.0 | Publicado, 5.337 descargas |
| `meta-models/Muse-Glimmer-1.5-30B` (modelo base) | 30B | no disponible | no disponible | no disponible | no disponible | Referenciado como `base_model` |
| `VX-Muse-Glimmer-1.5-30B` con `mmproj` `VTQ_T4` (variante compacta del mismo repo) | 30B | `VTQ_T3P5` + `VTQ_T4` | 32K de cache KV mencionada | Volta V100 16 GB | Apache 2.0 | Incluido en el mismo repo |
| Alternativas GGUF de 30B para GPU de 24 GB (p. ej. cuantizaciones `Q4_K` del mismo base) | 30B | `Q4_K` | no disponible | Ampere/Ada de 24 GB | Apache 2.0 | La card indica que `Q4_K` rinde peor que `VTQ` en Volta, pero no aporta comparativa de calidad fuera de Volta |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este artefacto con alternativas de la misma categoria; la comparativa se limita a formato, tamano y hardware objetivo.

## Limitaciones y advertencias

- Contradiccion de parametros: los metadatos del Hub indican 2.772.159.744 parametros mientras el nombre del repo y la card declaran 30B; conviene verificar el conteo real antes de dimensionar un despliegue.
- La cuantizacion a 3,625 bpw con SQNR medio de 18,93 dB implica una perdida de calidad no cuantificada con benchmarks publicos; no hay evaluaciones de MMLU, HumanEval ni GSM8K.
- Las cifras de velocidad y de encaje en VRAM proceden exclusivamente del autor y no se acompanan de reproducibilidad externa.
- La card advierte explicitamente de que en Volta (`sm_70`) se debe usar `VTQ` nativo y no `Q4_K` ni `FITQ-128`, lo que limita la portabilidad a otros motores de inferencia habituales de GGUF.
- El soporte fuera de Volta depende de forks concretos del ecosistema CUDAXceed y de la tabla `execution_tier.h`; no se detalla el comportamiento en esos casos.
- No se declaran idiomas soportados ni sesgos conocidos, por lo que no se puede garantizar calidad multilingue ni la ausencia de sesgos del modelo base.
- Riesgo de alucinacion inherente al modelo base y a la compresion agresiva: no hay evaluacion de fidelidad factual ni de robustez frente a entradas adversarias.
- Restricciones de licencia: se declara Apache 2.0 en el tag y en el fichero `LICENSE`, pero el modelo base pertenece a `meta-models/Muse-Glimmer-1.5-30B`, cuya licencia no se documenta en la informacion disponible; para uso comercial conviene verificar las condiciones del base antes de redistribuir.
- El repositorio pesa 16,4 GB (incluye cinco ficheros), por lo que la descarga completa es significativamente mayor que el backbone cuantizado en solitario.
- No hay informacion sobre tool calling, agentes, modo de razonamiento ni soporte de contexto mas alla de los 32K mencionados.
- El proyecto esta vinculado a un autor individual y a un ecosistema propio (GitHub `wjsghk7664`); conviene evaluar el mantenimiento de los binarios y del cuantizador antes de llevarlo a produccion.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Muse-Glimmer-1.5-30B-VTQ-3.6bpw
- README en coreano: https://huggingface.co/karwin7664/VX-Muse-Glimmer-1.5-30B-VTQ-3.6bpw/blob/main/README.ko.md
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Motor VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- Release `v0.1.1` para Linux x86_64 `sm_70`: https://github.com/wjsghk7664/VoltaXceed-Dense/releases/download/v0.1.1/voltaxceed-dense-v0.1.1-linux-x86_64-sm70.tar.gz
- Cuantizador VTQ: https://github.com/wjsghk7664/VTQ
- Forks por arquitectura: https://github.com/wjsghk7664/TuringXceed-Dense, https://github.com/wjsghk7664/AmpereXceed-Dense, https://github.com/wjsghk7664/AdaXceed-Dense, https://github.com/wjsghk7664/HopperXceed-Dense, https://github.com/wjsghk7664/BlackwellXceed-Dense
- Forks completos MoE + Dense: https://github.com/wjsghk7664/VoltaXceed, https://github.com/wjsghk7664/TuringXceed, https://github.com/wjsghk7664/AmpereXceed, https://github.com/wjsghk7664/AdaXceed, https://github.com/wjsghk7664/HopperXceed, https://github.com/wjsghk7664/BlackwellXceed
- Simulador de configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks del ecosistema: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil X del proyecto: https://x.com/CudaXceed
- Patrocinio del autor: https://github.com/sponsors/wjsghk7664
