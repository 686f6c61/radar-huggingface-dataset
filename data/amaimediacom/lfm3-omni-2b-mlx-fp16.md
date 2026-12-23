# AMAImediacom/LFM3-Omni-2B-MLX-fp16

## Resumen

LFM3-Omni-2B-MLX-fp16 es un empaquetado en formato MLX y precisión FP16 del modelo multimodal LiquidAI/LFM3-Omni-2B, publicado por el usuario AMAImediacom el 22 de diciembre de 2026. El modelo original pertenece a la familia LFM3 de Liquid AI y combina procesamiento de texto, visión y audio en una única arquitectura de aproximadamente 2.166 millones de parámetros. Este repositorio no introduce cambios en los pesos: es una conversión directa a MLX/Metal pensada para ejecutarse en Apple Silicon (M1 y posteriores) a través de `mlx_lm` y los cargadores de `mlx_audio`.

La relevancia de esta ficha radica en que permite ejecutar un modelo omni-modal de 2B parámetros en portátiles y equipos de sobremesa con chip de Apple, sin necesidad de cuantización ni de GPU dedicada. El paquete incluye el modelo principal, el tokenizador de audio (`audio_tokenizer`), procesadores de imagen y vídeo, y plantillas de chat, lo que facilita su integración en pipelines de dubbing, transcripción y generación multimodal local.

El modelo se publica como parte de la plataforma NOESIS Professional Multilingual Dubbing Automation Platform, un framework de automatización de doblaje multilingüe. Al tratarse de un empaquetado de terceros, la licencia, los idiomas y el rendimiento real dependen íntegramente del repositorio upstream de LiquidAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal omni (texto, visión y audio) con arquitectura LFM3; incluye submodelos de visión (`modeling_lfm3_vl.py`) y codec de audio (`modeling_liquid_codec.py`) |
| Parametros totales | 2.166.928.384 (aproximadamente 2,17B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no cuantizado; FP16 nativo (F16 en 665 tensores del safetensors principal) |
| Idiomas soportados | no disponible |
| Licencia | no disponible en este repo; heredada del repositorio original LiquidAI/LFM3-Omni-2B |
| Formato de pesos | safetensors (2 shards: `model.safetensors` y `audio_tokenizer/model.safetensors`), librería MLX |
| Tamano del repo | 4,5 GB (4.191 GiB) |
| Runtime objetivo | MLX / Metal en macOS Apple Silicon (M1 y posteriores) |
| Fecha de creacion | 2026-12-22 |
| Fecha de actualizacion | 2026-12-22 |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia LFM3 de Liquid AI, un modelo omni-modal que integra un backbone de lenguaje con módulos específicos para visión y audio. El repositorio incluye ficheros de configuración y modelado separados para cada modalidad: `configuration_lfm3.py`, `configuration_lfm3_omni.py`, `configuration_lfm3_vl.py` y `configuration_liquid_codec.py`, además de procesadores de imagen (`image_processing_lfm3_vl.py`), vídeo (`video_processing_lfm3_vl.py`) y audio (`feature_extraction_lfm3_omni.py`). El tokenizador de audio se distribuye como un segundo safetensors, lo que indica que el modelo puede generar y comprender audio además de texto e imagen.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card de este repositorio no los detalla y se remite al repositorio upstream. Tampoco se documentan innovaciones técnicas concretas como decodificación especulativa o atención lineal. La conversión a MLX es directa: el autor indica explícitamente que no se realizó conversión silenciosa de dtype ni recuantización, y que los 665 tensores del safetensors principal están en F16.

## Capacidades

- Generación de texto y razonamiento en el backbone de lenguaje LFM3.
- Comprensión de imagen mediante el módulo de visión (`modeling_lfm3_vl.py`).
- Comprensión y generación de audio mediante el codec `liquid_codec` y el tokenizador de audio incluido.
- Procesamiento de vídeo, según los ficheros `video_processing_lfm3_vl.py` y `video_preprocessor_config.json`.
- Plantilla de chat incluida (`chat_template.jinja`), lo que sugiere soporte de conversaciones multi-turno.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento explícito (etiquetas think): no disponible.

## Casos de uso

- Doblaje y automatización de audio multilingüe: el modelo forma parte de la plataforma NOESIS de dubbing, por lo que puede integrarse en pipelines de transcripción, traducción y síntesis de voz sobre Apple Silicon con el codec de audio incluido.
- Asistentes de voz locales en macOS: gracias al módulo de audio y al runtime MLX, se puede desplegar un asistente conversacional que escucha, transcribe y responde sin salir del equipo.
- Análisis de imagen en escritorio: el módulo de visión permite describir, clasificar o extraer información de imágenes en aplicaciones nativas de macOS.
- Procesamiento de vídeo en local: los preprocesadores de vídeo incluidos permiten resumir o etiquetar clips cortos en flujos de edición.
- Prototipado de investigación multimodal: al ser un paquete FP16 sin cuantizar, es adecuado para experimentos que requieran precisión completa en Apple Silicon.
- Integración en aplicaciones de accesibilidad: un modelo omni-modal de 2B que cabe en un portátil con chip M1 permite generar subtítulos, descripciones de imagen y respuestas habladas en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: aproximadamente 4,2 GB en FP16 para los pesos, más overhead de contexto y buffers de MLX; se recomienda al menos 8 GB de memoria unificada.
- GPU recomendadas: Apple Silicon M1, M2, M3 y M4 (incluido M1 Max, mencionado explícitamente por el autor). No está pensado para GPU NVIDIA ni AMD, ya que el formato es MLX.
- Cabe en equipos consumer: sí, en cualquier Mac con chip M1 o posterior y 8 GB o más de memoria unificada.
- Opciones de despliegue: `mlx_lm.load` / `mlx_lm.generate` para texto, y el cargador correspondiente de `mlx_audio` para las partes de voz/TTS. No se distribuye GGUF ni versión para llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LFM3-Omni-2B-MLX-fp16 (este repo) | 2,17B | no disponible | Texto, visión, audio, vídeo | MLX (Apple Silicon) | no disponible (heredada del upstream) | Hugging Face, 0 descargas |
| LiquidAI/LFM3-Omni-2B (upstream) | 2,17B | no disponible | Texto, visión, audio, vídeo | Transformers / PyTorch | no disponible en esta ficha | Hugging Face (repositorio original) |
| Qwen2-Audio-7B | 7B | no disponible | Texto y audio | Transformers, GGUF | Apache 2.0 (según versión) | Hugging Face |
| Llama 3.2 3B Vision | 3B | 128K | Texto y visión | Transformers, GGUF, MLX | Llama 3.2 Community License | Hugging Face |

La comparativa se ofrece a título orientativo: no se dispone de datos de benchmarks del modelo LFM3-Omni-2B en la información proporcionada, por lo que la superioridad o inferioridad frente a alternativas no puede afirmarse con rigor. La principal diferencia de este repositorio frente al upstream es el formato MLX optimizado para Apple Silicon, no el rendimiento del modelo en sí.

## Limitaciones y advertencias

- Repositorio de terceros: el empaquetado lo realiza AMAImediacom, no Liquid AI; la licencia y las condiciones de uso deben consultarse en el repositorio original `LiquidAI/LFM3-Omni-2B`.
- Licencia no disponible en este repositorio: no se puede confirmar si permite uso comercial sin revisar el fichero LICENSE incluido y el upstream.
- Idiomas no documentados: no se especifica qué lenguas soporta el modelo, lo que impide garantizar calidad multilingüe.
- Sesgos y alucinaciones: no se documentan sesgos conocidos ni tasas de alucinación; al ser un modelo de 2B parámetros, es esperable una fiabilidad inferior a modelos de mayor tamaño en tareas de razonamiento complejo.
- Contexto no disponible: se desconoce la ventana máxima, lo que limita el diseño de aplicaciones con documentos largos.
- Exclusivo de Apple Silicon: no se puede ejecutar en GPU NVIDIA, AMD ni en CPU x86 sin conversión adicional.
- Sin cuantización: el paquete FP16 ocupa unos 4,2 GB, más que una versión 4-bit; en equipos con 8 GB de memoria unificada el margen para contexto y otros procesos es reducido.
- Fecha de creación futura (2026-12-22): el repositorio tiene 0 descargas y 0 likes, por lo que no existe validación comunitaria del empaquetado.
- El repositorio incluye un fichero `.DS_Store` de macOS, lo que sugiere que el empaquetado se realizó manualmente y no mediante un pipeline automatizado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AMAImediacom/LFM3-Omni-2B-MLX-fp16
- Repositorio original upstream: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Organización AMAImedia: https://www.amaimedia.com
- Perfil en X (Twitter): https://x.com/AMAImediacom
- LinkedIn del autor: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/AMAImediacom
- Enlaces de donación mencionados en la model card: https://boosty.to/amaimediacom, https://donatex.gg/widgets/donation-goal/89bc59e8-b69c-467a-9aa0-5e1c3f8842d6, https://www.donationalerts.com/r/djbionicl
