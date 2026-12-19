# moteml/label-columns

## Resumen

`label-columns` es un modelo especializado en anotación de tipos de columna (column type annotation, CTA) sobre tablas, desarrollado por moteml. Su tarea consiste en asignar a cada columna de una tabla uno de 82 tipos de schema.org (por ejemplo `Book/name`, `price`, `Date`, `telephone`, `Photograph` o `addressLocality`), a partir únicamente de los valores de la columna. El modelo se construye sobre `sentence-transformers/all-MiniLM-L12-v2` (44 millones de parámetros) y se distribuye en formato ONNX para ejecutarse en CPU.

Su relevancia radica en que iguala o supera a los mejores sistemas publicados en los benchmarks SOTAB, incluyendo aproximaciones basadas en LLM de 7B parámetros con redes de grafos (TabEmb, REVEAL, DODUO) y el ganador de SemTab 2023 (TorchicTab), con un coste computacional de unos 9 ms por columna en CPU y sin necesidad de GPU ni conexión de red tras la primera descarga. Está publicado bajo licencia Apache 2.0 y ofrece variantes para los 46 tipos DBpedia y los 91 tipos schema.org originales de SOTAB V1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble: modelo lineal sobre características de valores y contexto de tabla + MiniLM-L12 (transformer, ONNX, fine-tuned) |
| Parametros totales | 44 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (distribucion en ONNX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo combina dos componentes cuyas predicciones se promedian. Por un lado, un modelo lineal que procesa las formas de los valores (dígitos hasta 9, letras hasta a/A), sus palabras, estadísticas de valores y las palabras de las demás columnas de la tabla. Por otro, MiniLM-L12 en ONNX, fine-tuneado, que lee los valores de la columna emparejados con los de las otras columnas. Sobre la predicción combinada se aplica una restricción: los tipos que casi nunca aparecen dos veces en una misma tabla (como el nombre de un libro o un precio) se asignan como máximo a una columna, la de mayor confianza. El modelo lee únicamente valores: no usa cabeceras de columna ni nombres de tabla.

El entrenamiento se realizó con datos de SOTAB V2 para SemTab 2023 (Zenodo 8422037, CC BY 4.0): split de entrenamiento y validación de Round 2 CTA schema.org (116.734 columnas), más las columnas de entrenamiento de Round 1 de `faxNumber` y `DeliveryMethod` (1.325). Las columnas de fichero de imagen etiquetadas como URL en el marcado se reetiquetaron como `Photograph`. Las etiquetas provienen del marcado schema.org de los propios sitios web, sin etiquetas generadas por modelos de lenguaje. Todas las decisiones de diseño (tamaño del modelo, mezcla, umbral de una por tabla y los dos cambios de datos) se tomaron sobre el split de validación y se documentaron antes de abrir el test. Existen variantes entrenadas con los 46 tipos DBpedia y con los 91 tipos schema.org de SOTAB V1.

## Capacidades

- Anotación de tipos de columna sobre tablas: asigna a cada columna uno de 82 tipos schema.org, o bien 46 tipos DBpedia o 91 tipos schema.org mediante las variantes correspondientes.
- Inferencia únicamente sobre valores: no requiere cabeceras ni nombres de tabla, lo que permite procesar tablas sin esquema explícito.
- Ejecución en CPU: aproximadamente 9 ms por columna, incluyendo la lectura de la tabla, sin GPU ni red tras la primera descarga.
- Tres conjuntos de etiquetas seleccionables mediante el parámetro `types` (`schema.org`, `dbpedia`, `schema.org-91`).
- Interfaz de línea de comandos (`moteml label columns`) y API de Python sobre `pandas.DataFrame`, listas de columnas o carga directa del modelo.
- Restricción de unicidad por tabla para tipos que rara vez se repiten.
- No dispone de generación de texto, razonamiento general, código, visión, tool calling ni capacidades de agente: es un clasificador específico de columnas.

## Casos de uso

- Enriquecimiento de catálogos de datos abiertos: procesar tablas CSV de portales de datos para anotar automáticamente cada columna con su tipo schema.org, facilitando la publicación como datos enlazados sin intervención manual y sin GPU.
- Integración en pipelines de descubrimiento de esquemas: usar la API de Python sobre DataFrames para etiquetar columnas antes de un proceso de mapeo a ontologías o de carga en un almacén de datos.
- Normalización de hojas de cálculo empresariales: identificar columnas de precio, fecha, teléfono o dirección local en exportaciones heterogéneas para aplicar validaciones y conversiones de tipo posteriores.
- Preprocesamiento para tareas de table matching y entity linking: la anotación de tipos de columna sirve como señal previa en sistemas que emparejan tablas o enlazan entidades con bases de conocimiento como DBpedia.
- Procesamiento por lotes en servidores sin GPU: gracias a los 9 ms por columna en CPU, es viable anotar miles de tablas en un contenedor estándar o en un portátil, por ejemplo en tareas de auditoría de datos.
- Clasificación de columnas en herramientas de BI y ETL: detectar automáticamente el tipo semántico de columnas desconocidas al importar ficheros para sugerir transformaciones o tipos de gráfico.
- Evaluación comparativa de sistemas CTA: servir como línea base reproducible en investigación sobre anotación de tablas, con scripts de reejecución que reproducen las puntuaciones publicadas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card (no verificados de forma independiente):

| Test publico | label-columns | Mejor numero publicado |
|---|---|---|
| SOTAB V2 column types, schema.org (609 tablas, 1.851 columnas) | 91.73 micro-F1 | 90.4 TabEmb (Mistral-7B congelado + red de grafos); REVEAL 86.6, DODUO 86.3 |
| SemTab 2023 Round 2, SOTAB column types (312 tablas, 1.112 columnas) | 91.55 micro-F1 | 89.66 TorchicTab (ganador de esa ronda) |
| SemTab 2023 Round 2, SOTAB column types con tipos DBpedia (279 tablas, 681 columnas), `--types dbpedia` | 92.36 micro-F1 | 91.0 TabEmb; TorchicTab 89.72, REVEAL 86.1, Doduo 85.2 |
| SOTAB original (V1), test completo de tipos de columna (7.026 tablas, 15.040 columnas, 91 tipos), `--types schema.org-91` | 88.57 micro-F1, 88.42 weighted F1 | 85.97 ArcheType-LLAMA+ (LLaMA-7B fine-tuneado); DODUO 84.82, TURL 78.96 |

Notas del autor: cada test se puntuó una sola vez (15 y 16 de diciembre de 2026) tras fijar todas las decisiones sobre validación. La ventaja sobre TabEmb en SOTAB V2 (1,33 puntos) es del orden del intervalo de confianza al 95 % (±1,3 puntos), por lo que debe leerse como "igual o por encima del mejor número publicado". En un test distinto y más pequeño (SOTAB V2 submuestreado con 824 columnas y 50 tipos), los autores de SOTAB reportan un GPT-4o fine-tuneado con 91,8 (Korini y Bizer, ADBIS 2025); no es el mismo test. En SOTAB V1, aproximadamente el 30 % de las columnas del test solapan por completo con columnas de entrenamiento, circunstancia que afecta a todos los sistemas evaluados en ese benchmark.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo pesa 44 millones de parámetros y el repositorio ocupa 0,2 GB.
- GPU recomendadas: ninguna; está diseñado para CPU.
- Cabe en cualquier equipo, incluidos portátiles sin GPU dedicada.
- Opciones de despliegue: paquete `moteml` (CLI `moteml label columns` y API `moteml.label_columns` / `moteml.load`), con pesos en ONNX.
- Latencia estimada: unos 9 ms por columna en CPU, incluyendo la lectura de la tabla.
- Funciona sin conexión de red después de la primera descarga.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | SOTAB V2 CTA (micro-F1) | Licencia | Notas |
|---|---|---|---|---|---|
| label-columns | Lineal + MiniLM-L12 ONNX, CPU | 44 M | 91.73 | Apache 2.0 | Sin GPU; 9 ms/columna |
| TabEmb | Mistral-7B congelado + red de grafos | ~7 B | 90.4 | no disponible | Requiere GPU |
| REVEAL | Transformer sobre contexto de tabla | no disponible | 86.6 | no disponible | Publicado en SOTAB |
| DODUO | Transformer sobre contexto de tabla | no disponible | 86.3 | no disponible | Publicado en SOTAB |
| TorchicTab | Sistema ganador de SemTab 2023 Round 2 | no disponible | 89.66 (SemTab 2023 R2) | no disponible | Ganador de la ronda |
| ArcheType-LLAMA+ | LLaMA-7B fine-tuneado | ~7 B | 85.97 (SOTAB V1) | no disponible | Requiere GPU |

## Limitaciones y advertencias

- Ámbito estricto: solo realiza anotación de tipos de columna; no es un modelo de lenguaje general y no sirve para generación de texto, razonamiento ni otras tareas.
- No utiliza cabeceras de columna ni nombres de tabla: si la información semántica está solo en el encabezado, el modelo no la aprovecha.
- Idiomas soportados no documentados; el entrenamiento proviene de SOTAB, con etiquetas del marcado schema.org de sitios web, lo que puede introducir sesgos hacia los dominios y estilos de tabla presentes en ese corpus.
- Las puntuaciones de benchmarks son declaradas por el autor y no están verificadas de forma independiente; las ventajas sobre TabEmb están dentro o cerca del intervalo de confianza al 95 % de los tests.
- En SOTAB V1, alrededor del 30 % de las columnas del test solapan con el entrenamiento, lo que infla las cifras de todos los sistemas evaluados.
- Riesgo de alucinación de etiquetas: al forzar una de las 82 (o 46/91) clases, columnas ambiguas o fuera de dominio recibirán igualmente una etiqueta, posiblemente incorrecta.
- La restricción de una columna por tipo para clases raras puede penalizar tablas con columnas legítimamente repetidas de esos tipos.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero conviene revisar las condiciones de los datos de entrenamiento (SOTAB V2, CC BY 4.0) si se redistribuyen derivados.
- El repositorio ocupa 0,2 GB y la librería `moteml` es necesaria para la carga; no se documentan formatos alternativos como GGUF o safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moteml/label-columns
- Variante con tipos DBpedia: https://huggingface.co/moteml/label-columns-dbpedia
- Variante con 91 tipos schema.org: https://huggingface.co/moteml/label-columns-91
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L12-v2
- Dataset SOTAB V2 para SemTab 2023: Zenodo 8422037 (CC BY 4.0)
- TabEmb: arXiv 2604.18939 (ACL 2026)
- TorchicTab: Results of SemTab 2023, CEUR-WS Vol-3557
- ArcheType: Feuer et al., PVLDB 17(9), 2024
- SOTAB: The WDC Schema.org Table Annotation Benchmark (Korini, Peeters, Bizer), SemTab 2022, CEUR-WS Vol-3320
- Korini y Bizer, ADBIS 2025 (GPT-4o fine-tuneado en SOTAB V2 submuestreado)
