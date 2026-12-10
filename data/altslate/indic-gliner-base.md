# altslate/indic-gliner-base

## Resumen

indic-gliner-base es un modelo de reconocimiento de entidades nombradas (NER) en modo zero-shot para lenguas de la India, hinglish e ingles, publicado por el usuario altslate en Hugging Face. Se trata de un modelo GLiNER de 318 millones de parametros construido sobre el encoder multilingue jhu-clsp/mmBERT-base, que permite extraer entidades de un texto indicando los tipos en lenguaje natural, sin necesidad de reentrenar para cada nueva categoria.

El problema que resuelve es concreto: la mayoria de los modelos NER multilingues genericos rinden mal en escrituras indicas porque sus tokenizadores dividen las palabras en los signos vocales, lo que degrada la deteccion de spans. Este modelo incorpora por defecto el divisor de palabras indico de la libreria indic-nlp-library, de modo que conserva las palabras completas y mantiene un rendimiento estable tanto con texto crudo como con palabras pre-segmentadas.

Es relevante ahora porque cubre doce lenguas (hindi, bengali, tamil, telugu, kannada, malayo, marathi, gujarati, punyabi, oriya, asames, urdu) mas ingles y hinglish, con licencia Apache-2.0 para uso comercial, y porque supera en sus pruebas a modelos GLiNER del mismo tamano e incluso a variantes mas grandes en varios conjuntos de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER sobre encoder transformer mmBERT-base |
| Parametros totales | 318.360.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; existe variante ONNX) |
| Idiomas soportados | hi, bn, ta, te, kn, ml, mr, gu, pa, or, as, ur, en (mas hinglish) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors; variante ONNX disponible en repositorio separado |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GLiNER, un esquema de extraccion de entidades zero-shot que combina un encoder de texto con un encoder de etiquetas: el texto y los tipos de entidad solicitados se proyectan a un espacio comun y se puntuan los spans candidatos. El backbone es mmBERT-base de jhu-clsp, un encoder multilingue de tipo BERT. El modelo tiene 318 millones de parametros y un peso de repositorio de 1,3 GB.

El entrenamiento se realizo sobre texto abierto de la web (licencia ODC-By) y mensajes sinteticos de atencion al cliente, etiquetados por un modelo con licencia MIT. Segun la model card, no se utilizo ningun dato de test durante el entrenamiento. La innovacion tecnica destacable es la integracion del divisor de palabras indico de indic-nlp-library, que evita la fragmentacion de palabras en escrituras indicas y hace que el rendimiento con texto crudo sea practicamente identico al obtenido con palabras pre-segmentadas. No se detalla en la informacion disponible si hubo fases de RLHF o DPO.

## Capacidades

- Extraccion de entidades nombradas zero-shot: se le pasan tipos de entidad en ingles sencillo ("person", "city", "bank name", "amount of money") y devuelve los spans coincidentes con una puntuacion de confianza.
- Soporte de doce lenguas indias mas ingles y hinglish en un unico modelo.
- Manejo correcto de escrituras indicas gracias al divisor de palabras integrado, que preserva palabras completas.
- Clasificacion de tokens (pipeline token-classification) con umbral de confianza configurable.
- No requiere fine-tuning para nuevos tipos de entidad.
- Inferencia rapida en CPU: unos 51 ms por mensaje (p50) y 58 ms (p90) en 4 hilos de CPU de un Apple M1 Pro con PyTorch fp32, para mensajes hinglish de 18 palabras con 6-8 tipos de entidad.
- Variante ONNX con predicciones identicas en dev y aproximadamente 2,8 veces mas rapida en CPU.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, audio, tool calling ni agentes; es un modelo exclusivamente de extraccion de entidades.

## Casos de uso

- Extraccion de datos en atencion al cliente: procesar transcripciones o mensajes de soporte en hindi, tamil o hinglish para extraer nombres de clientes, ciudades, fechas y numeros de pedido, aprovechando su F1 de 0,909 en mensajes sinteticos de llamadas en diez lenguas.
- Enrutamiento de tickets y automatizacion de CRM: detectar entidades como "producto", "importe" o "banco" en texto libre multilingue para clasificar y dirigir solicitudes sin reentrenar el modelo por cada nueva categoria.
- Extraccion de informacion de documentos financieros: identificar importes, entidades bancarias y fechas en comunicaciones en lenguas indias, con la ventaja de que los tipos de entidad se definen en lenguaje natural.
- Anonimizacion y cumplimiento normativo: localizar nombres de personas, direcciones y numeros de telefono en textos multilingues para su redaccion antes de almacenar o compartir datos.
- Procesamiento de resenas y redes sociales en hinglish: extraer marcas, lugares y productos de mensajes informales, un escenario donde el modelo obtiene 0,890 de F1 en hinglish romanizado.
- Analisis de corpus periodisticos o administrativos en lenguas indias: poblar bases de datos estructuradas a partir de texto no estructurado en once lenguas, con buen rendimiento en hindi (0,811), gujarati (0,766) y telugu (0,804) sobre Naamapadam.
- Despliegue en entornos con recursos limitados: al necesitar solo CPU para inferencia interactiva (51 ms por mensaje), encaja en servicios de extraccion de baja latencia sin GPU.

## Benchmarks y rendimiento

Resultados de F1 en conjuntos de test reservados (span y tipo exactos, umbral 0,5). "Propio" indica texto crudo con el divisor del modelo; "pre-segmentado" indica palabras de oro proporcionadas al modelo.

| Modelo | Tamano | Naamapadam (11 lenguas) | MultiCoNER hi | MultiCoNER bn | MultiCoNER en | Mensajes de llamada (10 lenguas) |
|---|---|---|---|---|---|---|
| indic-gliner-base (propio) | 318M | 0,671 | 0,484 | 0,408 | 0,591 | 0,909 |
| indic-gliner-base (pre-seg.) | 318M | 0,671 | 0,490 | 0,413 | 0,594 | 0,921 |
| gliner2-multi-v1 (pre-seg.) | 307M | 0,624 | 0,473 | 0,435 | 0,537 | 0,899 |
| gliner2.5-multi-v1 (pre-seg.) | 287M | 0,597 | 0,457 | 0,462 | 0,519 | 0,859 |
| gliner_multi-v2.1 (pre-seg.) | 289M | 0,584 | 0,485 | 0,483 | 0,528 | 0,794 |
| gliner-x-small (pre-seg.) | 300M | 0,605 | 0,334 | 0,310 | 0,397 | 0,744 |
| gliner-x-base (pre-seg.) | 494M | 0,639 | 0,439 | 0,418 | 0,514 | 0,866 |
| gliner-x-large (pre-seg.) | 865M | 0,692 | 0,559 | 0,548 | 0,607 | 0,905 |

Rendimiento por lengua en Naamapadam (F1):

| Modelo | as | bn | gu | hi | kn | ml | mr | or | pa | ta | te |
|---|---|---|---|---|---|---|---|---|---|---|---|
| indic-gliner-base | 0,421 | 0,717 | 0,766 | 0,811 | 0,754 | 0,788 | 0,795 | 0,156 | 0,640 | 0,734 | 0,804 |
| gliner2-multi-v1 | 0,381 | 0,640 | 0,727 | 0,760 | 0,733 | 0,764 | 0,706 | 0,117 | 0,608 | 0,682 | 0,745 |
| gliner-x-base (494M) | 0,353 | 0,664 | 0,755 | 0,760 | 0,773 | 0,793 | 0,745 | 0,131 | 0,589 | 0,703 | 0,765 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 318 millones de parametros, los pesos en fp32 ocupan aproximadamente 1,3 GB y en fp16 alrededor de 0,65 GB, por lo que cabe en cualquier GPU consumer moderna.
- GPU recomendadas: no se especifican; por tamano, una RTX 3060 o superior es suficiente. Para lotes grandes se puede usar A100 o H100, aunque el modelo esta pensado para inferencia ligera.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con mas de 2 GB de VRAM.
- Opciones de despliegue: libreria gliner (con PyTorch), variante ONNX para CPU, y el ecosistema transformers como dependencia subyacente. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: aproximadamente 51 ms por mensaje (p50) en 4 hilos de CPU de Apple M1 Pro con PyTorch fp32 para mensajes de 18 palabras con 6-8 tipos de entidad; la variante ONNX es unas 2,8 veces mas rapida en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Naamapadam F1 | MultiCoNER en F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| indic-gliner-base | 318M | no disponible | 0,671 | 0,591 | Apache-2.0 | Hugging Face |
| gliner2-multi-v1 | 307M | no disponible | 0,624 | 0,537 | no disponible | Hugging Face |
| gliner2.5-multi-v1 | 287M | no disponible | 0,597 | 0,521 | no disponible | Hugging Face |
| gliner-x-large | 865M | no disponible | 0,692 | 0,607 | no disponible | Hugging Face |

Frente a los modelos del mismo rango de tamano, indic-gliner-base lidera en Naamapadam y en MultiCoNER ingles, y empata practicamente en hindi. Solo gliner-x-large, con 865 millones de parametros, lo supera en Naamapadam y MultiCoNER, aunque indic-gliner-base es mejor en los mensajes de llamada sinteticos (0,909 frente a 0,905). En bengali, gliner_multi-v2.1 y gliner2.5-multi-v1 superan al modelo en MultiCoNER bn.

## Limitaciones y advertencias

- Bengalí es un punto debil: 0,408 de F1 en MultiCoNER bn, por debajo de todos los modelos del mismo tamano con pre-segmentacion (el mejor, gliner_multi-v2.1, alcanza 0,483).
- Oriya (Odia) rinde muy bajo en todos los modelos (0,12-0,16 de F1); en este caso concreto, 0,156, por lo que no es fiable para esa lengua.
- El modelo es exclusivamente de extraccion de entidades; no genera texto ni razona, y no debe usarse para tareas fuera de la clasificacion de tokens.
- Riesgo de alucinacion de spans: como todo modelo NER, puede devolver entidades espurias o con limites incorrectos, especialmente con umbrales de confianza bajos.
- El rendimiento depende de la formulacion de los tipos de entidad; etiquetas ambiguas o muy genericas pueden degradar la precision.
- No se documentan sesgos especificos, pero al entrenarse con texto web abierto y mensajes sinteticos puede heredar sesgos de representacion de esas fuentes.
- La longitud de contexto no esta especificada; textos muy largos pueden requerir troceado.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento (ODC-By) si se redistribuye el modelo o sus derivados.
- El modelo se publico en diciembre de 2026 y no registra descargas ni likes en el momento de la consulta, por lo que su validacion por la comunidad es practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/indic-gliner-base
- Variante ONNX: https://huggingface.co/altslate/indic-gliner-base-onnx
- Modelo base mmBERT-base: https://huggingface.co/jhu-clsp/mmBERT-base
- Repositorio GLiNER: https://github.com/urchade/GLiNER
- Libreria indic-nlp-library: no disponible como enlace directo en la informacion proporcionada
