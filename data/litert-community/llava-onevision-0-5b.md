# litert-community/LLaVA-OneVision-0.5B

## Resumen

LLaVA-OneVision-0.5B es una conversión al formato LiteRT-LM (`.litertlm`) del modelo de visión-lenguaje llava-hf/llava-onevision-qwen2-0.5b-ov-hf, publicada por la comunidad litert-community para ejecución en dispositivo (on-device) con el runtime LiteRT-LM de Google. Combina un codificador visual SigLIP con un proyector MLP y un decodificador de lenguaje Qwen2-0.5B, lo que permite responder preguntas sobre imágenes de forma totalmente offline.

El archivo pesa aproximadamente 829 MB y está cuantizado en int8 para la torre de visión y en int4 (simétrico, blockwise-32 + OCTAV) para el decodificador, con embeddings INT8 externalizados. La ventana de contexto de la caché KV es de 2048 tokens y la entrada de imagen se redimensiona a 384×384, generando 730 tokens de imagen.

Su relevancia actual radica en que demuestra que un VLM puede ejecutarse en hardware de consumo y móvil (Galaxy S26, Apple M4 Max) con latencias de decodificación de 69,5 a 239,3 tok/s según backend, y con licencia Apache 2.0, lo que facilita su integración en aplicaciones de borde sin dependencia de la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SigLIP (codificador visual) + MLP projector + Qwen2-0.5B (decodificador) |
| Parámetros totales | No disponible (decodificador Qwen2-0.5B; 896-dim, 24 capas) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 (caché KV) |
| Tipos de cuantización | Vision: int8; decoder: int4 (simétrico, blockwise-32 + OCTAV); embeddings INT8 externalizados |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) |

## Arquitectura y entrenamiento

El modelo sigue el diseño LLaVA-OneVision: un codificador visual SigLIP a 384×384 con 729 parches y sin token CLS, seguido de un proyector MLP que alimenta un decodificador Qwen2-0.5B de 896 dimensiones y 24 capas. La imagen se redimensiona a 384×384 con normalización OpenAI-CLIP integrada en el codificador visual, y produce 730 tokens de imagen (729 parches más un token `image_newline`). El cómputo es entero en todo el pipeline.

Se trata de una conversión cuantizada del modelo base llava-hf/llava-onevision-qwen2-0.5b-ov-hf, no de un entrenamiento nuevo. La model card no proporciona datos sobre el dataset de entrenamiento original, número de tokens, ni si hubo RLHF/DPO. La innovación destacable es la cuantización blockwise-32 con OCTAV y la externalización de embeddings, que permiten ejecutar el modelo en formato `.litertlm` con el runtime LiteRT-LM en macOS, Linux, Windows y Android.

## Capacidades

- Generación de texto e image-text-to-text: responde preguntas sobre imágenes (VQA) de una sola imagen.
- Comprensión visual: descripción de imágenes, respuestas fundamentadas en el contenido visual.
- Soporte de múltiples imágenes: la CLI acepta `--attachment` más de una vez para varias imágenes.
- Modo interactivo de chat y API local compatible con OpenAI (`litert-lm serve`).
- Ejecución offline en dispositivo, sin conexión a la nube.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.

## Casos de uso

- Descripción automática de imágenes en aplicaciones móviles: el modelo puede generar un pie de foto en una frase a partir de una foto adjunta, ejecutándose offline con el runtime LiteRT-LM en Android, macOS, Linux o Windows.
- Asistencia visual para accesibilidad: un usuario invidente puede fotografiar su entorno y recibir una descripción textual generada localmente, sin enviar imágenes a servidores externos.
- Moderación y etiquetado de contenido en el borde: clasificación y descripción de imágenes en dispositivos con recursos limitados gracias a los 829 MB del archivo y la cuantización int4/int8.
- Prototipado de VLM en investigación: evaluación rápida de un VLM compacto en portátiles y móviles con la CLI `litert-lm run`, sin necesidad de GPUs dedicadas.
- Integración en pipelines de visión por computador con API local: `litert-lm serve` expone el modelo como API compatible con OpenAI, lo que permite conectarlo a herramientas existentes que consuman ese formato.
- Aplicaciones de campo sin conectividad: inspección de equipos o documentación visual en entornos sin red, donde la inferencia local con 2048 tokens de contexto es suficiente para preguntas y respuestas sobre una imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican métricas de rendimiento de inferencia:

| Dispositivo | Backend | Prefill (256) | Decode | TTFT |
|---|---|---|---|---|
| Apple M4 Max (macOS) | CPU | 955 tok/s | 113,7 tok/s | 0,31 s |
| Apple M4 Max (macOS) | GPU (Metal) | 7030 tok/s | 239,3 tok/s | 0,04 s |
| Galaxy S26 (Android 16) | GPU | 1376 tok/s | 86,5 tok/s | 160 ms |
| Galaxy S26 (Android 16) | CPU | 303 tok/s | 69,5 tok/s | 720 ms |

Medido con `litert-lm benchmark` (0.15.0) en M4 Max con `-p 256 -d 256 --runs 3`, y con `litert_lm_advanced_main` (0.16.0) en Galaxy S26. Las cifras de escritorio cubren la ruta de texto; el codificador visual se ejecuta una vez por imagen y no está incluido. En Galaxy S26 con GPU se delegaron 3098/3098 operaciones en tres subgrafos de LiteRT GPU, con un pico de 441 MiB.

## Requisitos de hardware

- VRAM/RAM: archivo de aproximadamente 829 MB; pico medido de 441 MiB en Galaxy S26 con backend GPU.
- GPU recomendadas: no se especifican modelos de datacenter; el modelo está orientado a dispositivos de borde.
- Cabe en GPU de consumo y en móviles: verificado en Apple M4 Max (Metal) y Samsung Galaxy S26 (SM-S942Q / SM8850).
- Opciones de despliegue: runtime LiteRT-LM (`pip install litert-lm`), CLI `litert-lm run` y servidor `litert-lm serve` (API compatible con OpenAI). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (TTFT de 0,04 s en M4 Max GPU a 720 ms en Galaxy S26 CPU; decodificación de 69,5 a 239,3 tok/s).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. El modelo base sin cuantizar es llava-hf/llava-onevision-qwen2-0.5b-ov-hf, que comparte arquitectura pero no formato de despliegue. No disponible para el resto de alternativas.

## Limitaciones y advertencias

- Riesgo de alucinación: la model card solo indica que las respuestas son coherentes y fundamentadas en la imagen en VQA de una sola imagen; no se documentan tasas de error.
- Contexto limitado a 2048 tokens de caché KV, lo que restringe conversaciones largas y múltiples imágenes simultáneas.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe.
- La cuantización int4/int8 puede degradar la precisión frente al modelo base en tareas exigentes.
- Caveat de descarga: la CLI de litert-lm (0.14.0 a 0.19.2) puede conservar un archivo incompleto o la versión anterior del archivo en `~/.litert-lm/cache/huggingface/litert-community/LLaVA-OneVision-0.5B/` sin verificar su tamaño; si la ejecución falla con bus error (exit 138 en Mac) o con `too large for file size`, hay que borrar el archivo en caché y repetir la descarga.
- La sección de backend GPU en Galaxy S26 describe un archivo anterior del repositorio (el que contenía el 2026-08-25); para la ruta GPU Android del archivo actual se remite a "Known runtime issues".
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución; no se documentan restricciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/LLaVA-OneVision-0.5B
- Modelo base: https://huggingface.co/llava-hf/llava-onevision-qwen2-0.5b-ov-hf
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Ficha edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/llava-onevision-0.5b/CARD.md
- Benchmark Android (referenciado en la model card): https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
