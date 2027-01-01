# cstr/trocr-medieval-base-GGUF

## Resumen

`cstr/trocr-medieval-base-GGUF` es la conversión a formato GGUF del modelo `medieval-data/trocr-medieval-base`, un TrOCR (`VisionEncoderDecoderModel`) especializado en reconocimiento de texto manuscrito (HTR) y OCR sobre líneas de manuscritos medievales. Deriva de `microsoft/trocr-base-handwritten` (MIT) y ha sido ajustado sucesivamente sobre el corpus CATMuS/medieval y sobre `medieval-data/trocr-medieval-latin-caroline`.

El modelo tiene 333.921.792 parámetros y combina un encoder ViT-B (12 capas, 768 dimensiones, 12 cabezas, parches de 16×16 sobre entradas de 384×384) con un decoder Transformer de 12 capas, 1024 dimensiones, 16 cabezas y FFN de 4096, con `lm_head` atado a los embeddings. El vocabulario es un tokenizador GPT-2 Byte-Level BPE de 50.265 tokens. La tarea es image-to-text: recibe una imagen de línea manuscrita y devuelve la transcripción.

Su relevancia es doble: por un lado, cubre un nicho poco servido (transcripción automática de escrituras latinas medievales: textualis, hybrida, semihybrida, cursiva, humanística y praegótica); por otro, el repo publica únicamente dos artefactos (F16 y Q8_0) con evidencia de paridad frente a PyTorch y un barrido de cuantización documentado. Advertencia importante: el GGUF usa la arquitectura `general.architecture = trocr` y **no es compatible con llama.cpp**; requiere el runtime de CrispEmbed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VisionEncoderDecoder (ViT-B encoder + Transformer decoder), `general.architecture = trocr` en GGUF |
| Parametros totales | 333.921.792 (480 tensores) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo image-to-text sobre una línea; sin ventana de contexto de texto publicada) |
| Tipos de cuantizacion | F16 y Q8_0 publicados; barrido interno con F32, Q6_K, Q5_K, Q5_0, Q4_K, Q4_0 e IQ4_NL (no publicados) |
| Idiomas soportados | la (latín), fr (francés), es (español) |
| Licencia | MIT |
| Formato de pesos | GGUF (solo CrispEmbed; no compatible con llama.cpp) |

Detalles del encoder: ViT-B, 12 capas, 768 dimensiones, 12 cabezas, parches de 16, `qkv_bias=false`, GELU exacta, epsilon 1e-12. Detalles del decoder: 12 capas, 1024 dimensiones, 16 cabezas, FFN de 4096, `scale_embedding=false`, gelu, layernorm en embeddings, epsilon 1e-5. Preprocesado: RGB, resize bilineal (Pillow, resample 2) a 384×384, división por 255, media y desviación 0,5. Tokens especiales: `decoder_start_token_id=0`, `eos=2`, `pad=1`.

## Arquitectura y entrenamiento

El modelo es un `VisionEncoderDecoderModel` de la familia TrOCR. El encoder ViT procesa la imagen de la línea manuscrita y produce una secuencia de embeddings de parche; el decoder autoregresivo atiende a esa secuencia mediante atención cruzada y genera los tokens de la transcripción. La `lm_head` está atada a los embeddings del decoder (`dec.d.embed_tokens.weight`), lo que reduce el número de parámetros efectivos del vocabulario.

El entrenamiento es por ajuste fino encadenado: parte de `microsoft/trocr-base-handwritten`, se ajusta sobre líneas de manuscritos medievales de CATMuS (`CATMuS/medieval`, licencia CC-BY-4.0, no redistribuido en este repo) y pasa por un segundo ajuste con `medieval-data/trocr-medieval-latin-caroline`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO. La revisión fijada del modelo base es `2b54c9eba9966d12e7cfe9ac7f033648897d0561`; la del dataset, `e11965909ba89dea89476f665fc4d8541b0bf7a1`, configuración `default`, split `test` de 22.590 líneas.

La conversión a GGUF se realizó con `models/convert-trocr-to-gguf.py --fp16` (normas y sesgos 1-D en F32) y la cuantización con `crispembed-quantize ... q8_0` desde la F16, sin overrides por tensor. La Q8_0 es reproducible byte a byte desde la F16 con una build Release de CPU. La auditoría de precisión de tensores indica que cada archivo cuantizado conserva 282 tensores F32 (normas y sesgos 1-D más la tabla de posiciones 3-D, cls y pooler) y 40 tensores F16 (convolución de parches 4-D, embeddings y pesos ViT FFN/dense protegidos por la guarda `.dense.` del cuantizador); Q8_0 escribe 158 matrices Q8_0, Q6_K 156 matrices Q6_K más 2 tablas Q8_0, y las recetas de 4 bits 156 matrices Q4_K/Q4_0/IQ4_NL/Q5_0 más 2 tablas Q8_0.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) y OCR sobre líneas aisladas de manuscritos medievales.
- Transcripción en latín, francés y español, con foco en escrituras latinas medievales: textualis, hybrida, semihybrida, cursiva, humanística y praegótica.
- Image-to-text con decoder autoregresivo y decodificación greedy (el pipeline reportado es greedy decode).
- Manejo de vocabulario GPT-2 Byte-Level BPE de 50.265 tokens (cobertura robusta de texto con truncatura byte a byte).
- No dispone de tool calling, function calling, modo agente, modo de razonamiento explícito, ni capacidades de audio o visión generalista más allá de la imagen de la línea.
- No es un modelo de chat: no tiene plantilla de conversación ni soporte multirronda.

## Casos de uso

- Digitalización de archivos catedralicios y monásticos: pasar miles de líneas escaneadas a texto plano con un modelo afinado específicamente en escrituras medievales, que evita los fallos característicos de los OCR generalistas sobre letra gótica o cursiva.
- Proyectos de edición crítica asistida: transcripción previa automática de un manuscrito que el investigador luego corrige, reduciendo el trabajo manual en colecciones con escrituras homogéneas.
- Enriquecimiento de corpus históricos: alimentar repositorios de texto latino medieval y francés/español antiguo con transcripciones iniciales que se validan manualmente antes de su publicación.
- Búsqueda y recuperación sobre fondos documentales: indexar líneas transcritas para construir buscadores de archivo sobre documentos hasta ahora solo imágenes.
- Evaluación y benchmarking de HTR: usar el modelo como línea base reproducible (con las hashes SHA-256 publicadas) para comparar pipelines de transcripción en escrituras medievales.
- Integración en un flujo CrispEmbed: si el resto del stack ya desplega modelos con CrispEmbed, este GGUF se sirve con el runtime de TrOCR incluido (`-m trocr-medieval-base`, `-m trocr-medieval-base-f16`, `-m trocr-medieval-base-q8_0` o ruta local) sin necesidad de cargar transformers.
- Servicio de bajo recurso en CPU: la Q8_0 de 417,8 MB permite transcripción en servidores modestos, y la evidencia publicada se ejecutó en 4 hilos de CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.): el modelo no es un LLM de propósito general y no se reportan esas métricas.

La evidencia disponible es de paridad numérica y de cuantización, ejecutada en CPU el 1 de enero de 2027 (`tests/results/trocr-medieval/20270101/` en CrispEmbed):

- Paridad por etapas con PyTorch 4.57.1 (`VisionEncoderDecoderModel` + `TrOCRProcessor`): F32 con 221 etapas todas PASS a cos_min 1.0000000, texto decodificado, tokens y argmax idénticos; F16 todas PASS a cos_min ≥ 0,9997 con texto y tokens idénticos y 0 discrepancias de argmax.
- Barrido de cuantización sobre 3 líneas reales de test de CATMuS/medieval, partiendo de F16:

| Receta | Tamano | Lineas iguales a la referencia | Discrepancias de argmax | logits cos_global min |
|---|---:|---:|---:|---:|
| f32 | 1336.5 MB | 3/3 | 0/43 | 1.000000 |
| f16 | 669.3 MB | 3/3 | 0/43 | 1.000000 |
| q8_0 | 417.8 MB | 3/3 | 0/43 | 0.999455 |
| q6_k | 365.4 MB | 3/3 | 0/43 | 0.998255 |
| q5_k | 336.7 MB | 2/3 | 8/42 | 0.948218 |
| q4_k | 309.7 MB | 2/3 | 5/43 | 0.971639 |
| q4_0 | 309.7 MB | 1/3 | 11/43 | 0.022633 |
| iq4_nl | 309.7 MB | 2/3 | 9/43 | 0.714220 |
| q5_0 | 336.7 MB | 3/3 | 0/43 | 0.976842 |

El autor recomienda publicar F16 (referencia) y Q8_0 (conservadora: 3/3 líneas y 0/43 discrepancias de argmax). Q6_K y las recetas de 4 bits o Q5 cambian el texto decodificado o producen discrepancias de argmax; Q6_K mantuvo 3/3 líneas en base pero falló en print y textualis. No se publica ningún artefacto por debajo de 8 bits.

- Panel held-out de CER/WER sobre CATMuS/medieval: 60 líneas (10 por escritura: Textualis, Hybrida, Semihybrida, Cursiva, Humanistica, Praegothica), revisión `e11965909ba89dea89476f665fc4d8541b0bf7a1`, split `test`, decodificación greedy en 4 hilos de CPU. Los valores concretos de CER/WER no aparecen en la información disponible (el texto del punto de evidencia queda truncado).

## Requisitos de hardware

- VRAM estimada: en torno a 670 MB para F16 y unos 420 MB para Q8_0 en lo que respecta a pesos; el pico real de inferencia es mayor por las activaciones del ViT a 384×384 y la caché KV del decoder, pero no se publica una cifra medida.
- GPU recomendadas: no hay datos concretos. Por tamaño, cualquier GPU con ≥ 2 GB de VRAM puede cargar los pesos; el modelo se validó en CPU, no en GPU, en los resultados publicados.
- Cabe en GPU consumer: sí, cualquier RTX con al menos 2 GB de VRAM (por ejemplo, RTX 3050 o superiores) y también en GPUs integradas con suficiente memoria compartida, aunque no hay rendimiento medido en estos casos.
- Opciones de despliegue: exclusivamente CrispEmbed (runtime TrOCR incluido). **No compatible con llama.cpp**, y por extensión tampoco con Ollama, vLLM o TGI basados en llama.cpp; no se menciona soporte en TGI/vLLM en la información disponible.
- Latencia y throughput: no disponible. Los tests de cuantización se ejecutaron con decodificación greedy en 4 hilos de CPU, sin publicar tiempos por línea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `cstr/trocr-medieval-base-GGUF` | 333.921.792 | imagen 384×384, sin contexto de texto publicado | MIT | GGUF solo para CrispEmbed | F16 y Q8_0 con evidencia de paridad y barrido de cuantización |
| `medieval-data/trocr-medieval-base` | 333.921.792 (mismo modelo) | imagen 384×384 | MIT | Safetensors en Hugging Face (transformers) | Modelo base del que deriva esta conversión |
| `microsoft/trocr-base-handwritten` | ~334 M (TrOCR base) | imagen 384×384 | MIT | Hugging Face / transformers | Origen del ajuste fino; no especializado en escrituras medievales |
| TrOCR large (`microsoft/trocr-large-handwritten`) | no disponible en la información | imagen 384×384 | MIT | Hugging Face / transformers | Alternativa de mayor tamaño; rendimiento medieval no documentado aquí |

No se dispone de benchmarks comparativos numéricos frente a estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El GGUF usa la arquitectura `general.architecture = trocr` y es **solo para CrispEmbed**: no cargará en llama.cpp ni en runtimes derivados que no implementen TrOCR.
- Solo se publican dos artefactos (F16 y Q8_0). Las recetas Q6_K, Q5 y 4 bits fueron descartadas por el propio autor: alteran el texto decodificado o generan discrepancias de argmax. No usar cuantizaciones externas sin recalcular el CER/WER.
- El modelo trabaja sobre líneas aisladas de manuscrito; no detecta líneas ni segmenta páginas, ni maneja texto impreso moderno de forma fiable.
- El ámbito lingüístico está restringido a latín, francés y español históricos; la calidad fuera de estos idiomas o de otras familias de escritura no está documentada.
- La evaluación de CER/WER se hizo sobre 60 líneas de test de CATMuS/medieval, una muestra pequeña (10 líneas por escritura); no hay medición de sesgos por regiones, datación o autores.
- Los errores típicos de un decoder autorregresivo se manifiestan como sustituciones y omisiones de letras o palabras; en transcripción histórica esto afecta a nombres propios y abreviaturas, por lo que la validación humana sigue siendo necesaria en producción.
- El dataset CATMuS/medieval no se redistribuye en este repo (es CC-BY-4.0); cualquier uso debe respetar las condiciones de cada upstream.
- El modelo base tiene etiquetas de autoría y revisiones fijadas en `LICENSE`, `NOTICE` y `UPSTREAM.md`; conservar esos archivos al redistribuir.
- El repo no tiene descargas ni likes en el momento de esta ficha (0/0), y el modelo base se creó y actualizó el mismo día; no hay evidencia de uso en producción ni historial de mantenimiento.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/cstr/trocr-medieval-base-GGUF
- Modelo base: https://huggingface.co/medieval-data/trocr-medieval-base
- Modelo de ajuste intermedio: https://huggingface.co/medieval-data/trocr-medieval-latin-caroline
- Modelo original: https://huggingface.co/microsoft/trocr-base-handwritten
- Runtime CrispEmbed: https://github.com/CrispStrobe/CrispEmbed
- Dataset CATMuS/medieval: no disponible (no se proporciona un enlace directo en la información suministrada)
