# moteml/label-columns-dbpedia

## Resumen

`label-columns-dbpedia` es un modelo de anotación de tipo de columna (column type annotation, CTA) para tablas web, desarrollado por `moteml`. Su tarea consiste en asignar a cada columna de una tabla una clase semántica expresada como URI de DBpedia (por ejemplo `dbo:Person`, `dbo:Image` o `dbo:price`), partiendo únicamente de los valores de la columna y sin usar cabeceras ni nombres de tabla.

Se trata de un fine-tuning de `sentence-transformers/all-MiniLM-L12-v2` (un transformer tipo encoder de unos 38,6 millones de parámetros) con 46 tipos DBpedia definidos por el benchmark SOTAB, y se distribuye en formato ONNX para ejecutarse en CPU de portátil. La librería `moteml` encapsula el pipeline completo y devuelve las etiquetas como URIs de DBpedia.

Su relevancia radica en que declara 92,36 de micro-F1 en el conjunto de test público de SemTab 2023 Round 2 SOTAB CTA (279 tablas, 681 columnas), un valor por encima de las referencias publicadas que cita el autor (TabEmb 91,0; TorchicTab 89,72; REVEAL 86,1; Doduo 85,2), con una licencia Apache 2.0 y un coste de inferencia muy bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (fine-tuning de `sentence-transformers/all-MiniLM-L12-v2`) |
| Parametros totales | 38,6 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo base MiniLM-L12-v2; la model card no declara ventana) |
| Tipos de cuantizacion | no disponible (distribucion en ONNX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Tarea | Column type annotation (CTA) |
| Numero de clases | 46 tipos DBpedia (SOTAB) |
| Entrada | Valores de columna (sin cabeceras ni nombre de tabla) |
| Libreria | `moteml` |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo parte de `sentence-transformers/all-MiniLM-L12-v2`, un encoder transformer de 12 capas y 38,6 millones de parámetros, y se especializa en clasificación de columnas sobre 46 tipos DBpedia. La inferencia se ejecuta sobre los valores de cada columna, sin incorporar cabeceras ni el nombre de la tabla, de modo que la decisión depende exclusivamente de la distribución de los valores observados.

El entrenamiento se realizó sobre el split de entrenamiento de SOTAB V2 para SemTab 2023 (Round 2 CTA DBpedia), con 85.561 columnas y 46 tipos. Las etiquetas provienen del marcado propio de los sitios web, mapeadas a DBpedia por los autores de SOTAB, sin etiquetado generado por modelos de lenguaje. Se aplicó una única modificación respecto a la receta de `label-columns`: las columnas de ficheros de imagen etiquetadas como Website en el marcado se reetiquetaron como Image (1.056 columnas). El split de validación (731 columnas) se mantuvo fuera del entrenamiento, y el pipeline completo obtuvo 91,9 en validación. No se menciona en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Anotación de tipo de columna (CTA) sobre tablas web, devolviendo URIs de DBpedia (`https://dbpedia.org/ontology/...`) o su forma abreviada `dbo:...` en la interfaz de línea de comandos.
- Clasificación en 46 clases DBpedia definidas por SOTAB: personas, lugares, organizaciones, obras, productos, eventos y sus propiedades.
- Procesamiento basado únicamente en los valores de la columna, sin cabeceras ni nombres de tabla.
- Ejecución en CPU mediante ONNX, pensada para portátiles y entornos sin GPU.
- Integración como librería Python (`moteml.label_columns(columns, types="dbpedia")` o `moteml.load("label-columns-dbpedia").predict(columns)`) y como comando de línea (`moteml label columns table.csv --types dbpedia`).
- No dispone de generación de texto, razonamiento multi-paso, tool calling, capacidades de agente, visión ni audio.

## Casos de uso

- Enriquecimiento de catálogos de datos abiertos: anotar automáticamente las columnas de tablas CSV publicadas en portales de datos para asignarles tipos DBpedia y facilitar su descubrimiento y vinculación con la nube de datos enlazados.
- Preprocesado para pipelines de table matching y entity linking: etiquetar columnas antes de ejecutar tareas de alineación de esquemas o de resolución de entidades, de modo que el sistema posterior sepa qué tipo de entidad esperar en cada columna.
- Limpieza y normalización de hojas de cálculo corporativas: detectar columnas de personas, direcciones, precios o URLs en ficheros exportados de forma heterogénea y aplicar validaciones específicas por tipo.
- Integración en herramientas de ETL sin GPU: al ejecutarse en ONNX sobre CPU con 38,6 millones de parámetros, puede incorporarse a procesos batch de anotación de tablas en servidores modestos o en el propio portátil del analista.
- Construcción de conjuntos de datos para entrenamiento de modelos de tablas: usar las etiquetas generadas como pseudoetiquetas o como capa de control de calidad sobre corpus de tablas web.
- Evaluación reproducible de sistemas CTA: el repositorio `moteml/label-columns-bench` permite volver a calcular la métrica declarada con `python score.py --types dbpedia`, útil como línea base en comparativas de investigación.
- Anotación de columnas en informes financieros o administrativos con tipos SOTAB (organizaciones, lugares, obras, productos): adecuado cuando las columnas encajan en las 46 clases del benchmark, aunque no cubre columnas contables como cuentas del libro mayor o identificadores de proveedor.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card:

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Column type annotation | SemTab 2023 Round 2 SOTAB CTA, tipos DBpedia, test (279 tablas, 681 columnas) | micro-F1 | 92,36 |

Comparativa con referencias publicadas citadas por el autor en la misma model card:

| Sistema | micro-F1 en SOTAB CTA DBpedia (test) |
|---|---|
| label-columns-dbpedia | 92,36 |
| TabEmb | 91,0 |
| TorchicTab | 89,72 |
| REVEAL | 86,1 |
| Doduo | 85,2 |

El autor advierte de que la ventaja de 1,36 puntos sobre TabEmb queda dentro del intervalo de confianza del 95 % del test (más o menos 2,0 puntos), por lo que debe interpretarse como "igual o por encima del mejor número publicado". La métrica se puntuó una sola vez, el 15 de diciembre de 2026, con reglas fijadas antes de abrir el test. En validación (731 columnas), el pipeline completo obtuvo 91,9.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo se distribuye en ONNX y está pensado para CPU. Con 38,6 millones de parámetros, la huella en memoria es de unos cientos de MB en precisión completa.
- GPU recomendadas: no aplica; el autor indica explícitamente "a laptop CPU".
- Cabe en GPU de consumo: sí, aunque el caso de uso declarado es CPU; cualquier GPU consumer podría ejecutarlo si se convierte el grafo ONNX a un runtime con soporte GPU.
- Opciones de despliegue: runtime ONNX (por ejemplo ONNX Runtime) a través de la librería `moteml`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un encoder de clasificación.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| label-columns-dbpedia | 38,6 M | no disponible | Encoder MiniLM fine-tuneado, solo valores | Apache 2.0 | Hugging Face (`moteml/label-columns-dbpedia`), ONNX |
| TabEmb | no disponible (usa Mistral-7B congelado más red de grafo) | no disponible | LLM congelado más graph network | no disponible | referencia publicada (arXiv 2604.18939) |
| TorchicTab | no disponible | no disponible | no disponible | no disponible | referencia publicada |
| REVEAL | no disponible | no disponible | no disponible | no disponible | referencia publicada |
| Doduo | no disponible | no disponible | no disponible | no disponible | referencia publicada |

La comparación se limita a los números de micro-F1 recogidos en la model card; no se dispone de datos de parámetros, contexto ni licencia de los sistemas alternativos en la información proporcionada.

## Limitaciones y advertencias

- Cobertura de clases restringida: solo 46 tipos DBpedia definidos por SOTAB. Columnas empresariales como cuentas del libro mayor o identificadores de proveedor no están entre las clases.
- Solo lee valores: no utiliza cabeceras ni nombres de tabla, por lo que una columna de valores ambiguos (números planos, códigos cortos) puede recibir un tipo incorrecto aunque la cabecera lo resolvería.
- Convenciones de etiquetado heredadas de SOTAB: una columna de ficheros de imagen se etiqueta como Image y una dirección de página web como Website.
- Entrenado únicamente con el split de entrenamiento; el split de validación (731 columnas) se mantuvo fuera, con 91,9 de puntuación en el pipeline completo.
- La ventaja sobre TabEmb (1,36 puntos) está dentro del intervalo de confianza del test (más o menos 2,0 puntos), por lo que no debe presentarse como superioridad estadísticamente significativa.
- La métrica declarada no está verificada (`verified: false` en el `model-index`); el autor proporciona un script de reproducción en `moteml/label-columns-bench`.
- No se declaran idiomas soportados; el modelo trabaja sobre valores de columna y su comportamiento multilingüe no está documentado.
- Riesgo de alucinación de etiquetas: al ser un clasificador cerrado sobre 46 clases, siempre asignará una de ellas aunque ninguna sea adecuada para la columna.
- Licencia Apache 2.0: permite uso comercial, pero el dataset de entrenamiento SOTAB V2 (Zenodo 8422037) está bajo CC BY 4.0 y requiere atribución a los autores (Keti Korini, Ralph Peeters y Christian Bizer, Universidad de Mannheim), según el fichero NOTICE.
- El repositorio tiene un tamaño de 0,1 GB y 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopción en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moteml/label-columns-dbpedia
- Modelo base `label-columns`: https://huggingface.co/moteml/label-columns
- Dataset de reproducción: https://huggingface.co/datasets/moteml/label-columns-bench
- Modelo base `sentence-transformers/all-MiniLM-L12-v2`: https://huggingface.co/sentence-transformers/all-MiniLM-L12-v2
- Dataset SOTAB V2 para SemTab 2023 (Zenodo 8422037): https://zenodo.org/records/8422037
- Paper de TabEmb: arXiv 2604.18939
- Resultados de SemTab 2023: CEUR-WS Vol-3557
