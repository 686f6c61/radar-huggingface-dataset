# MaliosDark/Sablina

## Resumen

Sablina es una familia de modelos de lenguaje de escala extrema (entre 0,8 y 5,6 millones de parametros) desarrollada por MaliosDark para funcionar como el "cerebro" de un tamagotchi basado en ESP32-S3, capaz tambien de realizar auditorias Wi-Fi. Los modelos estan entrenados sobre un corpus propio del autor que combina frases y estados de animo del tamagotchi, preguntas y respuestas de linea de comandos, y conocimiento sobre herramientas de auditoria Wi-Fi (tanto ofensivas como defensivas).

La version activa es la de 0,8M de parametros (787.072), cuantizada en Q8 y con un peso de 838 KB en flash, lo que le permite ejecutarse completamente offline en un microcontrolador ESP32-S3. Las versiones de 3M y 5,6M se conservan como referencia historica: se probaron primero en el dispositivo, pero su tamano y la longitud de sus respuestas desbordaban la pantalla, por lo que se opto por la variante mas pequena.

El interes de este proyecto es poco habitual: demuestra que es posible entrenar e inferir un transformer completo en un dispositivo con recursos de memoria y computo muy limitados, con un vocabulario de solo 2048 tokens y una ventana de contexto de 256 tokens. La licencia GPL-2.0 y el formato llama2.c lo hacen facilmente reproducible para experimentacion en sistemas embebidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (formato llama2.c, export version 2, magic `ak42`) |
| Parametros totales | 0,8M: 787.072; 3M: 3.081.984; 5,6M: 5.639.424 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | Q8 (int8 con escala float por grupo de 64 valores) |
| Idiomas soportados | No disponibles (corpus predominantemente en ingles) |
| Licencia | GPL-2.0 |
| Formato de pesos | Checkpoints llama2.c (`sablina.bin`), tokenizadores llama2.c (`tok2048.bin`) |

Detalle de las tres variantes disponibles:

| Variante | Parametros | dim | hidden | capas | cabezas | vocab | contexto | Tamano en flash |
|---|---|---|---|---|---|---|---|---|
| 0,8M | 787.072 | 128 | 512 | 2 | 8 | 2048 | 256 | 838 KB |
| 3M | 3.081.984 | 256 | 768 | 3 | 8 | 2048 | 256 | ~3,1 MB |
| 5,6M | 5.639.424 | 256 | 768 | 6 | 8 | 2048 | 256 | ~6,0 MB |

## Arquitectura y entrenamiento

Los tres modelos son transformers decoder-only de arquitectura convencional, con embedding de entrada y salida compartido (weight tying), exportados en el formato binario de llama2.c (version 2, cabecera de 256 bytes, pesos int8 con una escala float por cada grupo de 64 valores). La variante de 0,8M usa dimension de modelo 128, capa interna de 512, 2 capas y 8 cabezas de atencion; las de 3M y 5,6M escalan a dimension 256 y capa interna 768, con 3 y 6 capas respectivamente. Todas comparten vocabulario de 2048 tokens y ventana de contexto de 256.

El entrenamiento se realizo sobre un corpus propio del autor que incluye frases y estados de animo del tamagotchi, saludos, pares de pregunta y respuesta de terminal/CLI, y conocimiento sobre auditoria Wi-Fi (herramientas ofensivas y defensivas). El tokenizador BPE fue entrenado con SentencePiece sobre el mismo corpus. La variante de 0,8M y la de 5,6M comparten un tokenizador reentrenado sobre el corpus ampliado, mientras que la de 3M tiene uno propio; el autor recomienda emparejar cada modelo con el tokenizador de su carpeta. No se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de alineacion como RLHF o DPO. La unica metrica de entrenamiento publicada es la validation loss de 3,260 para la variante de 5,6M, medida sobre su propio corpus sin repeticiones.

La inferencia en el dispositivo se realiza con un port en C de llama2.c (via DaveBben/esp32-llm), totalmente offline. Cada "pensamiento" se genera con 32 tokens, temperatura 1,0 y top-p 0,9. Es relevante que el modelo solo escribe lineas cortas en personaje; las decisiones del firmware las toma un selector deterministico, no el modelo.

## Capacidades

- Generacion de texto muy breve en ingles, limitada a lineas cortas de personaje del tamagotchi.
- Respuestas a preguntas de tipo terminal/CLI dentro del dominio de entrenamiento.
- Conocimiento basico de auditoria Wi-Fi (ofensiva y defensiva) incorporado en el corpus.
- Ejecucion totalmente offline en ESP32-S3, sin conexion a la nube.
- Compatibilidad con llama2.c `runq.c` en PC para pruebas y desarrollo.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, vision, audio, codigo general ni multilingue.
- Capacidad de generar un numero limitado de tokens por turno (32 en el firmware), con ventana de contexto de 256 tokens.

## Casos de uso

- Tamagotchi conversacional en ESP32-S3: el modelo genera estados de animo, saludos y frases de personaje en respuesta a eventos del firmware, usando solo 838 KB de flash y sin conexion a red.
- Demo educativa de inferencia on-device: sirve para ilustrar como un transformer completo, con cuantizacion int8 y weight tying, cabe en un microcontrolador y se ejecuta de forma autonoma.
- Prototipado de interfaces de linea de comandos minimalistas en hardware embebido: el corpus de terminal/CLI permite respuestas cortas y contextualizadas a preguntas basicas.
- Asistente de red local con fines defensivos: el conocimiento de auditoria Wi-Fi del corpus permite hacer preguntas guiadas en un dispositivo portatil, sin depender de un LLM en la nube.
- Juguete de seguridad educativa: el tamagotchi con funciones de auditoria Wi-Fi ofrece un escenario de aprendizaje sobre redes inalambricas y contramedidas defensivas.
- Pruebas de cuantizacion y despliegue en llama2.c: los checkpoints sirven como banco de pruebas para ajustar parametros de generacion (temperatura, top-p, longitud) y verificar el port C en distintos entornos.
- Experimentos de destilacion o comparativa de escalas: las tres variantes (0,8M, 3M y 5,6M) permiten comparar el efecto del tamano en la calidad de respuestas bajo un mismo corpus y vocabulario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de rendimiento reportado por el autor es la validation loss de 3,260 para la variante de 5,6M sobre su corpus propio no repetido. No se ofrecen metricas de MMLU, HumanEval, GSM8K ni comparativas con otros modelos.

## Requisitos de hardware

- Variante 0,8M: 838 KB en flash, disenada para ejecutarse en ESP32-S3 completamente offline.
- Variante 3M: ~3,1 MB en flash, ejecutable en ESP32-S3 pero descartada en el dispositivo por tamano y por respuestas que desbordaban la pantalla.
- Variante 5,6M: ~6,0 MB en flash, descartada en el dispositivo por las mismas razones.
- Inferencia en PC: las tres variantes se ejecutan con llama2.c `runq.c`, por lo que cualquier CPU moderna (o una GPU consumer) puede cargarlas sin problema; no se especifican requisitos concretos de VRAM, aunque el tamano de los pesos es inferior a 6 MB.
- No se documentan opciones de despliegue como vLLM, Ollama o TGI: el runtime oficial es el port C de llama2.c via DaveBben/esp32-llm para ESP32-S3 y llama2.c `runq.c` para PC.
- No se proporcionan datos de latencia ni throughput.

## Comparativa con modelos similares

No disponible. No hay en la informacion proporcionada modelos comparables del mismo rango de parametros (escala sub-10M) ni comparativas publicadas con alternativas como TinyStories, SmolLM o micro-transformers de llama2.c. El unico punto de comparacion interno son las tres variantes de Sablina, cuyas diferencias en capas, dimension y tamano de flash se detallan en las especificaciones tecnicas.

## Limitaciones y advertencias

- El vocabulario es de solo 2048 tokens y el contexto de 256, lo que limita drastica­mente la expresividad y la longitud de las respuestas.
- El dominio del corpus es muy estrecho (estados de animo del tamagotchi, CLI y auditoria Wi-Fi); fuera de ese dominio la calidad y la utilidad son muy limitadas.
- El modelo solo genera lineas cortas en personaje: las decisiones del firmware no se toman a partir del modelo, sino de un selector deterministico.
- No hay informacion publicada sobre sesgos, idiomas soportados ni evaluacion de alucinacion; el riesgo de alucinacion es relevante por el bajisimo numero de parametros y la validation loss de 3,260 en la variante de 5,6M.
- La licencia GPL-2.0 impone obligaciones de copyleft para distribucion derivada, lo que puede no ser adecuado para integracion en productos comerciales cerrados.
- El repo de Hugging Face aparece con 0 descargas, 0 likes y 0 GB reportados, y las fechas de creacion (2026-12-25) son recientes, por lo que la comunidad y el soporte son minimos.
- El formato de pesos (llama2.c) no es directamente compatible con runtimes mainstream como transformers, vLLM o TGI; requiere el runtime llama2.c o su port a ESP32.
- Debe emparejarse cada modelo con el tokenizador de su carpeta: el 0,8M y el 5,6M comparten tokenizador, mientras que el 3M tiene uno propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MaliosDark/Sablina
- Firmware del proyecto: https://github.com/MaliosDark/Sablina-Tamagotchi-ESP32
- Runtime ESP32 de llama2.c referenciado: https://github.com/DaveBben/esp32-llm
- README de la variante 0,8M: `0.8M/README.md` dentro del repositorio de Hugging Face
