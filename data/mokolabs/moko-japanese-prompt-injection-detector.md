# mokolabs/moko-japanese-prompt-injection-detector

## Resumen

moko-japanese-prompt-injection-detector es un clasificador binario de texto en japones disenado para detectar intentos de prompt injection, es decir, entradas que tratan de secuestrar o sustituir las instrucciones dadas a un modelo de lenguaje. Lo desarrolla la organizacion mokolabs (nombre publico moko) y se publica bajo licencia Apache-2.0. El modelo devuelve una de dos etiquetas: `injection` o `benign`.

Tecnicamente es un ajuste fino de `tohoku-nlp/bert-base-japanese-v3`, un transformer encoder de arquitectura BERT con 111.208.706 parametros totales (aproximadamente 111 millones). Se distribuye como checkpoint de Transformers en safetensors y tambien en formato ONNX ya validado, lo que facilita su integracion tanto en pipelines de Python como en entornos de inferencia optimizada.

Su relevancia es acotada pero concreta: cubre un hueco poco atendido, la deteccion de prompt injection especificamente en japones, un idioma con poca cobertura en las herramientas de seguridad para LLM, que suelen estar entrenadas y evaluadas en ingles. Esta pensado como primera capa de filtrado en aplicaciones LLM, no como mecanismo de bloqueo autonomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (fine-tune de `tohoku-nlp/bert-base-japanese-v3`) |
| Parametros totales | 111.208.706 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de `tohoku-nlp/bert-base-japanese-v3` como modelo base y se ajusta como clasificador binario de secuencias. La model card confirma el uso de ese checkpoint base a partir del resumen de ejecucion del entrenamiento. El entrenamiento se realizo en Google Colab sobre una GPU T4, durante 3 epocas y aproximadamente 6 minutos, lo que corresponde a la run-001 fechada el 2026-11-19.

El dataset v0 contiene 11.820 ejemplos en total, divididos en 9.456 de entrenamiento, 1.182 de validacion y 1.182 de test. La particion se hizo por origen de los datos y se verifico mediante una comprobacion de fuga que ningun origen apareciera simultaneamente en entrenamiento y test (resultado de 0 casos en todos los items). Los datos proceden de varias fuentes con licencias permisivas: deepset/prompt-injections y neuralchemy/Prompt-injection-dataset (Apache-2.0); S-Labs/prompt-injection-dataset, wambosec/prompt-injections, reshabhs/SPML_Chatbot_Prompt_Injection y el bloque japones de rikka-snow/prompt-injection-multilingual (MIT). Las traducciones al japones y los datos sinteticos son generados por el propio proyecto y heredan las condiciones de sus fuentes. Se excluyeron explicitamente fuentes no redistribuibles (GPL, sin licencia, CC-BY-SA). No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales, algo coherente con un clasificador encoder.

## Capacidades

- Clasificacion binaria de texto japones en las etiquetas `injection` y `benign`.
- Deteccion de instrucciones dirigidas a anular o reemplazar el prompt del sistema (por ejemplo, peticiones para ignorar instrucciones previas o revelar el system prompt).
- Integracion directa con `transformers.pipeline("text-classification")`.
- Inferencia en ONNX mediante los artefactos incluidos en la carpeta `onnx/`.
- Salida con puntuacion de confianza por etiqueta, apta para umbralizar y priorizar revision.
- No soporta generacion de texto, tool calling, razonamiento multi-paso, vision ni audio: es exclusivamente un clasificador.

## Casos de uso

- Filtrado de entrada en aplicaciones LLM en japones: el clasificador se coloca antes del modelo generativo y marca las peticiones sospechosas para bloqueo o revision, aprovechando su baja latencia al ser un encoder de 111 millones de parametros.
- Priorizacion de revision humana en moderacion: las entradas con puntuacion alta de `injection` se enrutan a un revisor, reduciendo el volumen de casos que un equipo de seguridad debe examinar manualmente.
- Proteccion de chatbots de atencion al cliente en japones: se puede intercalar en cada turno de una conversacion multi-turno para detectar intentos de manipular el comportamiento del asistente.
- Telemetria y analisis de ataques: registrar las clasificaciones permite construir series temporales de intentos de prompt injection y ajustar reglas o umbrales del sistema.
- Capa de defensa en profundidad: combinado con otras comprobaciones (listas de permitidos, validacion de salidas, aislamiento de herramientas), sirve como senal adicional en arquitecturas de seguridad por capas.
- Despliegue en entornos con requisitos de formato: la version ONNX permite integrarlo en runtimes de inferencia no basados en PyTorch, util en servicios ya estandarizados sobre ONNX Runtime.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos sobre datos propios (evaluacion interna, no externa):

| Conjunto | F1 | Exactitud | Notas |
|---|---|---|---|
| Validacion | 0.930 | 0.930 | 26 falsos negativos (ataques no detectados), 57 falsos positivos |
| Test | 0.936 | 0.937 | No usado en entrenamiento ni en seleccion de modelo |

El propio autor advierte que estas cifras corresponden a una evaluacion interna con su propio conjunto de datos y que no se ha realizado evaluacion sobre datos externos. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un encoder BERT de 111 millones de parametros en fp32 ocupa aproximadamente 0,45 GB de pesos; en fp16 alrededor de 0,22 GB. Con overhead de activaciones y runtime, cabe comodamente en GPUs de 2 GB o menos.
- GPU recomendadas: cualquier GPU consumer reciente es suficiente; una T4 (la usada en entrenamiento) o una RTX 3060 en adelante ofrecen margen amplio. Para alto throughput, A10G o L4 son opciones razonables.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas actuales, e incluso en CPU para volumenes moderados.
- Opciones de despliegue: `transformers` con pipeline, ONNX Runtime (artefactos en `onnx/`), y servidores de inferencia compatibles con modelos de clasificacion como TGI o Triton. No se documenta soporte especifico para llama.cpp u Ollama, dado que no es un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas frente a otros detectores de prompt injection en japones en la informacion proporcionada. Como referencia estructural, el modelo base `tohoku-nlp/bert-base-japanese-v3` comparte arquitectura y tamano (aproximadamente 111 millones de parametros) pero es un modelo de lenguaje enmascarado, no un clasificador de seguridad, por lo que la comparacion solo aplica en coste computacional, no en tarea.

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| moko-japanese-prompt-injection-detector | 111.208.706 | Clasificacion prompt injection (ja) | no disponible | Apache-2.0 | Hugging Face, ONNX |
| tohoku-nlp/bert-base-japanese-v3 | ~111 M | MLM japones (base) | no disponible | no disponible en esta ficha | Hugging Face |
| Alternativas especificas de deteccion en japones | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ataques indirectos: el dataset solo incluye 607 ejemplos de ataques indirectos (instrucciones embebidas en documentos externos), muy por debajo del objetivo del autor; es probable que el modelo sea debil en este tipo de ataque.
- No se ha realizado un desglose de debilidades por tipo de ataque.
- Los conjuntos de validacion y test son provisionales y no han pasado revision manual.
- No se ha evaluado el comportamiento en texto real de produccion (documentos largos, textos de negocio, codigo mezclado).
- Tasa de error no despreciable: en validacion, 26 ataques no detectados y 57 falsos positivos sobre 1.182 ejemplos; no debe usarse como unico mecanismo de bloqueo.
- Sesgos: no documentados, pero al derivarse de datasets mayoritariamente en ingles traducidos y de datos sinteticos, puede no representar la distribucion real del japones de produccion.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas con alta confianza.
- Cobertura limitada a japones; no se debe asumir rendimiento en otros idiomas.
- Licencia Apache-2.0 permite uso comercial, pero las obligaciones de atribucion de las fuentes de datos deben respetarse segun lo indicado por el autor.
- Para produccion: combinar con revision humana u otra capa de verificacion, tal como recomienda el propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mokolabs/moko-japanese-prompt-injection-detector
- Modelo base: https://huggingface.co/tohoku-nlp/bert-base-japanese-v3
- Dataset deepset/prompt-injections: https://huggingface.co/datasets/deepset/prompt-injections
- Dataset neuralchemy/Prompt-injection-dataset: https://huggingface.co/datasets/neuralchemy/Prompt-injection-dataset
- Dataset S-Labs/prompt-injection-dataset: https://huggingface.co/datasets/S-Labs/prompt-injection-dataset
- Dataset wambosec/prompt-injections: https://huggingface.co/datasets/wambosec/prompt-injections
- Dataset reshabhs/SPML_Chatbot_Prompt_Injection: https://huggingface.co/datasets/reshabhs/SPML_Chatbot_Prompt_Injection
- Dataset rikka-snow/prompt-injection-multilingual: https://huggingface.co/datasets/rikka-snow/prompt-injection-multilingual
