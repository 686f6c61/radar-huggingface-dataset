# mradermacher/Qwen4-35B-A3B-TableFree-GGUF

## Resumen

Qwen4-35B-A3B-TableFree-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo wolledotai/Qwen4-35B-A3B-TableFree, generadas por el usuario mradermacher. El modelo base pertenece a la familia Qwen4 y emplea una arquitectura de mezcla de expertos (MoE) con 35.875.202.944 parametros totales y, segun la nomenclatura "A3B", aproximadamente 3.000 millones de parametros activos por token. Incluye soporte multimodal (vision) mediante ficheros mmproj y etiquetas relacionadas con MTP (multi-token prediction).

La relevancia de esta publicacion radica en que permite ejecutar un modelo MoE de ~36.000 millones de parametros en hardware de consumo o en servidores modestos gracias a las cuantizaciones GGUF, que reducen el peso desde el tamaño full-precision hasta rangos de 14,2 GB (Q2_K) a 38,6 GB (Q8_0). El repositorio acumula 8.088 descargas y esta publicado bajo licencia Apache 2.0.

La model card del cuantizador no aporta detalles sobre el entrenamiento ni sobre el contexto maximo del modelo base; la informacion disponible se limita a metadatos del Hub, la tabla de cuantizaciones y las etiquetas declaradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformador; etiquetas: qwen4, moe, vision, mtp |
| Parametros totales | 35.875.202.944 (~35,9 B) |
| Parametros activos | ~3 B (segun nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj-Q8_0 y mmproj-f16 para vision |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 252,9 GB en total con todas las variantes) |

## Arquitectura y entrenamiento

El modelo base es un transformador con arquitectura de mezcla de expertos (MoE), segun las etiquetas declaradas en el repositorio. El nombre "A3B" indica que se activan aproximadamente 3.000 millones de parametros por token sobre un total de 35.875.202.944, lo que reduce el coste computacional por token frente a un modelo denso de tamaño equivalente. Las etiquetas incluyen "vision" y "mtp", lo que sugiere soporte multimodal de imagen y prediccion multi-token, aunque la model card no detalla como se implementan.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si se aplico RLHF o DPO, ni sobre innovaciones tecnicas especificas del modelo base. El cuantizador indica que las cuantizaciones son estaticas (no ponderadas ni imatrix) y que el proceso se realizo con quantize_version 2 y convert_type hf.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta "conversational").
- Razonamiento y procesamiento de lenguaje natural en el idioma ingles.
- Capacidades multimodales de vision, mediante ficheros mmproj-Q8_0 y mmproj-f16 que acompanan a los pesos GGUF.
- Prediccion multi-token (etiqueta "mtp"), segun la clasificacion del repositorio.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Compatibilidad declarada con vLLM (etiqueta "vllm").
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.

## Casos de uso

- Generacion de codigo y asistencia al desarrollo: el modelo, con ~3 B de parametros activos, puede ofrecer baja latencia en tareas de autocompletado y generacion de codigo dentro de un IDE, siempre que se valide su calidad real mediante pruebas propias, ya que no hay benchmarks publicados.
- Vision por computador en aplicaciones de documento: los ficheros mmproj permiten procesar imagenes junto con texto, util en extraccion de informacion de capturas o documentos escaneados mediante llama.cpp.
- Chat conversacional en local: las cuantizaciones Q4_K_M (22,6 GB) y Q5_K_M (26,2 GB) permiten desplegar un asistente en ingles en una estacion de trabajo con GPU de 24-32 GB.
- Procesamiento por lotes en servidor con vLLM: la etiqueta "vllm" indica compatibilidad con este motor de inferencia, adecuado para servir peticiones concurrentes aprovechando la eficiencia de la arquitectura MoE.
- Prototipado rapido de aplicaciones multimodales: la disponibilidad de mmproj-Q8_0 (0,7 GB) y mmproj-f16 (1,0 GB) facilita anadir entrada de imagen sin cargar pesos adicionales pesados.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 niveles de cuantizacion, lo que permite medir el compromiso entre tamano, latencia y calidad en un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto): Q2_K ~14,2 GB; Q3_K_S ~16,4 GB; Q4_K_S ~21,2 GB; Q4_K_M ~22,6 GB; Q5_K_M ~26,2 GB; Q6_K ~30,1 GB; Q8_0 ~38,6 GB. A estos valores hay que sumar el espacio para el contexto KV y, si se usa vision, el fichero mmproj (0,7-1,0 GB).
- GPU recomendadas: para Q4_K_M se necesita una GPU de 24 GB (RTX 4090, RTX 3090) o superior; para Q6_K y Q8_0, A100 40 GB, H100 o A6000 48 GB.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones Q2_K a Q4_K_M; en GPUs de 16 GB solo con Q2_K y contexto reducido, o mediante offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros motores basados en GGUF; vLLM segun la etiqueta declarada; el modelo base en transformers.
- Latencia y throughput estimados: no disponibles. El uso de ~3 B de parametros activos sugiere una velocidad de decodificacion superior a la de un modelo denso de 35 B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-TableFree-GGUF (este) | 35,9 B totales, ~3 B activos | no disponible | Apache 2.0 | GGUF | Cuantizaciones estaticas, vision via mmproj |
| wolledotai/Qwen4-35B-A3B-TableFree (base) | 35,9 B totales, ~3 B activos | no disponible | Apache 2.0 | transformers | Modelo original sin cuantizar |
| Otros modelos MoE de ~30-40 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de informacion suficiente para comparar rendimiento con alternativas concretas.

## Limitaciones y advertencias

- Idiomas: el modelo declara unicamente ingles; su uso en castellano u otros idiomas no esta garantizado.
- Sin datos de benchmarks: no hay evidencia publicada de calidad en MMLU, HumanEval, GSM8K ni otras tareas, por lo que cualquier evaluacion en produccion debe realizarse de forma independiente.
- Contexto desconocido: no se indica la longitud maxima de contexto, lo que impide planificar aplicaciones que requieran ventanas largas.
- Cuantizaciones estaticas: el cuantizador indica que no hay cuantizaciones ponderadas ni imatrix; las variantes Q2_K y Q3 pueden degradar notablemente la calidad.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay informacion sobre mitigaciones aplicadas en el entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de los ficheros mmproj.
- Sesgos: no hay informacion sobre sesgos conocidos del modelo base.
- Vision: el soporte multimodal depende de los ficheros mmproj y del motor de inferencia (llama.cpp); no todos los motores lo soportan.
- Tamanos: el repositorio completo ocupa 252,9 GB; conviene descargar solo la cuantizacion necesaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-TableFree-GGUF
- Modelo base: https://huggingface.co/wolledotai/Qwen4-35B-A3B-TableFree
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#Qwen4-35B-A3B-TableFree-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion (mradermacher): https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
