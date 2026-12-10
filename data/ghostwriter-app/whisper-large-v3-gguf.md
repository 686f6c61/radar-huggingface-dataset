# ghostwriter-app/whisper-large-v3-gguf

## Resumen

whisper-large-v3-gguf es una conversión al formato GGUF del modelo de reconocimiento automático del habla (ASR) openai/whisper-large-v3, publicada por el usuario ghostwriter-app para su uso con el motor de inferencia transcribe.cpp. El modelo original, desarrollado por OpenAI, es un transformer encoder-decoder de aproximadamente 1.543 millones de parámetros que resuelve la transcripción multilingüe, la detección de idioma y la traducción de voz a texto en inglés. La versión GGUF mantiene la arquitectura y los pesos del original, pero los cuantiza para reducir el espacio en disco y el consumo de memoria, lo que facilita su despliegue en hardware modesto.

La relevancia de esta ficha radica en que traslada un modelo de referencia en ASR a un ecosistema de inferencia local eficiente. Frente al checkpoint original en safetensors, la conversión GGUF permite ejecutar whisper-large-v3 en CPU y en GPUs de consumo con cuantizaciones que van de Q4_K_M (997 MB) a F16 (3,11 GB), con una degradación de WER mínima en inglés (1,86 % en Q4_K_M frente a 1,81 % en F16 sobre LibriSpeech test-clean). El modelo cubre 99 idiomas, incluye detección automática de idioma, marcas de tiempo a nivel de segmento y traducción al inglés, y se distribuye con licencia Apache 2.0.

La conversión se realizó a partir del commit 06f233f del modelo original (fijado el 25 de abril de 2026) y se validó contra la referencia de transformers en el commit 0a26478 de transcribe.cpp el 13 de septiembre de 2026. El repositorio tiene un tamaño de 8,2 GB y, en el momento de la consulta, no registraba descargas ni likes, lo que sugiere una publicación reciente o de nicho.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parámetros totales | 1.543.516.688 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de audio de 30 segundos con decodificación por fragmentos para audio largo |
| Tipos de cuantización | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | 99 idiomas (af, am, ar, as, az, ba, be, bg, bn, bo, br, bs, ca, cs, cy, da, de, el, en, es, et, eu, fa, fi, fo, fr, gl, gu, haw, ha, he, hi, hr, ht, hu, hy, id, is, it, ja, jw, ka, kk, km, kn, ko, la, lb, ln, lo, lt, lv, mg, mi, mk, ml, mn, mr, ms, mt, my, ne, nl, nn, no, oc, pa, pl, ps, pt, ro, ru, sa, sd, si, sk, sl, sn, so, sq, sr, su, sv, sw, ta, te, tg, th, tk, tl, tr, tt, uk, ur, uz, vi, yi, yo, yue, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (transcribe.cpp) |
| Modelo base | openai/whisper-large-v3 (commit 06f233f) |
| Entrada de audio | mel de 128 bins |
| Tamaño del repositorio | 8,2 GB |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper large-v3: un transformer encoder-decoder con atención completa, entrenado por OpenAI para ASR multitarea. El encoder procesa espectrogramas mel de 128 bins (frente a los 80 bins de las versiones anteriores) y el decoder genera tokens de texto condicionados por el audio y por tokens de control de tarea e idioma. El modelo original se entrenó con 680.000 horas de audio supervisado multilingüe y multitarea, combinando datos de transcripción, traducción y detección de idioma. La familia v3 incorpora el cantonés (yue) y amplía el vocabulario de tokens de idioma.

La conversión a GGUF no modifica el entrenamiento ni los pesos más allá de la cuantización. La model card indica que se partió del commit 06f233f del modelo base y se validó contra la implementación de referencia de transformers en el commit 0a26478 de transcribe.cpp. Las innovaciones destacables del original que se conservan son la decodificación por ventanas de 30 segundos con solapamiento para audio largo, la detección automática de idioma y la capacidad de traducción de voz a texto en inglés desde cualquier idioma soportado. La model card no detalla datos sobre RLHF, DPO ni composición exacta del dataset de entrenamiento original.

## Capacidades

- Transcripción de voz a texto multilingüe en 99 idiomas, con calidad especialmente alta en inglés, español, italiano, portugués, alemán, francés, neerlandés, polaco y ruso.
- Detección automática de idioma (`lang_detect: true`).
- Traducción de voz a texto en inglés desde cualquier idioma soportado (`translate: true`).
- Marcas de tiempo a nivel de segmento (`timestamps: segment`).
- Procesamiento de audio largo mediante decodificación por fragmentos con ventanas de 30 segundos.
- No soporta streaming (`streaming: false`): requiere audio completo o fragmentos cerrados.
- No es un modelo de texto generativo general ni soporta tool calling, agentes o razonamiento multi-paso; su tarea es exclusivamente ASR y traducción de voz.

## Casos de uso

- Transcripción de reuniones y entrevistas: el modelo procesa audio largo mediante decodificación por fragmentos y genera marcas de tiempo por segmento, lo que permite alinear la transcripción con el audio en herramientas de actas o subtitulado.
- Subtitulado automático de vídeo: con marcas de tiempo a nivel de segmento y buen WER en español (2,70 % en FLEURS) e italiano (2,54 %), es adecuado para generar subtítulos en plataformas de contenido o pipelines de postproducción.
- Traducción de contenido audiovisual al inglés: la capacidad `translate` permite convertir audio en cualquier idioma soportado a texto en inglés, útil para publicar transcripciones en inglés de material original en otras lenguas.
- Atención al cliente basada en voz: la detección automática de idioma y el soporte de 99 lenguas permiten transcribir llamadas multilingües antes de pasarlas a un sistema de análisis o a un LLM.
- Archivado y búsqueda de grabaciones: la transcripción con marcas de tiempo facilita indexar audio histórico y habilitar búsqueda por texto en archivos de radio, podcasts o reuniones.
- Despliegue en hardware de consumo: con la cuantización Q4_K_M (997 MB) el modelo cabe en equipos modestos y permite transcripción local sin enviar audio a servicios externos, relevante por privacidad y coste.
- Investigación lingüística y evaluación de ASR: los WER por idioma publicados en la model card permiten comparar el rendimiento del modelo en distintas lenguas y cuantizaciones.

## Benchmarks y rendimiento

WER sobre LibriSpeech test-clean (2.620 enunciados, batch size 1, sin marcas de tiempo), según la model card:

| Cuantización | Tamaño | WER LibriSpeech test-clean |
|---|---:|---:|
| F16 | 3,11 GB | 1,81 % |
| Q8_0 | 1,67 GB | 1,82 % |
| Q6_K | 1,30 GB | 1,83 % |
| Q5_K_M | 1,16 GB | 1,84 % |
| Q4_K_M | 997 MB | 1,86 % |

El dato autodeclarado por OpenAI para el mismo split es 2,01 %. Ambos se decodificaron sin marcas de tiempo.

WER/CER en FLEURS con cuantización Q8_0 (selección de los idiomas con mejor y peor resultado):

| Idioma | Métrica | Q8_0 |
|---|---|---:|
| Español (es) | WER | 2,70 |
| Italiano (it) | WER | 2,54 |
| Inglés (en) | WER | 4,03 |
| Alemán (de) | WER | 4,13 |
| Francés (fr) | WER | 5,39 |
| Neerlandés (nl) | WER | 5,42 |
| Ruso (ru) | WER | 4,96 |
| Polaco (pl) | WER | 4,69 |
| Portugués (pt) | WER | 3,88 |
| Catalán (ca) | WER | 4,97 |
| Japonés (ja) | CER | 4,81 |
| Coreano (ko) | CER | 4,89 |
| Chino (zh) | CER | 7,98 |
| Tailandés (th) | CER | 8,78 |
| Cantonés (yue) | CER | 22,06 |
| Bengalí (bn) | WER | 55,03 |
| Tamil (ta) | WER | 20,04 |
| Amárico (am) | WER | 132,70 |
| Sindhi (sd) | WER | 184,20 |
| Sinhala (si) | WER | 115,38 |
| Jemer (km) | CER | 101,09 |
| Lao (lo) | CER | 100,28 |
| Birmano (my) | CER | 143,39 |

Rendimiento en tiempo real (RTF, factor de tiempo real; valores menores indican más rápido que tiempo real):

| Plataforma | Backend | RTF |
|---|---|---:|
| Apple M4 Max | CPU | 3,67 |
| Apple M4 Max | Metal | 17,25 |
| AMD Ryzen 7 4750U | CPU | 0,97 |
| AMD Ryzen 7 4750U | Vulkan | 1,99 |

## Requisitos de hardware

- VRAM/memoria estimada: F16 requiere unos 3,11 GB de pesos más overhead de inferencia; Q8_0 unos 1,67 GB; Q6_K 1,30 GB; Q5_K_M 1,16 GB; Q4_K_M 997 MB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para F16 y 2 GB para Q4_K_M. Para uso intensivo, A100, H100 o RTX 4090 ofrecen margen sobrado; en el extremo de consumo, una RTX 3060 o superior ejecuta sin problemas las cuantizaciones bajas.
- Cabe en GPU de consumo: sí, incluso en iGPU y en CPU. La cuantización Q4_K_M (997 MB) es la opción más ligera para equipos con poca memoria.
- Opciones de despliegue: transcribe.cpp (motor nativo del formato), con backends CPU, Metal y Vulkan. No se indica compatibilidad con llama.cpp, vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: los RTF publicados muestran que en un Ryzen 7 4750U con CPU se procesa audio a 0,97 veces el tiempo real (ligeramente más rápido que tiempo real) y con Vulkan a 1,99 (más lento que tiempo real). En un Apple M4 Max los valores de RTF son 3,67 en CPU y 17,25 en Metal, lo que indica que en esa plataforma la inferencia es más lenta que tiempo real con los ajustes medidos. No se dispone de datos de throughput en GPU dedicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto de audio | Licencia | Formato |
|---|---:|---|---|---|---|
| whisper-large-v3-gguf (este) | 1.543 M | 99 | ventanas de 30 s con decodificación por fragmentos | Apache 2.0 | GGUF |
| openai/whisper-large-v3 | 1.543 M | 99 | ventanas de 30 s con decodificación por fragmentos | Apache 2.0 | safetensors |
| whisper-large-v2 | 1.550 M | 99 (sin yue) | ventanas de 30 s | Apache 2.0 | safetensors |
| whisper-medium | 769 M | 99 | ventanas de 30 s | Apache 2.0 | safetensors |

La comparación con whisper-large-v3 original es directa: mismos pesos y arquitectura, con la diferencia de que la versión GGUF está cuantizada y empaquetada para transcribe.cpp, lo que reduce el tamaño y el coste de memoria a cambio de una degradación mínima del WER (1,86 % frente a 1,81 % en Q4_K_M). Frente a whisper-large-v2, la v3 añade el cantonés y usa entrada mel de 128 bins. Frente a whisper-medium, este modelo ofrece mayor precisión a costa de más parámetros y memoria. No se dispone de datos de benchmarks comparativos con otros motores ASR en la información proporcionada.

## Limitaciones y advertencias

- El WER es muy desigual entre idiomas: mientras que en español, italiano, inglés, alemán y francés se mantiene por debajo del 6 %, en amárico (132,70), sindhi (184,20), birmano (143,39) o jemer (101,09) el modelo es prácticamente inutilizable.
- No soporta streaming (`streaming: false`): requiere audio completo o fragmentos cerrados, lo que limita su uso en transcripción en vivo.
- Las marcas de tiempo son solo a nivel de segmento, no a nivel de palabra.
- La cuantización introduce una degradación pequeña pero medible: el WER en LibriSpeech test-clean pasa de 1,81 % en F16 a 1,86 % en Q4_K_M.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la conversión la publica un usuario tercero (ghostwriter-app), no OpenAI; conviene validar los pesos antes de usarlos en producción.
- Los RTF publicados en Apple M4 Max (3,67 en CPU y 17,25 en Metal) indican que en esa plataforma la inferencia es más lenta que tiempo real con los ajustes medidos, lo que desaconseja su uso para procesamiento masivo en ese hardware.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base y citar adecuadamente a OpenAI y al conversor.
- Riesgo de alucinación en audio con ruido, silencios largos o música; es un comportamiento conocido de la familia Whisper y no se corrige en la conversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ghostwriter-app/whisper-large-v3-gguf
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Commit del modelo base: https://huggingface.co/openai/whisper-large-v3/commit/06f233f
- Motor transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validación de transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/0a26478
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Descarga F16: https://huggingface.co/handy-computer/whisper-large-v3-gguf/resolve/main/whisper-large-v3-F16.gguf
- Descarga Q8_0: https://huggingface.co/handy-computer/whisper-large-v3-gguf/resolve/main/whisper-large-v3-Q8_0.gguf
- Descarga Q6_K: https://huggingface.co/handy-computer/whisper-large-v3-gguf/resolve/main/whisper-large-v3-Q6_K.gguf
- Descarga Q5_K_M: https://huggingface.co/handy-computer/whisper-large-v3-gguf/resolve/main/whisper-large-v3-Q5_K_M.gguf
- Descarga Q4_K_M: https://huggingface.co/handy-computer/whisper-large-v3-gguf/resolve/main/whisper-large-v3-Q4_K_M.gguf
