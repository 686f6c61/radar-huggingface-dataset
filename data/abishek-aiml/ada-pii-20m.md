# abishek-aiml/ada-pii-20m

## Resumen
ada-pii-20m es un modelo de etiquetado de secuencias (token classification) de 19,5 millones de parametros desarrollado por abishek-aiml, orientado a la deteccion de datos personales identificables (PII) en texto: numeros de telefono, Aadhaar, cuentas bancarias, tarjetas, PAN, codigos de inicio de sesion y direcciones de correo electronico. Su funcion es localizar esos datos para ocultarlos (redaccion) antes de que el texto se almacene o comparta, procesando todo en local en una CPU convencional.

El modelo deriva de google/muril-base-cased, recortado a 2 capas y a los tokens necesarios para cubrir 13 idiomas. Cubre 7 idiomas declarados como soportados (ingles, hindi, marati, tamil, urdu, canares, asames), en su propia escritura, en alfabeto latin o mixto. Con 22 MB de descarga y unos 4 ms por frase en 4 hilos, esta pensado para entornos sin GPU y para volcados masivos de chats, correos y formularios.

Su relevancia actual reside en la combinacion de tamano minimo, ejecucion en CPU y umbrales de calidad documentados publicamente sobre el conjunto de test de IndicPIIDetX (8.028 documentos sinteticos en 13 idiomas): falla el 5,7% de los numeros de telefono y Aadhaar y modifica indebidamente el 3,3% de documentos limpios. No obstante, no supera el propio umbral del autor para numeros dictados en palabras, por lo que esta declarado como apto solo para texto mecanografiado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MuRIL, google/muril-base-cased) recortado a 2 capas |
| Parametros totales | 19,5 millones (20M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX (pesos ONNX; no se indican variantes adicionales) |
| Idiomas soportados | en, hi, mr, ta, ur, kn, as (7 soportados; otros 6 evaluados sin alcanzar los umbrales) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX |
| Tamano del repositorio | 0,0 GB (descarga de 22 MB) |
| Libreria | ada-speech |
| Pipeline | token-classification |
| Modelo base | google/muril-base-cased |

## Arquitectura y entrenamiento
El modelo es un etiquetador de tokens de tipo "un etiqueta por palabra" que parte de MuRIL (Google) truncado a 2 capas y reducido el vocabulario a las piezas necesarias para los 13 idiomas evaluados. La inferencia se realiza sobre runtime ONNX, sin dependencias de GPU, con un tiempo declarado de unos 4 ms por frase en 4 hilos. Tras la salida del modelo se aplican dos reglas: una regla de recuento de digitos que exige un minimo de digitos (escritos o dictados en palabras) para etiquetar un telefono o un Aadhaar, y una regla de forma que oculta por completo un numero con patron reconocible, como 4-4-4 separados por guiones.

El entrenamiento se realizo con mensajes generados para el proyecto (redactados con ayuda de un modelo de IA) en los que todos los numeros privados eran ficticios, mezclados con frases ordinarias, y con respuestas etiquetadas generadas por ada-pii-93m como modelo maestro. No se detalla el numero de tokens ni si se emplearon tecnicas como RLHF o DPO. La evaluacion se hizo sobre la particion de test de IndicPIIDetX (8.028 documentos sinteticos, 13 idiomas, CC BY 4.0), sin entrenar con ella; la particion de practica se uso para seleccionar el modelo y definir la regla de forma.

## Capacidades
- Deteccion de numeros de telefono y de Aadhaar (12 digitos) en texto.
- Deteccion de cuentas bancarias, tarjetas, PAN, codigos de inicio de sesion y direcciones de correo electronico.
- Redaccion automatica (metodo `hide`) y devolucion de posiciones y etiquetas (metodo `find`) mediante la clase `PrivacyFilter` del paquete incluido en el repositorio.
- Procesamiento multilingue en 7 idiomas, en escritura propia, transversal o mixta: ingles, hindi, marati, tamil, urdu, canares y asames.
- Ejecucion 100% local sobre CPU con ONNX; no requiere salida a servicios externos.
- No es modelo generativo: no produce texto ni razona; clasifica etiquetas sobre tokens.
- No hay soporte de tool calling, agentes ni modo de razonamiento.
- No procesa audio ni vision; se limita a texto escrito.

## Casos de uso
- Redaccion previa al registro de chats y correos: aplicar `PrivacyFilter.hide` a cada mensaje antes de persistirlo en una base de datos o compartirlo con terceros, de modo que telefonos y Aadhaar queden sustituidos por etiquetas.
- Enmascarado en formularios y tickets de soporte: detectar numeros de telefono, PAN o cuentas bancarias en campos de texto libre para evitar su almacenamiento en claro.
- Cumplimiento de privacidad en flujos de mensajeria masiva: volcados diarios de conversaciones procesados en CPU (4 ms por frase en 4 hilos) sin coste de GPU.
- Procesado de documentos historicos y sinteticos: escaneo de lotes de datos en 7 idiomas indios con 22 MB de footprint, adecuado para entornos con GPU limitada.
- Pre-filtrado en pipelines de anonimizacion: usar el modelo como primera capa rapida y delegar en ada-pii-93m los casos dudosos o los idiomas no soportados.
- Sistemas de redaccion de correo interno: aplicar `find` para localizar las entidades y reemplazarlas manteniendo las posiciones, util en revisiones humanas posteriores.
- Deteccion de numeros olvidados en tests y datasets publicables: revisar muestras antes de subirlas para evitar filtrar telefonos o Aadhaar.
- No es adecuado para transcripciones de llamadas (numeros dictados en palabras) ni para los idiomas bengali, telugu, gujarati, odia, malayalam o punjabi dentro de los umbrales del autor.

## Benchmarks y rendimiento

La model card reporta resultados sobre la particion de test de IndicPIIDetX (CobuildX, CC BY 4.0), 8.028 documentos sinteticos en 13 idiomas. Un numero se considera fallado si al menos un digito queda visible; los numeros ya tachados no cuentan.

| Modelo (telefono y Aadhaar) | Parametros | Numeros fallados | Documentos limpios modificados |
|---|---|---|---|
| ada-pii-20m | 20M | 5,7% | 3,3% |
| Modelo abierto, 17M | 17M | 8,0% | 3,7% |
| Modelo abierto, 32M | 32M | 10,3% | 1,9% |
| Modelo abierto, 36M | 36M | 6,2% | 4,5% |
| Modelo abierto, 58M | 58M | 4,8% | 4,3% |

Rendimiento por idioma del ada-pii-20m (numeros fallados / documentos limpios modificados):

| Idioma | Numeros fallados | Limpios modificados |
|---|---|---|
| Ingles | 3,2% | 4,6% |
| Hindi | 4,9% | 4,2% |
| Marati | 4,2% | 3,8% |
| Tamil | 3,2% | 0,0% |
| Urdu | 3,9% | 2,6% |
| Canares | 4,3% | 4,7% |
| Asames | 4,0% | 0,0% |

Comparativa de la familia:

| Modelo | Descarga | ms por frase | Numeros fallados | Numeros dictados fallados (tamil e ingles) | Idiomas dentro de umbrales |
|---|---|---|---|---|---|
| ada-pii-20m | 22 MB | 4 ms | 5,7% | 11,7% | 7 de 13 |
| ada-pii-34m | 37 MB | 7 ms | 2,8% | 8,7% | 12 de 13 |
| ada-pii-55m | 60 MB | 13 ms | 3,4% | 8,1% | 11 de 13 |
| ada-pii-93m | 99 MB | 18 ms | 2,1% | 6,3% | 13 de 13 |

Prueba de numeros dictados (solo tamil e ingles, 554 frases leidas por voz sintetica y transcritas): 11,7% de numeros dictados fallados (el limite del autor es 8%, por lo que no pasa). En la misma prueba, sobre 694 frases mecanografiadas y 800 limpias, falla 1,1% de los numeros mecanografiados y modifica indebidamente 1,5% de las frases limpias.

## Requisitos de hardware
- Pesos ONNX de 22 MB: cabe en CPU sin GPU; requiere `onnxruntime`, `tokenizers<1`, `numpy` y `huggingface_hub`.
- 4 ms por frase en 4 hilos, segun la model card; no se indica consumo de memoria RAM, aunque por tamano es inferior a 1 GB en la mayoria de despliegues.
- No requiere GPU para funcionar; puede ejecutarse en contenedores sin acelerador.
- Opciones de despliegue: runtime ONNX directamente en Python mediante la clase `PrivacyFilter` del repositorio; no se documenta integracion con vLLM, TGI, Ollama ni llama.cpp.
- Throughput estimado derivado de la cifra del autor: aproximadamente 250 frases por segundo en 4 hilos en condiciones descritas por el autor, sin datos de hardware especifico.

## Comparativa con modelos similares

| Modelo | Parametros | Descarga | Numeros fallados | Documentos limpios modificados | Licencia |
|---|---|---|---|---|---|
| ada-pii-20m | 20M | 22 MB | 5,7% | 3,3% | CC BY 4.0 |
| ada-pii-34m | 34M (aprox., no indicado) | 37 MB | 2,8% | no disponible | CC BY 4.0 (familia) |
| ada-pii-93m | 93M (aprox., no indicado) | 99 MB | 2,1% | no disponible | CC BY 4.0 (familia) |
| Modelos abiertos comparados (17M-58M) | 17M-58M | no disponible | 4,8%-10,3% | 1,9%-4,5% | no disponible |

Los modelos abiertos de referencia no se identifican por nombre en la model card; solo se indican tamanos y metricas. No hay datos de MMLU, HumanEval, GSM8K u otros benchmarks de razonamiento general, dado que el modelo no es un modelo de lenguaje general.

## Limitaciones y advertencias
- Riesgo de alucinacion en el sentido de falsos positivos y falsos negativos: el 3,3% de documentos limpios se modifican indebidamente y el 5,7% de numeros no se detectan.
- Excluidos como idiomas soportados por superar sus umbrales (mas del 5% de fallos o mas del 5% de documentos limpios modificados): bengali (6,2%), telugu (5,5%), gujarati (10,8%), odia (7,0%), malayalam (10,4%) y punjabi (7,5%).
- Tamano de muestra por idioma bajo (40 a 143 documentos limpios por idioma), por lo que diferencias pequenas entre idiomas no son significativas.
- No apto para numeros dictados en palabras (11,7% de fallos frente al limite del 8%): la model card recomienda ada-pii-93m para transcripciones de llamadas.
- La longitud de contexto no esta documentada; la evaluacion es por frase.
- Licencia CC BY 4.0: permite uso comercial con atribucion obligatoria; no se especifican restricciones adicionales en la informacion disponible.
- Entrenado con datos sinteticos generados con ayuda de IA y etiquetas del modelo maestro ada-pii-93m: los sesgos de dominio (documentos sinteticos de 13 idiomas, contexto indio) pueden no transferir a otros registros o paises.
- No se documentan sesgos demograficos ni linguisticos mas alla de las metricas por idioma.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopcion publica.

## Enlaces
- Hugging Face: https://huggingface.co/abishek-aiml/ada-pii-20m
- Perfil del autor: https://huggingface.co/abishek-aiml
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Dataset de evaluacion IndicPIIDetX: https://huggingface.co/datasets/CobuildX-AI/IndicPIIDetX
- Dataset de resultados del benchmark: https://huggingface.co/datasets/abishek-aiml/ada-pii-bench
- Modelo hermano ada-pii-34m: https://huggingface.co/abishek-aiml/ada-pii-34m
- Modelo hermano ada-pii-55m: https://huggingface.co/abishek-aiml/ada-pii-55m
- Modelo hermano ada-pii-93m: https://huggingface.co/abishek-aiml/ada-pii-93m
- Modelo base google/muril-base-cased: https://huggingface.co/google/muril-base-cased
- Dataset de entrenamiento citado (enlace truncado en la model card): https://huggingface
