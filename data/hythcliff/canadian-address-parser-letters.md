# Hythcliff/canadian-address-parser-letters

## Resumen

El Canadian address parser (letters) es un modelo de etiquetado de tokens (token classification) desarrollado por Juntao Simon Zhang (cuenta Hythcliff) y publicado en Hugging Face el 26 de diciembre de 2026. Su tarea es descomponer direcciones postales canadienses en campos estructurados: número de calle, nombre de la vía, tipo de vía, dirección (este, oeste, norte, sur) y ciudad, tanto en inglés como en francés.

El modelo parte de `google/canine-s` y explota su particularidad más distintiva: opera sobre caracteres individuales (letras) en lugar de subpalabras. Eso le permite mantener el rendimiento ante espacios ausentes, erratas, unidades, apartados postales (PO boxes) y nombres de empresa intercalados, casos que degradan seriamente a los parsers basados en BPE o WordPiece. Los pesos ocupan unos 132 millones de parámetros y el repositorio pesa aproximadamente 0,5 GB.

Es relevante ahora porque el cruce de la dirección canadiense es un cuello de botella habitual en geocodificación, logística y deduplicación de registros, y este modelo ofrece una alternativa ligera y desplegable localmente frente a llamadas a APIs de geocodificación. Además, el autor ha publicado un desglose por escenarios de ruido con tasas de acierto completo por dirección.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CANINE (transformer con atención lineal y entrada a nivel de carácter), fine-tune de `google/canine-s` |
| Parametros totales | 132.091.403 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 256 posiciones, una por carácter; se recomienda `max_length=256` con relleno fijo y truncado del texto a 254 caracteres |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones publicadas; los pesos están en safetensors y admiten cuantización por conversión a GGUF u otras herramientas) |
| Idiomas soportados | inglés (`en`) y francés (`fr`) |
| Licencia | no disponible (metadatos del Hub sin licencia indicada; el modelo base `google/canine-s` es Apache 2.0, y los datos derivados contienen información bajo Open Government Licence – Canada y Open Government Licence – Yukon) |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

La arquitectura es CANINE, un transformer que consume texto sin tokenizador de palabras: cada carácter se representa como una secuencia de puntos de código Unicode, y las capas de atención utilizan atención lineal para reducir el coste frente a la atención cuadrática. El modelo recibe texto en mayúsculas, con relleno a una longitud fija de 256 y una etiqueta por carácter en formato de esquema BIO para los campos `STREET_NO`, `STREET_NAME`, `STREET_TYPE`, `STREET_DIR` y `CITY`. El autor indica que el texto debe convertirse a mayúsculas antes de la inferencia y que la longitud fija funciona mejor que el relleno dinámico. El modelo base es `google/canine-s` (Apache 2.0), según los metadatos del Hub.

El entrenamiento se realizó con 315.846 direcciones procedentes de todas las provincias y territorios de Canadá, cada una replicada en cuatro versiones alteradas (espacios ausentes, erratas, unidades, apartados postales y nombres de empresa), en una sola pasada (una época). Los datos se adaptaron del National Address Register de Statistics Canada (diciembre de 2026) y del Open Database of Addresses (2021). No se informa de etapas de RLHF, DPO ni refinamiento por preferencias. No se especifican detalles sobre la composición exacta del dataset ni sobre el coste de cómputo empleado.

## Capacidades

- Extracción de campos de direcciones canadienses en inglés y francés: número de calle, nombre, tipo, dirección cardinal y ciudad.
- Robustez ante espacios ausentes, erratas, ausencia de tipo de vía, unidades pospuestas, apartados postales y nombres comerciales intercalados.
- Procesamiento a nivel de carácter: el modelo emite una etiqueta por letra, lo que permite reconstruir los campos con posiciones exactas en el texto de entrada.
- Clasificación de tokens con etiquetas BIO (`B-`/`I-` por campo), integrable en pipelines de extracción de entidades.
- Entrada fija de 256 caracteres; el ejemplo de la model card trunca el texto a 254 caracteres.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto libre.

## Casos de uso

- Geocodificación previa al envío a APIs: parsear la dirección con este modelo y pasar los campos estructurados a un geocodificador que espere calle y ciudad por separado; reduce fallos cuando la dirección llega como una cadena libre.
- Logística y etiquetado de envíos: normalizar direcciones de destinatarios procedentes de formularios, correos o transcripciones telefónicas, donde son frecuentes las erratas y los espacios ausentes que degradan los tokenizadores subword.
- Deduplicación de registros de clientes: comparar los campos extraídos en lugar de la cadena cruda para detectar duplicados en bases de datos con variaciones de formato o nombres de empresa incluidos.
- Enriquecimiento de datos abiertos: procesar listados inmobiliarios, registros municipales o catálogos comerciales que presentan la dirección como texto sin campos separados.
- Validación de cumplimiento de campos en formularios: señalar direcciones incompletas o con tipo de vía ausente antes de persistirlas en un sistema transaccional.
- Procesamiento bilingüe en Canadá: aplicar el mismo modelo a direcciones en Quebec y en provincias anglófonas sin cambiar de pipeline, gracias al soporte `en`/`fr`.
- Extracción de dirección desde texto de OCR de facturas o albaranes: al operar sobre caracteres, tolera mejor que un tokenizador subword los errores de espaciado habituales en OCR.

## Benchmarks y rendimiento

La model card publica la proporción de direcciones con todos los campos correctos sobre 2.000 direcciones con las calles excluidas del entrenamiento (84.360 direcciones totales). El propio autor advierte que el daño de los tests es sintético y que el rendimiento en listas reales será inferior.

| Escenario | Acierto completo |
|---|---|
| Limpio | 99,3 % |
| Sin espacios | 93,4 % |
| Con erratas | 98,7 % |
| Sin tipo de vía | 94,9 % |
| Unidad después de la calle | 99,2 % |
| Apartado postal (PO box) | 99,4 % |
| Nombre de empresa | 99,4 % |
| Texto de tipos no vistos en entrenamiento | 96,0 % |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otras suites) en la información disponible. No hay comparación numérica con otros parsers de direcciones.

## Requisitos de hardware

- Inferencia en CPU: viable. Con 132 millones de parámetros y entradas de 256 caracteres, el modelo es ligero y puede ejecutarse por lotes en CPU; no se han publicado cifras de latencia.
- VRAM estimada en FP32: en torno a 0,5 GB de pesos (132 M × 4 bytes) más los estados de activación de la secuencia de 256; el repositorio completo pesa 0,5 GB.
- VRAM estimada en FP16/BF16: aproximadamente 0,26 GB de pesos.
- GPU recomendadas: cualquier GPU consumer resulta sobrada (RTX 3060, RTX 4090); también A100 o H100 para servicios de alto volumen. No existen requisitos de memoria que obliguen a GPU de centro de datos.
- Cabe en cualquier GPU consumer y en portátiles con GPU discreta de gama de entrada.
- Opciones de despliegue: `transformers` (pipeline de token classification), vLLM no es la opción natural para token classification (se usa más para generación); TGI tampoco está pensado para este tipo de modelo; es posible convertirlo a ONNX o a GGUF mediante herramientas externas, aunque no se documenta. El despliegue recomendado es servicio basado en `transformers` con `AutoModelForTokenClassification` y `AutoTokenizer`.
- Latencia y throughput: no disponible en la información publicada.

## Comparativa con modelos similares

No se han facilitado datos de modelos comparables ni resultados numéricos de alternativas en la información disponible. Como referencia estructural del modelo base, sí se conoce `google/canine-s`, aunque es un modelo multitarea generalista y no un parser de direcciones.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hythcliff/canadian-address-parser-letters | 132.091.403 | 256 caracteres | Token classification de direcciones canadienses (`en`, `fr`) | no disponible en el Hub | Hugging Face |
| google/canine-s (modelo base) | no disponible en la informacion | 2.048 caracteres | Preentrenamiento multitarea (MLM, detección de idioma) | Apache 2.0 | Hugging Face |
| Otros parsers de direcciones | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo espera texto en mayúsculas; no convierte a mayúsculas por sí mismo y opera sobre caracteres individuales, por lo que cualquier diferencia de casos altera la entrada respecto al entrenamiento.
- Trunca a 254 caracteres (256 con el relleno fijo): direcciones muy largas con nombres comerciales extensos o múltiples unidades pueden perder campos.
- El autor advierte de que la provincia tras una coma a veces se lee como parte de la ciudad (ejemplo citado: `LAVAL, QUEBEC`); recomienda eliminar provincia y código postal antes de la inferencia.
- Las métricas publicadas corresponden a perturbaciones sintéticas; el rendimiento en listas reales será inferior al indicado.
- Sesgos y sesgo geográfico: no se documenta una evaluación por provincia o territorio, pese a que el entrenamiento cubre todas; no se informa de análisis de sesgos lingüísticos entre inglés y francés.
- Riesgo de alucinación: no aplica a generación libre, pero existe riesgo de segmentación incorrecta (campos intercambiados o atribuidos al carácter equivocado) en direcciones atípicas, con nombres indígenas, abreviaturas no estándar o formatos rurales.
- Cobertura limitada a dos idiomas (`en`, `fr`) y a la geografía y nomenclatura canadienses; no está concebido para direcciones de otros países ni para texto con caracteres no latinos.
- Licencia del modelo no declarada en el Hub: antes de agregarlo a un producto comercial y de redistribuirlo conviene confirmar la licencia con el autor, teniendo en cuenta que el modelo base `google/canine-s` es Apache 2.0 y que los datos derivados incluyen obligaciones de atribución bajo Open Government Licence – Canada y Open Government Licence – Yukon.
- Al haberse publicado el mismo día con cero descargas y cero likes (datos del Hub), no hay evidencia de uso en producción ni validación independiente.
- La prueba de datos subraya que el daño fue fabricado: no debe asumirse la tasa del 99 % en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hythcliff/canadian-address-parser-letters
- Modelo base: https://huggingface.co/google/canine-s
- Statistics Canada, National Address Register (fuente de datos citada): no disponible como URL en la información proporcionada
- Open Database of Addresses (2021): no disponible como URL en la información proporcionada
- Open Government Licence – Canada: no disponible como URL en la información proporcionada
- Open Government Licence – Yukon: no disponible como URL en la información proporcionada
- Cita sugerida por el autor: Zhang, Juntao Simon (2026), Canadian address parser (letters), Hugging Face, https://huggingface.co/Hythcliff/canadian-address-parser-letters
