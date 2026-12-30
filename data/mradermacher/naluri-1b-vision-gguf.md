# mradermacher/Naluri-1B-vision-GGUF

## Resumen

Naluri-1B-vision es un modelo multimodal de aproximadamente 1.000 millones de parametros (752.393.024 parametros en los metadatos del Hub) orientado a la toma de decisiones mediante preguntas tipadas. Lo desarrolla jerichosiahaya, y esta ficha corresponde a la cuantizacion en GGUF publicada por mradermacher. El modelo se presenta con etiquetas propias de una arquitectura "system-one" y de un "decision-model", es decir, esta disenado para resolver consultas estructuradas con entrada visual en lugar de generar texto libre de forma generica.

La relevancia de esta publicacion radica en que permite ejecutar un modelo multimodal de ~1B de parametros en hardware de consumo gracias a sus versiones GGUF, que ocupan entre 0,5 GB (Q2_K) y 1,6 GB (f16). El repositorio cuantizado incluye doce variantes de cuantizacion y ocupa 7,5 GB en total. Al tratarse de una cuantizacion estatica del modelo base sin model card tecnica detallada, gran parte de las especificaciones (contexto, licencia, datos de entrenamiento) no estan disponibles en la informacion proporcionada.

La publicacion es muy reciente (creada y actualizada el 30 de diciembre de 2026) y cuenta con 0 descargas y 1 like en el momento de la consulta, por lo que debe considerarse un artefacto experimental sin validacion comunitaria extensa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetas del autor: system-one, decision-model, multimodal) |
| Parametros totales | 752.393.024 (~752M; denominado "1B" por el autor) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | multilingual, en |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizacion estatica); modelo base en formato compatible con transformers |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna. Las etiquetas de la model card indican que se trata de un modelo multimodal ("multimodal"), con enfoque de "system-one" y de "decision-model" con "typed-questions", lo que sugiere un diseno orientado a responder preguntas con un esquema o tipo predefinido a partir de entradas visuales. El numero de parametros del checkpoint (752.393.024) es inferior al que sugiere el nombre "1B".

Tampoco hay datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. La model card del repositorio cuantizado es un documento generado por mradermacher que solo describe el proceso de cuantizacion estatica (convert_type: hf, quantize_version: 2) y no aporta detalles del entrenamiento. No se indica que existan cuantizaciones ponderadas con imatrix: el autor senala que no las ha planificado por el momento.

## Capacidades

- Procesamiento multimodal con entrada de imagen y texto (segun la etiqueta "multimodal").
- Resolucion de preguntas tipadas ("typed-questions") para tareas de decision.
- Enfoque "system-one" de respuesta directa, sin modo de razonamiento extendido documentado.
- Soporte multilingue declarado (idiomas: multilingual, en); el detalle de idiomas concretos no esta disponible.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible") y con el ecosistema transformers/GGUF.
- No hay informacion sobre tool calling, function calling, uso de agentes, generacion de codigo, matematicas avanzadas, audio o modo de pensamiento.

## Casos de uso

- Clasificacion visual de bajo coste en el borde: con cuantizaciones de 0,5-0,7 GB, el modelo puede desplegarse en portatiles o mini-PC para clasificar imagenes segun preguntas tipadas, sin depender de la nube.
- Moderacion de contenido con criterios estructurados: el enfoque de preguntas tipadas encaja en sistemas que necesitan respuestas cerradas (si/no o categorias) sobre imagenes, reduciendo la necesidad de postprocesar texto libre.
- Automatizacion de inspeccion en entornos con recursos limitados: revision de fotos de producto, documentos escaneados o capturas para responder a preguntas concretas con un modelo de ~0,6 GB.
- Prototipado rapido de pipelines multimodales: la disponibilidad de doce cuantizaciones permite ajustar el compromiso calidad/tamano en pruebas con llama.cpp u Ollama antes de pasar a un modelo mayor.
- Asistentes de decision en aplicaciones moviles o embebidas: el tamano reducido (Q4_K_M de 0,6 GB) permite integracion en dispositivos con poca memoria.
- Evaluacion comparativa de cuantizaciones: el repositorio sirve como banco de pruebas para medir el impacto de Q2_K frente a Q8_0 en tareas de decision multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): entre 0,5 GB (Q2_K, Q3_K_S) y 1,6 GB (f16), pasando por 0,6 GB (Q4_K_S, IQ4_XS, Q4_K_M), 0,7 GB (Q5_K_S, Q5_K_M, Q6_K) y 0,9 GB (Q8_0). Hay que anadir memoria para el contexto y el proyector multimodal, cuyo tamano no esta disponible.
- GPU recomendadas: no hay recomendaciones oficiales. Por tamano, cualquier GPU consumer con 2-4 GB de VRAM libre es suficiente para las cuantizaciones bajas y medias.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna; tambien es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp y derivados compatibles con GGUF (Ollama, LM Studio, entre otros); el modelo base es compatible con transformers. No hay informacion sobre soporte en vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naluri-1B-vision (GGUF) | 752M | no disponible | si (etiqueta) | no disponible | GGUF en HF |
| Modelos vision-language de ~1B (p. ej. familias tipo SmolVLM) | ~1B | no disponible en esta ficha | si | no disponible | no disponible |
| Modelos de decision textuales de <1B | <1B | no disponible | no | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones comparables verificadas en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si se permite el uso comercial; es un bloqueo para produccion hasta que el autor del modelo base la publique.
- Model card del cuantizador sin detalles tecnicos del modelo base: sin informacion de contexto, entrenamiento ni evaluacion.
- Repositorio muy reciente y sin traccion (0 descargas, 1 like): sin validacion de la comunidad.
- Riesgo de alucinacion no evaluado: no hay benchmarks ni estudios de fiabilidad.
- Cuantizaciones muy agresivas (Q2_K, Q3_*) pueden degradar notablemente la calidad; el propio autor marca Q3_K_M como "lower quality".
- El nombre "1B" no coincide con los 752M de parametros del checkpoint.
- Solo se declaran idiomas "multilingual" y "en"; la cobertura real de idiomas no esta documentada.
- No hay informacion sobre sesgos, seguridad ni comportamiento en dominios sensibles.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Naluri-1B-vision-GGUF
- Modelo base: https://huggingface.co/jerichosiahaya/Naluri-1B-vision
- Listado de descargas del cuantizador: https://hf.tst.eu/model#Naluri-1B-vision-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
