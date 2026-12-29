# Felamity-Technologies/Minmini-1B-GGUF

## Resumen

Minmini-1B es un modelo de lenguaje de 1.000 millones de parametros (999.885.952 pesos segun los metadatos del Hub) desarrollado por Felamity-Technologies y construido sobre Google Gemma-3-1B-IT. Su proposito es la conversacion en tamil hablado cotidiano, en tanglish (tamil escrito con letras latinas) y en escritura tamil, respondiendo en el idioma en que se le escribe. La version v8 anade una etapa de ajuste fino orientada a que el modelo reconozca cuando no sabe algo, en lugar de inventar respuestas.

El repositorio distribuye unicamente pesos cuantizados en formato GGUF para llama.cpp, LM Studio y Ollama, con tres variantes (Q8_0, Q4_K_M y BF16) que pueden ejecutarse en la CPU de un portatil convencional sin GPU. La arquitectura subyacente es la de Gemma 3 1B (transformer denso), con licencia Gemma y soporte para tamil y ingles.

Su relevancia actual es practica: cubre un nicho poco atendido (tamil coloquial y tanglish) con un modelo de tamano muy reducido, y documenta de forma transparente sus tasas de acierto y de absteccion en preguntas factuales, algo poco habitual en modelos de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base: Google Gemma-3-1B-IT) |
| Parametros totales | 999.885.952 (~1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q4_K_M, BF16 (GGUF) |
| Idiomas soportados | tamil (ta), ingles (en) |
| Licencia | Gemma |
| Formato de pesos | GGUF (llama.cpp, LM Studio, Ollama) |

## Arquitectura y entrenamiento

Minmini-1B-GGUF es la version cuantizada de Minmini-1B v8, un modelo derivado de Gemma-3-1B-IT mediante ajuste fino. La model card no detalla la arquitectura interna, pero al estar construido sobre Gemma 3 1B se trata de un transformer denso de aproximadamente 1.000 millones de parametros. El formato de prompt es el de Gemma (`<start_of_turn>user ... <end_of_turn>`), con el mensaje de sistema plegado en el primer turno de usuario y fin de generacion en `<end_of_turn>`.

La etapa de ajuste fino de v8 se centro en tres bloques de datos: aproximadamente 2.900 preguntas factuales sobre Tamil Nadu, India, comida, cultura, ciencia y vida cotidiana, formuladas en ingles, escritura tamil y tanglish, con respuestas verificadas o con absteccion explicita ("no estoy seguro, consulta una fuente fiable"); las mismas preguntas escritas de forma descuidada (sin puntuacion, en minusculas, con letras omitidas); 773 palabras tamil comunes con su significado en ingles; y kurals famosos del Thirukkural con su significado. Ademas se reutilizaron los datos de entrenamiento previos (chat, matematicas, QA, inferencia de lenguaje natural y traduccion) para evitar olvido catastrofico. No se indica el numero total de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en tamil escrito, tamil coloquial hablado y tanglish.
- Responde en el idioma en que se le escribe (tamil o ingles).
- Comprension de mensajes "descuidados": sin puntuacion, en minusculas y con letras omitidas.
- Respuesta a preguntas sobre un pasaje (passage QA) y verificacion de si una afirmacion tamil se deduce de otra (inferencia de lenguaje natural, IndicXNLI).
- Traduccion ingles-tamil y tamil-ingles (evaluada con FLORES y metrica chrF).
- Definiciones de palabras tamil comunes en ingles ("X english la enna", "X meaning", "X-க்கு அர்த்தம் என்ன").
- Matematicas basicas (GSM8K) en tamil, tanglish e ingles, con rendimiento bajo en tamil y tanglish.
- Conocimiento de kurals del Thirukkural y su significado.
- Absteccion explicita en preguntas factuales que no domina ("no estoy seguro, consulta una fuente fiable").
- No se documenta soporte de tool calling, function calling, capacidades de agente, vision ni audio.

## Casos de uso

- Asistente conversacional en tamil coloquial y tanglish: el modelo mantiene el registro hablado y responde en el mismo idioma y alfabeto del usuario, adecuado para apps de mensajeria donde los usuarios alternan escritura tamil y letras latinas.
- Correccion y comprension de mensajes descuidados: al estar entrenado con texto sin puntuacion y con letras omitidas, puede interpretar entradas tipicas de teclado movil en tanglish y devolver respuestas coherentes.
- Traduccion ingles-tamil para contenidos breves: con chrF de 43,4 / 42,5 en FLORES, sirve para traducir frases y parrafos cortos en entornos de bajo recurso, siempre con revision humana.
- Respuesta sobre pasajes y verificacion de afirmaciones: util para tareas de QA extractivo sobre textos tamil y para comprobar si una oracion se sigue de otra (IndicXNLI 74,0 %), por ejemplo en sistemas de moderacion o verificacion documental sencilla.
- Diccionario tamil-ingles de bolsillo: responde consultas del tipo "X english la enna" o "X meaning" sobre 773 palabras tamil comunes, con una tasa de acierto del 22,4 % en v8, por lo que requiere validacion.
- Despliegue en dispositivos de baja memoria: con 0,81 GB (Q4_K_M) o 1,07 GB (Q8_0) corre en CPU de portatil sin GPU, adecuado para demos locales, prototipos offline y entornos sin acelerador.
- Filtro de absteccion en asistentes factuales: el comportamiento de "decir que no sabe" (39,8 % de absteccion frente al 1,3 % de v7) puede aprovecharse como capa de seguridad en respuestas sobre cultura tamil, aunque el 40,1 % de respuestas siguen siendo erroneas.

## Benchmarks y rendimiento

Resultados publicados en la model card (v8 frente a v7):

| Metrica | v8 | v7 |
|---|---|---|
| Preguntas factuales correctas (684 en held-out) | 20,2 % | 19,4 % |
| Preguntas factuales con absteccion | 39,8 % | 1,3 % |
| Preguntas factuales erroneas | 40,1 % | 79,2 % |
| Significados de palabras cotidianas correctos | 22,4 % | 12,7 % |
| IndicXNLI | 74,0 % | 73,5 % |
| FLORES chrF (EN→TA / TA→EN) | 43,4 / 42,5 | 42,4 / 41,6 |
| GSM8K matematicas en tamil | 12,0 % | 14,8 % |
| GSM8K matematicas en tanglish | 6,4 % | 10,4 % |
| Chat multi-turno descuidado (sobre 5, 14 chats) | 3,00 | 3,43 |
| Mensajes individuales descuidados (sobre 5) | 4,35 | 3,98 |
| Respuestas atascadas repitiendo una frase | 2,9 % | 2,1 % |

Calidad de las cuantizaciones GGUF con llama.cpp y decodificacion greedy (columna MLX = modelo completo publicado):

| Metrica | MLX | BF16 | Q8_0 | Q4_K_M |
|---|---|---|---|---|
| FLORES EN→TA (chrF, 100 frases) | 43,42 | 43,86 | 43,75 | 43,60 |
| FLORES TA→EN (chrF) | 42,54 | 41,89 | 41,90 | 42,59 |

No se han publicado resultados de benchmarks de MMLU, HumanEval ni otros estandares generales en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 0,81 GB con Q4_K_M, 1,07 GB con Q8_0 y 2,01 GB con BF16 (tamano de los ficheros; el consumo real anade la cache de contexto).
- GPU recomendadas: no se requiere GPU; la model card indica que las tres variantes corren en la CPU de un portatil convencional.
- Cabe en cualquier GPU de consumo (incluso integradas) y en CPU sin acelerador.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), LM Studio, Ollama; el formato GGUF tambien es compatible con otras aplicaciones GGUF.
- Parametros de muestreo recomendados: temperature 0,3, top_p 0,95, repeat_penalty 1,1 (sin repeat penalty las respuestas largas, especialmente listas, tienden a repetir una frase).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Minmini-1B-GGUF (v8) | ~1B | no disponible | ta, en | Gemma | GGUF |
| Gemma-3-1B-IT (modelo base) | ~1B | no disponible | multilingue | Gemma | safetensors, GGUF (comunidad) |
| Modelos tamil de ~1B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- No es una fuente fiable de datos: en la prueba factual held-out de 684 preguntas, el 40,1 % de las respuestas son erroneas, a menudo con seguridad, y solo el 20,2 % son correctas. La model card lo declara explicitamente ("not a source of facts").
- La v8 no es mas conocedora que la v7: mejora la absteccion (39,8 % frente a 1,3 %) pero no la tasa de acierto (20,2 % frente a 19,4 %).
- Empeora en matematicas en tamil (14,8 % → 12,0 %) y tanglish (10,4 % → 6,4 %), en chat multi-turno descuidado (3,43 → 3,00 sobre 5) y en repeticion de frases (2,1 % → 2,9 %).
- Tendencia a quedarse en bucle repitiendo una frase en respuestas largas si no se aplica repeat penalty (recomendado 1,1).
- Los significados de palabras cotidianas solo aciertan el 22,4 %.
- Cobertura linguistica limitada a tamil e ingles; no se documenta soporte de otros idiomas.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de la licencia Gemma de Google, que deben revisarse antes de desplegar en produccion.
- La cuantizacion Q4_K_M produce respuestas mas alejadas del modelo completo y mas bucles que Q8_0; se recomienda Q8_0 salvo en dispositivos con poca memoria.
- Sesgos conocidos: no se documentan en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria practicamente nula.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Felamity-Technologies/Minmini-1B-GGUF
- Modelo base (model card completa, resultados, entrenamiento y limitaciones): https://huggingface.co/Felamity-Technologies/Minmini-1B
- Seccion "What's new in v8": https://huggingface.co/Felamity-Technologies/Minmini-1B#whats-new-in-v8
- Seccion "How to use" (prompts de passage QA e inferencia): https://huggingface.co/Felamity-Technologies/Minmini-1B#how-to-use
- Ficheros GGUF: `Minmini-1B-v8-Q8_0.gguf` (1,07 GB), `Minmini-1B-v8-Q4_K_M.gguf` (0,81 GB), `Minmini-1B-v8-BF16.gguf` (2,01 GB)
