# danyalfaheem/naaas-place-muril

## Resumen

naaas-place-muril es un modelo de clasificación y ranking de texto en inglés y urdu desarrollado por el usuario de Hugging Face danyalfaheem. Su tarea concreta es determinar cuál es el lugar principal de una noticia periodística paquistaní: es decir, dado un titular, un cuerpo de texto y una lista de lugares candidatos, devuelve una probabilidad para cada candidato indicando si es el lugar donde ocurrió el evento o al que se aplica una decisión. No extrae topónimos del texto; esos candidatos deben aportarse externamente mediante una gaceta o un modelo de reconocimiento de entidades.

Se trata de un ajuste fino de google/muril-base-cased, un transformer BERT multilingüe con 237,56 millones de parámetros, distribuido en formato safetensors y también en ONNX. Su relevancia radica en que resuelve una tarea de geoparsing y resolución de topónimos a nivel subnacional (provincia, división, distrito y tehsil) con un modelo de 238 millones de parámetros que, según la model card, funciona en un procesador convencional, lo que lo hace viable para pipelines de clasificación de noticias a gran escala sin depender de un LLM grande en producción.

El modelo forma parte del portal NAaaS, que organiza noticias paquistaníes por lugar desde la provincia hasta el tehsil. La licencia es Apache 2.0 y el repositorio ocupa 1,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (MuRIL, google/muril-base-cased), ajustado para clasificación/ranking de texto |
| Parametros totales | 237.556.993 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens de entrada combinada (texto de la noticia: titular más los primeros 128 tokens del cuerpo, aproximadamente 110 palabras) |
| Tipos de cuantizacion | No disponible (se distribuye en safetensors y ONNX; no se detallan cuantizaciones) |
| Idiomas soportados | Inglés (en) y urdu (ur) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y ONNX |
| Pipeline | text-ranking (con tag text-classification) |
| Modelo base | google/muril-base-cased |
| Tamano del repositorio | 1,8 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo se construye sobre google/muril-base-cased, un transformer tipo BERT con 237,56 millones de parámetros, adaptado mediante ajuste fino (finetune) para una tarea de ranking de lugares. La entrada combina el titular y los primeros 128 tokens del cuerpo de la noticia con cada uno de los lugares candidatos, y el modelo produce una puntuación por candidato sobre la que se aplica una softmax única sobre el conjunto de opciones de cada artículo. Las opciones incluyen etiquetas en inglés con jerarquía geográfica de menor a mayor área (por ejemplo, tehsil, distrito, división y provincia), además de tres opciones especiales obligatorias: Pakistan-wide, Outside Pakistan y Unplaced, y una cuarta opcional, Indian-administered Kashmir, que solo se ofrecía cuando el artículo nombraba un lugar allí.

Los datos de entrenamiento no se detallan en la información disponible. La evaluación se realiza sobre el conjunto de desarrollo NAaaS, cuyas etiquetas fueron asignadas por el modelo Qwen4-35B-A3B. Durante el entrenamiento, cada artículo tenía hasta 8 lugares candidatos además de las opciones especiales, todos ellos nombrados en su texto. No se indica en la información proporcionada la composición del dataset de entrenamiento, el número de tokens utilizados ni si hubo RLHF o DPO; en la model card no se expone ninguna innovación técnica adicional como decodificación especulativa o atención lineal.

## Capacidades

- Ranking de lugares candidatos para una noticia periodística: asigna una probabilidad a cada opción y permite determinar el lugar principal del artículo.
- Comprensión multilingüe inglés-urdu, heredada del modelo base MuRIL.
- Jerarquía geográfica subnacional de Pakistán en etiquetas en inglés: provincia o territorio, división, distrito y tehsil.
- Manejo de opciones especiales para casos sin lugar de Pakistán: Pakistan-wide, Outside Pakistan y Unplaced, y opcionalmente Indian-administered Kashmir.
- Uso como reranker de candidatos: la salida es una puntuación por opción sobre la que se aplica softmax.
- Ejecución en CPU ordinaria, según la model card.
- No realiza detección de entidades ni extracción de topónimos: los candidatos deben proporcionarse externamente.
- No hay constancia de soporte de tool calling, agentes, razonamiento multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Clasificación geográfica de noticias paquistaníes a escala: dado un feed de artículos y una lista de distritos o tehsiles generada mediante una gaceta, el modelo devuelve el lugar principal y una probabilidad, lo que permite poblar un portal de noticias por localidad.
- Enrutado de contenidos por redactores o alertas: el modelo puede asignar una noticia a la delegación o sección regional correspondiente (por ejemplo, Peshawar o Balakot) con la probabilidad asociada, útil para regiones con noticias en inglés y urdu.
- Monitorización de eventos por distrito: integrado en un pipeline que extrae candidatos con un NER, permite construir series temporales de noticias por distrito o tehsil en prensa anglófona y urdu.
- Desambiguación de topónimos en artículos con múltiples lugares: cuando una noticia menciona varios lugares, el modelo rankea los candidatos y distingue el lugar del evento del lugar de declaración o de la oficina del reportero.
- Clasificación de boletines y cabeceras: el modelo usa el titular más los primeros 128 tokens del cuerpo, por lo que encaja en tareas de triaje rápido de titulares y entradillas en entornos de streaming.
- Investigación sobre geoparsing de lenguas de bajos recursos: sirve como punto de partida o línea base para estudios sobre resolución de topónimos en urdu y en prensa regional pakistaní, con licencia Apache 2.0.
- Detección de noticias de ámbito nacional o internacional: las opciones Pakistan-wide, Outside Pakistan y Unplaced permiten separar noticias sin localización subnacional concreta de las que sí tienen un lugar principal.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index, evaluados sobre el conjunto de desarrollo NAaaS con etiquetas producidas por Qwen4-35B-A3B:

| Dataset | Metrica | Valor | Verificado |
|---|---|---|---|
| NAaaS development, ingles (4.085 articulos) | Acuerdo con el modelo etiquetador | 80,6 % | No |
| NAaaS development, ingles (4.085 articulos) | MRR cuando el lugar etiquetado esta entre las opciones | 91,8 % | No |
| NAaaS development, urdu (131 articulos) | Acuerdo con el modelo etiquetador | 84,7 % | No |
| NAaaS development, urdu (131 articulos) | MRR cuando el lugar etiquetado esta entre las opciones | 92,7 % | No |

Desglose adicional publicado en la model card:

| Subconjunto | Ingles | Urdu |
|---|---|---|
| Todos los articulos | 80,6 % de 4.085 | 84,7 % de 131 |
| Articulos con dos o mas lugares pakistanies entre los que elegir | 74,9 % de 1.616 | 72,2 % de 36 |
| Comparacion: lugar mas mencionado en titular y primer parrafo | 65,1 % | 60,3 % |

Calibracion por probabilidad de la primera opcion:

| Probabilidad de la primera opcion | Articulos en ingles | Coinciden con la etiqueta | Articulos en urdu | Coinciden con la etiqueta |
|---|---|---|---|---|
| Cualquiera | 100 % | 80,6 % | 100 % | 84,7 % |
| 0,50 o mas | 95,6 % | 83,2 % | 97,7 % | 85,9 % |
| 0,80 o mas | 81,4 % | 88,7 % | 80,2 % | 94,3 % |
| 0,95 o mas | 66,6 % | 92,6 % | 67,2 % | 96,6 % |

En el subconjunto de respuestas que son un distrito con probabilidad de 0,80 o más, el 85,4 % de 767 artículos en inglés coinciden con la etiqueta. NAaaS muestra un artículo a nivel de distrito solo a partir de 0,80.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 237,56 millones de parámetros; en precisión completa (fp32) los pesos ocupan alrededor de 0,95 GB, y en fp16 o bf16 unos 0,48 GB, a lo que hay que sumar el consumo de activaciones y del tokenizador para lotes pequeños. La model card indica que funciona en un procesador convencional.
- GPU recomendadas: no hay recomendaciones específicas en la información disponible; por tamaño, cualquier GPU consumer con al menos 2 GB de VRAM libre (por ejemplo, una RTX con soporte CUDA) es suficiente para inferencia en fp16, y también es viable en CPU.
- Cabe en GPU consumer: sí, por el tamaño del modelo (238 millones de parámetros) y por la afirmación de la model card de que corre en una CPU ordinaria.
- Opciones de despliegue: transformers (AutoModelForSequenceClassification y AutoTokenizer), ONNX Runtime (hay pesos en formato ONNX) y text-embeddings-inference (appears en los tags del Hub). La model card marca `inference: false`, por lo que la inferencia no está habilitada en el servicio gestionado de Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| danyalfaheem/naaas-place-muril | 237,56 M | 256 tokens combinados (titular mas 128 tokens del cuerpo) | Ranking de lugar principal de noticias | en, ur | Apache 2.0 | Hugging Face y ONNX |
| google/muril-base-cased | ~237 M (modelo base) | Hasta 512 tokens | Codificacion de texto multilingue (sin ajuste especifico) | Multilingue (incluye urdu) | Apache 2.0 | Hugging Face |
| Modelos de reranking genericos (por ejemplo, rerankers basados en BERT) | No disponible | Variable | Ranking de pasajes en busqueda | Multilingue | Variable | No disponible en la informacion proporcionada |

La comparación con alternativas concretas para geoparsing de noticias paquistaníes no está disponible en la información proporcionada. Frente a su modelo base, naaas-place-muril añade un ajuste específico para la tarea de ranking de lugares y el manejo de opciones especiales, pero hereda la longitud de entrada de MuRIL y no dispone de datos comparativos públicos con otros sistemas de geoparsing.

## Limitaciones y advertencias

- No extrae topónimos del texto: la lista de lugares candidatos debe aportarse desde fuera (gaceta o modelo de reconocimiento de entidades). La lista de lugares de NAaaS no forma parte del repositorio.
- Solo ve el titular y los primeros 128 tokens del cuerpo (aproximadamente 110 palabras); el resto del artículo no se utiliza.
- El cuerpo debe pasarse sin datelines (por ejemplo, «LAHORE:») ni líneas como «Also read», porque el dateline indica dónde estaba el reportero y no el lugar del evento.
- Las etiquetas de las opciones deben estar en inglés y ordenadas de menor a mayor área geográfica, incluso para artículos en urdu; otros formatos dan peores resultados.
- Se deben añadir siempre las tres opciones especiales (Pakistan-wide, Outside Pakistan, Unplaced); la opción Indian-administered Kashmir solo se ofrecía cuando el artículo nombraba un lugar allí.
- La softmax debe calcularse sobre todas las opciones de un artículo; una puntuación individual o una sigmoide no tiene significado por sí sola.
- En entrenamiento cada artículo tenía hasta 8 lugares candidatos además de las opciones especiales; listas más largas (como todos los distritos de una provincia) no se han probado y las probabilidades bajan.
- Las métricas declaradas comparan contra las etiquetas del modelo Qwen4-35B-A3B y figuran como no verificadas: miden acuerdo con un etiquetador automático, no exactitud contra anotación humana.
- El rendimiento es notablemente inferior en el subconjunto de artículos con dos o más lugares candidatos (74,9 % en inglés y 72,2 % en urdu) y el conjunto de evaluación en urdu es pequeño (131 artículos; 36 con dos o más lugares).
- Riesgo de desambiguación incorrecta cuando el titular y la entradilla contienen varios lugares y el evento principal aparece más adelante en el texto, fuera de los 128 tokens visibles.
- No se dispone de información sobre sesgos conocidos, y no se han publicado datos de latencia, throughput ni cuantizaciones validadas.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantías sobre la calidad en nuevas variedades de noticias o contextos fuera del dominio pakistaní.
- El modelo tiene cero descargas y cero likes en el momento de la ficha, por lo que carece de validación de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/danyalfaheem/naaas-place-muril
- Modelo base MuRIL: https://huggingface.co/google/muril-base-cased
- Repositorio del portal NAaaS: https://github.com/Danyal-Faheem/NAaaS
