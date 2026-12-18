# moteml/label-tables

## Resumen

label-tables es un modelo de clasificación de tablas desarrollado por moteml que anota el tipo de tabla (table type annotation) según el vocabulario de schema.org. Dado un fichero tabular, el modelo lee las celdas y asigna una de 17 clases schema.org (Product, Event, Recipe, Person, LocalBusiness, Book, Movie, Hotel, Restaurant, JobPosting y siete más), lo que permite ordenar grandes conjuntos de tablas extraídas de la web antes de mapear sus columnas.

El modelo parte de sentence-transformers/all-MiniLM-L12-v2 y suma un modelo lineal sobre la forma y las palabras de los valores; ambos componentes combinan sus probabilidades con pesos 0,7 y 0,3. Con 34,5 millones de parámetros y exportación a ONNX, está pensado para ejecutarse en CPU de portátil, lo que lo hace relevante para pipelines de anotación tabular a gran escala sin depender de GPU.

La ficha se publica con licencia Apache 2.0 y declara un micro-F1 de 97,88 en el conjunto de test de SOTAB V2 (schema.org), por encima de los números publicados de TabEmb (97,5), ArcheType (95,0), Doduo (90,5), TURL (85,1) y Sherlock (62,0), aunque el margen frente a TabEmb es estrecho (dos tablas de 565).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble: modelo lineal sobre forma y palabras de los valores (peso 0,7) + MiniLM-L12 en ONNX leyendo la tabla como texto (peso 0,3) |
| Parametros totales | 34,5 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (lee hasta 10 valores distintos por columna, primeros 5 valores por columna) |
| Tipos de cuantizacion | no disponible (exportacion ONNX para CPU) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (libreria moteml) |

## Arquitectura y entrenamiento

label-tables combina dos componentes cuyas probabilidades se promedian con pesos 0,7 y 0,3: un modelo lineal entrenado sobre la forma de los valores (dígitos hasta 9, letras hasta a/A) y sus palabras, y MiniLM-L12 exportado a ONNX que lee la tabla como un único texto formado por los primeros 5 valores de cada columna. El modelo lee hasta 10 valores distintos por columna y no utiliza cabeceras ni nombres de fichero como entrada.

El entrenamiento se realizó sobre el split de entrenamiento de column-relations (CPA) del WDC Schema.org Table Annotation Benchmark (SOTAB V2; Korini, Peeters y Bizer, Universidad de Mannheim): 29.158 tablas web, cada una etiquetada con la clase schema.org de la página de origen (17 clases). La clase es la respuesta y los nombres de fichero nunca se usaron como entrada. No se emplearon etiquetas generadas por modelos de lenguaje ni pesos u outputs de label-columns. El modelo base es sentence-transformers/all-MiniLM-L12-v2 (Apache 2.0). En las 497 tablas de validación, el pipeline completo obtuvo 97,18.

## Capacidades

- Clasificación de tipo de tabla en 17 clases schema.org: Product, Event, Recipe, Person, LocalBusiness, Book, Movie, Hotel, Restaurant, JobPosting y siete clases adicionales.
- Lectura de tablas en formato pandas o polars DataFrame, o como lista de columnas, mediante `moteml.label_table(df)`.
- Salida con tipo predicho, confianza, segunda opción y marca `needs_review` para revisión humana.
- Ejecución en CPU mediante ONNX, sin necesidad de GPU.
- Interfaz de línea de comandos: `moteml label table table.csv`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales.

## Casos de uso

- Ordenación previa de tablas extraídas de la web: antes de mapear columnas a un esquema destino, el modelo clasifica cada tabla en una de las 17 clases schema.org con una sola pasada en CPU, lo que permite enrutar cada tabla al mapeador adecuado.
- Limpieza de corpus de datos abiertos: en conjuntos con miles de tablas de origen heterogéneo, label-tables separa las tablas de producto, evento o receta de las que no encajan en ninguna clase, usando la marca `needs_review` para derivar a revisión manual las predicciones de baja confianza.
- Enriquecimiento de catálogos web: para páginas con markup schema.org, el modelo asigna el tipo de tabla y facilita la generación de metadatos estructurados coherentes con el vocabulario schema.org.
- Pipelines de integración de datos en CPU: al ejecutarse en ONNX sobre CPU de portátil, puede integrarse en procesos batch nocturnos o en contenedores sin GPU para clasificar tablas de forma masiva.
- Filtrado previo en sistemas de búsqueda de tablas: clasificar tablas por tipo permite construir índices facetados por clase schema.org y mejorar la recuperación de tablas relevantes para una consulta.
- Validación de calidad de datos: detectar tablas cuyo tipo predicho no coincide con el tipo esperado por el esquema de destino, marcándolas para revisión antes de cargarlas en un almacén de datos.
- Prototipado rápido de anotación tabular: la API de una línea (`moteml.label_table(df)`) permite incorporar clasificación de tablas en notebooks de exploración sin infraestructura adicional.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Table type annotation | SOTAB V2 (schema.org), table type, test (565 tablas web) | micro-F1 | 97,88 (553 de 565 correctas) |

Comparación con números publicados citados por el autor en el mismo test:

| Modelo | micro-F1 |
|---|---|
| label-tables | 97,88 |
| TabEmb (Mistral-7B congelado + red de grafos) | 97,5 |
| ArcheType | 95,0 |
| Doduo | 90,5 |
| TURL | 85,1 |
| Sherlock | 62,0 |

El autor advierte de que el margen frente a TabEmb es de dos tablas sobre 565 (0,18 puntos) y que, en la variante DBpedia de TabEmb (311 tablas), la misma receta no superó el resultado de referencia: 299 correctas (96,14) frente a 97,4 de TabEmb. En las 497 tablas de validación, el pipeline completo obtuvo 97,18.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está pensado para CPU (exportación ONNX).
- GPU recomendadas: no disponibles; el modelo no requiere GPU.
- Cabe en CPU de portátil según el autor, con 34,5 millones de parámetros y un repositorio de 0,1 GB.
- Opciones de despliegue: librería `moteml` (instalable con `pip install moteml`), ejecución en ONNX Runtime; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (SOTAB V2 TTA test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| label-tables | 34,5 M | no disponible | 97,88 micro-F1 | Apache 2.0 | Publicado en Hugging Face |
| TabEmb | no disponible (Mistral-7B congelado + red de grafos) | no disponible | 97,5 micro-F1 | no disponible | No publicado según el autor |
| ArcheType | no disponible | no disponible | 95,0 micro-F1 | no disponible | no disponible |
| Doduo | no disponible | no disponible | 90,5 micro-F1 | no disponible | no disponible |
| TURL | no disponible | no disponible | 85,1 micro-F1 | no disponible | no disponible |
| Sherlock | no disponible | no disponible | 62,0 micro-F1 | no disponible | no disponible |

## Limitaciones y advertencias

- Solo cubre 17 tipos schema.org, los presentes en las tablas web de SOTAB. Tablas de asientos contables, logs de servidor o registros de proveedores recibirán igualmente una de las 17 clases, a menudo con baja confianza; conviene comprobar la marca `needs_review`.
- Las tablas de test provienen del mismo tipo de páginas que las de entrenamiento (markup schema.org en sitios web), por lo que la generalización a otros dominios no está garantizada.
- Las clases con pocas tablas de entrenamiento (Museum 67, JobPosting 99, MusicAlbum 275) se aprenden peor que Product (7.065) o Event (4.435).
- El margen sobre TabEmb en el test de 565 tablas es de dos tablas; el resultado puede variar con pocas tablas de diferencia.
- En la variante DBpedia de TabEmb (311 tablas) la receta no superó la referencia (96,14 frente a 97,4).
- No lee cabeceras ni nombres de fichero; la clasificación depende únicamente de los valores de las celdas.
- El conjunto de datos SOTAB V2 no declara licencia en su página y no se redistribuye con el modelo.
- El resultado del benchmark está declarado por el autor como no verificado.
- No se documentan sesgos conocidos ni riesgos de alucinación en la información disponible, más allá de la asignación forzada a una de las 17 clases.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moteml/label-tables
- Dataset de benchmark: https://huggingface.co/datasets/moteml/label-tables-bench
- Modelo relacionado label-columns: https://huggingface.co/moteml/label-columns
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L12-v2
- SOTAB V2 (WDC Schema.org Table Annotation Benchmark): https://webdatacommons.org/structureddata/sotab/v2/
- Paper de TabEmb citado por el autor: arXiv 2604.18939 (TabEmb: Joint Semantic-Structure Embedding for Table Annotation, ACL 2026)
