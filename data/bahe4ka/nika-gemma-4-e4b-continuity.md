# BAHE4KA/Nika-Gemma-4-E4B-Continuity

## Resumen

Nika-Gemma-4-E4B-Continuity es un adaptador LoRA en ruso publicado por el usuario BAHE4KA sobre la base Huihui-gemma-4-E4B-it-abliterated, que a su vez deriva de Google Gemma 4 E4B IT. El adaptador define un personaje conversacional femenino llamado Nika, orientado a roleplay y conversacion multi-turno en ruso, con un tono ligeramente sarcastico y capacidad de proponer temas propios. No es un modelo completo: requiere descargar los pesos base y aplicar el adaptador mediante PEFT.

El adaptador contiene 9.076.736 parametros entrenados mediante QLoRA sobre una Tesla T4 en Colab, a partir de un corpus de 96 dialogos de autoria propia. El repositorio pesa 0,0 GB (solo el adaptador y el archivo de persona), con licencia Apache 2.0 y etiqueta de idioma exclusivamente ruso. La relevancia actual es limitada: se trata de un experimento de personificacion pequeno, sin benchmarks publicados ni descargas, pero ilustra el flujo tipico de especializacion de un modelo abliterated para roleplay mediante LoRA.

La arquitectura subyacente es la de Gemma 4 E4B IT en su variante multimodal (la model card usa AutoModelForImageTextToText), aunque el adaptador se centra en generacion de texto conversacional. El contexto, el numero total de parametros y los detalles de entrenamiento del modelo base no se detallan en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer multimodal Gemma 4 E4B IT (variante abliterated de huihui-ai) |
| Parametros totales | no disponible (el adaptador tiene 9.076.736 parametros entrenados) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantizacion (bitsandbytes) segun el ejemplo de la model card; otras no documentadas |
| Idiomas soportados | ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Huihui-gemma-4-E4B-it-abliterated (revision 03ce1f3a982b544afb03878ce80e7f042bcdc172), una version del modelo Google Gemma 4 E4B IT modificada por el equipo huihui-ai para eliminar rechazos (abliteration). La model card emplea AutoProcessor y AutoModelForImageTextToText, lo que indica que la base es un modelo multimodal texto-imagen; el adaptador, sin embargo, se entrena y evalua solo para texto conversacional en ruso.

El entrenamiento se realizo con QLoRA en una Tesla T4 (Colab), con un corpus de 96 dialogos de autoria propia y un total de 9.076.736 parametros entrenados. No se especifican el numero de tokens, la composicion exacta del dataset, ni si hubo RLHF o DPO. La innovacion principal es la definicion de un personaje mediante un archivo persona.txt que se inyecta como mensaje de sistema, junto con el uso de la etiqueta de fin de turno <turn|> como token de parada adicional en la generacion.

## Capacidades

- Generacion de texto conversacional en ruso con un personaje definido (Nika), incluyendo genero femenino consistente.
- Roleplay y mantenimiento de persona a lo largo de conversaciones multi-turno.
- Memoria de nombres tras cambios de tema, segun las pruebas del autor.
- Distincion entre eventos reales y ficcion dentro de la conversacion (segun la model card).
- Proposicion activa de temas de conversacion y discusion sobre detalles.
- Soporte de plantilla de chat con opcion enable_thinking=False (etiquetas think desactivables).
- No se documentan tool calling, function calling, agentes ni capacidades multimodales efectivas en el adaptador.

## Casos de uso

- Roleplay conversacional en ruso: el adaptador esta disenado para encarnar a Nika; se usaria cargando la base, aplicando el LoRA e inyectando persona.txt como system prompt para mantener el tono y el genero.
- Prototipos de chatbots con personalidad: util para experimentar con personajes definidos por archivo de persona sin reentrenar el modelo completo, gracias al bajo coste del adaptador (9M parametros).
- Investigacion sobre abliteration y roleplay: permite estudiar como un adaptador pequeno modifica el comportamiento de un modelo base sin censura en dominios conversacionales.
- Evaluacion de consistencia de personaje: sirve como banco de pruebas para medir memoria de nombres y coherencia tras cambios de tema en dialogos cortos en ruso.
- Generacion de dialogos sinteticos en ruso: podria emplearse para producir conversaciones de estilo coloquial con un personaje concreto, siempre con revision humana.
- Demostraciones educativas de QLoRA: el flujo completo (base 4-bit NF4, PEFT, plantilla de chat) es reproducible en una T4, lo que lo hace adecuado para talleres sobre fine-tuning eficiente.
- Asistente de escritura creativa en ruso: para generar intercambios de dialogo con una voz definida en guiones o ficcion, dado el enfasis del adaptador en tono y personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe pruebas cualitativas en escenarios de control: uso consistente del genero femenino, memoria de nombres tras cambios de tema y separacion entre ficcion y realidad, con fallos ocasionales (cede demasiado rapido al interlocutor, anade suposiciones y comete errores en calculo simple). La evaluacion se realizo sobre dialogos cortos en ruso.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el ejemplo de la model card usa cuantizacion 4-bit NF4 con device_map en una sola GPU, lo que sugiere que cabe en GPUs de gama media.
- GPU recomendadas: Tesla T4 (usada para el entrenamiento y valida para inferencia 4-bit); GPUs consumer con al menos 8-12 GB de VRAM son candidatas razonables, aunque no se confirma.
- Cabe en GPU consumer: probablemente si, en 4-bit, dado el tamano E4B de la base; no confirmado por el autor.
- Opciones de despliegue: transformers + peft + bitsandbytes (flujo documentado); vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nika-Gemma-4-E4B-Continuity | Adaptador de 9.076.736 parametros sobre Gemma 4 E4B | no disponible | Roleplay en ruso | Apache 2.0 | Hugging Face, 0 descargas |
| Huihui-gemma-4-E4B-it-abliterated | Base Gemma 4 E4B | no disponible | Modelo general sin rechazos | no disponible en la informacion | Hugging Face |
| Google Gemma 4 E4B IT | Gemma 4 E4B | no disponible | Modelo general multimodal | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador solo funciona junto con los pesos base en la revision exacta indicada; otras revisiones pueden romper la compatibilidad.
- Idioma limitado al ruso; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Evaluacion cualitativa sobre dialogos cortos unicamente; sin benchmarks estandar.
- El autor reporta que el personaje a veces cede demasiado rapido, anade suposiciones no solicitadas y falla en calculo simple.
- Riesgo de alucinacion inherente a los modelos generativos, agravado por el uso de una base abliterated sin rechazos.
- La base abliterated elimina mecanismos de rechazo, lo que aumenta el riesgo de contenido inapropiado en produccion.
- Sin datos sobre sesgos; el corpus de entrenamiento es muy pequeno (96 dialogos), lo que limita la generalizacion.
- Uso comercial permitido por Apache 2.0, pero conviene revisar el archivo LICENSE del repositorio y la licencia de la base, no detallada aqui.
- Sin descargas ni likes: no hay evidencia de uso en produccion ni de validacion por terceros.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/BAHE4KA/Nika-Gemma-4-E4B-Continuity
- Modelo base: https://huggingface.co/huihui-ai/Huihui-gemma-4-E4B-it-abliterated
- Modelo original: https://huggingface.co/google/gemma-4-E4B-it
