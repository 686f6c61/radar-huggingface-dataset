# existentialbirds/Inkling-2-Mini-4bit

## Resumen

Inkling-2-Mini-4bit es una cuantización mixta de precisión del modelo multimodal `thinkingmachines/Inkling-2-Mini`, desarrollado por Thinking Machines Lab y publicado por el usuario existentialbirds. El checkpoint está empaquetado en formato `mlx-vlm` para inferencia en Apple Silicon y mantiene las capacidades de texto, razonamiento, tool calling y visión del modelo original, que combina una arquitectura MoE con un esquema de capas en bucle (48 visitas de capa por token) y un total de 26.4B parámetros.

El modelo base pertenece a la familia Inkling-2, orientada a tareas de razonamiento multi-paso, generación de código y comprensión de imágenes. Esta versión cuantizada reduce el peso en disco a 17.27 GB (5.24 bits por peso) mediante una mezcla de expertos MoE en NVFP4/MXFP8 y capas densas en 4 bits afines con `group_size=64`, lo que permite ejecutarlo en un único Apple M4 Max de 48 GB.

Su relevancia práctica radica en que demuestra que un modelo MoE-VLM de 26B puede servirse en hardware de consumo con latencias de decodificación de 46.5 tok/s en modo `c1` y 93.3 tok/s agregados en `c4`, manteniendo paridad casi exacta con la versión NVFP4 de referencia (coseno de logits de primer token entre 0.9986 y 0.9996).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con capas en bucle (inkling2_loop), VLM (vision tower + language model) |
| Parametros totales | 26.4B |
| Parametros activos | no disponible |
| Longitud de contexto | 131K tokens (validado hasta 132.8K en pruebas needle) |
| Tipos de cuantizacion | Mixta: expertos MoE en NVFP4 (group_size=16) y MXFP8 (group_size=32), capas densas en 4-bit afín (group_size=64), vision tower y router/loop en BF16/FP32 |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout mlx-vlm) |
| Tamano en disco | 17.27 GB (16.08 GiB), 5.24 bpw |
| Libreria | mlx-vlm |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido MoE con visión, identificado en la model card como `inkling2_loop`. La innovación estructural principal es el esquema de bucle: cada token pasa por 48 visitas de capa, lo que incrementa la profundidad efectiva de cómputo sin aumentar proporcionalmente el número de parámetros. La torre de visión (`inkling2_vision`) se mantiene en BF16/FP32 en esta cuantización, y el router y el estado del bucle también conservan precisión completa, mientras que los expertos enrutados MoE conservan sus formatos de origen (NVFP4 para capas 0-19, MXFP8 para capas 20-23).

Esta versión concreta es una conversión de cuantización realizada con `mlx_vlm.convert -q --q-bits 4 --mtp`, no un reentrenamiento. Las capas densas de texto (atención, `embed_tokens` y `lm_head`) se cuantizan a 4 bits afines con `group_size=64`, reduciendo la lectura de decodificación de 6.30 a 3.03 GB por token. La model card no proporciona detalles sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo (hasta 131K tokens).
- Razonamiento multi-paso con niveles de esfuerzo configurables vía `reasoning_effort` (`none`, `low`, `medium`, `high`; por defecto 0.9).
- Tool calling nativo bajo el esquema `inkling`, validado en las pruebas del autor.
- Comprensión de imágenes (pipeline image-text-to-text, validado con `image_url`).
- Generación de código, con soporte de decodificación especulativa opcional mediante el drafter DSpark para cargas de código (54.3 tok/s a T=0.6).
- Capacidades multilingües limitadas al inglés según la model card.
- Integración con servidor `mlx_vlm.server` con soporte de multi-stream y `max-num-seqs`.

## Casos de uso

- Asistente de código en local sobre Apple Silicon: con el drafter DSpark y decodificación especulativa alcanza 54.3 tok/s en generación de código, suficiente para autocompletado interactivo y refactorización en un M4 Max sin GPU dedicada.
- Análisis de documentos con imágenes en contexto largo: la ventana de 131K tokens y la torre de visión permiten procesar capturas, diagramas y texto combinados; las pruebas needle recuperan 3/3 exactos a 132.8K tokens.
- Agentes con tool calling: el modelo emite llamadas de herramienta bajo el esquema `inkling`, validado en las pruebas de concurrencia, lo que permite orquestar pipelines multi-paso con APIs externas.
- Servicio de chat multi-usuario en hardware de consumo: con `--max-num-seqs 4` y `--cache-limit 4294967296`, el servidor `mlx_vlm` sostiene 93.3 tok/s agregados en `c4` con un pico de 23.9 GiB, viable en un M4 Max de 48 GB.
- Razonamiento con esfuerzo ajustable: para tareas de análisis que requieren cadenas de pensamiento más largas se sube `reasoning_effort` a `high`; para respuestas rápidas se baja a `none`, equilibrando latencia y calidad.
- Inferencia de solo texto de baja latencia con Merlin: el binario Rust + Metal elimina Python y alcanza 98-103 tok/s en `c1` en M4 Max, adecuado para asistentes de terminal o integraciones en herramientas CLI.
- Procesamiento por lotes en local para prototipado de investigación: la cuantización mixta mantiene paridad de logits (KL 0.00000 nats frente a NVFP4) y permite experimentar con un VLM de 26B en un portátil.

## Benchmarks y rendimiento

Resultados medidos en Apple M4 Max 40c GPU, 48 GB, macOS 26.6.1, `mlx 0.32.5`, T=0.6, `reasoning_effort="none"`:

| Metrica | Base NVFP4 | mlx-vlm stock + 4-bit | perf/inkling2-serving + flags |
|---|---:|---:|---:|
| Decode `c1` (mediana de 6) | 33.1 tok/s | 44.1 tok/s | 46.5 tok/s |
| Decode agregado `c4` | 16.2-34.7 tok/s (swap) | 79.4 tok/s | 93.3 tok/s |
| Prefill en frío (3.3K / 25.6K) | 333 / 307 tok/s | 551 / 524 tok/s | 591 / 547 tok/s |
| TTFT corto / arranque | 245 ms / 9.2 s | 198 ms / 7.3 s | 196 ms / 5.3 s |
| Memoria pico (ctx <= 33K) | 34.3 GiB | 29.9 GiB | 23.9 GiB |

Validación adicional a T=0: coseno de logits de primer token 0.9986-0.9996 y KL 0.00000 nats frente a NVFP4; recuperación needle 3/3 exacta a 33.2K (23.9 GiB) y 3/3 a 132.8K (22.7 tok/s de decode, 30.1 GiB); soak concurrente 6/6 exacto en 2 streams de 67.3K (25.2 GiB). Merlin en `c1` texto: 98-103 tok/s, y 100.5-101.0 tok/s con `--kv-f32` (paridad greedy 128/128 frente a MLX FP32, KL 7.21e-9 nats).

## Requisitos de hardware

- VRAM/unified memory estimada: 23.9 GiB de pico con contexto de hasta 33K; 30.1 GiB con contexto de 132.8K; 25.2 GiB en 2 streams concurrentes de 67.3K.
- Hardware de referencia: Apple M4 Max de 48 GB (40 núcleos GPU), macOS 26.6.1.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) por el pico de memoria; requiere al menos 32 GB de memoria unificada en Apple Silicon, con 48 GB recomendados para contexto largo o concurrencia.
- Despliegue con `mlx_vlm.server` (fork `existential-birds/mlx-vlm@f871d0b7`), con flags `--prefill-step-size 512` (limita máscaras de atención a 6.1 GiB frente a 24.3 GiB con 2048), `--cache-limit 4294967296` y `--max-num-seqs 4`.
- Despliegue solo texto con Merlin (Rust + Metal, macOS en Apple Silicon, Rust 1.92+, Xcode/Metal Toolchain), con `--chain 8` y `--kv-f32` opcional.
- Decodificación especulativa con el drafter `existentialbirds/Inkling-2-Mini-DSpark-mlx-vlm-4bit` (`--draft-kind dflash --draft-block-size 5`), recomendada solo para código y no para prosa muestreada o lotes `c4`.
- Throughput esperado: 46.5 tok/s en `c1` y 93.3 tok/s agregados en `c4` con el fork optimizado; 98-103 tok/s en `c1` texto con Merlin; 54.3 tok/s en código con DSpark a T=0.6.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-4bit (este) | 26.4B | 131K | mlx-vlm, Apple Silicon | Apache 2.0 | Cuantización mixta 4-bit, VLM, tool calling |
| thinkingmachines/Inkling-2-Mini (base) | 26.4B | no disponible en la información | NVFP4, requiere más memoria | Apache 2.0 | Referencia de paridad; 33.1 tok/s `c1` en M4 Max |
| Inkling-2-Mini-DSpark-mlx-vlm-4bit | no disponible | no disponible | mlx-vlm, Apple Silicon | Apache 2.0 | Drafter para decodificación especulativa, no modelo autónomo |

No se dispone en la información proporcionada de comparativas con modelos de otros fabricantes del mismo tamaño o categoría.

## Limitaciones y advertencias

- Idioma: la model card declara únicamente inglés; el rendimiento en castellano no está validado.
- La cuantización mixta mantiene paridad casi exacta con NVFP4, pero introduce desviaciones menores en los logits (coseno 0.9986-0.9996); no es equivalente bit a bit al modelo base.
- El fork de `mlx-vlm` necesario (`perf/inkling2-serving`) no es la versión upstream; requiere instalación desde Git y puede divergir de la rama principal.
- El uso de `--prefill-step-size 2048` con contexto de 131K dispara la máscara de atención a 24.3 GiB, lo que puede provocar swap o OOM en máquinas de 48 GB.
- La decodificación especulativa DSpark solo está recomendada para código; en prosa muestreada o lotes `c4` debe desactivarse.
- Sujeto a la Model Acceptable Use Policy de Thinking Machines Lab además de la licencia Apache 2.0; conviene revisar las notas de seguridad y la documentación de datos de entrenamiento del modelo base.
- Riesgo de alucinación inherente a modelos generativos; no se han publicado evaluaciones de sesgo en la información disponible.
- Sin soporte de audio ni otras modalidades más allá de texto e imagen.

## Enlaces

- Hugging Face: https://huggingface.co/existentialbirds/Inkling-2-Mini-4bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter DSpark: https://huggingface.co/existentialbirds/Inkling-2-Mini-DSpark-mlx-vlm-4bit
- Fork mlx-vlm: https://github.com/existential-birds/mlx-vlm/tree/perf/inkling2-serving
- Merlin (Rust + Metal): https://github.com/existential-birds/merlin
- Peregrine (benchmarks): https://github.com/existential-birds/peregrine
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Documentación de datos de entrenamiento: https://thinkingmachines.ai/training-data-documentation/
