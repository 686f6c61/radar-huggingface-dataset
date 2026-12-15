# moteml/label-columns

## Resumen

`moteml/label-columns` es un modelo especializado en anotación de tipos de columna (column type annotation, CTA) sobre tablas web, desarrollado por moteml. Toma una tabla y asigna a cada columna uno de 82 tipos de schema.org (por ejemplo `Book/name`, `price`, `Date`, `telephone`, `Photograph`, `addressLocality`), devolviendo además un nivel de confianza y una segunda opción. El modelo se distribuye en formato ONNX, ocupa 0,2 GB en el repositorio y está pensado para ejecutarse en CPU sin GPU ni conexión de red tras la primera descarga.

Técnicamente combina dos componentes: un modelo lineal que procesa la forma de los valores, sus palabras, estadísticas y las palabras de las demás columnas de la tabla, y un MiniLM-L12 fine-tuneado (base `sentence-transformers/all-MiniLM-L12-v2`) que lee los valores de la columna emparejados con los de las otras columnas. Las predicciones de ambos se promedian y se aplica una restricción de unicidad para tipos que rara vez aparecen dos veces en una misma tabla. Con unos 44 millones de parámetros y aproximadamente 10 ms por columna en CPU, es relevante porque iguala o supera el mejor resultado publicado en los tests públicos de SOTAB V2 y SemTab 2023 Round 2 con un coste de inferencia muy bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de modelo lineal sobre características de valores y columnas + MiniLM-L12 fine-tuneado en ONNX (base `sentence-transformers/all-MiniLM-L12-v2`) |
| Parametros totales | 44M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en ONNX) |
| Idiomas soportados | No disponible (el modelo trabaja sobre valores de tablas; la model card no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Tarea | Column type annotation (82 tipos schema.org) |
| Libreria | `moteml` |
| Tamano del repositorio | 0,2 GB |
| Hardware objetivo | CPU |

## Arquitectura y entrenamiento

El modelo es un ensemble de dos ramas. La primera es un modelo lineal que lee las formas de los valores (dígitos normalizados a 9, letras a a/A), sus palabras, estadísticas de valores y las palabras de las otras columnas de la tabla. La segunda es un MiniLM-L12 en ONNX, fine-tuneado, que procesa los valores de la columna emparejados con los de las demás columnas. Las salidas de ambas ramas se promedian y se aplica una regla de unicidad por tabla: los tipos que casi nunca aparecen dos veces en una misma tabla (por ejemplo el nombre de un libro o un precio) se asignan como máximo a una columna, la de mayor confianza. El modelo solo lee valores: no usa cabeceras de columna ni nombres de tabla, porque las tablas de entrenamiento no tenían cabeceras y los nombres de fichero de SOTAB revelaban el tipo de tabla.

El entrenamiento se realizó sobre SOTAB V2 para SemTab 2023 (Zenodo 8422037, CC BY 4.0): split de train y validación de Round 2 CTA schema.org (116.734 columnas) más las columnas de train de Round 1 de `faxNumber` y `DeliveryMethod` (1.325). Las columnas de ficheros de imagen etiquetadas como URL en el marcado se reetiquetaron como `Photograph`. Las etiquetas provienen del marcado schema.org de los propios sitios web, sin etiquetado por modelos de lenguaje. Las decisiones de diseño (tamaño de modelo, mezcla, umbral de unicidad y los dos cambios de datos) se tomaron sobre validación y se documentaron antes de abrir el test. El modelo base es `sentence-transformers/all-MiniLM-L12-v2` (Apache 2.0). No se indica en la información disponible si hubo RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Anotación de tipos de columna sobre tablas: asigna a cada columna uno de 82 tipos schema.org.
- Devuelve por columna el tipo predicho, la confianza, una segunda opción (`second_choice`) y una marca `needs_review`.
- Restricción de unicidad por tabla para tipos que rara vez se repiten.
- Inferencia en CPU, sin GPU ni red tras la primera descarga.
- Uso mediante CLI (`moteml label columns table.csv`) y API Python (`moteml.load("label-columns")`).
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio según la información disponible.
- No se declaran capacidades multilingües explícitas.

## Casos de uso

- Enriquecimiento de catálogos web: dado un CSV extraído de una tienda o directorio, el modelo etiqueta cada columna con su tipo schema.org (`price`, `Book/name`, `addressLocality`, etc.) para mapearla después a un esquema de datos estructurados o a un almacén analítico.
- Integración en pipelines de extracción de tablas web: tras un extractor HTML-to-table, `label-columns` añade semántica a las columnas en unos 10 ms por columna en CPU, sin necesidad de GPU, lo que permite procesar lotes grandes en servidores modestos.
- Detección de columnas ambiguas para revisión humana: el campo `needs_review` y la `second_choice` permiten derivar a revisión manual las columnas de baja confianza antes de cargarlas en producción.
- Normalización de datos para motores de búsqueda o bases de conocimiento: los tipos schema.org asignados facilitan la indexación y el alineamiento con ontologías estándar.
- Preprocesado para tareas posteriores de entity matching o table matching: disponer del tipo de cada columna ayuda a emparejar columnas entre tablas de distintos orígenes.
- Limpieza de exportaciones de datos web: identificar columnas de imagen (`Photograph`), URL o fechas (`Date`) para aplicar validaciones o transformaciones específicas por tipo.
- Prototipado local sin infraestructura: al ejecutarse en CPU y en ONNX, es adecuado para pruebas en portátiles o entornos sin GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card:

| Test publico | Metrica | label-columns | Mejor numero publicado |
|---|---|---|---|
| SOTAB V2 column types, schema.org (609 tablas, 1.851 columnas) | micro-F1 | 91,73 | 90,4 TabEmb (Mistral-7B congelado + red de grafo); REVEAL 86,6; DODUO 86,3 |
| SemTab 2023 Round 2, SOTAB column types (312 tablas, 1.112 columnas) | micro-F1 | 91,55 | 89,66 TorchicTab (ganador de esa ronda) |

Notas del autor: la evaluación se realizó una sola vez, el 15 de diciembre de 2026, tras fijar todas las decisiones sobre validación. La ventaja sobre TabEmb (1,33 puntos) es del orden del intervalo de confianza del 95 % del test (±1,3 puntos), por lo que debe leerse como "igual o por encima del mejor número publicado". En un test distinto y más pequeño (SOTAB V2 submuestreado con 824 columnas y 50 tipos), los autores de SOTAB reportan un GPT-4o fine-tuneado en 91,8 (Korini y Bizer, ADBIS 2025); no es el mismo test. Fuentes citadas: TabEmb, arXiv 2604.18939, Tabla 4; TorchicTab, Results of SemTab 2023, CEUR-WS Vol-3557.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo está diseñado para ejecutarse en CPU (pesos ONNX, repositorio de 0,2 GB).
- GPU recomendadas: no requiere GPU; puede ejecutarse en cualquier CPU moderna.
- Cabe en GPU consumer: sí, aunque no es necesario; el modelo es de 44M de parámetros.
- Opciones de despliegue: librería `moteml` (CLI y API Python) con runtime ONNX; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: aproximadamente 10 ms por columna en CPU, incluyendo la lectura de la tabla, según el autor.
- Conectividad: no necesita red tras la primera descarga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SOTAB V2 CTA (micro-F1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| label-columns | 44M | No disponible | 91,73 | Apache 2.0 | Hugging Face (ONNX, CPU) |
| TabEmb | Basado en Mistral-7B congelado + red de grafo | No disponible | 90,4 | No disponible | No disponible |
| REVEAL | No disponible | No disponible | 86,6 | No disponible | No disponible |
| DODUO | No disponible | No disponible | 86,3 | No disponible | No disponible |
| TorchicTab | No disponible | No disponible | 91,55 (SemTab 2023 Round 2) | No disponible | No disponible |

Los datos de los modelos comparables provienen de las fuentes citadas por el autor (TabEmb, arXiv 2604.18939; Results of SemTab 2023, CEUR-WS Vol-3557). No se dispone de información sobre parámetros, contexto ni licencia de esas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Cobertura de tipos limitada a los 82 tipos schema.org usados en tablas web (productos, libros, música, películas, eventos, recetas, negocios locales, ofertas de empleo, personas). Columnas de negocio como cuentas contables o identificadores de proveedor no están cubiertas; para exportaciones financieras el autor recomienda `read-columns`.
- Ignora las cabeceras de columna: una columna con valores ambiguos (números simples, códigos cortos) puede recibir un tipo incorrecto aunque la cabecera lo resolvería.
- Confusiones frecuentes en validación entre tipos cercanos: `CreativeWork` y `Review`, modelo de producto e identificador de producto, nombre de restaurante y nombre de negocio local.
- Las etiquetas siguen las convenciones de SOTAB: una columna de ficheros de imagen es `Photograph` y una dirección de página web es `URL`.
- Riesgo de alucinación de etiquetas en columnas atípicas no representadas en el conjunto de entrenamiento; el campo `needs_review` mitiga parcialmente este riesgo.
- La ventaja sobre el mejor resultado publicado está dentro del margen de error del test (±1,3 puntos), por lo que no debe interpretarse como superioridad estadísticamente significativa.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se entrenó con SOTAB V2 (CC BY 4.0) y deriva de `all-MiniLM-L12-v2` (Apache 2.0); deben respetarse las atribuciones indicadas en el fichero NOTICE.
- No se declaran idiomas soportados ni longitud de contexto; el modelo opera sobre valores de tabla y no sobre texto libre extenso.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un modelo reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moteml/label-columns
- Dataset de benchmark y script de reproducción: https://huggingface.co/datasets/moteml/label-columns-bench
- Modelo relacionado (columnas de negocio): https://huggingface.co/moteml/read-columns
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L12-v2
- SOTAB V2 para SemTab 2023 (Zenodo): https://zenodo.org/records/8422037
- TabEmb, arXiv 2604.18939
- Results of SemTab 2023, CEUR-WS Vol-3557
- Korini y Bizer, ADBIS 2025 (referencia citada en la model card)
- Test SOTAB V2: webdatacommons.org
