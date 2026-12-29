# kreatixdev/tts

## Resumen

Fish Audio Drama 3 es un modelo de texto a voz (text-to-speech) de nueva generación desarrollado por Fish Audio, orientado a escenas con múltiples personajes y contenido de formato largo. Se distribuye en el Hub bajo la licencia comunitaria de Fish Audio y el repositorio `kreatixdev/tts` es una réplica o redistribución con 35.899.643.008 parámetros totales según los metadatos del Hub y un tamaño de 41,5 GB.

El modelo combina un backbone de texto de arquitectura MoE con atención híbrida (completa y lineal), 35B parámetros totales y 3B activos por token, junto con un decodificador de audio Codebook-MTP que decodifica de forma causal 10 codebooks sobre toda la secuencia. Esto le permite generar voz clonada, edición de audio y control emocional en lenguaje natural con etiquetas de hablante (`<|speaker:0|>` a `<|speaker:15|>`) que admiten hasta 16 personajes en un mismo texto.

Su relevancia ahora radica en que llega con soporte de día uno en SGLang-Omni y vLLM-Omni, con rendimiento medido en H200 que alcanza 166,7 frames/s y un TTFA p50 de 88,9 ms con concurrencia 1, lo que lo sitúa como una opción de producción para síntesis de voz multi-hablante en streaming.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atencion hibrida (completa + lineal) y decodificador de audio Codebook-MTP de 10 codebooks causales |
| Parametros totales | 35.899.643.008 (aproximadamente 35B) |
| Parametros activos | 3B por token |
| Longitud de contexto | no disponible (el texto largo se trocea automaticamente y se puede transmitir por fragmentos) |
| Tipos de cuantizacion | Expertos MoE en FP8; resto de pesos en bf16 |
| Idiomas soportados | 80 idiomas, incluyendo zh, en, ja, ko, es, pt, ar, ru, fr, de, sv, it, tr, no, nl, cy, eu, ca, da, gl, ta, hu, fi, pl, et, hi, la, ur, th, vi, jw, bn, yo, sl, cs, sw, nn, he, ms, uk, id, kk, bg, lv, my, tl, sk, ne, fa, af, el, bo, hr, ro, sn, mi, yi, am, be, km, is, az, sd, br, sq, ps, mn, ht, ml, sr, sa, te, ka, bs, pa, lt, kn, si, hy, mr, as, gu, fo |
| Licencia | fish-audio-community-license (etiquetada como `other`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea un backbone de lenguaje de tipo Mixture-of-Experts con atención híbrida, que combina capas de atención completa con capas de atención lineal para reducir el coste en secuencias largas. Con 35B parámetros totales y 3B activos por token, el coste de inferencia por token se mantiene en el orden de un modelo denso de 3B. Los expertos MoE se almacenan en FP8 mientras el resto de pesos permanece en bf16, una combinación que reduce la huella de memoria sin degradar las capas sensibles.

La parte de audio la resuelve un decodificador Codebook-MTP (multi-token prediction) que decodifica causalmente 10 codebooks a lo largo de toda la secuencia, lo que permite generar voz de forma autoregresiva y coherente con el contexto textual y acústico previo. El modelo soporta clonación de voz a partir de una referencia (audio más transcripción) y edición como continuación: se envían los tokens VQ de tomas anteriores y se pide una nueva versión del texto, lo que permite encadenar ediciones sucesivas manteniendo la coherencia. Además, admite etiquetas de punto como `[sighs]` o `[laughs]` insertadas en el texto para controlar eventos no verbales en la posición exacta en que deben aparecer.

No se han detallado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Síntesis de voz multi-hablante: hasta 16 personajes diferenciados en un mismo texto mediante etiquetas de hablante `<|speaker:0|>` a `<|speaker:15|>`.
- Clonación de voz a partir de un clip de referencia y su transcripción.
- Control emocional y de eventos no verbales mediante etiquetas de punto como `[sighs]` y `[laughs]`.
- Edición de audio como continuación: se reescribe texto manteniendo los tokens VQ de tomas previas y se encadenan ediciones sucesivas.
- Gestión de texto largo mediante troceado automático y streaming por fragmentos.
- Soporte de 80 idiomas, con etiquetas que incluyen castellano, catalán, euskera y gallego.
- Inferencia en streaming con baja latencia de primera audio (TTFA p50 de 88,9 ms en H200 con concurrencia 1).
- Integración con servidores de inferencia SGLang-Omni y vLLM-Omni.

No se mencionan capacidades de visión, tool calling ni razonamiento multi-paso; el pipeline declarado es exclusivamente `text-to-speech`.

## Casos de uso

- Audiolibros y ficción multi-personaje: el modelo puede narrar un capítulo completo con hasta 16 voces distintas mediante etiquetas de hablante, y el troceado automático de texto largo permite procesar capítulos extensos por fragmentos en streaming.
- Doblaje y localización de contenido: con 80 idiomas soportados, incluido castellano, catalán, euskera y gallego, se puede clonar la voz de un actor y generar la versión localizada de un guion manteniendo el timbre original.
- Producción de pódcast y publicidad: las etiquetas de punto `[sighs]`, `[laughs]` y similares permiten insertar eventos no verbales en posiciones exactas del guion, lo que reduce el número de tomas necesarias en estudio.
- Edición iterativa de locuciones: la capacidad de edición como continuación permite corregir una palabra o frase concreta de una toma previa sin regenerar toda la locución, encadenando ediciones sucesivas sobre el contexto acústico acumulado.
- Atención al cliente por voz: el TTFA p50 inferior a 100 ms y el streaming por fragmentos hacen viable una respuesta hablada fluida en un bot telefónico o de chat con voz, con una voz de marca clonada.
- Videojuegos y experiencias interactivas: la generación de diálogos de varios personajes en una sola pasada simplifica la producción de escenas con conversaciones cruzadas y reacciones emocionales.
- Accesibilidad y lectura de contenido: conversión de documentos largos a audio en castellano con una voz clonada del usuario, aprovechando el troceado automático y el streaming.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (por ejemplo WER, MOS o comparativas con Seed-TTS) en la información disponible. Sí se incluye una tabla de rendimiento de servicio en streaming medida en NVIDIA H200 con prompts de Seed-TTS en inglés, clonación desde una referencia pre-codificada (`vq_codes` con transcripción), `temperature` 1.0, `top_p` 0.9, `top_k` 30 y `max_new_tokens` 500:

| Concurrencia | Throughput (frames/s) | TTFA p50 | TTFA p95 | RTF (media) |
|---:|---:|---:|---:|---:|
| 1 | 166,7 | 88,9 ms | 90,8 ms | 0,131 |
| 2 | 287,0 | 96,2 ms | 130,1 ms | 0,152 |
| 4 | 467,6 | 108,2 ms | 156,4 ms | 0,186 |
| 8 | 678,1 | 153,2 ms | 210,9 ms | 0,256 |
| 16 | 927,6 | 210,1 ms | 287,2 ms | 0,373 |
| 32 | 1.244,7 | 304,6 ms | 396,1 ms | 0,551 |
| 64 | 1.687,3 | 450,9 ms | 1.020,1 ms | 0,801 |

Cada celda es la media de cuatro ejecuciones. El throughput cuenta frames acústicos generados por segundo y el RTF es el tiempo desde el envío de la petición hasta el último fragmento de audio dividido por la duración del audio devuelto. No se proporcionan comparativas con modelos alternativos.

## Requisitos de hardware

- El repositorio ocupa 41,5 GB con los pesos en bf16 y los expertos MoE en FP8, por lo que la carga completa requiere una GPU con al menos 48 GB de VRAM, como una A100 de 80 GB, H100 de 80 GB o H200.
- Con 35B parámetros totales y 3B activos, las GPU de consumo como la RTX 4090 (24 GB) no pueden albergar los pesos completos sin cuantización adicional; no se documentan cuantizaciones GGUF ni de 4 bits en la información disponible.
- El rendimiento publicado se midió en NVIDIA H200: 166,7 frames/s y TTFA p50 de 88,9 ms con una sola petición concurrente, y 1.687,3 frames/s con concurrencia 64.
- Despliegue mediante SGLang-Omni (`sgl-omni serve --model-path fishaudio/drama-3 --port 8000`) y vLLM-Omni (`vllm serve fishaudio/drama-3 --omni --port 8091`).
- No se mencionan soporte para llama.cpp, Ollama, TGI ni otras alternativas en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fish Audio Drama 3 | 35B totales / 3B activos (MoE) | no disponible | TTFA p50 88,9 ms, 166,7 frames/s en H200 (concurrencia 1) | fish-audio-community-license | Repositorio `kreatixdev/tts` en Hugging Face; soporte en SGLang-Omni y vLLM-Omni |
| Alternativas de la misma categoría (TTS multi-hablante) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La licencia es la Fish Audio Community License, no una licencia open source estándar; es necesario revisar sus condiciones antes de usarla en producción comercial.
- La model card menciona un identificador `arxiv:2610.18010` en las etiquetas del repositorio, pero no se han descrito en la información disponible los datos de entrenamiento, los sesgos ni las evaluaciones de calidad del modelo.
- No hay benchmarks de calidad publicados (WER, MOS ni comparativas con modelos similares), por lo que no se puede evaluar el rendimiento objetivo de la síntesis.
- La longitud de contexto no está especificada; el texto largo se trocea automáticamente, lo que puede afectar a la coherencia entre fragmentos en locuciones muy extensas.
- Los expertos MoE están en FP8, lo que puede impedir la inferencia en GPU sin soporte nativo de FP8 y complica las técnicas de cuantización adicionales.
- El tamaño del repositorio (41,5 GB) y la ausencia de cuantizaciones GGUF documentadas limitan su uso a GPUs de centro de datos.
- El soporte de 80 idiomas no implica calidad uniforme en todos ellos; no se publican métricas por idioma.
- El repositorio `kreatixdev/tts` no es el repositorio oficial de Fish Audio (`fishaudio/drama-3`), por lo que conviene verificar la integridad de los pesos antes de usarlo en producción.
- El riesgo de alucinación y las limitaciones de fidelidad en la clonación no se abordan en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kreatixdev/tts
- Repositorio oficial referenciado en la model card: https://huggingface.co/fishaudio/drama-3
- SGLang-Omni: https://sgl-project.github.io/sglang-omni/
- Receta y cookbook de Drama 3 en SGLang-Omni: https://sgl-project.github.io/sglang-omni/cookbook/fishaudio_drama3.html
- Repositorio SGLang-Omni en GitHub: https://github.com/sgl-project/sglang-omni
- Repositorio vLLM-Omni en GitHub: https://github.com/vllm-project/vllm-omni
- Receta de Drama 3 en vLLM-Omni: https://recipes.vllm.ai/fishaudio/drama-3
- Clip de referencia `en0` (audio): https://github.com/user-attachments/files/33393249/en0.wav
- Muestra de etiquetas de punto: https://github.com/user-attachments/files/33393205/A1_point_tags.wav
- Muestra de edición con contexto: https://github.com/user-attachments/files/33393156/K1_edit_word_with_context.wav
- Muestra de segunda edición encadenada: https://github.com/user-attachments/files/33393164/K5_second_edit_chained.wav
