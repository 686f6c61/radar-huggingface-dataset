# Mattres/Tenet-Inkling2-Unslop-v3-Basalt

## Resumen

Tenet Inkling2 Unslop v3 Basalt es un empaquetado comunitario del checkpoint mr-andrey-isachenko/Tenet-26B-A3B-Inkling2-Unslop-v3, convertido al formato nativo Basalt v2 por el usuario Mattres. No se trata de un modelo nuevo ni de un fine-tune: es un reempaquetado directo de los safetensors originales al formato `.basalt`, sin paso intermedio por GGUF y sin recuantizar los expertos, de modo que conserva los expertos MoE nativos en NVFP4/MXFP8 y el decodificador especulativo DSpark MTP. El paquete pesa 18,26 GiB (19.606.374.333 bytes) y esta pensado para ejecutarse exclusivamente con el runtime Basalt.

El modelo subyacente es un transformer de mezcla de expertos (MoE) de 26B parametros totales con 3B activos, segun se deduce de la nomenclatura "26B-A3B". Incluye una torre de vision con resolucion dinamica y proyector `inkling2v`, lo que lo habilita para tareas image-text-to-text. La ventana de contexto practica depende del hardware: el autor del paquete ha verificado hasta 336k tokens en una RTX 5060 Ti de 16 GB con 32 GB de RAM, aunque el perfil recomendado de uso diario es de 131.072 tokens.

La relevancia de esta ficha radica en que documenta un caso poco habitual: un modelo multimodal MoE de gran contexto empaquetado para inferencia nativa en GPU de consumo, con cuantizacion microscaling Blackwell y decodificacion especulativa. Su utilidad practica esta condicionada al runtime Basalt, lo que limita seriamente la portabilidad frente a ecosistemas como llama.cpp o vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con torre de vision y decodificador especulativo MTP (DSpark) |
| Parametros totales | 26B (segun nomenclatura del modelo base) |
| Parametros activos | 3B (segun nomenclatura del modelo base) |
| Longitud de contexto | Hasta 336k tokens verificado en 16 GB VRAM / 32 GB RAM; perfil recomendado 131.072 tokens |
| Tipos de cuantizacion | Expertos MoE nativos en NVFP4 / MXFP8; KV cache en FP8 o FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` v2 (nativo del runtime Basalt); no compatible con safetensors, GGUF ni otros formatos |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con 128 expertos por capa y 8 activos, cuyos pesos se conservan en formato microscaling NVFP4/MXFP8 sin recuantizar durante la conversion. Incorpora un decodificador especulativo DSpark MTP de 3 capas con rango de Markov 256, que acelera la generacion mediante aceptacion de tokens especulados (64-76% de aceptacion medida). La torre de vision emplea resolucion dinamica y un proyector denominado `inkling2v`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo base paso por RLHF, DPO u otras fases de alineamiento. El paquete Basalt fue convertido desde la revision `77dc992c00854ba38df28ab0e7d823bbda68b277` del repositorio upstream, que no es la cabeza actual del repositorio; los pesos y el tokenizer corresponden a esa revision concreta.

## Capacidades

- Generacion de texto y razonamiento multi-turno con ventanas de contexto muy largas (hasta 336k tokens verificados).
- Entrada de imagen nativa (pipeline image-text-to-text) con resolucion dinamica mediante la torre de vision.
- Decodificacion especulativa DSpark MTP activable con el flag `--spec`, con tasas de aceptacion del 64-76%.
- Inferencia nativa con cuantizacion microscaling Blackwell (NVFP4/MXFP8) en los expertos.
- Soporte de KV cache en FP8 y FP16.
- Capacidades multilingues: no disponibles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Analisis de documentos extensos con imagen: el modelo puede procesar contratos, informes o papers de cientos de paginas junto con figuras y tablas gracias a su ventana verificada de hasta 336k tokens y a la torre de vision.
- Asistente de investigacion sobre corpus largos: con 131k tokens de contexto en el perfil diario, permite mantener conversaciones multi-turno sobre multiples articulos sin reindexar, adecuado para revisiones bibliograficas.
- Procesamiento de imagenes tecnicas con texto asociado: capturas de pantalla, diagramas o radiografias acompanadas de preguntas en lenguaje natural, aprovechando el pipeline image-text-to-text.
- Generacion de texto en local en GPU de consumo: con ~14 GiB de VRAM en una RTX 5060 Ti 16 GB y decodificacion de ~100 tok/s, es viable para prototipado y uso personal sin depender de la nube.
- Pruebas de aguja en pajar (needle-in-a-haystack) y evaluacion de contexto largo: el autor documenta rendimiento estable hasta 330k tokens, util para validar sistemas RAG de gran ventana.
- Despliegue de servidor local compatible con API: el comando `basalt serve` expone el modelo en un puerto local (por defecto 18080), lo que permite integrarlo en herramientas de escritorio o scripts propios.
- Experimentacion con cuantizacion microscaling: investigadores interesados en NVFP4/MXFP8 y decodificacion especulativa pueden usar el paquete como referencia reproducible en hardware Blackwell.

## Benchmarks y rendimiento

Rendimiento medido por el autor en Basalt 0.6.0 con `--kv fp8 --spec 16` sobre RTX 5060 Ti 16 GB y 32 GB DDR5-6000:

| Escenario | Prefill | Decode | RAM libre |
|---|---|---|---|
| Prompt corto (~2k tokens), ventana 32k-128k | 3.160-3.440 tok/s | 102,6-103,9 tok/s | 8,6-10,3 GB |
| Prompt de 30k tokens (ventana 128k) | 4.271 tok/s (6,9 s) | 93,3 tok/s | 8,5 GB |
| Contexto lleno de 130k (needle test) | 2.667 tok/s | 94,8 tok/s | no disponible |
| Contexto lleno de 262k (needle test) | 1.960 tok/s | 52,5 tok/s | no disponible |
| Contexto lleno de 330k (maximo cargable: 336k) | 1.748 tok/s | 41,3 tok/s | ~7 GB |

- Aceptacion DSpark/MTP: 64-76% en prompts cortos y de 30k; media de ~72,3% en ejecuciones repetidas a 32k.
- VRAM: estable en ~14,0 GiB (14.378-14.380 MiB) en la serie de ventanas de 8k a 256k; el KV en FP16 anade ~82 MiB; la ejecucion a 330k requirio 15.016 MiB.
- No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~14 GiB para el perfil de 131k tokens; hasta ~15 GiB para 330k tokens. El runtime desplaza 6,7-11,9 GiB de expertos enrutados a RAM del sistema fijada (pinned) a medida que crece la ventana.
- GPU verificada: NVIDIA GeForce RTX 5060 Ti 16 GB (driver 616.92). No se han probado otras GPU.
- Cabe en GPU de consumo de 16 GB, pero requiere al menos 32 GB de RAM del sistema; con menos RAM hay que reducir `--max-context` a 65.536 u 8.192 tokens.
- Configuracion de prueba completa: AMD Ryzen 5 9600X, 32 GB DDR5-6000, SSD NVMe Kingston KC3000 1 TB, Windows 11 Home (build 26200).
- Opciones de despliegue: exclusivamente Basalt 0.6.0 (commit `111b050d`) o compatible. llama.cpp, LM Studio y vLLM no estan soportados por este paquete.
- Latencia y throughput: ver tabla de benchmarks; el rendimiento depende fuertemente de la velocidad de RAM y CPU porque parte de los expertos se transmiten desde RAM del sistema.
- `--kv-resident` no esta soportado en este modelo con Basalt 0.6.0.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base publicados de forma independiente, por lo que la comparativa se limita a caracteristicas estructurales conocidas.

| Modelo | Parametros | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| Tenet Inkling2 Unslop v3 Basalt (este paquete) | 26B totales / 3B activos | Hasta 336k verificado | `.basalt` v2 | Apache-2.0 | Basalt unicamente |
| mr-andrey-isachenko/Tenet-26B-A3B-Inkling2-Unslop-v3 (modelo base) | 26B totales / 3B activos | no disponible | safetensors | no disponible | Ecosistema estandar (segun modelo base) |
| Alternativas MoE de ~26B con ~3B activos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para comparar rendimiento (benchmarks academicos) con alternativas de la misma categoria.

## Limitaciones y advertencias

- Dependencia total del runtime Basalt: el formato `.basalt` solo lo lee Basalt, lo que excluye llama.cpp, LM Studio, vLLM y TGI. Esto limita la portabilidad y la integracion en infraestructura existente.
- Verificado en una unica configuracion (Windows 11, RTX 5060 Ti 16 GB, 32 GB DDR5-6000); los resultados dependen en gran medida de la RAM y la CPU por el streaming de expertos desde RAM del sistema.
- Techo de contexto practico de 336k tokens en 16 GB VRAM / 32 GB RAM; contextos de 500k y 1M no caben en tarjetas de 16 GB.
- No se ha comparado la calidad de salida entre KV FP8 y FP16, por lo que el impacto de la cuantizacion en la calidad no esta documentado.
- El paquete se construyo desde una revision del repositorio upstream (`77dc992c`) que no es la cabeza actual; los pesos y el tokenizer no reflejan cambios posteriores del modelo base.
- No es un release oficial del autor original: es un empaquetado comunitario publicado con su permiso.
- Idiomas soportados no documentados; riesgo de comportamiento degradado en castellano u otros idiomas no verificados.
- Riesgo de alucionacion y sesgos: no documentados en la informacion disponible, pero inherentes a modelos de lenguaje sin evaluacion publicada.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de benchmarks academicos y de evaluacion de sesgos hace recomendable una validacion propia antes de produccion.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/Mattres/Tenet-Inkling2-Unslop-v3-Basalt
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A3B-Inkling2-Unslop-v3
- Runtime Basalt: https://github.com/jesdga95/basalt
- Revision del modelo base usada en la conversion: `77dc992c00854ba38df28ab0e7d823bbda68b277`
- Documentacion de construccion: `BUILD_INFO.md` (en el repositorio del paquete)
- Benchmarks: `benchmarks/performance.md` y `benchmarks/performance_results.csv` (en el repositorio del paquete)
- Sumas de verificacion: `SHA256SUMS.txt` (en el repositorio del paquete)
