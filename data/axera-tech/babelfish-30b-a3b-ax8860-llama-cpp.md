# AXERA-TECH/Babelfish-30B-A3B-AX8860-llama.cpp

## Resumen

Babelfish-30B-A3B-AX8860-llama.cpp es una conversión cuantizada en formato GGUF del modelo Babelfish-30B-A3B (base: timekettle/Babelfish-SimulST), publicada por AXERA-TECH para ejecutarse sobre el SoC de inferencia AX8860 de Axera Semiconductor mediante el backend `ggml-axera` de llama.cpp. El modelo original es un sistema de traducción simultánea de voz bidireccional inglés-chino (SimulST) de tipo audio-text-to-text, construido sobre una arquitectura MoE derivada de Qwen3-Omni: 48 capas GQA con 128 expertos y Top-8, más un codificador de audio Whisper-Conv de 32 capas.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar un modelo MoE de 30.532.665.537 parámetros con capacidades de audio en un chip de borde (edge) con 4 núcleos NPU y DDR a 8533 MT/s, alcanzando velocidades de decodificación cercanas a 49 tokens/s en texto y 45-47 tokens/s en traducción de voz con un TTFT de 260 ms. El repositorio incluye binarios estáticos, kernels `.axmodel` precompilados y scripts de despliegue con servidor compatible con OpenAI para hasta 8 peticiones concurrentes y 65.536 tokens de contexto.

La licencia Apache-2.0 y la disponibilidad de pesos en GGUF (17,4 GB) lo convierten en una opción práctica para integración en dispositivos de traducción simultánea, asistentes de voz multilingües y pipelines de subtitulado en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con GQA (48 capas, 128 expertos, Top-8) + codificador de audio Whisper-Conv de 32 capas |
| Parametros totales | 30.532.665.537 |
| Parametros activos | No disponible (Top-8 de 128 expertos; no se explicita el número de parámetros activos) |
| Longitud de contexto | 65.536 tokens (KV cache BF16 paginado a 256 tokens) |
| Tipos de cuantizacion | NVFP4 (formato propietario de `ggml-axera` con layout `.scale`); el codificador de audio se distribuye en F16 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`Babelfish-30B-A3B-NVFP4.gguf`, 17,4 GB) + `mmproj-Babelfish-30B-A3B-F16.gguf` (1,3 GB, no incluido en el repo) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE de tipo transformer con atención GQA en 48 capas y 128 expertos con enrutamiento Top-8, sobre la base del modelo Qwen3-Omni, según las etiquetas del repositorio. La parte de audio se resuelve mediante un codificador Whisper-Conv de 32 capas que se ejecuta como kernel `.axmodel` en los 4 núcleos NPU del AX8860 (3,9 MB, 31,8 ms para un WAV de 4,32 s). El modelo base es timekettle/Babelfish-SimulST, orientado a traducción simultánea de voz (SimulST).

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicó RLHF, DPO u otras técnicas de alineación. La innovación técnica destacable en esta publicación es la cuantización NVFP4 específica para el backend `ggml-axera`, con kernels de prefill y decode fusionados, caché KV paginada y soporte de prompt caching para concurrencia.

## Capacidades

- Traducción simultánea de voz bidireccional inglés-chino (entrada de audio, salida de texto traducido).
- Generación de texto puro (modo `-t` sin necesidad del codificador de audio).
- Razonamiento y respuesta a instrucciones en inglés y chino.
- Procesamiento multimodal audio-texto (`input_audio` en la API compatible con OpenAI).
- Servidor HTTP compatible con OpenAI para integración en aplicaciones existentes.
- Concurrencia de hasta 8 peticiones (modo `-np 8`), con mezcla de audio y texto y reutilización de caché de prompt (`-kvu`).
- Contexto largo de hasta 65.536 tokens con KV cache paginada.
- Modo de decodificación con temperatura 0 recomendado para traducción determinista.
- No se documentan capacidades de visión, tool calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Dispositivos de traducción simultánea de voz: el modelo está diseñado para ejecutar SimulST en el SoC AX8860 con TTFT de 260 ms y velocidad de 45-47 t/s, adecuado para conversaciones cara a cara en inglés-chino con latencia subsegundo.
- Subtitulado en tiempo real en streaming: la combinación de codificador de audio Whisper-Conv (31,8 ms) y decodificación rápida permite transcribir y traducir audio en vivo en aplicaciones de vídeo o reuniones.
- Atención al cliente multilingüe en el borde: el servidor OpenAI-compatible con 8 slots concurrentes permite atender varias conversaciones simultáneas en inglés y chino sin salida a la nube.
- Integración en pipelines CI/CD de pruebas de traducción: el modo texto puro (`-t`) y la API HTTP permiten automatizar evaluaciones de calidad de traducción sobre corpus de referencia.
- Asistentes de voz embebidos en hardware: la licencia Apache-2.0 y los binarios estáticos permiten distribuir el modelo en dispositivos con NPU AX8860 sin dependencias externas.
- Investigación en cuantización NVFP4 y backends de NPU: el repositorio publica kernels, checksums y scripts reproducibles, útil para estudiar despliegues MoE de bajo bit en hardware de borde.
- Sistemas de traducción de documentos técnicos con contexto largo: los 65.536 tokens de ventana permiten traducir fragmentos extensos manteniendo coherencia terminológica.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados corresponden a mediciones de inferencia en el AX8860 (4 núcleos NPU, DDR 8533 MT/s, `-ngl 99 --temp 0`, `cache_prompt=False`, `GGML_AXERA_ASYNC=1`):

| Escenario | Métrica | Valor |
|---|---|---|
| Texto puro (N=1, prompt p=19/150/439) | Velocidad / TTFT | 48,71-48,95 t/s / 167,0-365,5 ms |
| Traducción de voz (N=1, `zh_birds_and_dinosaurs.wav`) | Velocidad / TTFT / E2E | 45,10-47,15 t/s / 259,9 ms / 490 ms |
| Codificador de audio (`en_birds.wav`, 4,32 s, 65 tokens) | Tiempo NPU | 31,8 ms |
| Prefill largo (p=1.210 / 2.510 / 4.200) | Velocidad | 1.303,4 / 1.422,9 / 1.305,6 t/s |
| Texto concurrente (N=4) | Media por usuario / agregado / TTFT | 35,51 t/s / 142,04 t/s / 449 ms |
| Texto concurrente (N=8) | Media por usuario / agregado / TTFT | 23,83 t/s / 190,62 t/s / 653 ms |
| Audio+texto concurrente (N=8, 4A+4T) | Media por usuario / agregado / TTFT | 28,34 t/s / 226,74 t/s / 1.389 ms |
| Arranque en frío | Multimodal / CLI / carga de kernels | 13,75 s / 9,63 s / 1,53-1,55 s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, BLEU u otros) en la información disponible.

## Requisitos de hardware

- VRAM/CMM: la memoria compartida del AX8860 debe ser ≥ 24 GiB según las recomendaciones del autor; el GGUF NVFP4 ocupa 17,4 GB y el codificador de audio F16, 1,3 GB.
- GPU/NPU recomendada: exclusivamente SoC Axera AX8860 con 4 núcleos NPU y DDR a 8533 MT/s; el modelo requiere el backend `ggml-axera` y los kernels `.axmodel` incluidos.
- No cabe en GPU de consumo (RTX 4090, etc.) con el formato NVFP4 propietario de `ggml-axera`; el repositorio no publica pesos estándar para CUDA.
- Despliegue: binarios estáticos `llama-mtmd-cli`, `llama-server` y `llama-completion` incluidos en el repo, con `run.sh` como entrada; requiere Linux SDK V0.9.0 o superior y exclusividad sobre los 4 núcleos NPU.
- Latencia y throughput: 48,7-49,0 t/s en texto (N=1), 45,1-47,2 t/s en voz (N=1), 190,6 t/s agregados en texto con N=8 y 226,7 t/s agregados en mezcla audio+texto con N=8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Babelfish-30B-A3B (AX8860, esta ficha) | 30,53 B (MoE 128 expertos, Top-8) | 65.536 | Audio-texto (SimulST en/zh) | Apache-2.0 | GGUF NVFP4 para `ggml-axera`; binarios y kernels en el repo |
| timekettle/Babelfish-SimulST (base) | 30,53 B (MoE) | No disponible | Audio-texto (SimulST en/zh) | Apache-2.0 | GGUF y mmproj F16 en Hugging Face |
| Qwen3-Omni (arquitectura base) | No disponible | No disponible | Audio-texto | No disponible | No disponible |
| Whisper-large-v3 (referencia ASR) | ~1,55 B | No disponible | Audio-texto (transcripción) | MIT | Disponible en múltiples formatos |

La comparativa se limita a los modelos referenciados en la información proporcionada; no se dispone de datos de benchmarks cruzados entre ellos.

## Limitaciones y advertencias

- Solo soporta inglés y chino; no se documenta cobertura de otros idiomas.
- El formato NVFP4 con layout `.scale` es propietario de `ggml-axera`; los pesos no son portables a otros backends sin reconversión.
- Requiere exclusividad sobre los 4 núcleos NPU del AX8860; no se puede ejecutar concurrentemente con otras tareas NPU.
- El codificador de audio (`mmproj-Babelfish-30B-A3B-F16.gguf`) no se distribuye en este repo y debe descargarse del modelo base; sin él, el modo multimodal no funciona.
- El consumo de CMM crece con `-c`; en concurrencia se recomienda `-kvu` y planificar ≥ 24 GiB de memoria compartida.
- No se han publicado benchmarks de calidad (BLEU, MMLU, etc.), por lo que no hay evidencia cuantitativa de precisión de traducción en la información disponible.
- Riesgo de alucinación y sesgos no documentados en la model card; al ser un modelo de traducción simultánea, la calidad puede degradarse en audio con ruido, acentos marcados o solapamiento de hablantes.
- La licencia Apache-2.0 permite uso comercial, pero el software y kernels incluidos deben verificarse contra los avisos `LICENSE`/`NOTICE` del repositorio.
- Los binarios están compilados para el SDK Linux V0.9.0+ del AX8860; versiones anteriores pueden no ser compatibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AXERA-TECH/Babelfish-30B-A3B-AX8860-llama.cpp
- Modelo base: https://huggingface.co/timekettle/Babelfish-SimulST
- Codificador de audio (mmproj F16): https://huggingface.co/timekettle/Babelfish-SimulST/blob/main/Babelfish-30B-A3B-GGUF/mmproj-Babelfish-30B-A3B-F16.gguf
- Axera Semiconductor (web corporativa): https://www.axera-tech.com/en
- Axera Semiconductor (sobre la empresa): https://www.axera-tech.com/en/about
