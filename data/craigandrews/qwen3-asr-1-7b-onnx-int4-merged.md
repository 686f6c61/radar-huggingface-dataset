# craigandrews/qwen3-asr-1.7b-onnx-int4-merged

## Resumen

qwen3-asr-1.7b-onnx-int4-merged es una reexportación cuantizada a int4 y en formato ONNX del modelo de reconocimiento automático de voz Qwen3-ASR-1.7B, desarrollado originalmente por el equipo Qwen de Alibaba y adaptado aquí por el usuario craigandrews. El modelo resuelve el problema de ejecutar ASR multilingüe de calidad en CPU sin necesidad de GPU, manteniendo la capacidad de sesgar la decodificación mediante un prompt de texto libre en el turno de sistema de la plantilla de chat.

La innovación principal de esta ficha es la fusión del decodificador en un único grafo que acepta simultáneamente una caché KV y una longitud de secuencia dinámica, algo que la exportación dividida original (decoder_init + decoder_step) no permitía. Esto permite calcular una sola vez el estado de atención del prompt de sesgo (por ejemplo, nombres de entidades de domótica) y reutilizarlo entre utterances, reduciendo el paquete de 3,06 GB a 1,81 GB.

El modelo está pensado para despliegues de asistente de voz en local, integrable con Wyoming y faster-whisper, con licencia Apache 2.0 y soporte multilingüe. Su relevancia actual radica en que demuestra que un ASR de 1.700 millones de parámetros puede correr en CPU doméstica con latencias de alrededor de 850 ms para comandos cortos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-ASR), exportado a ONNX con decodificador fusionado |
| Parametros totales | 1.700 millones (1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del prompt de sesgo; se documentan prompts de hasta 182 tokens) |
| Tipos de cuantizacion | int4 (MatMulNBits con accuracy_level=4); variante float16 de KV descartada por no aportar velocidad en CPU |
| Idiomas soportados | multilingüe (se citan 9 idiomas en las pruebas: comandos de Home Assistant) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (onnxruntime); grafo decoder_merged y decoder_gqa.int4.onnx |

## Arquitectura y entrenamiento

El modelo base Qwen3-ASR-1.7B es un transformer de 1.700 millones de parámetros para reconocimiento de voz, con un codificador de audio y un decodificador autorregresivo que emplea la plantilla de chat de Qwen3. La particularidad es que acepta texto libre en el turno de sistema para sesgar la decodificación hacia grafías concretas (nombres de entidades, marcas, etc.), de modo que ese prompt se sitúa antes del audio y su estado de atención es invariante entre utterances.

La exportación de craigandrews introduce dos grafos. `decoder_merged` recibe el embedding (no token ids, por lo que no incluye tabla de embeddings) y acepta la caché KV completa junto con una longitud de secuencia dinámica, además de un input opcional `num_logits_to_keep` que limita el cálculo del `lm_head` (2048×151936) a las posiciones efectivamente leídas. `decoder_gqa.int4.onnx` sustituye la atención por el operador fusionado `GroupQueryAttention` de onnxruntime, mantiene la caché KV en un único buffer por capa que se escribe in situ y elimina la máscara de atención. Ambos grafos exponen una salida `next_tokens` con el argmax de logits para decodificación voraz. No se detallan en la información disponible los datos de entrenamiento originales (número de tokens, composición del dataset, uso de RLHF/DPO), que corresponden al modelo base Qwen.

## Capacidades

- Reconocimiento automático de voz multilingüe (transcripción de audio a texto).
- Sesgo de decodificación mediante prompt de texto libre en el turno de sistema (útil para nombres propios, entidades de domótica, marcas).
- Decodificación voraz eficiente gracias a la salida `next_tokens` (argmax de logits).
- Soporte de caché KV reutilizable entre utterances cuando el prompt es fijo.
- Detección de idioma en el preámbulo de la transcripción (se menciona un caso donde el preámbulo cambió de "English" a "Chinese").
- Modo streaming mediante la opción `--qwen3-asr-streaming` de wyoming-faster-whisper.
- Ejecución en CPU con onnxruntime (no requiere GPU).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Asistente de voz para domótica: el modelo acepta un prompt con los nombres de las entidades del hogar (por ejemplo, 50 nombres, 182 tokens) y reutiliza su estado de atención entre comandos, logrando 853 ms de media en comandos cortos y 1,12 s con prompt de 50 nombres en un Ryzen 7 5700X.
- Transcripción local en CPU sin GPU: con 1,81 GB en disco y 3,07 GB de RSS pico, cabe en equipos de consumo y permite desplegar ASR en servidores modestos o mini-PC.
- Integración con Home Assistant vía Wyoming: el modelo se ha probado a través de wyoming-faster-whisper, lo que facilita su uso como backend de voz en asistentes domésticos autoalojados.
- Dictado y notas de voz multilingüe: al soportar 9 idiomas en las pruebas, sirve para transcribir audio de usuarios en distintos idiomas con una sola instancia.
- Procesamiento por lotes de audio de duración media: 17,4 s de audio en 4,52 s en modo batch (4 hilos), adecuado para pipelines de transcripción diferida.
- Streaming de subtítulos o comandos en tiempo real: el modo streaming reduce 17,4 s de audio a 3,34 s, útil para respuesta interactiva.
- Sesgo de vocabulario específico de dominio: en entornos con jerga o nombres propios (médico, legal, industrial) se puede inyectar un prompt con el vocabulario esperado para mejorar la grafía de salida.

## Benchmarks y rendimiento

Mediciones del autor en Ryzen 7 5700X, 4 hilos, onnxruntime 1.23.2, a través de wyoming-faster-whisper. "Comandos cortos" son 19 clips de 1,9 a 3,5 s; los tiempos se miden desde el fin del audio.

| Metrica | 0.6B merged | 1.7B split | 1.7B merged (este) |
|---|---|---|---|
| Tamano en disco | 0,79 GB | 3,06 GB | 1,81 GB |
| RSS pico | 1,95 GB | 4,52 GB | 3,07 GB |
| Comando corto, media | 438 ms | 876 ms | 853 ms |
| Comando 3,2 s con prompt de 50 nombres (182 tokens) | — | 2486 ms | 1123 ms |
| Audio 17,4 s, batch | 2,41 s | 4,55 s | 4,52 s |
| Audio 17,4 s, streaming | 1,74 s | 3,47 s | 3,34 s |

Efecto de `num_logits_to_keep` (onnxruntime 1.32, misma máquina):

| Escenario | Todas las posiciones | `num_logits_to_keep` |
|---|---|---|
| Prefill de 100 tokens, 4 hilos | 720 ms | 603 ms |
| 38 transcripciones (19 clips, con y sin prompt) | 39,5 s | 37,7 s |

Efecto de `decoder_gqa` + `next_tokens` (onnxruntime 1.32, 4 hilos, medianas de ejecuciones intercaladas):

| Escenario | decoder_merged | next_tokens | decoder_gqa + next_tokens |
|---|---|---|---|
| 38 transcripciones | 33,5 s | 33,3 s | 30,9 s (−8 %) |
| Comando 3,2 s con prompt de 50 nombres | 1,18 s | 1,17 s | 0,96 s (−19 %) |
| 19,5 s de audio | 5,17 s | 5,13 s | 4,02 s (−22 %) |
| 19,5 s de audio con draft | 4,61 s | 4,53 s | 3,81 s (−17 %) |
| RSS pico (50 nombres + 19,5 s) | 3,22 GB | — | 2,84 GB |

Precisión: las transcripciones fueron idénticas a la exportación split 1.7B en 38 de 38 comprobaciones (19 comandos de Home Assistant en 9 idiomas, con y sin prompt de tres nombres). El autor advierte que esto no es una evaluación WER y que el conjunto es demasiado pequeño y fácil para mostrar la mejora de precisión que Qwen atribuye al 1.7B. `decoder_gqa` difiere en redondeo: logits con diferencias de hasta ~4 y hasta 2,9 cuando una entrada se mueve un ulp, debido a la cuantización int8 de activaciones en `MatMulNBits`; el texto resultó idéntico salvo un empate cercano y un preámbulo de idioma que cambió de "English" a "Chinese" en un clip que es chino.

## Requisitos de hardware

- VRAM estimada: no aplica para CPU; en GPU no se documenta consumo de VRAM, pero el paquete pesa 1,81 GB en disco y el RSS pico en CPU es de 3,07 GB (2,84 GB con `decoder_gqa`).
- GPU recomendadas: no disponibles en la información; `decoder_gqa` está pensado solo para CPU porque el `GroupQueryAttention` de onnxruntime en CUDA solo acepta float16. Para GPU el autor recomienda usar `decoder_merged`.
- ¿Cabe en GPU de consumo? No se especifica; el tamaño (1,7B en int4) sugiere que sí en GPUs con 4-8 GB, pero no hay datos publicados.
- CPU de referencia: Ryzen 7 5700X con 4 hilos; el modelo está optimizado para ejecución en CPU.
- Opciones de despliegue: onnxruntime (librería principal), wyoming-faster-whisper (probado por el autor); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 853 ms de media en comandos cortos; 1,12 s con prompt de 50 nombres; 4,52 s para 17,4 s de audio en batch; 3,34 s en streaming. El 1.7B es aproximadamente el doble de lento que el 0.6B a cualquier longitud y necesita unas 1,6 veces su memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| qwen3-asr-1.7b-onnx-int4-merged (este) | 1,7B | no disponible | Apache 2.0 | ONNX int4 | Decodificador fusionado con caché KV reutilizable; 1,81 GB |
| rhasspy/qwen3-asr-0.6b-onnx-int4-merged | 0,6B | no disponible | Apache 2.0 | ONNX int4 | Misma familia, más rápido (438 ms en comandos cortos) y ligero (0,79 GB) |
| andrewleech/qwen3-asr-1.7b-onnx (split) | 1,7B | no disponible | Apache 2.0 | ONNX int4 | Exportación dividida decoder_init + decoder_step; 3,06 GB, no reutiliza el prompt |
| Qwen/Qwen3-ASR-1.7B-hf (base) | 1,7B | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar; referencia de precisión |

## Limitaciones y advertencias

- La evaluación de precisión es limitada: 38 comprobaciones sobre 19 clips cortos y fáciles; el autor no la considera una evaluación WER y recomienda medir sobre audio propio.
- En esas pruebas el 1.7B no fue más preciso que el 0.6B (solo diferían en escribir números como dígitos), por lo que la mejora de precisión reportada por Qwen no queda demostrada aquí.
- Un prompt de tres nombres corrigió "Ecobee", pero uno de 50 nombres no lo hizo, en ambas variantes.
- `decoder_gqa` altera el redondeo: diferencias de logits de hasta ~4 y hasta 2,9 ante cambios de un ulp, por la cuantización int8 de activaciones; puede producir empates cercanos resueltos de forma distinta.
- `decoder_gqa` no es válido para GPU con onnxruntime CUDA (solo float16); en GPU debe usarse `decoder_merged`.
- La cuantización int4 puede degradar la precisión frente al modelo base en safetensors; no se publican comparativas WER frente a este.
- No se documentan sesgos específicos, riesgos de alucinación ni limitaciones de idioma más allá de los 9 idiomas probados.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-ASR-1.7B.
- El modelo está pensado para CPU; el rendimiento en GPU y en otros aceleradores no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/craigandrews/qwen3-asr-1.7b-onnx-int4-merged
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Modelo base (variante hf): https://huggingface.co/Qwen/Qwen3-ASR-1.7B-hf
- Contraparte 0.6B: https://huggingface.co/rhasspy/qwen3-asr-0.6b-onnx-int4-merged
- Exportación split de referencia: https://huggingface.co/andrewleech/qwen3-asr-1.7b-onnx
- wyoming-faster-whisper: no disponible (mencionado en la model card sin enlace)
- Paper, blog o repositorio adicionales: no disponibles en la información proporcionada.
