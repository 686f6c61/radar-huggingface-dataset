# MouseWurX/Qwen3.5-4B-heretic-WickTrim-GGUF

## Resumen

Qwen3.5-4B-heretic-WickTrim-GGUF es una coleccion de builds GGUF de investigacion derivados de tvall43/Qwen3.5-4B-heretic, una variante "heretic" del Qwen3.5-4B original de Alibaba. Los publica el usuario MouseWurX dentro de su proyecto WickTrim, un metodo de cuantizacion extremadamente agresiva (en torno a 1,6 y 2 bits por peso) evaluado sobre tareas de codigo, correo, ofimatica, repositorios y web.

El modelo base es un transformer denso de aproximadamente 4.000 millones de parametros, etiquetado como "dense" en la model card, y esta pensado para generacion de texto conversacional. Lo relevante de esta publicacion no es el modelo en si, sino la evidencia practica de cuantizacion sub-2 bits con tecnicas propias (trellis codes y tipos de tensor exclusivos de Lamplight) y su comparativa frente a cuantizaciones estandar IQ2_XXS e IQ1_M.

Es importante senalar que estos ficheros no funcionan en llama.cpp estandar, LM Studio ni Ollama: usan tipos de tensor propietarios que solo lee Lamplight, el motor basado en llama.cpp del mismo autor. Se conservan como artefactos de investigacion reproducibles, no para uso diario en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (segun etiqueta "dense" de la model card; detalles internos no disponibles) |
| Parametros totales | No disponible de forma verificada (el nombre indica 4B; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ2_XXS (~2 bits/peso) e IQ1_M (~1,6 bits/peso), mas variantes "heal" y builds NARIQ / WickTrim con tipos de tensor propietarios de Lamplight |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (segun badge de la model card); el campo de licencia del repo figura como no disponible |
| Formato de pesos | GGUF (con tipos de tensor propietarios de Lamplight en la mayoria de tensores) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-4B, un transformer denso de la familia Qwen 3.5 anunciada por Alibaba el 2 de marzo de 2026. Sobre esa base, tvall43 publico el 3 de marzo de 2026 una version "heretic", termino habitual para modelos a los que se ha aplicado una ablacion o modificacion de pesos orientada a reducir el rechazo (refusal) en respuestas. No se dispone de detalles verificados sobre el procedimiento exacto de "heretic" ni sobre los datos de entrenamiento, numero de tokens, composicion del dataset o uso de RLHF/DPO.

La innovacion tecnica de esta publicacion reside en la cuantizacion. WickTrim, en su "forma trellis" temprana (2 de diciembre de 2026), produce pesos de ~2 y ~1,6 bits mediante codigos trellis y otros tipos de tensor propietarios de Lamplight. Se generaron seis ficheros: NARIQ-2-IQ2_XXS, NARIQ-1.6-IQ1_M, WICK-2-IQ2_XXS, WICK-1.6-IQ1_M, HEAL-WICK-2-IQ2_XXS y HEAL-WICK-1.6-IQ1_M. Los ficheros `.base` asocian cada build con la cuantizacion estandar de referencia (STOCK-IQ2_XXS o STOCK-IQ1_M) y se menciona un techo Q8 llamado "FRAME". Las herramientas actuales de WickTrim en GitHub escriben tipos estandar de llama.cpp; estos ficheros proceden de la forma trellis anterior y no se generaron con ellas. La evaluacion se hizo en un pod con GPU L40S sobre tareas held-out de correo, ofimatica, repositorio y web.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag "conversational").
- Razonamiento y resolucion de tareas de codigo, segun las tareas de evaluacion descritas (codigo, repo, correo, ofimatica, web).
- Ejecucion en CPU: los builds WICK-2, WICK-1.6 y NARIQ-2 cargaron y respondieron correctamente en Lamplight commit 2908ea7 (21 de diciembre de 2026) sobre CPU.
- Cuantizacion extrema a ~1,6 y ~2 bits por peso, con variantes "heal" para recuperar calidad tras la cuantizacion.
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en cuantizacion sub-2 bits: reproducir y comparar los builds NARIQ, WICK y HEAL-WICK frente a IQ2_XXS e IQ1_M usando `keep-sha256.txt` como referencia de integridad.
- Validacion de motores de inferencia: probar la compatibilidad de tipos de tensor propietarios en Lamplight y detectar regresiones de carga y generacion (solo WICK-2, WICK-1.6 y NARIQ-2 estan verificados en CPU).
- Despliegue en entornos con memoria muy limitada: con ~1,6-2 bits por peso y un modelo de 4B, el fichero cabe en hardware modesto, siempre que se ejecute con Lamplight y no con llama.cpp estandar.
- Evaluacion de calidad conversacional tras ablacion de rechazo: analizar el comportamiento de la variante "heretic" en tareas de correo y ofimatica, teniendo en cuenta las implicaciones de seguridad de un modelo con rechazo reducido.
- Prototipado offline en CPU: los builds verificados en CPU permiten pruebas sin GPU, utiles para pipelines de evaluacion automatizada en entornos sin acelerador.
- Estudio comparative de tecnicas de cuantizacion (trellis frente a IQ estandar): usar el techo Q8 "FRAME" y los ficheros `.base` para medir la degradacion por bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que los seis builds se puntuaron sobre tareas held-out de Bob (correo, ofimatica, repositorio y web), pero no incluye cifras numericas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El repo ocupa 8,9 GB en total y contiene seis GGUF, por lo que el tamano de cada fichero individual no se detalla; con ~1,6-2 bits por peso y un modelo nominal de 4B, el peso de cada build estaria en el orden de 1-2 GB, pero es una estimacion no verificada.
- GPU recomendadas: la evaluacion se realizo en un pod con NVIDIA L40S. El soporte en GPU de Lamplight no estaba probado en el momento de publicar la model card ("running on a graphics card, haven't been tested yet").
- Cabe en GPU de consumo: no confirmado; el unico caso documentado es CPU con Lamplight.
- Opciones de despliegue: exclusivamente Lamplight (https://github.com/MouseWurX/Lamplight). No compatible con llama.cpp estandar, LM Studio, Ollama ni otras aplicaciones basadas en llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Compatibilidad | Estado |
|---|---|---|---|---|---|---|
| Qwen3.5-4B-heretic-WickTrim-GGUF | ~4B (nominal, no verificado) | no disponible | ~1,6-2 bits (trellis, propietaria) | Apache-2.0 segun model card | Solo Lamplight | Builds de investigacion, 3 de 6 verificados en CPU |
| tvall43/Qwen3.5-4B-heretic | ~4B (nominal) | no disponible | Pesos del modelo base | no disponible | Motores compatibles con el formato del base | Modelo origen de esta cuantizacion |
| Qwen3.5-4B (Alibaba) | ~4B (nominal) | no disponible | Estándar | no disponible | llama.cpp, vLLM, TGI, etc. | Modelo original publicado el 2 de marzo de 2026 |
| Cuantizaciones stock IQ2_XXS / IQ1_M del base | ~4B (nominal) | no disponible | ~2 y ~1,6 bits, tipos llama.cpp | no disponible | llama.cpp y derivados | Usadas como referencia; no almacenadas en este repo |

## Limitaciones y advertencias

- Incompatibilidad critica: los ficheros no cargan en llama.cpp estandar, LM Studio ni Ollama; usan tipos de tensor propietarios de Lamplight y otras aplicaciones los rechazan o reportan un tipo de tensor desconocido.
- Solo WICK-2, WICK-1.6 y NARIQ-2 han sido verificados (en CPU, Lamplight commit 2908ea7); los otros tres ficheros (incluidas las variantes HEAL) y la ejecucion en GPU no estan probadas.
- La variante "heretic" reduce el rechazo por diseno, lo que conlleva riesgo elevado en despliegues de cara al publico y requiere filtros o politicas adicionales.
- Cuantizacion a 1,6-2 bits por peso: se espera degradacion de calidad frente al modelo sin cuantizar y al techo Q8; no hay cifras publicadas que cuantifiquen la perdida.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos, idiomas soportados y longitud de contexto: no disponibles.
- Licencia: el campo del repositorio figura como no disponible; el badge de la model card indica Apache-2.0, lo que conviene confirmar antes de un uso comercial.
- Orientacion investigadora explicita: los propios autores indican que se conservan para verificar resultados, no para uso cotidiano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MouseWurX/Qwen3.5-4B-heretic-WickTrim-GGUF
- Modelo base: https://huggingface.co/tvall43/Qwen3.5-4B-heretic
- Historial de subidas del modelo base: https://huggingface.co/tvall43/Qwen3.5-4B-heretic/commits/main
- Historial de subidas de este repo: https://huggingface.co/MouseWurX/Qwen3.5-4B-heretic-WickTrim-GGUF/commits/main
- Modelo original Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper de WickTrim: https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Paper de Lightwell: https://huggingface.co/spaces/MouseWurX/Lightwell-paper
- Codigo de WickTrim: https://github.com/MouseWurX/WickTrim
- Motor Lamplight: https://github.com/MouseWurX/Lamplight
- Perfil del autor en Hugging Face: https://huggingface.co/MouseWurX
- Anuncio de Qwen 3.5 4B: https://x.com/Alibaba_Qwen/status/2028460046510965160
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
