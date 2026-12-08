# MarBad/siglip2-giant-opt-patch16-384-eng-4096-coco-train

## Resumen

`siglip2-giant-opt-patch16-384-eng-4096-coco-train` es un modelo de vision-lenguaje de tipo SigLIP 2 publicado por el usuario MarBad en Hugging Face. No se trata de un entrenamiento desde cero, sino de una derivacion del modelo `google/siglip2-giant-opt-patch16-384` en la que se ha aplicado una poda de vocabulario (*vocabulary trimming*): el vocabulario del tokenizer de texto se ha reducido a 4.096 tokens, seleccionados como los mas frecuentes en el conjunto de datos COCO-train para el idioma ingles.

El resto de los pesos del modelo es identico al de la base de Google, segun declara el autor. La unica modificacion afecta a la capa de embedding de texto y a la cabeza de proyeccion asociada, de modo que los textos cuyos tokens estan completamente cubiertos por el vocabulario reducido producen exactamente los mismos vectores que el modelo original. El tokenizer, ademas, pasa el texto a minusculas, replicando el preprocesamiento empleado en el entrenamiento de SigLIP 2.

El modelo cuenta con 1.581.692.018 parametros segun los pesos en safetensors y ocupa 6,3 GB en el repositorio. Su relevancia es limitada y muy especifica: interesa a quienes necesiten reducir el coste de la capa de embedding de texto y el tamano del tokenizer en despliegues de recuperacion o clasificacion imagen-texto en ingles, asumiendo la perdida de cobertura lexica fuera del dominio de COCO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (transformer vision-encoder + text-encoder con atencion sigmoide), variante giant, patch 16, resolucion 384 |
| Parametros totales | 1.581.692.018 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | ingles (vocabulario reducido a partir de COCO-train) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es SigLIP 2 en configuracion giant con parches de 16x16 y entrada de imagen a 384x384, el mismo backbone que `google/siglip2-giant-opt-patch16-384`. SigLIP 2 sustituye la perdida contrastiva softmax clasica por una perdida sigmoide por pares, lo que permite entrenar con lotes mas grandes y mejora el rendimiento en tareas de recuperacion y clasificacion de imagen. El modelo base de Google fue entrenado con datos imagen-texto a gran escala y tecnicas de destilacion y ajuste fino multilingue, aunque esta variante concreta no documenta esos detalles.

La modificacion introducida por MarBad es exclusivamente de vocabulario: se conservan los 4.096 tokens mas frecuentes del split de entrenamiento de COCO para ingles y se recorta el resto. No se documenta ningun reentrenamiento adicional de los pesos, ni fases de RLHF, DPO o ajuste supervisado. Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset ni hiperparametros, por lo que no es posible evaluar el impacto real de la poda mas alla de la afirmacion del autor de que los textos totalmente cubiertos generan los mismos vectores que la base.

## Capacidades

- Representacion conjunta de imagen y texto para tareas de recuperacion (texto a imagen e imagen a texto) y clasificacion zero-shot.
- Similitud imagen-texto con vocabulario de texto reducido a 4.096 tokens en ingles.
- Preprocesamiento de texto en minusculas, coherente con el entrenamiento original de SigLIP 2.
- Equivalencia de embeddings con el modelo base para textos cuyos tokens estan todos presentes en el vocabulario reducido.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades de generacion de texto, codigo, matematicas, audio ni modo thinking.
- Capacidad multilingue practicamente nula: el vocabulario esta limitado al ingles de COCO-train.

## Casos de uso

- Recuperacion de imagenes a partir de descripciones en ingles: el modelo puede indexar un catalogo de imagenes y responder a consultas textuales mediante similitud coseno en el espacio conjunto, con la ventaja de un tokenizer mas pequeno y una capa de embedding de texto reducida.
- Clasificacion zero-shot de imagenes en dominios proximos a COCO (objetos cotidianos, escenas, personas): se construyen prompts de clase en ingles y se elige la etiqueta con mayor similitud, sin necesidad de reentrenar.
- Filtrado y deduplicacion de datasetsmultimodales: comparar pares imagen-texto para descartar pares mal alineados antes de un entrenamiento posterior, aprovechando la poda de vocabulario para acelerar el preprocesamiento textual.
- Moderacion de contenido visual asistida por texto: puntuar la afinidad entre una imagen y una descripcion de politica en ingles, usando el modelo como scorer dentro de un pipeline existente.
- Busqueda semantica en bases de datos de productos o imagenes medicas anonimizadas en ingles: el menor tamano del vocabulario reduce el coste de almacenamiento de los embeddings de texto en indices vectoriales.
- Prototipado de sistemas de captioning o VQA por recuperacion: usar el modelo como retriever para seleccionar candidatos y delegar la generacion en un modelo de lenguaje, con un coste de inferencia menor que el de la base completa.
- Investigacion sobre poda de vocabulario: servir de referencia para medir la degradacion de rendimiento al recortar el vocabulario de un modelo SigLIP 2, comparando contra la base original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye metricas de recuperacion (Recall@k), clasificacion zero-shot (ImageNet, COCO) ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 3,2 GB solo para pesos, mas activaciones y cache; en la practica se recomienda un minimo de 6-8 GB para lotes pequenos a 384x384.
- En fp32 los pesos ocupan aproximadamente 6,3 GB, por lo que se necesita una GPU con al menos 10-12 GB para trabajar con comodidad.
- GPU recomendadas: A100 40/80 GB o H100 para procesamiento por lotes a gran escala; RTX 4090 (24 GB), RTX 3090 (24 GB) y RTX 4080 (16 GB) son suficientes para inferencia en fp16 con lotes moderados.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16 para lotes pequenos; en 4-6 GB requeriria cuantizacion, que no esta documentada para este repositorio.
- Opciones de despliegue: transformers con PyTorch (carga directa de safetensors), y en principio cualquier servidor compatible con SigLIP 2 como TGI o vLLM si la version soporta la arquitectura; no se documentan variantes GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles. Al tratarse de un modelo giant de 1.580 M de parametros, el coste por imagen a 384x384 es superior al de variantes base o large de SigLIP 2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario de texto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| siglip2-giant-opt-patch16-384-eng-4096-coco-train (este) | 1.581 M | no disponible | 4.096 tokens, ingles | no disponible | Hugging Face, 0 descargas |
| google/siglip2-giant-opt-patch16-384 | 1.581 M (aprox.) | no disponible | vocabulario completo del original | no disponible en la informacion | Hugging Face, modelo base oficial |
| google/siglip2-base-patch16-224 | no disponible en la informacion | no disponible | vocabulario completo del original | no disponible en la informacion | Hugging Face, modelo oficial |
| google/siglip2-so400m-patch14-384 | no disponible en la informacion | no disponible | vocabulario completo del original | no disponible en la informacion | Hugging Face, modelo oficial |

La comparacion se limita a la familia SigLIP 2 porque no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas como CLIP o EVA-CLIP en la informacion proporcionada. La diferencia clave frente a la base es unicamente el tamano del vocabulario de texto y la ausencia de cobertura multilingue.

## Limitaciones y advertencias

- La poda de vocabulario elimina cualquier token fuera de los 4.096 mas frecuentes en COCO-train en ingles; los textos con palabras poco comunes, terminos tecnicos, nombres propios o idiomas distintos del ingles se tokenizaran de forma degradada o incompleta.
- El autor solo garantiza equivalencia de embeddings con la base para textos completamente cubiertos por el vocabulario reducido; no se documenta el comportamiento en el resto de casos.
- No hay benchmarks publicados, por lo que se desconoce la degradacion real en recuperacion y clasificacion zero-shot frente al modelo original.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en 2026; no hay evidencia de validacion por parte de la comunidad.
- La licencia no esta disponible, lo que impide confirmar si se permite uso comercial; debe verificarse la licencia del modelo base de Google antes de cualquier despliegue en produccion.
- Riesgo de alucinacion no aplicable en el sentido generativo (el modelo no genera texto libre), pero si de falsos positivos en similitud imagen-texto cuando las descripciones contienen vocabulario fuera del dominio.
- El preprocesamiento en minusculas puede afectar a tareas sensibles a mayusculas (nombres propios, siglas, acronimos).
- No se documentan cuantizaciones oficiales ni soporte en frameworks de inferencia de alto rendimiento; la integracion en produccion requiere validacion previa.
- El modelo esta pensado para investigacion y experimentacion con poda de vocabulario, no como sustituto general del SigLIP 2 original.

## Enlaces

- Hugging Face: https://huggingface.co/MarBad/siglip2-giant-opt-patch16-384-eng-4096-coco-train
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios ni demos adicionales asociados a esta variante.
