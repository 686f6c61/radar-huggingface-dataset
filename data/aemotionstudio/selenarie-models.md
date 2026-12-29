# AEmotionStudio/selenarie-models

## Resumen

`AEmotionStudio/selenarie-models` no es un modelo único, sino un repositorio espejo (mirror) de 192,7 GB que agrupa copias sin modificar de 26 modelos que utiliza la aplicación Selenarie, del propio autor. El objetivo es la reproducibilidad: Selenarie descarga los pesos desde este repositorio para seguir funcionando aunque las páginas originales se muevan o desaparezcan. El autor declara explícitamente que no ha creado ninguno de los modelos y que sus autores originales no avalan esta copia.

El contenido es heterogéneo y abarca varias modalidades: generación de imagen (Qwen-Image 2.1, FLUX.2 klein 4B, MOSS-Image, el modelo de imagen de Wan 2.2), reconstrucción 3D y gaussian splatting (TripoSplat, SAM 3D Objects, LHM++ 700M, UIKA, SHARP, ZipSplat, FlashWorld, NeoVerse, 4DAnyone, ActionMeshV2, ReconViaGen), visión por computador (DINOv3 ViT-H+/16, DINOv2 ViT-L/14, BiRefNet, BEN3, MediaPipe Face Landmarker), animación y cuerpo humano (GEM-X con SOMA-X y YOLOX-m, Kimodo-SOMA-RP v1.2 con su codificador de texto) y audio/TTS (Kokoro-82M con diez voces, LAM Audio2Expression, TAEHV).

Su relevancia práctica es doble: por un lado, sirve como punto de descarga único para un pipeline completo de captura y animación 3D con avatar; por otro, es un caso claro de la complejidad legal de los espejos de modelos, ya que cada carpeta tiene su propia licencia y varias son de uso exclusivamente no comercial o de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio agregado; incluye difusores, ViT, codificadores de video, modelos 3D y TTS, entre otras) |
| Parametros totales | No disponible (varía por carpeta; p. ej. LHM++ 700M, Kokoro-82M, FLUX.2 klein 4B, Wan 2.2 14B, Qwen3-Embedding 0.6B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio distribuye pesos en safetensors y ONNX; no se documentan cuantizaciones GGUF ni formatos de baja precisión) |
| Idiomas soportados | No disponibles (Kokoro-82M incluye diez voces; el codificador de texto de Kimodo parte de Qwen3-Embedding-0.6B) |
| Licencia | `other` / `several-see-each-folder`: cada carpeta tiene su licencia (Apache-2.0, MIT, CC BY-NC 4.0, CC BY-NC-SA 4.0, Qwen Research License, DINOv3 License, SAM License, NVIDIA Open Model License, Apple ML Research Model License, FAIR Noncommercial Research License) |
| Formato de pesos | `safetensors` y `onnx` (también contenido de `diffusers` y ficheros `NOTICE`) |

## Arquitectura y entrenamiento

No hay una arquitectura única: el repositorio es una colección de checkpoints originales copiados tal cual, sin modificaciones respecto a las versiones con las que se probó Selenarie. Por la naturaleza de las carpetas, el conjunto combina difusores de texto-a-imagen e imagen-a-video (Qwen-Image 2.1, FLUX.2 klein 4B, MOSS-Image, Wan 2.2 5B y 14B), backbones de visión tipo transformer (DINOv2 ViT-L/14, DINOv3 ViT-H+/16), modelos de segmentación de primer plano (BiRefNet), estimadores de profundidad y geometría (MoGe, VGGT y sus derivados), modelos de reconstrucción 3D y gaussian splatting (TripoSplat, SHARP, ZipSplat, FlashWorld, NeoVerse, 4DAnyone, ActionMeshV2), modelos de cuerpo y mano (SOMA-X, GEM-X, SMPL-X y FLAME, estos últimos no incluidos por restricciones de licencia) y un sintetizador TTS de 82 millones de parámetros (Kokoro-82M).

No se documentan detalles de entrenamiento: ni número de tokens, ni composición de datasets, ni fases de RLHF o DPO. Tampoco se describe ninguna innovación técnica propia del autor; el único valor añadido del espejo es la fijación de versiones, la inclusión de ficheros `NOTICE` cuando procede y la constatación de qué piezas no se pueden redistribuir (SMPL-X y FLAME). El repositorio soporta `diffusers` y `onnx`, pero no hay pipeline declarado en Hugging Face (el campo pipeline figura como no disponible).

## Capacidades

- Generación de imagen a partir de texto con Qwen-Image 2.1, FLUX.2 klein 4B y MOSS-Image.
- Generación de vídeo imagen-a-vídeo con Wan 2.2 14B (A14B) y su variante de 5B, más LoRAs de cuatro pasos.
- Reconstrucción 3D y representación por gaussian splatting: TripoSplat, SHARP, ZipSplat, FlashWorld, NeoVerse, 4DAnyone (reconstrucción 4D) y ActionMeshV2 (malla de acción).
- Segmentación de objetos y primer plano con BiRefNet; detección con YOLOX-m.
- Extracción de características visuales con DINOv2 ViT-L/14, DINOv3 ViT-H+/16 y BEN3.
- Reconstrucción y modelado de cuerpo humano con GEM-X y SOMA-X; animación y cinemática con Kimodo-SOMA-RP v1.2.
- Lectura de imagen para modelos que la requieren (el lector de imagen situado en `flux-klein-4b` se comparte con Idol, TripoSplat y MOSS-Image).
- Síntesis de voz con Kokoro-82M y diez voces; síntesis de expresión facial desde audio con LAM Audio2Expression.
- Seguimiento de puntos faciales con MediaPipe Face Landmarker.
- Decodificación latente de vídeo con TAEHV (`taew2_2`).
- Empaquetado en ONNX para ejecución sin PyTorch.
- No se declara soporte de tool calling, de agentes ni de modo de razonamiento extendido en la información disponible.

## Casos de uso

- Pipeline de avatar 3D a partir de video: usando SAM 3D Objects, DINOv2/VGGT y GEM-X para reconstruir cuerpo y escena, y Kimodo para animar el resultado. El conjunto está fijado a versiones concretas, lo que evita que una actualización de un modelo original rompa el flujo.
- Generación de retratos o avatares 2D como entrada intermedia: FLUX.2 klein 4B (solo 4 000 millones de parámetros, Apache-2.0) permite generar la imagen de partida en una GPU de consumo antes de entrar en las etapas 3D.
- Captura de movimiento facial y labial desde video: MediaPipe Face Landmarker aporta los landmarks y LAM Audio2Expression genera la expresión a partir de la pista de voz, lo que sirve para doblaje o para sincronización labial en personajes animados.
- Locución sintética para prototipos: Kokoro-82M produce diez voces con un modelo de 82 millones de parámetros, viable en CPU, útil para generar pistas de audio temporales en un flujo de animación.
- Segmentación automática de fondos en un lote de imágenes: BiRefNet (MIT) recorta el sujeto y alimenta las etapas posteriores de reconstrucción 3D sin intervención manual.
- Reconstrucción 3D de objetos a partir de una imagen: TripoSplat y SHARP (este último solo para investigación) generan representaciones 3D y gaussian splats; el espejo permite fijar la versión exacta que se validó en Selenarie.
- Ejecución sin PyTorch en un entorno de producción: las carpetas con pesos ONNX permiten desplegar inferencia en runtimes ligeros cuando no se quiere arrastrar la pila de `diffusers`.
- Replicación de un entorno de investigación reproducible: al ser copias sin modificar con ficheros `NOTICE`, un tercero puede auditar exactamente qué licencia aplica a cada pieza del pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del espejo no incluye ninguna métrica propia ni referencias a resultados de los modelos originales.

## Requisitos de hardware

- Tamaño total del repositorio: 192,7 GB. La descarga debe hacerse de forma selectiva por carpeta, no en bloque.
- No se publican cifras de VRAM ni de latencia para ninguna de las carpetas.
- Por tamaño de pesos, las piezas ligeras son Kokoro-82M, el codificador de texto de Kimodo (Qwen3-Embedding-0.6B), LHM++ 700M, DINOv2 ViT-L/14 y DINOv3 ViT-H+/16; las pesadas son Wan 2.2 14B (imagen a vídeo), Qwen-Image 2.1, FLUX.2 klein 4B y los modelos de reconstrucción 3D y splatting, que en la práctica requieren GPU de datacenter (A100, H100 o similares) o GPU de consumo con memoria alta y cuantización adicional.
- Formatos de ejecución disponibles: `diffusers` (declarado como librería del repositorio) y `onnx`. No se documentan recetas para llama.cpp, Ollama ni TGI, ni ficheros GGUF.
- Los modelos de cuerpo SMPL-X y FLAME no se incluyen y deben obtenerse por separado bajo su propia licencia.

## Comparativa con modelos similares

No disponible: el repositorio no es un modelo único y no hay información de rendimiento que permita compararlo con alternativas de la misma categoría.

| Aspecto | Selenarie model mirror | Modelo original individual | Alternativa cuantizada (p. ej. GGUF) |
|---|---|---|---|
| Naturaleza | Paquete de 26 checkpoints | Un único checkpoint | Un único checkpoint |
| Tamaño | 192,7 GB | Variable por carpeta | Menor por cuantización |
| Licencia | Mixta por carpeta | La del autor original | La del autor original |
| Mantenimiento | Espejo fijado a versiones probadas | Actualizable por el autor | Depende de terceros |
| Documentación de rendimiento | No disponible | No disponible en esta ficha | No disponible |

## Limitaciones y advertencias

- Licencia mixta y restrictiva: `qwen-image`, `lhmpp`, `uika`, `reconviagen`, `sharp`, `zipsplat`, `flashworld`, `4danyone` y `actionmesh` son de uso no comercial o solo de investigación. Cualquier uso comercial exige revisar carpeta por carpeta y consultar `LICENSES.md`.
- LHM++ 700M presenta una contradicción: su página indica Apache-2.0, pero el repositorio de código usa CC BY-NC 4.0; la model card recomienda tratarlo como no comercial.
- El espejo no está respaldado por los autores originales de los modelos y puede quedarse desactualizado respecto a las versiones originales.
- Riesgo de alucinación y sesgos: no hay información específica por ser un agregado; aplican los sesgos documentados de cada modelo original.
- Idiomas: no se declaran; Kokoro-82M aporta diez voces pero la cobertura lingüística no está detallada.
- SMPL-X y FLAME no pueden redistribuirse por su licencia, por lo que un clon completo del repositorio no basta para reproducir LHM++ y UIKA.
- Conviene leer los ficheros `NOTICE` de cada carpeta cuando existan, además de las licencias principales.
- El repositorio no declara pipeline de Hugging Face, por lo que la carga con `diffusers` requiere seleccionar la carpeta y el componente concretos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia pública de uso ni de validación por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AEmotionStudio/selenarie-models
- Licencias del espejo: https://huggingface.co/AEmotionStudio/selenarie-models/blob/main/LICENSES.md
- Proyecto Selenarie: https://github.com/AEmotionStudio/Selenarie
- Qwen-Image 2.1: https://huggingface.co/Qwen/Qwen-Image-2.1
- FLUX.2 klein 4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- MOSS-Image SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- BEN3: https://huggingface.co/PramaLLC/BEN3
- BiRefNet: https://huggingface.co/ZhengPeng7/BiRefNet
- DINOv3: https://github.com/facebookresearch/dinov3
- Idol: https://huggingface.co/Comfy-Org/Idol
- TripoSplat: https://huggingface.co/VAST-AI/TripoSplat
- SAM 3D Objects: https://huggingface.co/facebook/sam-3d-objects
- LHM++ 700M: https://www.modelscope.cn/models/Damo_XR_Lab/LHMPP-700M-PixelShuffle
- UIKA: https://huggingface.co/Yuukki/UIKA
- LAM Audio2Expression: https://huggingface.co/3DAIGC/LAM_audio2exp
- Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- MediaPipe Face Landmarker: https://ai.google.dev/edge/mediapipe/solutions/vision/face_landmarker
- Kimodo-SOMA-RP v1.2: https://huggingface.co/nvidia/Kimodo-SOMA-RP-v1.2
- Qwen3-Embedding-0.6B: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Adaptador de Kimodo: https://huggingface.co/ubaada/kimodo-qwen3-0.6b-adapter
- GEM-X: https://huggingface.co/nvidia/GEM-X
- SOMA-X: https://huggingface.co/nvidia/SOMA-X
- YOLOX: https://github.com/Megvii-BaseDetection/YOLOX
- trellis-vggt-v0-2: https://huggingface.co/Stable-X/trellis-vggt-v0-2
- vggt-object-v0-1: https://huggingface.co/Stable-X/vggt-object-v0-1
- SHARP: https://huggingface.co/apple/Sharp
- ZipSplat: https://huggingface.co/veichta/zipsplat
- FlashWorld: https://huggingface.co/imlixinyang/FlashWorld
- Wan 2.2 TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- NeoVerse: https://huggingface.co/Yuppie1204/NeoVerse
- 4DAnyone: https://huggingface.co/AntResearch/4DAnyone
- TAEHV: https://github.com/madebyollin/taehv
- ActionMeshV2: https://huggingface.co/facebook/ActionMeshV2
- DINOv2 large: https://huggingface.co/facebook/dinov2-large
- Wan 2.2 I2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
