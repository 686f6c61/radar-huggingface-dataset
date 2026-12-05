# Maryam033/bert-privacy-detector

## Resumen

bert-privacy-detector es un clasificador binario de texto basado en un encoder BERT, desarrollado por Maryam Zubair Ahmed (Universidad de Gwadar) y publicado en Hugging Face. Su tarea es determinar si un mensaje corto contiene informacion personal sensible (numeros de telefono, CNIC/identificadores, direcciones, correos, IBAN, contrasenas, OTP, tarjetas, pasaportes o fechas de nacimiento) frente a texto no sensible. La motivacion practica es la proteccion de la privacidad en aplicaciones de mensajeria: avisar al usuario antes de que envie datos personales.

El modelo parte de google-bert/bert-base-multilingual-cased, un transformer encoder-only de 177,8 millones de parametros, y se ajusta como clasificacion de secuencia binaria (etiqueta 0 = no sensible, etiqueta 1 = sensible). Esta orientado a mensajes cortos en urdu, ingles y roman urdu, con una longitud maxima de 128 tokens. El repositorio ocupa 1,0 GB y los pesos se distribuyen en safetensors.

Es relevante por su enfoque bilingue poco habitual (urdu/roman urdu junto a ingles) en una tarea de privacidad, y por su licencia Apache 2.0, que permite uso comercial. No obstante, se trata de un modelo pequeno, con un dataset en buena parte sintetico y sin metricas de evaluacion publicadas, por lo que debe considerarse un componente auxiliar y no un sistema completo de prevencion de fuga de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (BERT multilingue, base) |
| Parametros totales | 177.854.978 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (maximo de entrenamiento; el texto mas largo se trunca) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision completa; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | Urdu (ur), ingles (en) y roman urdu (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un BERT base multilingue (encoder-only, 12 capas, atencion bidireccional, vocabulario multilingue con casing preservado) al que se le anade una cabeza de clasificacion de secuencia para dos clases. El ajuste fino se realizo con Hugging Face Transformers y PyTorch sobre una longitud maxima de 128 tokens, 3 epocas, learning rate 2e-5 y batch size 16, con una particion estratificada 80/10/10 (train/validacion/test).

Los datos de entrenamiento combinan tres fuentes: un corpus NER de urdu en formato CoNLL (una frase se etiqueta como sensible si contiene etiquetas de persona o localizacion, configurable mediante SENSITIVE_TAGS), un conjunto sintetico bilingue (urdu, ingles y roman urdu) generado por plantillas que cubren telefonos, CNIC, correo, direccion, cuenta bancaria/IBAN, contrasena, OTP, tarjeta, pasaporte y fecha de nacimiento, y datos propios del autor. Las plantillas sinteticas se reparten entre train, validacion y test. No se documenta el numero total de tokens de entrenamiento ni si hubo RLHF/DPO (no aplica en un clasificador de este tipo).

## Capacidades

- Clasificacion binaria de texto: distingue mensajes con informacion personal sensible de mensajes no sensibles.
- Deteccion de categorias concretas de datos personales: numeros de telefono, CNIC/identificadores, correos, direcciones, cuentas bancarias/IBAN, contrasenas, OTP, tarjetas, pasaportes y fechas de nacimiento (segun la descripcion del dataset sintetico).
- Cobertura multilingue limitada a urdu, ingles y roman urdu.
- Funciona sobre mensajes cortos (hasta 128 tokens), idoneo para chats y formularios.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking ni de capacidades de vision o audio.
- No es un modelo generativo: no produce texto, solo una etiqueta y su probabilidad.

## Casos de uso

- Aviso en tiempo real en apps de mensajeria: antes de enviar un mensaje, el clasificador puntua el texto y muestra una advertencia si detecta datos personales; su latencia baja y su tamano reducido permiten ejecutarlo en el dispositivo o en un servicio ligero.
- Filtro previo en formularios y chats de soporte: interceptar campos donde el usuario pega un telefono, CNIC o IBAN antes de que llegue al backend, reduciendo la exposicion de datos en logs.
- Moderacion y cumplimiento en centros de contacto: marcar conversaciones que contienen identificadores personales para su redaccion o anonimizacion antes del almacenamiento.
- Deteccion de fugas en correos y tickets internos: pasada rapida sobre mensajes de empleados para localizar contrasenas, OTP o numeros de tarjeta enviados por error.
- Investigacion en PLN multilingue: modelo de referencia para experimentos de clasificacion de privacidad en urdu y roman urdu, idiomas con pocos recursos en esta tarea.
- Prototipado de sistemas DLP: como primera capa de un pipeline de prevencion de perdida de datos, combinado con reglas y modelos mayores para reducir falsos negativos.
- Demo interactiva: la app Streamlit incluida permite probar el clasificador con ejemplos bilingues sin infraestructura adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una tabla de Accuracy, Precision, Recall y F1 con valores de plantilla (XX.XX) sin rellenar, por lo que no existen metricas verificables del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7-1,0 GB en FP32 (177,9 M de parametros) y alrededor de 0,4 GB en FP16/INT8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; T4, RTX 3060/4090, A100 o H100 son mas que suficientes y quedan sobredimensionadas.
- Cabe en GPU de consumo y tambien en CPU para cargas moderadas; el cuello de botella sera la latencia, no la memoria.
- Opciones de despliegue: transformers (PyTorch), Text Embeddings Inference (el tag text-embeddings-inference indica compatibilidad), endpoints compatibles de Hugging Face, y exportacion a ONNX para inferencia en CPU.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo se espera un throughput alto en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maryam033/bert-privacy-detector | 177,9 M | 128 tokens | Clasificacion de privacidad bilingue (ur/en) | Apache 2.0 | Hugging Face |
| google-bert/bert-base-multilingual-cased | 177,9 M | 512 tokens | Modelo base multilingue (sin ajuste de privacidad) | Apache 2.0 | Hugging Face |
| Modelos PII/NER genericos (p. ej. basados en spaCy o Presidio) | variable | variable | Deteccion de entidades personales | variable | variable |

La comparacion con alternativas especificas de deteccion de PII en urdu no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Las etiquetas derivadas de NER son un proxy debil de sensibilidad: pueden marcar como sensibles frases con nombres o lugares sin datos personales reales.
- La parte sintetica del dataset es basada en plantillas, por lo que su puntuacion de test es optimista; el autor recomienda tomar como referencia el conjunto de test real.
- Dataset limitado: puede no detectar formatos poco habituales de datos personales (variantes de numeros, identificadores regionales, ofuscaciones).
- Entrenado para mensajes cortos; el texto se trunca a 128 tokens, de modo que datos personales situados mas alla de ese limite no se evaluan.
- Cobertura linguistica restringida a urdu, ingles y roman urdu; el rendimiento en otros idiomas no esta documentado y se espera degradado.
- No sustituye a un sistema completo de prevencion de perdida de datos (DLP); debe usarse como capa auxiliar.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y falsos negativos en la clasificacion.
- No se documentan sesgos especificos; la naturaleza sintetica y de plantillas del dataset puede introducir sesgos de distribucion.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero el autor no ofrece garantias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maryam033/bert-privacy-detector
- Modelo base: https://huggingface.co/bert-base-multilingual-cased
- Demo Streamlit: https://Privacy_Sensitive_Detection.app (enlace tal como figura en la model card; puede no ser valido)
- Repositorio del proyecto (notebook, app y dataset): estructura descrita en la model card, sin URL publica disponible
- Paper o publicacion tecnica: no disponible
