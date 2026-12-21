# Mrbizarro/ltx-2.5-mlx-q4

## Resumen

LTX-2.5 MLX Q4 es una conversión cuantizada a 4 bits del modelo de generación de vídeo LTX-2.5 de Lightricks, empaquetada por Mrbizarro para ejecutarse de forma nativa en Apple Silicon mediante el framework MLX de Apple. El modelo es un diffusion transformer audio-vídeo que genera vídeo y sonido estéreo sincronizado a 48 kHz a partir de texto, una imagen fija o una pista de audio, y funciona completamente en local sin conexión en Macs con memoria unificada desde 8 GB hasta 512 GB.

La relevancia de esta ficha radica en que permite ejecutar un modelo de generación de vídeo de última generación en hardware de consumo de Apple, algo impensable con los pesos originales en bf16. La cuantización a 4 bits (grupo 64) reduce el paquete a unos 21 GB (27,5 GB con el codificador de texto), y el ecosistema asociado (la app Phosphene, de código abierto MIT) ofrece benchmarks medidos sobre 5.580 Macs y 203.240 renders, lo que permite estimar tiempos de inferencia reales por chip y por resolución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion transformer audio-vídeo (LTX-2.5) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit (group size 64) para el transformer; conectores, VAEs y upsamplers en bf16 |
| Idiomas soportados | en |
| Licencia | ltx-2.x-community-license-agreement |
| Formato de pesos | MLX (repo de 20,7 GB; ~21 GB pack 4-bit, ~27,5 GB con text encoder) |

## Arquitectura y entrenamiento

El modelo base es LTX-2.5 de Lightricks, un diffusion transformer diseñado para generación conjunta de audio y vídeo. La conversión de Mrbizarro mantiene el transformer de difusión cuantizado a 4 bits con tamaño de grupo 64, mientras que los conectores, los VAE y los upsamplers permanecen en bf16 para preservar calidad en las etapas de codificación y decodificación. El paquete completo ocupa unos 21 GB y unos 27,5 GB si se incluye el codificador de texto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card destaca la gestión de memoria a nivel de bloque introducida en Phosphene 5.2.13+, que permite ejecutar el modelo en Macs de 8 GB y escalar hasta 512 GB de memoria unificada. También se menciona el soporte de generación de vídeo con sonido sincronizado, lip-sync a partir de audio y extensiones como keyframes, Video Extend y Remake en configuraciones de gama alta.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video).
- Generación de vídeo a partir de una imagen fija (image-to-video).
- Generación de vídeo a partir de audio con sincronización labial (audio-to-video, lip-sync).
- Generación conjunta de vídeo y audio estéreo sincronizado a 48 kHz.
- Generación de audio a partir de texto (text-to-audio-video según las etiquetas del repo).
- Ejecución 100 % offline en Apple Silicon (M1 a M6, M5 Ultra, M6).
- Resoluciones escalables según memoria: 640×384 en 8 GB, 768×448 y 1024×576 en 16-18 GB, 1280×704 en 24-36 GB, y hasta 1920×1088 (1080p) en 48-512 GB.
- Duración de clips escalable: hasta 3 s en 8 GB, hasta 15 s en 16-18 GB, y sin límite definido en configuraciones superiores.
- Funciones avanzadas en configuraciones de 48 GB o más: keyframes, Video Extend y Remake.
- Soporte de almacenamiento de pesos en SSD externo USB-C o Thunderbolt para Macs de 256 GB.

## Casos de uso

- Creación de clips publicitarios cortos en local: en un Mac con 24-36 GB se pueden generar clips de 5 s a 720p (1280×704) en tiempos de entre 1 min 50 s (M5 Max) y 7 min 50 s (M4 Pro), suficiente para prototipado rápido sin subir material a la nube.
- Producción de vídeo con sonido sincronizado para redes sociales: la generación conjunta de vídeo y audio estéreo a 48 kHz elimina la necesidad de una segunda herramienta de doblaje o musicalización en clips de 3 a 15 s.
- Lip-sync para doblaje y avatares: la modalidad audio-to-video permite sincronizar los labios de un personaje con una pista de voz grabada, útil en vídeos formativos o presentaciones con personajes.
- Integración en flujos de edición profesional: la model card documenta un flujo FCPXML para Final Cut Pro, DaVinci Resolve y Blender, de modo que los clips generados se importan directamente en la línea de tiempo del editor.
- Prototipado de storyboards y previsualización: a partir de una imagen fija (image-to-video) se pueden animar keyframes para validar planos antes de rodar, con la ventaja de que todo ocurre offline y sin coste por API.
- Investigación y experimentación con modelos de difusión: al estar empaquetado en MLX y ser ejecutable en Macs de 8 GB, sirve como banco de pruebas para estudiar cuantización 4-bit y gestión de memoria en modelos de difusión de audio-vídeo.
- Generación de sonido y vídeo para entornos con requisitos de privacidad: al funcionar 100 % offline, encaja en organizaciones que no pueden enviar material a servicios en la nube.

## Benchmarks y rendimiento

La model card publica medianas de tiempo de reloj extremo a extremo (incluida la carga del modelo) para un clip de 5 s con sonido sincronizado en calidad Balanced, sobre el pack base 4-bit, medido en 5.580 Macs y 203.240 renders entre el 21 de septiembre y el 20 de diciembre de 2026:

| Chip Apple Silicon | Memoria unificada | 1024×576 (5 s) | 768×448 (5 s) | 1280×704 (5 s) |
|---|---|---|---|---|
| M5 Ultra | 96-256 GB | 0 min 45 s | 0 min 30 s | 1 min 10 s |
| M5 Max | 36-128 GB | 1 min 20 s | 0 min 50 s | 1 min 50 s |
| M3 Ultra | 96-512 GB | 1 min 50 s | 1 min 05 s (Std) | 2 min 30 s |
| M5 Pro | 24-64 GB | 2 min 35 s | 1 min 40 s | 3 min 50 s |
| M2 Ultra | 64-192 GB | 2 min 25 s | — | 2 min 45 s |
| M4 Max | 36-128 GB | 3 min 15 s | 2 min 00 s | 3 min 50 s |
| M1 Ultra | 64-128 GB | 3 min 20 s | — | 4 min 15 s (Std) |
| M6 (base) | 16-32 GB | 4 min 10 s | 2 min 35 s | 6 min 40 s (Std) |
| M3 Max | 36-128 GB | 4 min 10 s | 2 min 30 s | 6 min 20 s (Std) |
| M2 Max | 32-96 GB | 4 min 15 s | 2 min 50 s | 6 min 50 s (Std) |
| M4 Pro | 24-64 GB | 5 min 40 s | 3 min 35 s | 7 min 50 s |

En Macs de 8 GB se midió un pico de proceso de ~4,2 GB (4,21 GiB) para clips de hasta 3 s a 640×384, con tiempos de 4,5 a 11 minutos por clip en chips M1-M3 base. No se han publicado resultados de benchmarks de calidad (FVD, CLIP score, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~4,2 GB de pico de proceso en configuración mínima (8 GB de RAM unificada); ~21 GB de pack 4-bit y ~27,5 GB con codificador de texto para carga completa; escalable hasta 512 GB.
- GPU recomendadas: Apple Silicon M1 a M6, M5 Max, M5 Ultra y M3 Ultra. No se soportan GPUs NVIDIA ni AMD en esta conversión.
- Cabe en hardware de consumo: sí, en Macs base de 8 GB (M1-M4) con clips de hasta 3 s a 640×384, y en Macs de 16-18 GB para clips de hasta 15 s a 768×448.
- Opciones de despliegue: app Phosphene (MIT, DMG firmado y notarizado, Homebrew `brew install --cask mrbizarro/phosphene/phosphene`, o Pinokio), y ejecución directa con MLX.
- Latencia y throughput: ver tabla de benchmarks; por ejemplo, M5 Ultra genera un clip de 5 s a 1024×576 en 45 s (mediana), mientras que M4 Pro tarda 5 min 40 s en la misma configuración. En 8 GB, entre 4,5 y 11 minutos por clip de 3 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LTX-2.5 MLX Q4 (este) | no disponible | no disponible | Benchmarks por chip en tabla anterior | LTX-2.x Community License | Hugging Face, MLX |
| LTX-2.5 (original, bf16) | no disponible | no disponible | no disponible | LTX-2.x Community License | Hugging Face, Lightricks |
| Otras alternativas de vídeo open source | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con modelos de vídeo de otras familias (Wan, HunyuanVideo, Mochi, etc.); se indica "no disponible".

## Limitaciones y advertencias

- Licencia restrictiva: la LTX-2.x Community License exige un acuerdo adicional para descargar y restringe usos (secciones 4 y Attachment A). Cualquier entidad con ingresos anuales de 10 millones de dólares o más necesita una licencia de pago de Lightricks para usos que no sean no comerciales.
- Solo inglés: el modelo está etiquetado únicamente con `en`, por lo que los prompts en castellano pueden degradar la calidad.
- Dependencia de hardware Apple: no hay soporte para GPUs NVIDIA, AMD ni CPU x86 en esta conversión; el despliegue queda limitado al ecosistema MLX y a macOS.
- Riesgo de alucinación visual y artefactos: como todo modelo de difusión, puede producir incoherencias temporales, anatomías incorrectas o desincronización audio-vídeo, especialmente en clips largos o resoluciones altas.
- Restricciones de memoria: en Macs de 8 GB la duración máxima es de 3 s y la resolución de 640×384; superar esos límites provoca fallos o swap intensivo.
- Dependencia de la app Phosphene para funciones avanzadas: keyframes, Video Extend, Remake y 1080p nativo requieren configuraciones de 48 GB o más y, en algunos casos, Phosphene Pro.
- Sesgos no documentados: la model card no detalla sesgos conocidos del modelo base ni del proceso de cuantización.
- Cuantización 4-bit: puede introducir pérdida de calidad frente al modelo bf16 original; no se han publicado métricas comparativas de calidad en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mrbizarro/ltx-2.5-mlx-q4
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- Licencia LTX-2.x: https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2_x
- App Phosphene: https://phosphene.video/
- Requisitos por RAM: https://phosphene.video/mac-requirements/
- Benchmarks: https://phosphene.video/benchmarks/
- Space interactivo de benchmarks: https://huggingface.co/spaces/Mrbizarro/apple-silicon-mlx-benchmarks
- Guía para ejecutar LTX-2.5 en Mac: https://phosphene.video/blog/how-to-run-ltx-on-a-mac/
- Estudio de memoria en 8 GB y 16 GB: https://phosphene.video/blog/ai-video-on-8gb-and-16gb-mac/
- Flujo FCPXML para Final Cut Pro, DaVinci Resolve y Blender: https://phosphene.video/blog/final-cut-pro-davinci-resolve-blender-ai-workflow-mac/
- Descarga de Phosphene: https://phosphene.video/download/
