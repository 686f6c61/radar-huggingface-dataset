# Hythcliff/us-address-parser-letters

## Resumen
`Hythcliff/us-address-parser-letters` es un modelo de clasificación de tokens (token classification) desarrollado por Juntao Simon Zhang para extraer las componentes de una dirección postal estadounidense. Detecta número de vía, nombre de vía, tipo de vía, dirección cardinal, ciudad y su comportamiento ante ruido, unidades, apartados postales (PO boxes) y nombres comerciales. Es un fine-tune del modelo `google/canine-s`, que trabaja sobre caracteres (CANINE, Character-level Architecture for Neural Information, encoder de 132 millones de parámetros) en lugar de subpalabras, lo que le permite leer "letra a letra" y tolerar espacios ausentes o erratas tipográficas.

La relevancia actual es doble: los modelos de geocodificación y normalización de direcciones suelen fallar ante direcciones mal formateadas o sin espacios (típicas de bases de datos heredadas y de linkages con fuentes distintas), y el enfoque a nivel de carácter de CANINE funciona razonablemente bien en ese caso. Es un modelo pequeño (0.5 GB de repo, 132M parámetros) y de despliegue sencillo, orientado a pipelines de limpieza de datos.

El entrenamiento partió de 313 518 direcciones de todos los estados, DC y Puerto Rico, con cuatro variantes alteradas por dirección, y fue evaluado sobre 2000 direcciones con calles no vistas durante el entrenamiento. No es un modelo generativo: devuelve etiquetas por carácter, no texto libre.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | CANINE (encoder transformer a nivel de carácter) |
| Parametros totales | 132.091.403 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 256 caracteres por petición en el ejemplo del autor (entrada limitada a 254 en el código de ejemplo) |
| Tipos de cuantizacion | no disponible (pesos safetensors; se podría cuantizar con herramientas estándar) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible (el modelo base `google/canine-s` es Apache 2.0 según la model card, pero la licencia de este fine-tune no está declarada) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento
El modelo parte de `google/canine-s`, un codificador transformer preentrenado a nivel de carácter, y se afina para clasificación de secuencias etiquetando cada letra de la dirección con un esquema B/I/E/S-O (prefijo B-, I-, etc. y campo correspondiente, p. ej. `B-STREET_NO`, `I-STREET_NAME`). La entrada se procesa en mayúsculas y se trunca a 254 caracteres; el código de ejemplo llama al tokenizador con `padding="max_length", max_length=256`, y descarta la primera etiqueta (`[1:len(text)+1]`) para alinear mencionar salida con la entrada.

El entrenamiento usó 313 518 direcciones procedentes de todos los estados, el distrito de Columbia y Puerto Rico, y generó cuatro copias alteradas de cada una (espacios eliminados, erratas, unidades, apartados postales, nombres comerciales) para una sola pasada (one pass). Las direcciones provienen de la National Address Database (US Department of Transportation) y de calles de los ficheros TIGER/Line de 2023 (US Census Bureau).

## Capacidades
- Clasificación de tokens a nivel de carácter para direcciones postales de EE. UU.
- Extracción de campos: número de vía (`STREET_NO`), nombre de vía (`STREET_NAME`), tipo de vía (`STREET_TYPE`), dirección cardinal (`STREET_DIR`) y ciudad (`CITY`) según el ejemplo de la model card.
- Tolerancia a direcciones sin espacios, erratas tipográficas, unidades posteriores a la vía, apartados postales y nombres comerciales.
- Procesa texto en inglés, en mayúsculas (el autor indica que fue entrenado con mayúsculas; el ejemplo aplica `address.upper()`).
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de etiquetado, no un modelo conversacional.
- No hay capacidades de visión, audio ni generación de texto libre.
- No dispone de modo "pensamiento" (thinking mode) ni de etiquetas think.

## Casos de uso
- Normalización de direcciones en bases de datos heredadas: el modelo tokeniza por carácter, por lo que puede separar campos en direcciones con espacios ausentes o erratas (el 92,6% de acierto completo con espacios eliminados en las pruebas del autor).
- Limpieza previa a geocodificación: extraer `STREET_NO`, `STREET_NAME`, `STREET_TYPE`, `STREET_DIR` y `CITY` antes de enviarlas a un geocodificador para mejorar la precisión de coordenadas.
- Enriquecimiento de CRM o registros comerciales: al tolerar nombres comerciales y unidades, puede localizar la parte de dirección dentro de cadenas que incluyen razones sociales.
- Procesado de listados con apartados postales: el autor reporta 99,1% de acierto completo en la categoría PO box, lo que lo hace adecuado para datasets que mezclan direcciones físicas y buzones.
- Pipelines de validación en lotes: al ser un modelo de 132M de parámetros con salida determinista (argmax por carácter), encaja en procesos por lotes con CPU o GPU modesta.
- Prototipado y analítica de datos: para proyectos de investigación de geocodificación o limpieza de direcciones sin necesidad de servicios externos.
- Verificación de formatos con estado y código postal: el ejemplo devuelve `CITY` sin incluir estado ni ZIP; la model card advierte que un estado de dos letras sin coma ni ZIP puede absorberse en la ciudad (`SALEM OR`), por lo que conviene retirar estado y código postal antes.

## Benchmarks y rendimiento
El autor publica el porcentaje de direcciones con todas las partes correctas sobre 2000 direcciones con calles fuera del entrenamiento. No hay comparación con otros modelos en la información disponible.

| Escenario | Acierto completo (%) |
|---|---|
| Limpio (Clean) | 98,6 |
| Coma antes del estado | 98,8 |
| Espacios ausentes | 92,6 |
| Errata tipográfica (Typo) | 98,2 |
| Sin tipo de vía | 92,5 |
| Unidad tras la vía | 98,8 |
| Apartado postal (PO box) | 99,1 |
| Nombre comercial (Business name) | 98,6 |
| Texto de tipos no entrenados | 93,4 |

Notas del autor: las alteraciones de prueba fueron construidas y, por tanto, se espera un rendimiento menor en listados reales. No se han publicado números de MMLU, HumanEval ni GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware
- VRAM estimada: con 132M parámetros en fp16, aproximadamente 0,3 GB de pesos (más overhead de activaciones y batch, del orden de 0,5–1 GB en GPU); en fp32, unos 0,5 GB. En CPU es viable con lotes pequeños.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; RTX 3060, RTX 4090, A100 y H100 son más que suficientes. En la práctica, una GPU consumer de gama media o entrada basta.
- Cabe sobradamente en GPU consumer (p. ej. RTX 3050, RTX 3060, RTX 4060) y también en CPU.
- Opciones de despliegue: la model card usa `transformers` con `AutoModelForTokenClassification` y `AutoTokenizer`; también puede servirse con vLLM o TGI (es compatible con endpoints según las etiquetas del Hub) y para CPU con ONNX/quantización propia. Para CANINE no se reporta uso con llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares
No se dispone de resultados de comparación del autor frente a otros parsers de direcciones. A continuación se comparan alternativas plausibles en el mismo nicho (parsers/clasificadores de direcciones en inglés) usando datos públicos de las tarjetas de modelos de Hugging Face:

| Modelo | Parámetros | Enfoque | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hythcliff/us-address-parser-letters` | 132M | Clasificación de tokens a nivel de carácter (CANINE) | Hasta 254 caracteres | No disponible | Hugging Face (este repo) |
| `google/canine-s` | 132M | Encoder a nivel de carácter; no es un parser de direcciones | 2048 tokens/bytes | Apache 2.0 | Hugging Face |
| Parsers basados en BERT/DeBERTa (p. ej. `dslim/bert-base-NER` u otros fine-tunes de direcciones) | 110M–184M | Token classification a nivel de subpalabras | 512 tokens | Depende del modelo (MIT/Apache en muchos casos) | Hugging Face |

La diferencia principal frente a los enfoques basados en subpalabras es la tokenización por carácter: el modelo de CANINE no depende de que los espacios estén bien delimitados y procesa erratas letra a letra, pero requiere relleno a longitud fija (el ejemplo usa 256) y tiene un contexto efectivo de caracteres, no de tokens de subpalabra.

## Limitaciones y advertencias
- Licencia no declarada para este fine-tune: aunque el modelo base `google/canine-s` es Apache 2.0, el autor no especifica la licencia del modelo derivado; en producción hay que asumir la necesidad de solicitar autorización o aclaración al autor antes de uso comercial.
- Sesgo de formato: entrenado con texto en mayúsculas (`address.upper()`), por lo que conviene normalizar la entrada.
- Limitación de longitud: la entrada se trunca a 254 caracteres en el ejemplo (el modelo admite 256 con relleno), por lo que direcciones o cadenas más largas, con nombre comercial y unidad extensos, se cortan.
- Confusión documentada: un estado de dos letras sin coma ni código postal puede leerse como parte de la ciudad (`SALEM OR`); el autor recomienda eliminar estado y ZIP antes de llamar al modelo.
- Rendimiento inferior con tipos de texto no vistos en entrenamiento (93,4%) y con espacios ausentes (92,6%) o sin tipo de vía (92,5%).
- Las pruebas se hicieron sobre datos alterados de forma producida y no sobre listados reales, por lo que la precisión en producción puede ser menor.
- No cubre direcciones fuera de EE. UU., ni textos multilingües (solo `en`).
- No es un modelo generativo: no corrige ni inventa campos; si un campo no está presente, no aparece en la salida.
- No se ha publicado información sobre latencia, throughput ni versiones cuantizadas.
- Los organismos de origen de los datos (US Department of Transportation y US Census Bureau) no avalan este modelo, según la propia model card.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Hythcliff/us-address-parser-letters
- Modelo base: https://huggingface.co/google/canine-s
- National Address Database (US Department of Transportation): https://www.transportation.gov/gis/national-address-database
- TIGER/Line 2023 (US Census Bureau): https://www.census.gov/geographies/mapping-files/time-series/geo/tiger-line-file.html
