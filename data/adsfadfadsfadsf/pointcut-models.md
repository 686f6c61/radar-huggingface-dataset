# adsfadfadsfadsf/pointcut-models

## Resumen

`adsfadfadsfadsf/pointcut-models` no es un modelo de lenguaje único, sino un repositorio espejo que agrupa los pesos de una decena de modelos abiertos de audio, vídeo, imagen y visión que la aplicación de edición de vídeo PointCut descarga en macOS. El autor publica copias byte a byte idénticas de los pesos originales para que la instalación de la aplicación no dependa de que los ficheros sigan alojados en los repositorios de sus autores originales. El repositorio incluye un `MANIFEST.txt` con el tamaño y el hash SHA-256 de cada fichero, y la aplicación descarga primero desde este espejo (con un commit fijado) y recurre al original si la copia no está disponible.

El contenido cubre tareas muy distintas: transcripción de voz con Whisper large-v3-turbo en formato whisper.cpp a 5 bits, lipsync con MuseTalk 1.5, síntesis de voz con Qwen3-TTS 12Hz 1.7B Base en MLX a 8 bits, generación de imagen con Z-Image-Turbo en MLX a 4 bits, generación musical con ACE-Step 1.5 turbo, intercambio de caras con HyperSwap 1b 256, segmentación con SAM 2.1 Hiera tiny, eliminación de objetos con LaMa, reducción de ruido con DeepFilterNet 3, separación de pistas con Demucs v4 y cambio de voz con OpenVoice v2. El tamaño total del repositorio es de 19,8 GB.

Cada modelo conserva su licencia original (MIT, Apache-2.0, BSD-3, OpenRAIL-AS o investigación no comercial) y el repositorio no relicencia nada: es un espejo para el instalador de una aplicación concreta, no una redistribución bajo términos nuevos. Por tanto, la ficha siguiente describe el repositorio y sus componentes, no un modelo fundacional con arquitectura y entrenamiento propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Repositorio espejo multi-modelo (no es un modelo único); incluye UNet, VAE, transformers, ONNX y modelos acústicos según el componente |
| Parametros totales | no disponible (varía por componente; p. ej. Qwen3-TTS 1.7B, Whisper large-v3-turbo, ACE-Step 1.5 turbo, HyperSwap 1b) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a la mayoría de componentes; Whisper large-v3-turbo usa ventanas de 30 s de audio) |
| Tipos de cuantizacion | 5-bit (whisper.cpp), fp16 (UNet MuseTalk), 8-bit MLX (Qwen3-TTS), 4-bit MLX (Z-Image-Turbo), ONNX (SAM 2.1, LaMa, FaceFusion) |
| Idiomas soportados | no disponible (Whisper large-v3-turbo es multilingüe; el resto depende del componente) |
| Licencia | mixed-open-licenses (cada componente conserva su licencia: MIT, Apache-2.0, BSD-3, OpenRAIL-AS, investigación no comercial) |
| Formato de pesos | safetensors, ONNX, GGUF/whisper.cpp, formato MLX (Hugging Face cache layout), pesos PyTorch (`.pth`) |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: es un espejo de pesos ya publicados. La organización es `<feature id>/<ruta dentro de la carpeta de la feature en el Mac>`, y cada carpeta incluye las licencias o model cards de los modelos que contiene (`LICENSE-*`, `MODELCARD-*`). La aplicación PointCut descarga desde un commit fijado de este repositorio y recurre al fichero original si la copia no está disponible; `MANIFEST.txt` lista cada fichero como `size  sha256  path`.

Los componentes y sus orígenes son: `whisper/` (Whisper large-v3-turbo, 5 bits, whisper.cpp, MIT), `lipsync/` (MuseTalk 1.5, MIT, con el UNet convertido a fp16 con `tensor.to(torch.float16)` sin más cambios, 1,7 GB en lugar de 3,4 GB; SD VAE ft-MSE MIT; whisper-tiny Apache-2.0; BiSeNet de face-parsing MIT con backbone ResNet-18 BSD-3), `voice/` (Qwen3-TTS 12Hz 1.7B Base, 8-bit MLX, Apache-2.0, en el layout de caché de Hugging Face que carga mlx-audio offline), `image/` (Z-Image-Turbo, 4-bit MLX para mflux, Apache-2.0), `music/` (ACE-Step 1.5 turbo con su VAE MIT y Qwen3-Embedding-0.6B Apache-2.0), `faceswap/` (HyperSwap 1b 256 OpenRAIL-AS de FaceFusion, ArcFace w600k r50 de InsightFace solo para investigación no comercial, GFPGAN 1.4 Apache-2.0, BiSeNet ResNet-34 MIT, en ONNX tal como los publica FaceFusion), `cleanup/` (SAM 2.1 Hiera tiny ONNX Apache-2.0 y LaMa big-lama ONNX Apache-2.0), `denoise/` (DeepFilterNet 3, programa `deep-filter` para Apple silicon y modelo MIT/Apache-2.0, release v0.5.6), `separate/` (Demucs v4 htdemucs y código del modelo en v4.0.1, MIT) y `voicechange/` (OpenVoice v2 tone colour converter y su código, MIT).

No se documentan en la información disponible detalles de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) para ninguno de los componentes; esos datos corresponden a las model cards originales de cada modelo, enlazadas más abajo.

## Capacidades

- Transcripción de voz a texto multilingüe con Whisper large-v3-turbo en formato whisper.cpp a 5 bits.
- Sincronización labial (lipsync) de vídeo con audio mediante MuseTalk 1.5, con VAE SD ft-MSE, whisper-tiny y segmentación facial BiSeNet.
- Síntesis de voz (TTS) con Qwen3-TTS 12Hz 1.7B Base en MLX a 8 bits, cargable offline con mlx-audio.
- Generación de imagen texto-a-imagen con Z-Image-Turbo en MLX a 4 bits para mflux.
- Generación musical con ACE-Step 1.5 turbo, con VAE y embeddings Qwen3-Embedding-0.6B.
- Intercambio de caras con HyperSwap 1b 256, detección/embedding facial con ArcFace w600k r50 y restauración con GFPGAN 1.4 y BiSeNet ResNet-34.
- Segmentación de objetos e imágenes con SAM 2.1 Hiera tiny y borrado/inpainting con LaMa big-lama, ambos en ONNX.
- Reducción de ruido de audio con DeepFilterNet 3 (binario para Apple silicon).
- Separación de pistas (voces/instrumentos) con Demucs v4 htdemucs.
- Cambio de voz (tone colour conversion) con OpenVoice v2.
- No incluye tool calling, function calling ni razonamiento multi-paso: no es un modelo de lenguaje conversacional.

## Casos de uso

- Edición de vídeo con transcripción automática: Whisper large-v3-turbo a 5 bits permite generar subtítulos y buscar por palabras en la línea de tiempo sin salir del Mac, con ventanas de 30 s de audio por paso.
- Doblaje y sincronización labial: MuseTalk 1.5 junto con el VAE ft-MSE y whisper-tiny permite animar la boca de un hablante para que coincida con una pista de audio nueva, útil en localización de vídeos.
- Voz en off generada: Qwen3-TTS 12Hz 1.7B Base en MLX a 8 bits produce narración a partir de texto en un Mac con Apple silicon, sin conexión.
- Generación de miniaturas e ilustraciones: Z-Image-Turbo a 4 bits en mflux genera imágenes de apoyo para el proyecto de vídeo a partir de una descripción textual.
- Música de fondo: ACE-Step 1.5 turbo con su VAE permite crear pistas musicales originales para el montaje.
- Intercambio de caras y retoque facial: HyperSwap 1b 256 con ArcFace y GFPGAN 1.4 sirve para sustituir rostros en planos y restaurar detalle, con la salvedad de que ArcFace está limitado a investigación no comercial.
- Limpieza de planos: SAM 2.1 Hiera tiny para segmentar objetos y LaMa big-lama para rellenar la zona eliminada (eliminación de objetos no deseados en vídeo o imagen).
- Postproducción de audio: DeepFilterNet 3 reduce ruido de fondo y Demucs v4 separa voces e instrumentos para remezclar o limpiar diálogos.
- Cambio de timbre de voz: OpenVoice v2 permite convertir el tono de una grabación a otra voz manteniendo el contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio no incluye métricas de calidad, latencia ni throughput para ninguno de los componentes; esos datos, si existen, estarían en las model cards originales de cada modelo.

## Requisitos de hardware

- El repositorio está pensado para macOS con Apple silicon: varios componentes usan MLX (Qwen3-TTS 8-bit, Z-Image-Turbo 4-bit) y DeepFilterNet 3 se distribuye como binario `deep-filter` para Apple silicon.
- Tamaño de descarga total del repositorio: 19,8 GB; conviene reservar al menos ese espacio en disco más el espacio de la caché de Hugging Face.
- MuseTalk 1.5 ocupa 1,7 GB solo el UNet en fp16 (frente a 3,4 GB en el `.pth` original), más VAE, whisper-tiny y BiSeNet.
- VRAM/RAM estimada: no disponible de forma agregada; depende del componente cargado simultáneamente. Los pesos cuantizados (5-bit, 8-bit MLX, 4-bit MLX) reducen el consumo frente a sus originales, pero no se publican cifras concretas.
- GPU recomendadas: no disponible. El diseño apunta a Apple silicon (MLX, Core ML/ONNX, whisper.cpp) más que a GPUs NVIDIA; no se documentan requisitos para A100, H100 o RTX 4090.
- Opciones de despliegue: mlx-audio (Qwen3-TTS), mflux (Z-Image-Turbo), whisper.cpp (Whisper), ONNX Runtime (SAM 2.1, LaMa, FaceFusion), binario DeepFilterNet, y los runners propios de Demucs, OpenVoice, MuseTalk y ACE-Step.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

El repositorio no es comparable como un todo con un modelo único; se compara por componente con sus originales, que son precisamente la fuente de este espejo.

| Componente | Version en este repo | Original | Diferencia | Licencia |
|---|---|---|---|---|
| Whisper large-v3-turbo | 5 bits, whisper.cpp | ggerganov/whisper.cpp | Cuantizado a 5 bits para whisper.cpp | MIT |
| MuseTalk 1.5 | UNet fp16 (1,7 GB) | TMElyralab/MuseTalk | UNet convertido a fp16, resto idéntico | MIT |
| Qwen3-TTS 12Hz 1.7B Base | 8-bit MLX | mlx-community/Qwen3-TTS-12Hz-1.7B-Base-8bit | Copia del ya cuantizado por mlx-community | Apache-2.0 |
| Z-Image-Turbo | 4-bit MLX para mflux | mflux-community/z-image-turbo-mflux-q4 | Copia del cuantizado para mflux | Apache-2.0 |
| ACE-Step 1.5 turbo | Con VAE y Qwen3-Embedding-0.6B | ACE-Step/Ace-Step1.5 | Copia con dependencias | MIT / Apache-2.0 |
| HyperSwap 1b 256 | ONNX de FaceFusion | facefusion/models-3.3.0 | Copia tal como la publica FaceFusion | OpenRAIL-AS |
| ArcFace w600k r50 | ONNX de FaceFusion | facefusion/models-3.0.0 | Copia | Investigación no comercial (InsightFace) |
| SAM 2.1 Hiera tiny | ONNX | onnx-community/sam2.1-hiera-tiny-ONNX | Copia | Apache-2.0 |
| LaMa big-lama | ONNX | Carve/LaMa-ONNX | Copia | Apache-2.0 |
| DeepFilterNet 3 | Binario + modelo, v0.5.6 | Rikorose/DeepFilterNet | Copia del release | MIT / Apache-2.0 |
| Demucs v4 htdemucs | Pesos + código v4.0.1 | facebookresearch/demucs | Copia | MIT |
| OpenVoice v2 | Tone colour converter + código | myshell-ai/OpenVoiceV2 | Copia | MIT |

## Limitaciones y advertencias

- No es un modelo entrenado ni afinado por el autor: cualquier limitación de sesgo o alucinación es la del modelo original correspondiente, no la de este repositorio.
- La licencia es mixta: cada componente conserva la suya. El uso comercial del conjunto exige revisar componente a componente; en particular, ArcFace w600k r50 (InsightFace) está restringido a investigación no comercial y HyperSwap usa OpenRAIL-AS con sus propias cláusulas de uso.
- El repositorio está diseñado como espejo para el instalador de PointCut en macOS; no se documenta soporte para otras plataformas ni para despliegue en servidores Linux con GPU.
- Las copias se fijan a un commit concreto; si el autor original actualiza un modelo, este espejo no lo refleja automáticamente.
- El tamaño total (19,8 GB) y la dependencia de Apple silicon limitan su uso en entornos con poco disco o sin hardware Apple.
- No se publican métricas de calidad, latencia ni consumo de memoria, por lo que la evaluación de rendimiento debe hacerse a partir de las model cards originales.
- No hay información sobre idiomas soportados de forma agregada; solo Whisper large-v3-turbo es explícitamente multilingüe.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/adsfadfadsfadsf/pointcut-models
- Licencia del repositorio: https://huggingface.co/adsfadfadsfadsf/pointcut-models/blob/main/README.md
- Whisper.cpp: https://huggingface.co/ggerganov/whisper.cpp
- MuseTalk: https://huggingface.co/TMElyralab/MuseTalk
- SD VAE ft-MSE: https://huggingface.co/stabilityai/sd-vae-ft-mse
- Whisper tiny: https://huggingface.co/openai/whisper-tiny
- Face parsing BiSeNet: https://huggingface.co/ManyOtherFunctions/face-parse-bisent
- Qwen3-TTS 12Hz 1.7B Base 8-bit MLX: https://huggingface.co/mlx-community/Qwen3-TTS-12Hz-1.7B-Base-8bit
- Z-Image-Turbo mflux q4: https://huggingface.co/mflux-community/z-image-turbo-mflux-q4
- ACE-Step 1.5: https://huggingface.co/ACE-Step/Ace-Step1.5
- FaceFusion models 3.3.0: https://huggingface.co/facefusion/models-3.3.0
- FaceFusion models 3.0.0: https://huggingface.co/facefusion/models-3.0.0
- SAM 2.1 Hiera tiny ONNX: https://huggingface.co/onnx-community/sam2.1-hiera-tiny-ONNX
- LaMa ONNX: https://huggingface.co/Carve/LaMa-ONNX
- DeepFilterNet: https://github.com/Rikorose/DeepFilterNet
- Demucs: https://github.com/facebookresearch/demucs
- OpenVoiceV2: https://huggingface.co/myshell-ai/OpenVoiceV2
- OpenVoice: https://github.com/myshell-ai/OpenVoice
