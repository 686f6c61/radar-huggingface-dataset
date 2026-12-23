# litert-community/sarashina2.2-0.5b-instruct-v0.1

## Resumen

sarashina2.2-0.5b-instruct-v0.1 es un modelo de lenguaje de 0,5 mil millones de parámetros desarrollado por SB Intuitions y especializado en japonés. Esta ficha corresponde a la conversión realizada por la comunidad litert-community al formato `.litertlm` de Google LiteRT-LM, pensado para ejecución en dispositivo (on-device) en móviles y ordenadores sin conexión a red. El modelo base es un transformer denso de tipo Llama con 24 capas, dimensión oculta de 1280, atención GQA 16:8 y un vocabulario de 102.400 tokens sin atar (untied).

La relevancia de esta variante radica en que permite desplegar un chatbot en japonés completamente local en un smartphone Android o en un Mac, con latencias de centenas de milisegundos y velocidades de decodificación de decenas de tokens por segundo en GPU móvil. Se distribuye en dos cuantizaciones (int8 e int4) y bajo licencia MIT, lo que facilita su integración en aplicaciones comerciales.

No es un modelo de razonamiento: carece de canal de pensamiento y está orientado a chat generalista, con un rendimiento modesto en tareas de conocimiento (JCommonsenseQA 62/100 en int8) y un enfoque claro en japonés, con soporte limitado de inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Llama (24 capas, hidden 1280, GQA 16:8, vocabulario 102.400 untied) |
| Parametros totales | 0,5 mil millones (500M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (límite de KV cache configurado en el bundle) |
| Tipos de cuantizacion | int8 dynamic (capas lineales + embeddings, 871 MB) e int4 blockwise-32 con OCTAV (capas lineales) + embeddings int8 (534 MB) |
| Idiomas soportados | Japonés (ja) e inglés (en), con claro sesgo hacia japonés |
| Licencia | MIT |
| Formato de pesos | `.litertlm` (LiteRT-LM); modelo base en safetensors en el repositorio de SB Intuitions |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de arquitectura Llama con 24 capas, dimensión oculta de 1280, atención con query grouping 16:8 (GQA) y un vocabulario de 102.400 tokens sin atar entre embeddings de entrada y capa de salida. Fue preentrenado y ajustado por instrucciones por SB Intuitions específicamente para japonés. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La variante publicada por litert-community es una conversión cuantizada para el runtime LiteRT-LM de Google, con dos configuraciones: int8 dynamic (capas lineales y embeddings en int8) e int4 blockwise-32 con OCTAV en las capas lineales y embeddings en int8. El bundle incorpora la plantilla de chat oficial (`<|user|>…</s><|assistant|>…</s>`, con `<|system|>…</s>`) como plantilla estructurada, declara el token de parada `</s>` (id 2) y expone 11 firmas de prefill entre 1 y 1024 tokens. En GPU, el grafo completo se delega a LITERT_CL (1066/1066 nodos en prefill_2 a 1024, 975/975 en decode), sin retorno a XNNPack.

## Capacidades

- Generación de texto y chat multi-turno en japonés, con soporte secundario de inglés.
- Instrucciones conversacionales generales: cálculo, capitales, antónimos, días de la semana, traducción, comparación de decimales y preguntas de conocimiento sencillo.
- Sin modo de razonamiento explícito (no dispone de canal de pensamiento ni etiquetas think).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas: el modelo está ajustado para japonés y responde con resultados pobres en inglés (en la demo web, la misma pregunta obtiene respuesta correcta en japonés y sin sentido en inglés).
- Tokenización verificada con el tokenizer de Hugging Face: coincidencia exacta de IDs en 7 cadenas de prueba (tokens especiales, japonés, mixto, emoji y variantes, Latin-1, espacios y símbolos como ①㈱〒).
- Decodificación incremental sin caracteres de reemplazo (U+FFFD) en emojis y variantes ideográficas, pese a que el vocabulario parte los emojis en cuatro tokens de byte.

## Casos de uso

- Chat local en Android sin conexión: el bundle int8 o int4 se importa en Google AI Edge Gallery y permite conversaciones en japonés en el dispositivo, sin enviar datos a la nube, con TTFT de 0,39 s en GPU de Galaxy S26.
- Asistente de escritorio en Mac con GPU Apple: con 197 tok/s de decodificación en M4 Max, es adecuado para un asistente de productividad local que responda en japonés con baja latencia.
- Traducción y asistencia de redacción japonés-inglés en el dispositivo: útil para aplicaciones de viaje o atención en mostrador donde no hay conectividad y el volumen de texto es moderado.
- Clasificación y respuesta a preguntas sencillas en japonés: con 62/100 en JCommonsenseQA (int8), puede cubrir tareas de FAQ o enrutado de consultas básicas en japonés dentro de una app móvil.
- Prototipado de aplicaciones de voz o chat en japonés con WebGPU: la demo web carga el int4 (535 MB) y ejecuta el modelo en el navegador, útil para validar experiencias de usuario antes de empaquetar la app.
- Educación y práctica de japonés: el modelo responde preguntas básicas de cultura, cálculo y vocabulario en japonés, y puede usarse como tutor offline en dispositivos de gama media.
- Evaluación de pipelines on-device con LiteRT-LM: sirve como banco de pruebas para medir delegación de operadores, prefill y decode en distintos SoC (Galaxy S26, Pixel 8a, Apple M4 Max) antes de adoptar modelos mayores.

## Benchmarks y rendimiento

Precisión en JCommonsenseQA (JGLUE v1.3 valid, primeras 100 preguntas, greedy, harness propio del autor de la conversión; no comparable con los scores publicados de JGLUE):

| Configuracion | Aciertos |
|---|---|
| PyTorch bf16 (referencia, MPS) | 65/100 |
| LiteRT int8 (CPU) | 62/100 |
| LiteRT int4 block-32 (CPU) | 65/100 |

Rendimiento en Galaxy S26 (SM-S942Q, Adreno GPU, litert-lm 0.16.0, prompt de 321 tokens, dos ejecuciones por condición):

| Archivo | Backend | Prefill (321) | Decode | TTFT | RSS pico |
|---|---|---|---|---|---|
| int8 | GPU (OpenCL) | 862–895 tok/s | 36,2–36,5 tok/s | 0,39–0,40 s | 848–849 MiB |
| int8 | CPU | 295–349 tok/s | 20,1–21,0 tok/s | 0,97–1,14 s | 1623–1625 MiB |
| int4 | GPU (OpenCL) | 661–903 tok/s | 31,8–40,3 tok/s | 0,38–0,52 s | 882–883 MiB |
| int4 | CPU | 133–135 tok/s | 18,8–19,5 tok/s | 2,44–2,47 s | 1316–1400 MiB |

Rendimiento en Apple M4 Max (litert-lm benchmark 0.16.0, `-p 256 -d 256 --runs 3 --cache no`, GPU tras 300 s de reposo):

| Archivo | Backend | Prefill (256) | Decode | TTFT |
|---|---|---|---|---|
| int8 | GPU | 5722 tok/s | 197,1 tok/s | 0,058 s |
| int8 | CPU | 1029 tok/s | 47,0 tok/s | 0,530 s |
| int4 | GPU | 5754 tok/s | 197,8 tok/s | 0,058 s |
| int4 | CPU | 546 tok/s | 42,7 tok/s | 0,565 s |

Resultados de la model card original de SB Intuitions: Elyza-tasks-100 2,38 y Japanese MT Bench 4,55. En la comprobación de 8 preguntas en Mac M4 Max (greedy): inglés int8 CPU 7/8, int8 GPU 6/8, int4 CPU 6/8, int4 GPU 6/8; japonés int8 CPU 7/8, int8 GPU 7/8, int4 CPU 8/8, int4 GPU 8/8; referencia bf16 PyTorch inglés 6/8 y japonés 8/8.

## Requisitos de hardware

- VRAM/RAM para inferencia: el bundle int8 ocupa 871 MB en disco y el int4 534 MB. El pico de RSS medido en Galaxy S26 es de 848–883 MiB en GPU y de 1316–1625 MiB en CPU.
- GPU recomendadas: Adreno (Galaxy S26), GPU de Pixel 8a, GPU integrada de Apple M4 Max. No se han publicado medidas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo y en móviles: sí, con margen amplio; es un modelo de 0,5B pensado para on-device.
- Opciones de despliegue: LiteRT-LM 0.16.x (CLI `litert-lm run` y `litert-lm benchmark`, con backends CPU y GPU), Google AI Edge Gallery en Android, y demo web con WebGPU. No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: en Galaxy S26, TTFT de 0,39 s y 36 tok/s en GPU con int8; en M4 Max, TTFT de 58 ms y 197 tok/s en GPU. En CPU de Galaxy S26, TTFT de 0,97–1,14 s (int8) y 2,44–2,47 s (int4).
- Recomendación del autor: usar int8 por defecto; int4 solo si el espacio es crítico (39 % menos de tamaño) y sin ganancia de velocidad apreciable.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sarashina2.2-0.5b-instruct-v0.1 (LiteRT-LM) | 0,5B | 4096 tokens | ja, en | MIT | Hugging Face (litert-community) |
| sarashina2.2-0.5b-instruct-v0.1 (base SB Intuitions) | 0,5B | no disponible | ja, en | MIT | Hugging Face (sbintuitions) |
| Otros modelos on-device de 0,5B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgo de idioma: el modelo está ajustado para japonés y responde de forma deficiente en inglés; en la demo web la misma pregunta obtiene respuesta correcta en japonés y sin sentido en inglés.
- Riesgo de alucinación: con 0,5B de parámetros y 62/100 en JCommonsenseQA (int8), la fiabilidad en conocimiento factual es limitada; no debe usarse como fuente de verdad sin verificación.
- Problema conocido en GPU con prompts largos: con la configuración por defecto en GPU y prompts de más de aproximadamente 2048 tokens (incluyendo system y turnos previos), puede producir errores silenciosos como transcripción incorrecta de números largos o repetición de caracteres y palabras. El autor recomienda usar CPU cuando el prompt supere ese umbral. Este comportamiento se ha observado en otros bundles de construcción similar; no se ha probado específicamente en este.
- Contexto limitado a 4096 tokens de KV cache; no apto para documentos extensos ni conversaciones muy largas.
- Sin modo de razonamiento ni capacidades de tool calling documentadas; no es adecuado para agentes ni pipelines que requieran llamadas a funciones.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base y la conversión deben conservar la atribución correspondiente.
- En producción: validar el comportamiento en GPU con prompts largos, comprobar la tokenización con el tokenizer embebido y considerar el pico de memoria en CPU (hasta 1,6 GiB) en dispositivos con poca RAM.
- La comprobación de 8 preguntas en inglés muestra fallos atribuidos al modelo base (la referencia bf16 también falla en la pregunta de rima con "merci"), lo que indica que parte de las limitaciones provienen del modelo original y no de la cuantización.

## Enlaces

- Repositorio Hugging Face de la conversión: https://huggingface.co/litert-community/sarashina2.2-0.5b-instruct-v0.1
- Modelo base: https://huggingface.co/sbintuitions/sarashina2.2-0.5b-instruct-v0.1
- LiteRT-LM (Google AI Edge): https://github.com/google-ai-edge/litert-lm
- Demo web de chat con WebGPU: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/sarashina2.2-0.5b-instruct-v0.1
- Google AI Edge Gallery: https://github.com/google-ai-edge/gallery
- Ficha edge-compat int4: https://github.com/john-rocky/edge-compat/blob/main/cards/sarashina2.2-0.5b-instruct-v0.1-int4/CARD.md
- Ficha edge-compat int8: https://github.com/john-rocky/edge-compat/blob/main/cards/sarashina2.2-0.5b-instruct-v0.1-int8/CARD.md
