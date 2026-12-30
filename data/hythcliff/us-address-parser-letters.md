# Hythcliff/us-address-parser-letters

## Resumen

US address parser (letters) es un modelo de clasificación de tokens basado en CANINE, fine-tuneado por Juntao Simon Zhang (Hythcliff) a partir de `google/canine-s`, para extraer campos estructurados de direcciones postales de Estados Unidos (número, nombre y tipo de vía, dirección y ciudad). El problema que resuelve es el parseo fiable de direcciones en formatos sucios o no normalizados: nombres de empresa antepuestos, apartamentos, apartados postales, ausencia de espacios o erratas.

La particularidad técnica es que CANINE opera directamente sobre caracteres, sin tokenización por subpalabras, de modo que el modelo etiqueta una etiqueta BIO por letra y tolera espacios ausentes, abreviaturas y nombres comerciales. El checkpoint tiene 132.091.403 parámetros y un tamaño de repositorio de 0,5 GB.

Es relevante para pipelines de geocodificación, normalización de datos y deduplicación de registros en el contexto estadounidense, con 313.518 direcciones de entrenamiento y una licencia Apache 2.0 que permite uso comercial. El modelo es de publicación reciente (diciembre de 2026) y con muy poca adopción todavía (46 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CANINE (transformer sin tokenizador de subpalabras, clasificación de tokens por carácter) |
| Parametros totales | 132.091.403 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 caracteres de entrada en el ejemplo de uso (`max_length=256`); el model card trunca la dirección a 254 caracteres |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | en (únicamente inglés, direcciones de Estados Unidos) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un `AutoModelForTokenClassification` que parte de `google/canine-s` (CANINE-small, Apache 2.0). CANINE es un transformer que recibe caracteres Unicode en lugar de tokens de subpalabras: la entrada es la secuencia de letras, y la salida es una etiqueta BIO por letra (`B-`/`I-` sobre los campos STREET_NO, STREET_NAME, STREET_TYPE, STREET_DIR y CITY). En el ejemplo del autor se introduce el texto en mayúsculas y con padding fijo a 256, y luego se reconstruyen los campos recorriendo las etiquetas letra a letra.

Entrenamiento: 313.518 direcciones de todos los estados, DC y Puerto Rico, cada una con cuatro copias alteradas (espacios ausentes, erratas, unidades, apartados postales y nombres de empresa), en una sola pasada. Las fuentes son el National Address Database del US Department of Transportation y las calles de los ficheros TIGER/Line 2023 del US Census Bureau; ninguna de las dos agencias respalda el modelo. No se documenta RLHF ni DPO; el modelo card no menciona técnicas de alineación por preferencias.

## Capacidades

- Extracción de campos de dirección de EE. UU.: número de vía (STREET_NO), nombre (STREET_NAME), tipo (STREET_TYPE), dirección (STREET_DIR) y ciudad (CITY).
- Robustez ante ruido de formato: direcciones sin espacios, erratas, ausencia de tipo de vía, unidades tras la calle, apartados postales y nombres de empresa antepuestos.
- Procesamiento a nivel de carácter: no requiere tokenizador de subpalabras y permite reconstruir los campos recorriendo las etiquetas por letra.
- Clasificación de tokens mediante etiquetas BIO con `id2label` en la configuración del modelo.
- Funciona con `AutoTokenizer` y `AutoModelForTokenClassification` de transformers, e incluye la etiqueta `endpoints_compatible` del Hub.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio; el modelo es exclusivamente de extracción de entidades para direcciones estadounidenses.

## Casos de uso

- Normalización de direcciones en bases de datos de clientes: el modelo extrae los campos por carácter, lo que permite estructurar registros escritos a mano o con espacios inconsistentes antes de pasarlos a un geocodificador.
- Geocodificación previa a la consulta: separar número, calle, dirección y ciudad permite construir la consulta canónica que espera un servicio de geocodificación y reduce fallos por formato.
- Deduplicación de registros: comparar los campos extraídos (por ejemplo, coincidencia de `STREET_NO` + `STREET_NAME` normalizados) permite identificar el mismo domicilio expresado con abreviaturas o nombres de empresa distintos.
- Limpieza de listas de envío y apartados postales: la puntuación documentada para PO box (99,1 %) y nombre de empresa (98,6 %) lo hace adecuado para depurar listados de correo antes de un envío.
- Procesamiento de formularios y texto legal: al leer letras y no subpalabras, tolera direcciones sin espacios o con erratas frecuentes en documentos escaneados y transcritos.
- Validación de direcciones en pipelines de e-commerce o logística: el parseo en campos permite contrastar la dirección con una fuente maestra y marcar registros incompletos o mal formados antes de la entrega.
- Enriquecimiento de datos públicos: sobre datos de tipo TIGER/NATIONAL ADDRESS, aplicar el modelo para separar componentes de direcciones no estructuradas en datasets de investigación.

## Benchmarks y rendimiento

Porcentaje de direcciones con todos los campos correctos, sobre 2.000 direcciones con calles excluidas del entrenamiento (según el model card):

| Escenario | Precisión |
|---|---|
| Limpio | 98,6 % |
| Coma antes del estado | 98,8 % |
| Espacios ausentes | 92,6 % |
| Errata | 98,2 % |
| Sin tipo de vía | 92,5 % |
| Unidad tras la calle | 98,8 % |
| Apartado postal | 99,1 % |
| Nombre de empresa | 98,6 % |
| Textos de tipos no entrenados | 93,4 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor advierte de que las alteraciones de las pruebas son sintéticas, por lo que el rendimiento en listas reales será inferior.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 132.091.403 parámetros en precisión de entrenamiento (fp32) rondaría algo más de 0,5 GB solo de pesos, más las activaciones para secuencias de 256 caracteres.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cualquier GPU de consumo con unos pocos GB de VRAM debería ser suficiente.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de parámetros, aunque no hay mediciones publicadas.
- Opciones de despliegue: transformers (librería declarada) y endpoints compatibles del Hub (`endpoints_compatible`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. La única referencia interna es el modelo base `google/canine-s`, del que este checkpoint es un fine-tune. Se puede señalar como alternativa de la misma familia a los modelos basados en BERT para NER de direcciones, pero no hay datos de rendimiento comparados en la información proporcionada.

## Limitaciones y advertencias

- La entrada debe pasarse en mayúsculas: el autor indica que el modelo se entrenó con capitales y su ejemplo aplica `.upper()`.
- Se trunca la dirección a 254 caracteres (padding fijo a 256), por lo que direcciones muy largas pierden información.
- Un estado de dos letras sin coma ni código postal puede leerse como parte de la ciudad (ejemplo del autor: "SALEM OR"); recomienda eliminar estado y código postal antes de pasar la dirección.
- El modelo solo cubre direcciones de EE. UU. y está entrenado únicamente en inglés; no soporta otros países ni idiomas.
- Las métricas se obtuvieron con alteraciones sintéticas; el propio autor advierte de que el rendimiento en listas reales será menor.
- El conjunto de entrenamiento combina datos del US DOT y del US Census Bureau; ninguna de las dos agencias respalda el modelo y sus créditos de datos siguen aplicando.
- Adopción muy baja (46 descargas, 0 likes) y publicación reciente: no hay evidencia de uso en producción ni validación independiente.
- Licencia Apache 2.0: permite uso comercial, pero exige conservar el aviso de copyright y la licencia; se debe revisar el archivo `LICENSE`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hythcliff/us-address-parser-letters
- Modelo base: https://huggingface.co/google/canine-s
- National Address Database (US Department of Transportation): no se proporciona enlace en la información disponible
- 2023 TIGER/Line files (US Census Bureau): no se proporciona enlace en la información disponible
