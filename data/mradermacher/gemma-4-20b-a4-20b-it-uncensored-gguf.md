# mradermacher/Gemma-4-20B-A4.20B-it-Uncensored-GGUF

## Resumen

Gemma-4-20B-A4.20B-it-Uncensored-GGUF es la version cuantizada en formato GGUF del modelo Nitral-AI/Gemma-4-20B-A4.20B-it-Uncensored, un ajuste fino "uncensored" (sin las capas de rechazo tipicas de los modelos alineados) derivado de la familia Gemma 4 de Google. El modelo emplea una arquitectura de mezcla de expertos (MoE) con aproximadamente 19.520 millones de parametros totales, de los cuales solo una fraccion se activa por token (el sufijo A4.20B sugiere unos 4.200 millones de parametros activos). Esta ficha cubre especificamente la publicacion de cuantizaciones estaticas realizada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles.

La relevancia de esta publicacion radica en que traduce un modelo MoE de ~20B en ficheros GGUF de entre 8,4 GB (Q2_K) y 20,9 GB (Q8_0), ademas de incluir los ficheros mmproj necesarios para conservar la capacidad de vision del modelo original. El autor del ajuste fino aplico tecnicas de poda de expertos (expert pruning) mediante el metodo REAP y un proceso de "abliteracion"/desalineacion conocido como heretic, orientado a eliminar las respuestas de rechazo. El resultado es un modelo conversacional multimodal, con licencia Apache 2.0, pensado para ingles y para escenarios donde se requiere menor censura en las respuestas.

Es importante senalar que esta publicacion es exclusivamente una redistribucion de cuantizaciones: no introduce entrenamiento nuevo ni modifica los pesos mas alla de la cuantizacion. La calidad final depende del modelo base de Nitral-AI, sobre el cual no se aportan en esta informacion datos de benchmarks ni detalles completos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), con poda de expertos (REAP); soporte multimodal (vision) via mmproj |
| Parametros totales | 19.520.941.406 (~19,52 B) |
| Parametros activos | ~4,20 B (inferido del nombre A4.20B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en safetensors/transformers |
| Tamano del repo | 143,8 GB (incluye todas las cuantizaciones) |
| Cuantizacion con imatrix | No disponible en el momento de la publicacion (solo estaticas) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos (MoE) de la familia Gemma 4, con unos 19,52 mil millones de parametros totales y aproximadamente 4,20 mil millones activos por token segun la nomenclatura del nombre. Sobre esa base, Nitral-AI aplico dos procesos principales: poda de expertos mediante REAP (Router-weighted Expert Activation Pruning), que elimina expertos redundantes para reducir el tamano manteniendo el rendimiento, y un proceso de desalineacion de rechazos etiquetado como "heretic" (abliteracion de la direccion de rechazo en el espacio de activaciones). El modelo conserva la torre de vision del Gemma original, lo que se refleja en los ficheros mmproj incluidos en esta publicacion GGUF.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO en el ajuste fino. La cuantizacion realizada por mradermacher es estatica (sin imatrix/weighted), con salida en formato GGUF compatible con llama.cpp, y no altera la arquitectura ni el entrenamiento del modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento y respuesta a instrucciones (modelo "it", instruction-tuned).
- Capacidad multimodal de vision, preservada mediante los ficheros mmproj (Q8_0 o f16) que acompanan a las cuantizaciones.
- Comportamiento "uncensored": menor tendencia a rechazar peticiones que los modelos alineados convencionales.
- No se confirma en la informacion disponible soporte explicito de tool calling, function calling, agentes o modo de razonamiento extendido (thinking).
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: usar la cuantizacion Q4_K_M (13,1 GB) o Q4_K_S (12,1 GB) en una RTX 4090 (24 GB) para inferencia conversacional a velocidad interactiva, aprovechando que solo se activan ~4,2 B de parametros por token.
- Experimentacion en investigacion sobre alineacion y censura: el ajuste heretic permite estudiar el comportamiento del modelo ante peticiones sensibles y comparar con la version alineada, en entornos controlados y con supervision humana.
- Procesamiento de imagenes con descripcion textual: cargando el fichero mmproj junto al GGUF, el modelo puede analizar capturas, diagramas o documentos escaneados y generar descripciones o respuestas en ingles.
- Prototipado de asistentes conversacionales en ingles: gracias a su naturaleza MoE con bajo coste de activacion, es adecuado para iterar rapidamente en local antes de escalar a produccion.
- Evaluacion de tecnicas de poda de expertos: util para investigadores que quieran medir el impacto de REAP en calidad y latencia comparando cuantizaciones Q4 frente a Q8 sobre el mismo modelo.
- Generacion de contenido creativo sin restricciones de estilo: para guiones, ficcion o dialogos donde los filtros de rechazo de modelos alineados resultan limitantes, siempre con revision editorial posterior.
- Servicio de inferencia en CPU/edge con llama.cpp u Ollama: las cuantizaciones Q2_K (8,4 GB) y Q3_K_S (9,6 GB) permiten ejecutar el modelo en equipos sin GPU dedicada, a costa de menor calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~8,4 GB; Q3_K_S ~9,6 GB; Q4_K_M ~13,1 GB; Q5_K_M ~14,9 GB; Q6_K ~17,6 GB; Q8_0 ~20,9 GB. Sumar ~1 GB adicional si se carga el mmproj de vision.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M/Q5_K_M con contexto amplio; RTX 3090 (24 GB) equivalente; A100/H100 para despliegues concurrentes o cuantizaciones Q8_0; GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) limitadas a Q3_K_L o IQ4_XS con contexto reducido.
- Cabe en GPU de consumo: si, desde Q2_K en GPUs de 12 GB (con contexto corto) hasta Q8_0 en GPUs de 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y otros runners compatibles con GGUF. No se recomienda vLLM/TGI para estos ficheros GGUF (requieren el modelo en safetensors).
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser MoE con ~4,2 B activos, se espera un throughput superior al de un denso de 20 B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-4-20B-A4.20B-it-Uncensored (GGUF, este) | ~19,52 B totales / ~4,2 B activos | no disponible | Apache 2.0 | GGUF | MoE podado con REAP, heretic, vision |
| Nitral-AI/Gemma-4-20B-A4.20B-it-Uncensored (base) | ~19,52 B totales / ~4,2 B activos | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar |
| Gemma 4 (familia oficial de Google) | no disponible | no disponible | Gemma license | safetensors | Version alineada de referencia; datos concretos no disponibles en esta informacion |

No se dispone de datos de rendimiento comparado ni de especificaciones detalladas de la familia Gemma 4 oficial en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": la desalineacion deliberada de los rechazos implica mayor probabilidad de generar contenido ofensivo, ilegal o danino; requiere filtros y supervision en cualquier despliegue publico.
- Solo ingles: la model card declara unicamente el idioma en; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede inventar hechos, especialmente en tareas de conocimiento factual o con contexto largo.
- Sesgos: al derivar de Gemma y aplicar un ajuste fino no documentado en detalle, los sesgos del modelo original pueden persistir o amplificarse.
- Cuantizaciones estaticas: no hay versiones imatrix/weighted en el momento de la publicacion, lo que puede reducir la calidad frente a cuantizaciones ponderadas equivalentes en bits.
- Longitud de contexto no documentada: no se puede garantizar un contexto largo sin verificacion empirica.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume la responsabilidad legal del contenido generado y de las posibles obligaciones derivadas del modelo base.
- Fecha de creacion futura (2026-12-09) en los metadatos: verificar la vigencia y procedencia antes de usar en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Gemma-4-20B-A4.20B-it-Uncensored-GGUF
- Modelo base: https://huggingface.co/Nitral-AI/Gemma-4-20B-A4.20B-it-Uncensored
- Pagina de descargas del autor: https://hf.tst.eu/model#Gemma-4-20B-A4.20B-it-Uncensored-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
