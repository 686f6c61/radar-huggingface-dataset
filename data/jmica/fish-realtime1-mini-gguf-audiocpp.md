# Jmica/Fish-Realtime1-Mini-GGUF-audiocpp

## Resumen

Fish Realtime1-Mini es un modelo de lenguaje y audio en tiempo real desarrollado por Fish Audio, orientado a la deteccion automatica de turno de palabra (ATD) y la generacion de respuestas de texto a partir de entrada hablada. Esta ficha cubre la conversion comunitaria a formato GGUF realizada por Jmica para su uso con la libreria audio.cpp, que permite ejecutar el modelo en entornos de inferencia locales con soporte CUDA y CPU.

El paquete se distribuye en dos ficheros independientes: un modelo ATD (6,38 GB en cuantizacion Q8_0) que detecta voz, interrupciones y finales de turno cada 320 ms a partir del audio del usuario y el estado de reproduccion del asistente, y un modelo Thinker (38,67 GB en Q8_0) que recibe entrada hablada y genera una respuesta textual. La respuesta hablada requiere un modelo de texto a voz separado.

El modelo base cuenta con aproximadamente 4.860 millones de parametros segun los metadatos del Hub. Su relevancia radica en que habilita pipelines de conversacion por voz de baja latencia completamente locales, con deteccion de turno integrada, algo poco comun en modelos open source de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje de audio (audio-language model) con modulo ATD y modulo Thinker; arquitectura interna no disponible |
| Parametros totales | 4.864.492.416 (~4,86 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unica cuantizacion publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Fish Audio Community License v1.1 |
| Formato de pesos | GGUF (audio.cpp) |

## Arquitectura y entrenamiento

El modelo se compone de dos submodelos que se ejecutan de forma independiente: ATD (automatic turn detection), que analiza el audio del usuario y el estado de reproduccion del asistente para decidir cuando responder, y Thinker, que procesa la entrada hablada y produce texto. El modulo ATD evalua el estado cada 320 ms, lo que permite detectar habla, interrupciones y finales de turno con granularidad subsegundo.

No se dispone de informacion sobre la arquitectura interna (transformer, MoE, SSM o hibrida), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas mas alla de la deteccion de turno integrada y el diseno en dos modulos. Los ficheros GGUF incluyen la configuracion del modelo, la especificacion de audio.cpp, la licencia y el aviso legal; el fichero Thinker incluye ademas su tokenizer.

## Capacidades

- Deteccion automatica de turno de palabra (ATD) cada 320 ms sobre audio del usuario y estado de reproduccion del asistente.
- Deteccion de habla, interrupciones y finales de turno.
- Comprension de entrada hablada y generacion de respuestas textuales (modulo Thinker).
- Generacion de texto a partir de audio (speech-to-text con respuesta generativa).
- Ejecucion local en CUDA y CPU mediante audio.cpp.
- No se documentan capacidades de tool calling, agentes, vision ni multilingues.
- La salida de voz requiere un modelo TTS externo, no incluido.

## Casos de uso

- Asistentes de voz en tiempo real: el modulo ATD decide cuando el asistente debe responder y cuando el usuario ha terminado de hablar, permitiendo conversaciones naturales con deteccion de interrupciones cada 320 ms.
- Atencion al cliente telefonica automatizada: Thinker transcribe y genera respuestas textuales a partir de la voz del cliente, que luego se sintetizan con un TTS separado para completar el ciclo de voz.
- Pipelines de transcripcion con respuesta generativa: en entornos donde se necesita convertir audio en texto y generar una respuesta contextual sin depender de la nube.
- Sistemas de dictado inteligente: el modulo Thinker puede transformar entrada hablada en texto estructurado o resumido para aplicaciones de productividad.
- Integracion en agentes conversacionales locales: al ejecutarse via audio.cpp en CUDA o CPU, puede embeberse en aplicaciones de escritorio o edge con requisitos de privacidad.
- Prototipado de interfaces de voz: util para desarrolladores que quieren validar flujos de conversacion por voz antes de pasar a modelos propietarios o de mayor escala.
- Investigacion en deteccion de turno: el modulo ATD aislado (6,38 GB) sirve para evaluar y comparar algoritmos de turn-taking en conversaciones habladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card reporta unicamente comprobaciones de referencia:

| Comprobacion | Resultado |
|---|---|
| ATD: etiquetas de referencia coincidentes | 159 de 159 en CUDA y CPU Windows |
| Thinker: transcripcion de referencia | Reproducida en CUDA |
| Thinker: predicciones de siguiente token | 40 de 41 con tokens de referencia como contexto |

Estas comprobaciones cubren solo los ejemplos probados y no constituyen una evaluacion exhaustiva.

## Requisitos de hardware

- VRAM estimada para ATD Q8_0: aproximadamente 6,4 GB (tamano del fichero, mas overhead de inferencia).
- VRAM estimada para Thinker Q8_0: aproximadamente 38,7 GB (tamano del fichero, mas overhead de inferencia).
- GPU recomendadas para Thinker: A100 80 GB, H100 80 GB o configuraciones multi-GPU; una RTX 4090 (24 GB) no es suficiente para la cuantizacion Q8_0 publicada.
- GPU recomendadas para ATD: RTX 4090, RTX 3090 o cualquier GPU con 8 GB o mas de VRAM.
- Ejecucion en CPU: verificada en Windows CPU para ATD; el rendimiento en CPU para Thinker no esta documentado.
- Opciones de despliegue: audio.cpp con los loaders nativos de Fish Realtime (se requiere el build del PR #1696 para revision). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la unica referencia temporal es la evaluacion del ATD cada 320 ms.

## Comparativa con modelos similares

No se dispone de datos suficientes para establecer una comparativa fiable con modelos alternativos de la misma categoria. No hay informacion sobre benchmarks, contexto ni rendimiento de modelos comparables en la documentacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Fish Realtime1-Mini (este) | ~4,86 mil millones | no disponible | Fish Audio Community License v1.1 | GGUF | ATD + Thinker, audio.cpp |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados.
- Riesgo de alucinacion: no evaluado en la documentacion proporcionada; el Thinker genera texto libre a partir de audio, por lo que cabe esperar riesgo de errores de transcripcion o respuestas imprecisas.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles.
- Restricciones de licencia: la Fish Audio Community License v1.1 regula el uso comercial y los servicios alojados (seccion III) y los requisitos de uso y redistribucion (seccion IV). Es obligatorio conservar la licencia y el fichero NOTICE junto a los GGUF.
- Dependencia de audio.cpp: requiere un build con los loaders nativos de Fish Realtime; la implementacion esta en revision (PR #1696) y es experimental.
- La salida de voz no esta incluida: se necesita un modelo TTS separado para respuestas habladas.
- Las comprobaciones de referencia son limitadas (159 etiquetas ATD y 40/41 predicciones Thinker) y no garantizan el comportamiento en produccion.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria extensa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Jmica/Fish-Realtime1-Mini-GGUF-audiocpp
- Modelo base ATD: https://huggingface.co/fishaudio/realtime1-mini-atd
- Modelo base Thinker: https://huggingface.co/fishaudio/realtime1-mini-thinker
- PR de audio.cpp: https://github.com/0xShug0/audio.cpp/pull/1696
- Fichero ATD Q8_0: https://huggingface.co/Jmica/Fish-Realtime1-Mini-GGUF-audiocpp/resolve/main/Fish-Realtime1-Mini-ATD-Q8_0.gguf
- Fichero Thinker Q8_0: https://huggingface.co/Jmica/Fish-Realtime1-Mini-GGUF-audiocpp/resolve/main/Fish-Realtime1-Mini-Thinker-Q8_0.gguf
- Licencia: https://huggingface.co/Jmica/Fish-Realtime1-Mini-GGUF-audiocpp/blob/main/LICENSE
- Aviso legal: https://huggingface.co/Jmica/Fish-Realtime1-Mini-GGUF-audiocpp/blob/main/NOTICE
