# litert-community/Qwen2-VL-2B

## Resumen

Qwen2-VL-2B (LiteRT-LM) es una conversión del modelo visión-lenguaje Qwen/Qwen2-VL-2B-Instruct de Alibaba al formato `litertlm` de LiteRT-LM, el runtime on-device de Google (antes TensorFlow Lite). La conversión la mantiene la comunidad `litert-community` con `litert-torch` y está pensada para inferencia multimodal imagen+texto completamente local en dispositivos de borde: móviles Android, portátiles Apple Silicon y equipos de escritorio.

El modelo combina un encoder visual ViT de 32 capas y dimensión 1280 con un decoder de lenguaje Qwen2-1.5B (28 capas, hidden 1536, GQA con 2 cabezas KV) cuantizado a int4. El encoder se fija a resolución estática 672×672, lo que produce 2304 parches que, tras un merge 2×2, se traducen en 576 tokens de imagen. La ventana de contexto del KV cache es de 4096 tokens.

Su relevancia actual radica en que demuestra que un VLM de calidad razonable para VQA general, descripción de imágenes y lectura de documentos/OCR cabe en un fichero de ~1,78 GB y se ejecuta en la GPU de un smartphone con 46,3 tokens/s de decodificación, sin depender de la nube. La licencia Apache-2.0 del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM: encoder ViT (32 capas, dim 1280, atención completa, resolución estática 672×672) + adaptador PatchMerger + decoder Qwen2-1.5B (28 capas, hidden 1536, GQA kv2) |
| Parametros totales | ~2B (modelo base Qwen2-VL-2B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 (KV cache) |
| Tipos de cuantizacion | Decoder int4 (simétrico, blockwise-32 + OCTAV); embedder externo int8; encoder visual int8; adaptador PatchMerger int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) |

## Arquitectura y entrenamiento

La arquitectura sigue el diseño Qwen2-VL: un encoder visual ViT de 32 capas y dimensión 1280 con atención completa procesa la imagen a resolución estática 672×672 (normalización OpenAI-CLIP integrada en el encoder), generando 2304 parches que se fusionan 2×2 hasta 576 tokens de imagen. Un adaptador PatchMerger (LayerNorm → agrupación 2×2 → MLP) proyecta la salida a la dimensión oculta del texto (1536). El decoder es Qwen2-1.5B, con 28 capas, hidden 1536 y GQA con 2 cabezas KV.

La conversión a LiteRT-LM se realizó con `litert-torch` (antes `ai-edge-torch`). El fichero publicado el 2026-11-14 reescribe los grafos de prefill/decode para GPU mediante un script separado, sin modificar los pesos. El decoder usa cuantización int4 simétrica con bloques de 32 y OCTAV, el embedder externo es int8 y tanto el encoder visual como el adaptador están en int8. El modelo se ejecuta a través del camino multimodal `fast_vlm` de LiteRT-LM.

No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición de datos ni si hubo RLHF/DPO en esta conversión; esos detalles pertenecen al modelo base Qwen2-VL-2B-Instruct y no se incluyen en la model card de la conversión.

## Capacidades

- Generación de texto multimodal: recibe imagen y pregunta, devuelve respuesta fundamentada en la imagen.
- Descripción de imágenes y VQA general.
- Lectura de documentos y OCR.
- Soporte de múltiples imágenes por prompt (el CLI acepta `--attachment` repetido).
- Ejecución completamente on-device, sin conexión a la nube.
- API local compatible con OpenAI mediante `litert-lm serve`.
- Chat interactivo multi-turno (hasta 4096 tokens de contexto, incluyendo 576 tokens por imagen).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni thinking mode en la información disponible.

## Casos de uso

- Descripción automática de imágenes en apps móviles: el modelo procesa una foto y genera una descripción en una sola frase, ejecutándose en la GPU del teléfono a 46,3 tokens/s, sin enviar datos a servidores externos.
- OCR y lectura de documentos en dispositivos de borde: el encoder ViT a 672×672 y el decoder Qwen2-1.5B permiten extraer texto de recibos, etiquetas o documentos escaneados directamente en el dispositivo, útil en apps de accesibilidad o digitalización de documentos.
- Asistente visual offline para personas con discapacidad visual: el modelo puede describir el entorno a partir de una imagen capturada por la cámara y responder preguntas de seguimiento en un chat multi-turno con contexto de 4096 tokens.
- Moderación de contenido visual en el dispositivo: clasificación y descripción de imágenes subidas por usuarios antes de enviarlas a un servidor, reduciendo costes de ancho de banda y mejorando la privacidad.
- Automatización de inventario o control de calidad: análisis de fotos de productos en línea de producción para describir defectos o verificar etiquetas, con inferencia local en hardware de bajo coste.
- Prototipado de aplicaciones VLM sin GPU: gracias a LiteRT-LM, el mismo fichero corre en macOS, Linux y Windows, permitiendo desarrollar y probar flujos multimodales en un portátil antes de desplegar en móvil.
- Integración en pipelines locales con API OpenAI-compatible: `litert-lm serve` expone el modelo como endpoint local, lo que permite conectarlo a herramientas existentes que esperan la API de OpenAI sin modificar el código cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card incluye mediciones de rendimiento de inferencia:

| Dispositivo | Backend | Prefill (256) | Decode | TTFT |
|---|---|---|---|---|
| Apple M4 Max (macOS) | CPU | 141 tok/s | 42,7 tok/s | 1,96 s |
| Galaxy S26 (Android 16) | GPU | 657 tok/s (prefill 1024) | 46,3 tok/s | no disponible |

Mediciones adicionales: en una prueba de copia de un número de 48 dígitos con prompts de 2300 a 3600 tokens, la variante `Qwen2-VL-2B_long_prompt_fix.litertlm` acertó en 9 de 9 casos, mientras que el fichero original falló en los 9 (Mac Studio M4 Max, LiteRT-LM 0.21.0, 2026-12-23).

## Requisitos de hardware

- VRAM/RAM estimada: el fichero pesa ~1,78 GB (variante long prompt ~1,79 GB); la inferencia requiere espacio adicional para el KV cache de 4096 tokens.
- GPU recomendadas: GPU de smartphone (Galaxy S26 medido), Apple Silicon (M4 Max medido); no se especifican modelos de GPU de escritorio.
- Cabe en GPU de consumo: sí, en Apple Silicon (M4 Max medido) y en GPU de móvil Android; no hay datos para RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: LiteRT-LM (`pip install litert-lm`, requiere Python 3.10+ para 0.20.0/0.20.1 y Python 3.11+ para 0.21.0), CLI `litert-lm run`, servidor local `litert-lm serve` (API OpenAI-compatible), backend CPU o GPU (WebGPU sobre Metal en macOS).
- Latencia y throughput: en Apple M4 Max con CPU, prefill 141 tok/s, decode 42,7 tok/s, TTFT 1,96 s; en Galaxy S26 GPU, prefill 657 tok/s (1024 tokens), decode 46,3 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2-VL-2B (LiteRT-LM) | ~2B | 4096 | Apache-2.0 | litertlm | On-device, cuantizado int4/int8, encoder estático 672×672 |
| Qwen/Qwen2-VL-2B-Instruct | ~2B | no disponible en esta ficha | Apache-2.0 | safetensors | Modelo base original, sin cuantizar, resolución dinámica |
| Otros VLM on-device de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Problema conocido en GPU: con la configuración por defecto, `Qwen2-VL-2B.litertlm` puede copiar mal números largos o entrar en repetición cuando el prompt supera ~2048 tokens (el system text, turnos previos y la imagen —576 tokens— cuentan). Sin error visible. Para prompts largos, usar `Qwen2-VL-2B_long_prompt_fix.litertlm`.
- La prueba del fix se realizó en Mac Studio M4 Max con LiteRT-LM 0.21.0; no se probó en teléfono ni se midió velocidad ni respuestas sobre imágenes.
- Descargas incompletas: el CLI de litert-lm (0.14.0 a 0.19.2) puede conservar un fichero incompleto en caché y reutilizarlo sin verificar su tamaño; si el proceso falla con bus error (exit 138) o error `too large for file size`, borrar el fichero de caché y reintentar.
- Caché obsoleta: si se descargó el fichero antes del 2026-11-14 (11:21 UTC), hay que borrar la copia en `~/.litert-lm/cache/huggingface/litert-community/Qwen2-VL-2B/Qwen2-VL-2B.litertlm` para que el CLI use la versión nueva.
- Resolución de imagen fija a 672×672: las imágenes se redimensionan siempre a ese tamaño, lo que puede perder detalle en documentos de alta resolución o imágenes con texto pequeño.
- Contexto limitado a 4096 tokens: no apto para conversaciones muy largas o documentos extensos.
- Idiomas soportados no documentados en la ficha; el modelo base Qwen2-VL tiene soporte multilingüe pero no se detalla aquí.
- Riesgo de alucinación inherente a modelos de 2B parámetros; no se han publicado evaluaciones de fidelidad en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen2-VL-2B-Instruct.
- No se documenta soporte de tool calling ni agentes; no asumir estas capacidades en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/Qwen2-VL-2B
- Modelo base: https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Medición LiteRT en Galaxy S26: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
