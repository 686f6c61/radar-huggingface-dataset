# CordwainerSmith/GolemPII-v2-base

## Resumen

GolemPII-v2-base es un clasificador de tokens (token classification) especializado en la deteccion de informacion personal identificable (PII) en texto en hebreo, incluyendo hebreo mezclado con ingles tal y como aparece en sistemas empresariales: correos electronicos, tickets de soporte, chats, registros clave-valor, JSON y logs. Lo desarrolla CordwainerSmith (autor individual, liranbaba.dev) y se publica bajo licencia MIT, lo que permite uso comercial sin restricciones adicionales.

El modelo se construye sobre `FacebookAI/xlm-roberta-base`, un encoder transformer de 277 millones de parametros, afinado para etiquetado BIO con 15 etiquetas que cubren nombres, documentos de identidad, datos financieros, contacto, direccion y fechas. Sustituye a la version anterior GolemPII-v1 y forma parte de una familia de tres tamanos (tiny de 45M, small de 125M y base de 277M) pensada para distintos compromisos entre precision y velocidad.

Su relevancia actual radica en que la mayoria de soluciones de deteccion de PII estan optimizadas para ingles, mientras que el hebreo presenta retos especificos (escritura de derecha a izquierda, morfologia rica, mezcla frecuente con terminos en ingles). GolemPII-v2-base ofrece un F1 a nivel de entidad de 0,924 en el benchmark REDACT PII en hebreo, con un recall especialmente alto (0,983), lo que resulta critico en tareas de redaccion y cumplimiento normativo donde los falsos negativos son costosos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base), token classification con etiquetado BIO |
| Parametros totales | 277.476.895 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (ventana estandar de XLM-RoBERTa); el pipeline admite textos mas largos con `stride=128` |
| Tipos de cuantizacion | no disponible (no se documentan variantes cuantizadas oficiales) |
| Idiomas soportados | Hebreo (he), con ingles embebido en texto hebreo |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `FacebookAI/xlm-roberta-base`, un encoder transformer multilingue basado en RoBERTa con 277 millones de parametros. La cabeza de clasificacion de tokens produce 15 etiquetas agrupadas en cinco categorias: persona (`FIRST_NAME`, `LAST_NAME`), documentos de identidad (`ID_NUM`, `PASSPORT_NUM`, `DRIVER_LICENSE_NUM`), financiero (`BANK_ACCOUNT_NUM`, `IBAN`, `CC_NUM`, `CC_PROVIDER`), contacto (`PHONE_NUM`, `EMAIL`), direccion (`STREET`, `CITY`, `POSTAL_CODE`) y otros (`DATE`). Se emplea esquema BIO y se etiquetan tambien numeros de tarjeta enmascarados con el formato `**** **** **** 1234`.

La model card no detalla el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en un modelo discriminativo de este tipo). La evaluacion se realizo sobre la mitad reservada (held-out) del benchmark REDACT PII en hebreo y sobre el corpus NEMO para nombres de persona, con codigo de evaluacion publicado en el repositorio. No se documentan innovaciones arquitectonicas mas alla del fine-tuning estandar de un encoder preentrenado.

## Capacidades

- Deteccion de entidades PII en hebreo: nombres, apellidos, documentos de identidad, pasaporte, permiso de conducir, cuentas bancarias, IBAN, tarjetas de credito y su proveedor, telefonos, correo electronico, calle, ciudad, codigo postal y fechas.
- Manejo de texto mixto hebreo-ingles, habitual en correos, tickets y logs de sistemas empresariales.
- Procesamiento de textos largos mediante el pipeline de transformers con `aggregation_strategy="simple"` y `stride=128`, que permite cubrir documentos de mas de 512 tokens.
- Reconocimiento de numeros de tarjeta enmascarados (`**** **** **** 1234`) como `CC_NUM`.
- No etiqueta organizaciones, cargos, paises ni numeros de referencia (pedido, ticket, empleado), lo que reduce falsos positivos en esos contextos.
- Capacidad de redaccion (redaction) de PII mediante post-procesado de los spans devueltos.
- No dispone de generacion de texto, razonamiento, codigo ni tool calling: es un modelo puramente discriminativo.

## Casos de uso

- Redaccion automatica de PII en logs y trazas de aplicaciones: el modelo identifica correos, telefonos, IBAN y tarjetas en lineas de log en hebreo (incluyendo mensajes de error y payloads JSON) para enmascararlos antes de enviarlos a sistemas de observabilidad o analitica.
- Cumplimiento de proteccion de datos (GDPR y normativa israeli): integrado en pipelines de preprocesado, permite detectar y anonimizar datos personales en documentos antes de su almacenamiento o comparticion con terceros, con un recall de 0,983 a nivel de entidad que minimiza fugas.
- Atencion al cliente: procesamiento de tickets y conversaciones multilingues (hebreo con terminos en ingles) para extraer y enmascarar datos sensibles antes de que se envien a sistemas de ticketing o a modelos generativos externos.
- Enmascarado en correos electronicos corporativos: deteccion de nombres, direcciones, telefonos y datos financieros en cuerpos de correo y firmas, con el objetivo de cumplir politicas internas de retencion y minimizacion de datos.
- Preprocesado para entrenamiento de modelos: limpieza de datasets en hebreo para eliminar PII antes de usarlos en fine-tuning de modelos generativos, reduciendo el riesgo de memorizacion de datos personales.
- Analisis de documentos financieros: extraccion y etiquetado de IBAN, cuentas bancarias y tarjetas en extractos y registros contables en hebreo para auditoria o anonimizacion.
- Anonimizacion en entornos sanitarios o legales: deteccion de nombres y fechas en expedientes o transcripciones en hebreo antes de su uso en investigacion o comparticion con terceros.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Dataset | Metrica | Precision | Recall | F1 |
|---|---|---|---|---|
| REDACT PII Benchmark (hebreo, mitad held-out) | Caracter | 0,886 | 0,951 | 0,917 |
| REDACT PII Benchmark (hebreo, mitad held-out) | Entidad | 0,872 | 0,983 | 0,924 |
| NEMO corpus (nombres de persona) | Entidad (person) | 0,853 | 0,925 | 0,887 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB (277M parametros). En fp16: alrededor de 0,55 GB. En int8: unos 0,28 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM. Funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin problema; el cuello de botella es el throughput, no la memoria.
- Cabe holgadamente en GPUs de consumo e incluso en CPU para volumenes moderados.
- Opciones de despliegue: pipeline de `transformers`, `vLLM` no aplica (no es generativo), `TGI` con soporte de token-classification, `ONNX Runtime`, `TorchScript` y exportacion a `llama.cpp` no aplicable. Para CPU, `transformers` con `torch` en modo inferencia es suficiente.
- Latencia y throughput: no se publican cifras concretas. El autor indica que la variante tiny es aproximadamente cinco veces mas rapida que base; se puede esperar un throughput del orden de cientos a miles de documentos cortos por segundo en una GPU moderna, pero no hay datos oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 (entidad) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GolemPII-v2-base | 277M | 512 tokens | 0,924 (REDACT hebreo) | MIT | Hugging Face |
| GolemPII-v2-small | 125M | 512 tokens | no disponible | MIT | Hugging Face |
| GolemPII-v2-tiny | 45M | 512 tokens | no disponible | MIT | Hugging Face |
| GolemPII-v1 | no disponible | 512 tokens | no disponible | MIT | Hugging Face (sustituido) |

No se dispone de datos publicos de benchmarks de otros detectores de PII en hebreo comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente para hebreo (con ingles embebido); su rendimiento en otros idiomas no esta garantizado y probablemente sea deficiente.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y falsos negativos: la precision a nivel de entidad es 0,872, por lo que aproximadamente un 13% de las entidades detectadas pueden ser incorrectas.
- No etiqueta organizaciones, cargos, paises ni numeros de referencia; si el caso de uso requiere esas categorias, hay que complementar con otro modelo.
- La ventana de 512 tokens exige usar `stride` en el pipeline para documentos largos; un mal uso puede provocar perdida de entidades en los bordes de los fragmentos.
- La licencia MIT permite uso comercial sin restricciones, pero el autor no ofrece garantias ni soporte; la responsabilidad del cumplimiento normativo recae en el integrador.
- No se documentan sesgos especificos, pero al ser un fine-tuning sobre XLM-RoBERTa hereda los sesgos del corpus de preentrenamiento multilingue.
- El modelo tiene muy pocas descargas (92) y likes (0), lo que sugiere una adopcion limitada y poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CordwainerSmith/GolemPII-v2-base
- Demo en Spaces: https://huggingface.co/spaces/CordwainerSmith/GolemPII-v2-demo
- Blog del autor: https://liranbaba.dev/blog/agent-built-hebrew-pii-model/
- Repositorio GitHub: https://github.com/cordwainersmith/golempii
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Benchmark REDACT PII: https://huggingface.co/datasets/guneeshv/REDACT-PII-Benchmark
- Corpus NEMO: https://huggingface.co/datasets/imvladikon/nemo_corpus
- Codigo de evaluacion: https://huggingface.co/CordwainerSmith/GolemPII-v2-base/tree/main/evaluation
- Licencia: https://huggingface.co/CordwainerSmith/GolemPII-v2-base/blob/main/LICENSE
