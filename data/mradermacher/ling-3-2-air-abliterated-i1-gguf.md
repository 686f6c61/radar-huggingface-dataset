# mradermacher/Ling-3.2-air-abliterated-i1-GGUF

## Resumen

Ling-3.2-air-abliterated-i1-GGUF es una recopilacion de cuantizaciones GGUF generadas por mradermacher a partir del modelo Ling-3.2-air-abliterated, publicado originalmente por el usuario mrfakename. Se trata de una variante "abliterated" (con los mecanismos de rechazo suavizados o eliminados) del modelo Ling-3.2-air, una arquitectura de mezcla de expertos (MoE) con 127.486.405.600 parametros totales. El paquete incluye cuantizaciones de tipo imatrix/weighted en formatos Q2 a Q6, pensadas para ejecucion local con llama.cpp y derivados.

El modelo base pertenece a la familia Ling, una serie de modelos MoE con capacidades conversacionales y, segun la model card, tambien de vision (se mencionan ficheros mmproj en el repositorio estatico). La variante abliterated elimina los comportamientos de rechazo del modelo original, lo que la orienta a casos de uso donde se requiere baja censura, a costa de posibles riesgos de seguridad y alineacion.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran tamano en hardware de consumo mediante cuantizacion agresiva (desde 46,6 GB en i1-Q2_K hasta 104,9 GB en i1-Q6_K repartido en tres partes), con licencia MIT y soporte de la libreria transformers y de llama.cpp. No obstante, la informacion publicada sobre arquitectura interna, contexto, entrenamiento y benchmarks es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), segun etiquetas del autor; detalles internos no disponibles |
| Parametros totales | 127.486.405.600 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (partido en 3 ficheros); fichero imatrix incluido |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones); modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base es de tipo MoE (etiqueta "moe") y que pertenece a la familia Ling-3.2-air. El numero total de parametros asciende a 127.486.405.600, lo que situa al modelo en la categoria de modelos de gran escala con enrutamiento por expertos. No se dispone de datos sobre el numero de expertos, la dimension oculta, el numero de capas, la longitud de contexto nativa ni la composicion del dataset de entrenamiento.

El proceso de "abliteration" aplicado por mrfakename consiste en modificar los pesos para reducir o eliminar las respuestas de rechazo, una tecnica que suele implicar la identificacion de direcciones de activacion asociadas al rechazo y su proyeccion fuera del espacio de representaciones. No se detalla en la model card la metodologia exacta, el numero de tokens de entrenamiento, ni si hubo fases de RLHF o DPO. Las cuantizaciones de mradermacher emplean ficheros imatrix (importance matrix) para mejorar la calidad de las cuantizaciones de baja precision, y se ofrecen tanto variantes i1 (imatrix) como estaticas en el repositorio hermano.

## Capacidades

- Generacion de texto conversacional en ingles, con etiqueta "conversational" en el repositorio.
- Razonamiento de tipo "lucid" (etiqueta del autor), orientado a respuestas directas y sin filtros.
- Capacidades de vision: la model card indica que es un modelo de vision y que los ficheros mmproj, si existen, estan en el repositorio estatico.
- Comportamiento "uncensored"/"abliterated": baja tasa de rechazo ante peticiones sensibles.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible") para despliegue en infraestructura de inferencia.
- Soporte de cuantizacion GGUF para llama.cpp y ecosistema derivado (Ollama, LM Studio, etc.).
- No se dispone de informacion sobre tool calling, function calling, agentes multi-paso ni modo thinking.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un MoE abliterated frente a su version original, comparando tasas de rechazo y calidad de respuesta en entornos controlados.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido narrativo donde el modelo original aplicaria filtros de rechazo, aprovechando la variante abliterated.
- Procesamiento de documentos e imagenes: al ser un modelo de vision (con mmproj en el repositorio estatico), puede emplearse para descripcion de imagenes y tareas multimodal en ingles.
- Despliegue local en estaciones de trabajo: las cuantizaciones i1-Q4_K_M (77,1 GB) e i1-Q5_K_M (90,6 GB) permiten ejecutar el modelo en equipos con suficiente VRAM o RAM, sin depender de APIs externas.
- Analisis de conversaciones multi-turno en ingles: la etiqueta "conversational" y el formato GGUF lo hacen adecuado para chatbots locales en ingles.
- Experimentacion con cuantizacion: el fichero imatrix incluido permite a investigadores generar sus propias cuantizaciones y evaluar el impacto de la precision en la calidad del modelo.
- Evaluacion de riesgos en produccion: util para probar filtros y salvaguardas externas antes de desplegar modelos abliterated en entornos con requisitos de moderacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion: i1-Q2_K ~46,6 GB; i1-IQ3_S ~55,2 GB; i1-Q4_K_M ~77,1 GB; i1-Q5_K_M ~90,6 GB; i1-Q6_K ~104,9 GB (repartido en 3 ficheros).
- Para cuantizaciones Q4 y superiores se recomienda un sistema con 96-128 GB de memoria unificada o VRAM, o bien configuraciones multi-GPU.
- GPU recomendadas: A100 80 GB, H100 80 GB, o combinaciones de RTX 4090 (24 GB) en multi-GPU para las cuantizaciones mas bajas.
- No cabe en una unica GPU de consumo (RTX 4090, 24 GB) ni en la mayoria de equipos consumer; requiere configuraciones de gama alta o servidor.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runners compatibles con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ling-3.2-air-abliterated-i1-GGUF (este) | 127,5 B | no disponible | MIT | GGUF | MoE abliterated, cuantizaciones i1 |
| Ling-3.2-air-abliterated (base) | 127,5 B | no disponible | MIT | safetensors | Version sin cuantizar |
| Ling-3.2-air (original) | no disponible | no disponible | no disponible | no disponible | Version con filtros de rechazo |
| Otros MoE abliterated de gran escala | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion |

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de rechazos puede producir contenido danino, ofensivo o inseguro; no es adecuado para produccion sin salvaguardas externas.
- Riesgo elevado de alucinacion, especialmente en cuantizaciones de baja precision (Q2, Q3).
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta garantizado.
- Longitud de contexto no documentada; no se puede planificar su uso en tareas de contexto largo sin verificacion previa.
- Licencia MIT permite uso comercial, pero la responsabilidad legal sobre el contenido generado recae en el desplegador.
- El repositorio ocupa 993 GB; la descarga de cuantizaciones grandes requiere almacenamiento considerable y la concatenacion de ficheros multiparte.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- La fecha de creacion (2026) y la ausencia de likes y de documentacion detallada sugieren que se trata de un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Ling-3.2-air-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/mrfakename/Ling-3.2-air-abliterated
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Ling-3.2-air-abliterated-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Ling-3.2-air-abliterated-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
