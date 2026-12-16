# moteml/label-columns-91

## Resumen

`moteml/label-columns-91` es un modelo especializado en anotación de tipos de columna (column type annotation, CTA) sobre tablas web, desarrollado por moteml y publicado en Hugging Face. Su tarea consiste en asignar a cada columna de una tabla un tipo de Schema.org (por ejemplo, `Product/name`, `price`, `DateTime` o `telephone`), a partir únicamente de los valores de la columna. Se distribuye como modelo ONNX preparado para ejecutarse en CPU y deriva del codificador `sentence-transformers/all-MiniLM-L12-v2`, con unos 45,5 millones de parámetros.

El modelo se entrenó sobre el split de entrenamiento del benchmark SOTAB V1 (WDC Schema.org Table Annotation Benchmark), que contiene 130.471 columnas en 46.790 tablas etiquetadas con 91 tipos de Schema.org. Su relevancia radica en que alcanza 88,57 de micro-F1 y 88,42 de F1 ponderado en el conjunto de test completo de SOTAB V1, superando en 2,60 y 2,45 puntos respectivamente el mejor resultado publicado previo (ArcheType-LLAMA+, con 85,97), con un modelo tres órdenes de magnitud menor que un LLaMA-7B y ejecutable en un portátil. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador transformer derivado de sentence-transformers/all-MiniLM-L12-v2, exportado a ONNX con cabecera de clasificación de 91 tipos |
| Parametros totales | 45,5 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (distribucion en ONNX; el tag indica `quantized` sobre el modelo base) |
| Idiomas soportados | No disponibles (los valores de las tablas de SOTAB son principalmente en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (tamano del repositorio: 0,2 GB) |

## Arquitectura y entrenamiento

El modelo parte del codificador MiniLM-L12, un transformer de 12 capas y 45,5 millones de parámetros, y se especializa mediante fine-tuning supervisado para clasificar columnas en 91 tipos de Schema.org. La entrada son los valores de la columna, sin cabeceras ni nombres de tabla; la salida es una etiqueta de tipo por columna. El artefacto publicado es un grafo ONNX orientado a inferencia en CPU.

El entrenamiento utiliza exclusivamente el split de entrenamiento de SOTAB V1 (130.471 columnas en 46.790 tablas), con etiquetas procedentes del marcado Schema.org de los propios sitios web, sin etiquetado generado por modelos de lenguaje. No se emplearon pesos de otros modelos `label-columns` ni datos de SOTAB V2. El split de validación (16.840 columnas) se mantuvo aparte y el pipeline completo obtuvo 90,91 en validación. La receta es la misma que la del modelo `label-columns` original, sin modificaciones, y la evaluación se realizó una sola vez el 16 de diciembre de 2026 con reglas y umbral predefinidos antes de descargar datos.

## Capacidades

- Anotación de tipos de columna (CTA) sobre tablas web con 91 tipos de Schema.org de SOTAB V1: productos, eventos, negocios locales, recetas, ofertas de empleo, personas y sus propiedades.
- Clasificación basada únicamente en los valores de la columna, sin usar cabeceras ni nombres de tabla.
- Inferencia en CPU mediante ONNX, pensada para entornos sin GPU.
- Integración con la librería `moteml` tanto por línea de comandos (`moteml label columns table.csv --types schema.org-91`) como por API de Python (`moteml.label_columns(...)` o `moteml.load("label-columns-91").predict(...)`).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni modo de pensamiento: es un clasificador de columnas.

## Casos de uso

- Enriquecimiento de catálogos web: dado un CSV o una tabla extraída de una web, el modelo etiqueta cada columna con su tipo Schema.org para generar metadatos estructurados y facilitar la indexación o la publicación de datos abiertos.
- Integración en pipelines de extracción de datos: tras extraer tablas HTML con herramientas de scraping, se ejecuta `moteml label columns` en CPU para anotar el esquema antes de cargar los datos en un almacén o en un grafo de conocimiento.
- Normalización de esquemas en procesos ETL: columnas con valores de tipo `price`, `DateTime` o `telephone` pueden identificarse automáticamente para aplicar validaciones y conversiones de tipo, reduciendo la configuración manual por fuente.
- Anotación de tablas en entornos sin GPU: al ser un ONNX de 45,5 millones de parámetros ejecutable en CPU, es adecuado para servidores modestos, portátiles o procesos por lotes donde no se justifica desplegar un LLM.
- Búsqueda y descubrimiento de datos: etiquetar columnas de un corpus de tablas permite construir índices por tipo de columna y responder consultas del tipo "tablas que contengan precios de productos" o "tablas con fechas de eventos".
- Evaluación y benchmarking reproducible: el modelo y el repositorio `moteml/label-columns-bench` permiten reproducir la puntuación sobre SOTAB V1 (`python score.py --types schema.org-91`), útil como línea base en investigación sobre anotación de tablas.
- Filtrado previo en pipelines de datos empresariales: detectar columnas de tipo `Person`, `Organization` o `PostalAddress` para aplicar políticas de privacidad o anonimización antes de compartir conjuntos de datos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados de forma independiente; `verified: false`):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Column type annotation | SOTAB CTA (V1, 91 types), test | micro-F1 | 88,57 |
| Column type annotation | SOTAB CTA (V1, 91 types), test | weighted F1 | 88,42 |

Comparacion con cifras publicadas citadas por el autor (test completo de SOTAB V1: 7.026 tablas, 15.040 columnas):

| Sistema | Resultado citado |
|---|---|
| label-columns-91 (este modelo) | 88,57 micro-F1 / 88,42 weighted F1 |
| ArcheType-LLAMA+ (LLaMA-7B fine-tuned en SOTAB con remapeo de etiquetas basado en reglas) | 85,97 |
| DODUO | 84,82 |
| TURL | 78,96 |

El autor senala que la ventaja de 2,60 y 2,45 puntos es aproximadamente cuatro veces el rango del 95% del test (mas o menos 0,6 puntos) y que alrededor del 30% de las columnas del test se solapan por completo con columnas de entrenamiento, circunstancia que afecta a todos los sistemas evaluados en este benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo es un ONNX de 45,5 millones de parámetros (repositorio de 0,2 GB) disenado para CPU.
- GPU recomendadas: no aplica; el autor indica explicitamente ejecucion en CPU de portatil.
- Cabe en GPU consumer: si, en cualquier GPU con unos pocos cientos de MB de memoria libre, aunque el caso de uso previsto es CPU.
- Opciones de despliegue: libreria `moteml` (CLI y Python) sobre ONNX Runtime; el repositorio de benchmark `moteml/label-columns-bench` incluye el script de puntuacion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en SOTAB V1 CTA (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| label-columns-91 | 45,5 M | No disponible | 88,57 micro-F1 / 88,42 weighted F1 | Apache 2.0 | Hugging Face, ONNX para CPU |
| ArcheType-LLAMA+ | LLaMA-7B (fine-tuned) | No disponible | 85,97 (cifra citada por el autor) | No disponible | Publicacion PVLDB 17(9), 2024 |
| DODUO | No disponible | No disponible | 84,82 (cifra citada por el autor) | No disponible | No disponible |
| TURL | No disponible | No disponible | 78,96 (cifra citada por el autor) | No disponible | No disponible |

La comparacion debe interpretarse con cautela: las cifras de los sistemas alternativos proceden de la Tabla 3 del articulo de ArcheType (Feuer et al., PVLDB 17(9), 2024) tal como las cita el autor, y no se ha verificado su reproducibilidad en el mismo entorno.

## Limitaciones y advertencias

- Cobertura de tipos limitada: solo los 91 tipos de Schema.org usados en las tablas web de SOTAB V1 (productos, eventos, negocios locales, recetas, ofertas de empleo, personas y sus propiedades). Columnas empresariales como cuentas contables o identificadores de proveedor no estan entre ellos.
- Solo lee valores: no usa cabeceras ni nombres de tabla, por lo que una columna de valores ambiguos (numeros planos, codigos cortos) puede recibir un tipo incorrecto aunque su cabecera lo aclararia.
- Convenciones de etiquetado de SOTAB V1: incluye tipos amplios como `Text`, `Thing` e `Integer` que V2 elimino, y carece de los siete tipos de descripcion de V2.
- Solapamiento en el test: segun el autor, cerca del 30% de las columnas del test se solapan por completo con columnas de entrenamiento, lo que puede inflar las metricas de todos los sistemas evaluados.
- Datos de entrenamiento sin licencia explicita: la pagina de SOTAB indica que no tiene licencia declarada y los datos no se redistribuyen con el modelo; conviene revisar las condiciones de uso de SOTAB antes de un despliegue comercial basado en el entrenamiento derivado.
- Metricas no verificadas: los resultados del `model-index` figuran con `verified: false`; el autor proporciona un script de reproduccion, pero no hay verificacion independiente publicada.
- Idiomas: no se declaran idiomas soportados; el benchmark de origen esta dominado por tablas web en ingles, por lo que el rendimiento en otros idiomas es incierto.
- Uso comercial: la licencia Apache 2.0 del modelo lo permite, pero las restricciones, si las hubiera, del dataset SOTAB deben evaluarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moteml/label-columns-91
- Modelo relacionado (receta original): https://huggingface.co/moteml/label-columns
- Dataset de benchmark para reproducir resultados: https://huggingface.co/datasets/moteml/label-columns-bench
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L12-v2
- SOTAB: WDC Schema.org Table Annotation Benchmark: https://webdatacommons.org/structureddata/sotab/
- Referencia citada: Feuer et al., ArcheType, PVLDB 17(9), 2024 (Tabla 3)
- Referencia citada: Korini, Peeters, Bizer, SOTAB, SemTab 2022, CEUR-WS Vol-3320
