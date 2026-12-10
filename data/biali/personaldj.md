# biali/PersonalDJ

## Resumen

PersonalDJ no es un modelo de lenguaje único, sino un repositorio espejo que agrupa todos los pesos que descarga la aplicación PersonalDJ, una herramienta de generación multimedia autoalojada. El repo reproduce la carpeta `checkpoints/` de una instalación: un fichero en `<backend>/<path>` se monta en el contenedor de ese backend como `/models`. Por tanto, el ID de Hugging Face corresponde a una colección heterogénea de modelos de terceros (audio, imagen, vídeo, voz y visión), no a un transformer entrenado por el autor.

El contenido abarca detectores faciales (YuNet, SFace), modelos de generación musical (ACE-Step 1.5), separación de fuentes (Demucs), transcripción y alineado forzado (Whisper large-v3-turbo, MMS-300m), generación de imagen (FLUX.2 klein 4B), eliminación de fondo (BiRefNet), generación de vídeo (LTX-2.3 22B distilled), upscaling (Real-ESRGAN), síntesis de voz (Qwen3-TTS) y efectos de sonido (Stable Audio Open Small). Cada componente conserva su licencia original.

Es relevante porque centraliza en un solo repositorio de 157,6 GB todos los artefactos necesarios para ejecutar un pipeline multimedia completo en local, incluyendo variantes GGUF y safetensors. El recuento real de safetensors (1.854.243.840 parámetros) corresponde solo a los pesos almacenados en ese formato, no al total agregado del conjunto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Coleccion heterogenea: DiT (FLUX.2, LTX-2.3, ACE-Step), CNN (Demucs, Real-ESRGAN, YuNet/SFace), transformer encoder-decoder (Whisper, MMS), transformer (Qwen3-TTS, BiRefNet, T5) |
| Parametros totales | 1.854.243.840 (solo safetensors); el total agregado del repo no esta disponible |
| Parametros activos | no disponible (no es un modelo MoE unico) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (Q3_K_S, Q4_0, Q8_0), F16, safetensors, ONNX |
| Idiomas soportados | no disponible (depende de cada componente; Whisper y MMS son multilingues) |
| Licencia | other (cada componente mantiene su licencia upstream; Noto Sans CJK bajo SIL OFL 1.1; Stable Audio Open Small bajo Stability AI Community License) |
| Formato de pesos | safetensors, GGUF, ONNX |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura propia ni un proceso de entrenamiento unificado. Es un espejo de artefactos de inferencia organizados por backend de la aplicación: `app/`, `studio/`, `drawer/` y `video/`. Cada carpeta contiene el modelo o modelos que ese backend carga en tiempo de ejecución, con sus propios formatos (GGUF para los DiT de FLUX.2 y LTX-2.3, safetensors para el resto, ONNX para los detectores faciales).

Las innovaciones técnicas son las de los modelos upstream: LTX-2.3 es un DiT distilled de 22B con un IC-LoRA ("Ingredients") fusionado; FLUX.2 klein 4B es un DiT de 4B con encoder de texto Qwen3-4B; ACE-Step 1.5 combina LM, DiTs y VAE para generación musical; Qwen3-TTS ofrece VoiceDesign (1,7B) y clonación de voz (0,6B). No se documenta en la información disponible ningún entrenamiento, dataset ni proceso de RLHF/DPO propio del autor del repo.

## Capacidades

- Generación de música y canciones mediante ACE-Step 1.5 (LM, DiTs, VAE y text embedding en GGUF).
- Separación de pistas y eliminación de voces con Demucs (htdemucs_ft y htdemucs).
- Transcripción y alineado temporal de letras con Whisper large-v3-turbo y MMS-300m CTC forced aligner.
- Generación de imágenes con FLUX.2 klein 4B (Q4_0 y Q8_0) y encoder Qwen3-4B.
- Eliminación de fondos con BiRefNet.
- Generación de vídeo con LTX-2.3 22B distilled e IC-LoRA fusionado.
- Upscaling de vídeo e imagen con Real-ESRGAN (general x4v3, general-wdn x4v3, animevideov3).
- Síntesis de voz con Qwen3-TTS: diseño de voz a partir de texto y clonación de voz.
- Generación de efectos de sonido con Stable Audio Open Small y T5-base como encoder.
- Detección y reconocimiento facial con YuNet y SFace para comprobaciones en la app.
- Renderizado de subtítulos con Noto Sans CJK Bold.

## Casos de uso

- Producción musical asistida: el backend `studio` encadena ACE-Step 1.5 para generar la canción, Demucs para separar pistas y Whisper/MMS para alinear la letra, todo en local sin depender de APIs externas.
- Creación de vídeo con audio sincronizado: `video` usa LTX-2.3 para clips, Qwen3-TTS para voces y Stable Audio Open Small para efectos, con Real-ESRGAN para el reescalado final.
- Generación de ilustraciones y material gráfico: `drawer` emplea FLUX.2 klein 4B en cuantizaciones Q4_0 y Q8_0, aptas para GPUs de consumo, y BiRefNet para recortar fondos automáticamente.
- Postproducción de audio: Demucs permite extraer voces o instrumentales de grabaciones existentes para remezclas o karaoke.
- Doblaje y clonación de voz: Qwen3-TTS Base (0,6B) clona una voz de referencia y VoiceDesign (1,7B) genera voces nuevas a partir de una descripción textual.
- Automatización de subtítulos: Whisper large-v3-turbo transcribe y MMS-300m alinea los tiempos, útil para subtitular vídeos de forma masiva.
- Verificación facial en aplicaciones: YuNet y SFace cubren comprobaciones de rostro dentro del flujo de la app sin servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repo completo ocupa 157,6 GB, por lo que el almacenamiento es el primer requisito; conviene descargar solo los subdirectorios necesarios.
- LTX-2.3 22B en Q3_K_S GGUF requiere del orden de 12-16 GB de VRAM solo para el DiT, más los VAEs, text encoder y vocoder; se recomienda GPU de 24 GB o superior.
- FLUX.2 klein 4B en Q4_0 cabe en GPUs de consumo de 8-12 GB; la variante Q8_0 necesita 12-16 GB.
- ACE-Step 1.5, Demucs, Whisper large-v3-turbo y Qwen3-TTS 1,7B requieren GPU dedicada de gama media-alta para latencias razonables; en CPU son funcionales pero lentos.
- YuNet, SFace, BiRefNet y Real-ESRGAN son ligeros y pueden ejecutarse en GPUs modestas o incluso en CPU para imágenes pequeñas.
- Opciones de despliegue: los GGUF son compatibles con llama.cpp y stable-diffusion.cpp; los safetensors con diffusers; los ONNX con ONNX Runtime; el conjunto se orquesta mediante los contenedores de PersonalDJ.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| biali/PersonalDJ | Coleccion multimedia | 1.854.243.840 (safetensors) | no disponible | other (mixta upstream) | Hugging Face |
| ACE-Step | Generacion musical | no disponible | no disponible | no disponible | Hugging Face (ACE-Step) |
| FLUX.2 klein 4B | Generacion de imagen | 4B | no disponible | no disponible | Hugging Face (black-forest-labs) |
| LTX-2.3 | Generacion de video | 22B | no disponible | no disponible | Hugging Face (Lightricks) |

La comparativa directa no es posible porque PersonalDJ agrega modelos de categorías distintas; cada alternativa cubre una sola tarea frente al conjunto completo.

## Limitaciones y advertencias

- No es un modelo entrenado por el autor: cualquier evaluación de calidad debe hacerse sobre cada componente upstream por separado.
- La licencia `other` agrupa licencias distintas; el uso comercial exige revisar la licencia de cada subcarpeta (por ejemplo, Stability AI Community License para Stable Audio Open Small y SIL OFL 1.1 para Noto Sans CJK).
- El recuento de parámetros en safetensors no refleja el tamaño total del conjunto; los GGUF y ONNX no están contabilizados.
- El repo no documenta idiomas soportados de forma global; dependen de cada modelo (Whisper y MMS son multilingües, otros pueden estar limitados al inglés).
- Los modelos generativos de imagen, vídeo y audio pueden producir contenido sesgado o inapropiado; no se documentan mitigaciones en la información disponible.
- Riesgo de alucinación en la transcripción de Whisper y en la alineación forzada de MMS en audio ruidoso.
- El tamaño del repo (157,6 GB) y la dependencia de contenedores por backend complican el despliegue fuera de la aplicación PersonalDJ.
- No se han publicado benchmarks ni métricas de latencia en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/biali/PersonalDJ
- Repositorio del proyecto: https://github.com/biali/PersonalDJ
- ACE-Step: https://huggingface.co/ACE-Step
- Demucs: https://github.com/facebookresearch/demucs
- Whisper large-v3-turbo: https://huggingface.co/openai/whisper-large-v3-turbo
- MMS-300m forced aligner: https://huggingface.co/MahmoudAshraf/mms-300m-1130-forced-aligner
- FLUX.2 (black-forest-labs): https://huggingface.co/black-forest-labs
- Qwen: https://huggingface.co/Qwen
- BiRefNet: https://huggingface.co/ZhengPeng7/BiRefNet
- LTX-2.3 (Lightricks): https://huggingface.co/Lightricks
- Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- Stable Audio Open Small: https://huggingface.co/stabilityai/stable-audio-open-small
- T5-base: https://huggingface.co/google-t5/t5-base
- OpenCV Zoo (YuNet, SFace): https://github.com/opencv/opencv_zoo
- Noto CJK: https://github.com/notofonts/noto-cjk
