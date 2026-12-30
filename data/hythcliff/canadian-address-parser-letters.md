# Hythcliff/canadian-address-parser-letters

## Resumen

`Hythcliff/canadian-address-parser-letters` es un modelo de etiquetado de tokens (token classification) especializado en extraer los componentes estructurados de direcciones canadienses en inglés y francés: número de calle, nombre, tipo, dirección cardinal y ciudad. Lo desarrolla Juntao Simon Zhang (cuenta Hythcliff en Hugging Face) y está afinado a partir de `google/canine-s`, el modelo CANINE de Google que opera sobre caracteres en lugar de subpalabras.

La relevancia técnica del enfoque reside precisamente en esa tokenización a nivel de carácter: al leer letras y no piezas de palabra, el modelo tolera direcciones mal formateadas, con espacios ausentes, errores tipográficos, unidades, apartados postales y nombres comerciales incrustados, casos que degradan los parsers basados en BPE o WordPiece. Cuenta con 132.091.403 parámetros y un tamaño de repositorio de 0,5 GB.

Se distribuye con licencia Apache 2.0, es compatible con la librería `transformers` y con los endpoints del Hub, y se entrenó sobre 315.846 direcciones de todas las provincias y territorios de Canadá con cuatro copias alteradas de cada una. Con 43 descargas y creado en diciembre de 2026, es un modelo reciente y de nicho, orientado a pipelines de geocodificación y normalización de direcciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CANINE (transformer caracter-a-caracter con atención local y global, sin tokenizador de subpalabras) |
| Parámetros totales | 132.091.403 |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 256 tokens de carácter en la configuración de referencia del autor (límite práctico de entrada de 254 caracteres) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; admite las cuantizaciones estándar de `transformers`, sin recetas oficiales publicadas) |
| Idiomas soportados | inglés (en) y francés (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | token-classification |
| Modelo base | google/canine-s |
| Tamaño del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

El modelo parte de `google/canine-s` y conserva su arquitectura CANINE: un transformer que procesa la secuencia de caracteres directamente, combinando atención local (bloques convolucionales de atención) con bloques de atención global de menor tamaño, de modo que la longitud efectiva de la secuencia se reduce respecto a una atención completa sobre caracteres. La cabeza es de etiquetado de tokens por clasificación de caracteres, con etiquetas en formato `B-`/`I-`/`E-`/`S-` sobre los campos `STREET_NO`, `STREET_NAME`, `STREET_TYPE`, `STREET_DIR` y `CITY`. El autor indica que el modelo se entrenó con texto en mayúsculas y con entradas de longitud fija de 256 caracteres.

El entrenamiento se realizó sobre 315.846 direcciones procedentes de todas las provincias y territorios de Canadá, con cuatro copias alteradas de cada una (espacios ausentes, erratas, unidades, apartados postales y nombres comerciales), durante una sola pasada. No se mencionan fases de RLHF, DPO ni ajuste por preferencias, lo cual es coherente con una tarea de extracción de campos. Los datos proceden del National Address Register de Statistics Canada (diciembre de 2026) y del Open Database of Addresses (2021), con licencias Open Government Licence – Canada y Open Government Licence – Yukon.

## Capacidades

- Extracción de entidades de dirección a nivel de carácter: número de calle, nombre, tipo, dirección cardinal y ciudad.
- Manejo de entradas degradadas: espacios ausentes, erratas tipográficas, unidades, apartados postales (PO boxes) y nombres comerciales antepuestos a la dirección.
- Procesamiento bilingüe inglés y francés dentro del mismo modelo.
- Robustez ante texto de categorías no vistas durante el entrenamiento (el autor reporta un 96,0 % de aciertos completos en esa prueba).
- Compatible con el pipeline `token-classification` de `transformers` y con los endpoints del Hub.
- No dispone de tool calling, modo de razonamiento, capacidades multimodales ni generación de texto libre.

## Casos de uso

- Normalización de direcciones en bases de datos postales: se pasa cada dirección en mayúsculas al modelo y se obtienen los campos separados, lo que permite deduplicar y estandarizar registros antes de almacenarlos.
- Geocodificación previa: los campos extraídos (número, nombre, tipo, dirección y ciudad) alimentan consultas a geocodificadores o APIs de mapas con menos ambigüedad que la cadena completa.
- Enrutamiento logístico y de última milla: separar el número y la dirección cardinal evita errores de entrega en direcciones con unidades o nombres comerciales antepuestos.
- Limpieza de formularios de usuario: direcciones introducidas sin espacios o con erratas frecuentes se resuelven gracias a la tokenización por caracteres, sin necesidad de un paso previo de corrección ortográfica.
- Procesamiento de listados inmobiliarios o comerciales importados: el modelo absorbe nombres de negocio delante de la dirección y extrae el campo de calle correcto.
- Pipelines de CRM y facturación en Canadá: extracción estructurada bilingüe para clientes que rellenan direcciones en inglés o francés, con salida directa a un esquema de base de datos.
- Preprocesado de documentos escaneados con OCR: al trabajar sobre caracteres tolera artefactos de OCR y espacios mal insertados en el texto reconocido.

## Benchmarks y rendimiento

El autor publica el porcentaje de direcciones en las que todos los componentes son correctos, evaluado sobre 2.000 direcciones cuyas calles se excluyeron del entrenamiento:

| Limpio | Espacios ausentes | Errara | Sin tipo de calle | Unidad tras la calle | Apartado postal | Nombre comercial | Texto de tipos no entrenados |
|---|---|---|---|---|---|---|---|
| 99,3 % | 93,4 % | 98,7 % | 94,9 % | 99,2 % | 99,4 % | 99,4 % | 96,0 % |

El propio autor advierte de que las alteraciones de esas pruebas se generaron de forma sintética, por lo que los resultados sobre listados reales serán inferiores. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) ni comparaciones numéricas con otros parsers en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: viable; con 132 millones de parámetros y secuencias de 256 caracteres, el coste por dirección es bajo y no requiere GPU.
- VRAM estimada en GPU: en torno a 0,5-0,6 GB en float32 (unos 528 MB de pesos) y aproximadamente 0,3 GB en float16, más el coste de activaciones de una secuencia corta.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) sirve de sobra; también tarjetas de datacenter (A100, H100) para procesamiento por lotes masivo.
- Cabe en GPU consumer: sí, en cualquier modelo con al menos 1 GB de VRAM, incluidas GPUs integradas modestas.
- Opciones de despliegue: `transformers` con `AutoModelForTokenClassification` y `AutoTokenizer` (el snippet del autor usa `padding="max_length"` y `max_length=256`), endpoints del Hub y servidores de inferencia basados en `transformers`. No hay conversión oficial a GGUF ni a ONNX publicada.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El batching con longitud fija de 256 caracteres es la vía natural para maximizar throughput.

## Comparativa con modelos similares

No se proporcionan datos de modelos comparables en la información disponible. Los parsers de direcciones más habituales en la práctica (libpostal, libpostal con modelos específicos o parsers basados en expresiones regulares) no aparecen en la ficha ni con especificaciones ni con métricas comparables.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hythcliff/canadian-address-parser-letters | 132.091.403 | 256 caracteres | 99,3 % acierto completo en direcciones limpias (evaluación sintética) | Apache 2.0 | Hugging Face |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requiere entrada en mayúsculas: el modelo se entrenó sobre texto en mayúsculas y el snippet de uso aplica `text = address.upper()[:254]`. Sin ese paso, el rendimiento no está garantizado.
- Truncamiento a 254 caracteres: las direcciones más largas pierden información.
- Provincia y código postal: el autor aconseja eliminarlos antes de la inferencia, porque una provincia tras una coma puede leerse como parte de la ciudad (por ejemplo, `LAVAL, QUEBEC`).
- Las métricas publicadas proceden de alteraciones sintéticas; en listas reales el porcentaje de acierto completo será menor, especialmente en la categoría de espacios ausentes (93,4 %).
- Cobertura limitada a direcciones canadienses; no está validado para direcciones de otros países ni para formatos no canadienses.
- Bilingüe en inglés y francés, pero no hay evaluación separada por idioma en la información disponible.
- Riesgo de alucinación de campo: al ser un etiquetador de tokens puede asignar una etiqueta `B-STREET_NAME` a texto que no es una calle cuando la estructura de la entrada se aleja mucho del formato esperado.
- Sesgos de datos: el modelo refleja la distribución del National Address Register y del Open Database of Addresses; los sesgos geográficos o de formato de esas fuentes se trasladan al modelo.
- Licencia Apache 2.0 en el código y los pesos, con créditos de datos obligatorios: Attribution a Statistics Canada y la Open Government Licence – Canada y – Yukon siguen aplicando, y el autor especifica explícitamente que el uso del modelo no implica aval de Statistics Canada.
- No es un modelo generativo: no produce texto libre, solo etiquetas por carácter.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hythcliff/canadian-address-parser-letters
- Modelo base `google/canine-s`: https://huggingface.co/google/canine-s
- Estadísticas Canada, National Address Register: https://www.statcan.gc.ca/en/lode/databases/naad
- Open Database of Addresses: https://www.statcan.gc.ca/en/lode/databases/oda
- Cita del autor: Zhang, Juntao Simon. *Canadian address parser (letters)*, 2026, Hugging Face.
