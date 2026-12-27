# biali/PersonalDJ

## Resumen

PersonalDJ no es un modelo único, sino un repositorio de agregación de pesos: reúne en un solo lugar todos los ficheros de modelos que descarga la aplicación PersonalDJ, un proyecto open source alojado en GitHub que combina generación de canciones, ilustración, vídeo y utilidades multimedia. El repositorio replica la carpeta `checkpoints/` de una instalación y organiza los pesos por backend (`app/`, `studio/`, `drawer/`, `video/`), de forma que cada ruta coincide con el directorio montado como `/models` en el contenedor correspondiente.

El contenido abarca modelos de muy distinta naturaleza: detectores y reconocedores faciales OpenCV (YuNet, SFace), el pipeline de generación musical ACE-Step 1.5 en GGUF, separadores de fuentes Demucs, Whisper large-v3-turbo y un alineador forzado MMS-300m para el sincronizado de letras, FLUX.2 klein 4B (DiT, encoder de texto Qwen3-4B y VAE) y BiRefNet para eliminación de fondos, LTX-2.3 y LTX-2.5 (DiT de 22B destilado con LoRA Ingredients fusionada), Real-ESRGAN para reescalado, Qwen3-TTS (1.7B VoiceDesign y 0.6B Base) y Stable Audio Open Small con T5-base como encoder de texto.

Es relevante ahora porque actúa como espejo reproducible de un sistema multimodal completo: con 8.590 descargas y 312,4 GB de tamaño, permite desplegar el stack entero sin depender de decenas de repositorios upstream, si bien cada peso conserva su licencia original, con restricciones comerciales destacadas en LTX-2.x y Stable Audio Open Small.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Repositorio agregado de múltiples arquitecturas: DiT (ACE-Step, FLUX.2, LTX-2.x), CNN/transformers de visión (YuNet, SFace, BiRefNet), U-Net/Demucs, encoder-decoder (Whisper), CTC (MMS), GAN superresolución (Real-ESRGAN), TTS (Qwen3-TTS), DiT de audio (Stable Audio Open Small) |
| Parametros totales | No disponible como cifra única; componentes citados: LTX-2.3 y LTX-2.5 DiT de 22B, FLUX.2 klein 4B, Qwen3-4B (encoder), Whisper large-v3-turbo, MMS-300m, Qwen3-TTS 1.7B y 0.6B, ACE-Step 1.5 LM/DiTs/VAE, T5-base |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (Q4_0, Q8_0, Q3_K_S), safetensors, ONNX |
| Idiomas soportados | No disponible (la app incluye fuente Noto Sans CJK Bold para subtítulos) |
| Licencia | other (cada componente mantiene su licencia upstream; LTX-2.x Community License y Stability AI Community License aplican a sus respectivos modelos) |
| Formato de pesos | safetensors, GGUF, ONNX |

## Arquitectura y entrenamiento

No aplica en sentido estricto: el repositorio no entrena ni publica un modelo propio, sino que empaqueta artefactos de terceros. La carpeta `studio/acestep/` contiene el LM, los DiT, el VAE y el embedding de texto de ACE-Step 1.5 en formato GGUF; `studio/demucs/` incluye `htdemucs_ft` (cuatro ficheros, variante "best") y `htdemucs` ("fast"); `studio/whisper/` aloja Whisper large-v3-turbo y el alineador CTC MMS-300m. En `drawer/`, FLUX.2 klein 4B se distribuye como DiT GGUF Q4_0 y Q8_0, con Qwen3-4B y VAE preparados para stable-diffusion.cpp, más BiRefNet para recorte de fondo. En `video/`, LTX-2.3 y LTX-2.5 se ofrecen como DiT de 22B destilado con la LoRA Ingredients fusionada en GGUF Q3_K_S, acompañados de encoder de texto (Gemma 3 en 2.3, Gemma 4 en 2.5), conectores, VAEs, vocoder, scheduler y upscaler espacial; la carpeta `video/ltx-2.3/merge/` guarda el DiT F16 y la LoRA originales solo para fusión offline y nunca se descarga automáticamente. Se añaden Real-ESRGAN (x4v3 general, general-wdn y animevideov3), Qwen3-TTS 12Hz 1.7B VoiceDesign y 0.6B Base, y Stable Audio Open Small con T5-base.

No se documentan en la información disponible detalles de datos de entrenamiento, número de tokens, composición de datasets ni procesos de RLHF/DPO, porque corresponden a los modelos upstream y no se reproducen aquí. La innovación práctica del repositorio es logística: una estructura de rutas `<backend>/<path>` que mapea directamente sobre `checkpoints/<backend>/<path>`, con deduplicación de ficheros compartidos entre backends (Hugging Face los almacena una sola vez) y modelos cuantizados a GGUF para ejecución local con memoria contenida.

## Capacidades

- Generación musical completa (canciones) mediante ACE-Step 1.5: LM, DiT y VAE en GGUF.
- Separación de pistas y eliminación de voces con Demucs (`htdemucs_ft` y `htdemucs`).
- Sincronizado de letras: transcripción con Whisper large-v3-turbo y alineación forzada con MMS-300m CTC.
- Generación de imágenes con FLUX.2 klein 4B (DiT + encoder Qwen3-4B + VAE), en cuantizaciones Q4_0 y Q8_0.
- Eliminación de fondos con BiRefNet.
- Detección y reconocimiento facial (YuNet y SFace) para comprobaciones de caras en capturas.
- Generación de vídeo con LTX-2.3 y LTX-2.5 (DiT 22B destilado, opcional el 2.5), incluidos encoder de texto Gemma, vocoder y upscaler espacial.
- Reescalado de vídeo/imagen con Real-ESRGAN (general x4v3, general-wdn x4v3, animevideov3).
- Síntesis de voz con Qwen3-TTS: diseño de voz desde texto (1.7B VoiceDesign) y clonado (0.6B Base).
- Efectos de sonido con Stable Audio Open Small y T5-base como encoder de texto.
- Subtítulos con Noto Sans CJK Bold.
- Tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible (no son capacidades documentadas de este repositorio).

## Casos de uso

- Producción musical asistida: generar canciones completas con ACE-Step 1.5 en local, usando los GGUF para ajustar el consumo de memoria según la GPU disponible.
- Karaoke y sincronizado de letras: transcribir la voz con Whisper large-v3-turbo y alinear cada palabra con MMS-300m para generar subtítulos temporizados.
- Edición de audio y remezclas: separar voces, batería y bajo con Demucs (`htdemucs` para iteración rápida, `htdemucs_ft` para calidad final) antes de remezclar o eliminar voces en vídeo.
- Generación de ilustraciones y portadas: usar FLUX.2 klein 4B (Q4_0 para equipos modestos, Q8_0 para mayor fidelidad) para crear carátulas y material gráfico.
- Creación de vídeo clips: generar clips con LTX-2.3 o LTX-2.5 (22B destilado, Q3_K_S), añadir voces con Qwen3-TTS y efectos con Stable Audio Open Small, y reescalar el resultado con Real-ESRGAN.
- Recorte automático de fondos: aplicar BiRefNet a fotos de artistas o productos para integrarlas en composiciones.
- Verificación facial en la app: usar YuNet para detectar rostros y SFace para compararlos en las comprobaciones de capturas.
- Despliegue reproducible de un stack multimodal: montar el repositorio como `/models` en los contenedores de cada backend y evitar descargas dispersas desde múltiples repos upstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra global; el repositorio ocupa 312,4 GB en disco y contiene componentes de tamaños muy dispares (desde detectores faciales de pocos MB hasta DiT de 22B en Q3_K_S).
- Componentes grandes: LTX-2.3/2.5 (DiT 22B en GGUF Q3_K_S más encoders Gemma y VAEs) y ACE-Step 1.5 exigen GPUs con bastante memoria; FLUX.2 klein 4B en Q4_0/Q8_0 y Qwen3-TTS 1.7B/0.6B son aptos para GPUs de consumo.
- GPU recomendadas: no disponible en la información proporcionada.
- Opciones de despliegue: contenedores por backend con `checkpoints/<backend>/<path>` montado como `/models`; GGUF para motores compatibles (se menciona stable-diffusion.cpp para el drawer); el resto según el runtime de cada backend.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Aspecto | biali/PersonalDJ | ACE-Step (upstream) | LTX-2.3 / LTX-2.5 (upstream) | FLUX.2 klein 4B (upstream) |
|---|---|---|---|---|
| Tipo | Agregador de pesos de la app PersonalDJ | Modelo de generación musical | Modelos de generación de vídeo | Modelo de generación de imágenes |
| Parámetros | Múltiples componentes (hasta 22B en LTX) | No disponible | 22B (DiT destilado) | 4B |
| Contexto | No disponible | No disponible | No disponible | No disponible |
| Formatos | safetensors, GGUF, ONNX | GGUF en este repo | GGUF Q3_K_S en este repo | GGUF Q4_0/Q8_0 en este repo |
| Licencia | other (agregada) | La de upstream | LTX-2.x Community License (licencia de pago si ingresos ≥ 10 M USD) | La de upstream |
| Disponibilidad | Repo único con todo el stack | Repo propio | Repo propio | Repo propio |

## Limitaciones y advertencias

- Licencias heterogéneas: cada componente conserva su licencia upstream; antes de uso comercial hay que revisar cada una.
- LTX-2.5 está bajo LTX-2.x Community License: las empresas con ingresos anuales de 10 M USD o más necesitan una licencia de pago de Lightricks.
- Stable Audio Open Small está bajo Stability AI Community License, con sus propias condiciones.
- La model card no documenta idiomas, benchmarks, requisitos de hardware ni cifras de rendimiento.
- La carpeta `video/ltx-2.3/merge/` no se descarga automáticamente y solo sirve para fusión offline; no debe tratarse como parte del flujo estándar.
- Riesgo de alucinación y sesgos: no evaluados en este repositorio; dependen de cada componente upstream (por ejemplo, Whisper en transcripción o FLUX/LTX en generación visual).
- El tamaño total (312,4 GB) implica requisitos de almacenamiento y ancho de banda considerables; conviene descargar solo los backends necesarios.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- https://huggingface.co/biali/PersonalDJ
- https://github.com/biali/PersonalDJ
- https://github.com/opencv/opencv_zoo
- https://github.com/notofonts/noto-cjk
- https://huggingface.co/ACE-Step
- https://github.com/facebookresearch/demucs
- https://huggingface.co/openai/whisper-large-v3-turbo
- https://huggingface.co/MahmoudAshraf/mms-300m-1130-forced-aligner
- https://huggingface.co/black-forest-labs
- https://huggingface.co/Qwen
- https://huggingface.co/ZhengPeng7/BiRefNet
- https://huggingface.co/Lightricks/LTX-2.3
- https://huggingface.co/Lightricks/LTX-2.5
- https://github.com/xinntao/Real-ESRGAN
- https://huggingface.co/stabilityai/stable-audio-open-small
- https://huggingface.co/google-t5/t5-base
