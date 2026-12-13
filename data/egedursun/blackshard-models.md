# egedursun/blackshard-models

## Resumen

BlackShard models no es un modelo de lenguaje único, sino un repositorio agregado que contiene copias sin modificar de los pesos que la aplicación BlackShard descarga en su primer uso. El autor, egedursun, mantiene este espacio para que su aplicación no dependa de que repositorios de terceros sigan en línea. El repositorio agrupa más de una veintena de componentes heterogéneos: modelos de visión 3D, reconocimiento de voz, segmentación de hablantes, generación de imagen, clonación de voz, síntesis musical, percepción de vídeo y audio, y un conjunto muy amplio de recursos genómicos.

El dato de parámetros totales reportado por safetensors (1.720.574.976, aproximadamente 1,72 mil millones) corresponde a la suma de los tensores detectados en el repositorio, no a un único modelo transformer. Cada carpeta tiene su propia licencia y su propio origen, y el archivo LICENSE del repositorio las recopila. La licencia global figura como "mixed" y "other", con componentes Apache-2.0, MIT, MPL-2.0, GPL-3.0, CC BY 4.0, CC BY-SA 4.0, CC BY-NC 4.0 y la LFM Open License v1.0, entre otras.

Por su naturaleza, este repositorio es relevante para quienes despliegan la aplicación BlackShard o quieren auditar exactamente qué pesos descarga, con checksums SHA-256 publicados para verificación. No es un modelo para evaluar por sus capacidades de razonamiento o generación de texto, sino un paquete de dependencias de inferencia multimodal y bioinformática.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Agregado heterogéneo: difusión (Z-Image-Turbo, ACE-Step), ViT/CLIP/SigLIP2, Whisper (ASR), modelos de voz (VoxCPM2, CAM++), detección de objetos (YoloMT), VLM (Qwen3-VL-2B, LFM2.5-VL-450M), modelos 3D (SAM 3D Body, LAM-20K), talking head (Ditto/LivePortrait), LaMa (inpainting), entre otros |
| Parámetros totales | 1.720.574.976 (suma de tensores safetensors del repo; no es un único modelo) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Incluye GGUF (whisper.cpp, Qwen3-VL), ONNX (LaMa, SigLIP2, Silero VAD, modelo de emociones cuantizado), bnb-4bit (Z-Image-Turbo), fp32 (LaMa, MiDashengLM), safetensors y coreml |
| Idiomas soportados | No disponible a nivel de repositorio; los componentes individuales tienen sus propios idiomas (Whisper multilingüe, Qwen3-VL multilingüe, modelo de emociones multilingüe) |
| Licencia | Mixta ("mixed"/"other"); ver tabla de componentes en la model card |
| Formato de pesos | safetensors, GGUF, ONNX, CoreML, checkpoints .ckpt/.pt |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo propio: replica pesos ya publicados, fijados a commits concretos, para garantizar reproducibilidad. La model card documenta cada carpeta con su fuente original y su commit de referencia, e incluye checksums SHA-256 para los archivos principales. Entre los componentes destacan SAM 3D Body (facebook/sam-3d-body-dinov3) para reconstrucción corporal 3D, LaMa-ONNX para inpainting de texturas, whisper.cpp para transcripción, Silero VAD para detección de voz, CAM++ para embeddings de hablante, Qwen3-VL-2B-Instruct-GGUF para descripción de imágenes, SigLIP2 base patch16-256 para búsqueda semántica de fotos, VoxCPM2 para clonación de voz y Z-Image-Turbo en cuantización bnb-4bit para generación de imágenes.

El bloque de percepción combina YoloMT, LFM2.5-VL-450M, MiDashengLM-0.6B, pesos Lighthouse, CLIP ViT-B/32, MS-CLAP y GPT-2. La síntesis musical usa ACE-Step 1.5 (con Qwen3-Embedding-0.6B embebido), y la clonación facial usa LAM-20K (no comercial) más una plantilla Audio2Expression. El avatar con sincronización labial proviene de un derivado de Ditto con redes LivePortrait. El directorio dna/ no contiene pesos neuronales, sino recursos de referencia genómica (ClinVar, PharmCAT, Haplogrep, Beagle, 1000 Genomes, PGS Catalog, AADR, FLARE, YFull, GWAS Catalog, GenCC, PharmGKB, Ensembl).

No se documentan en la información disponible detalles de datasets de entrenamiento, número de tokens ni procesos de RLHF/DPO para los componentes individuales; esa información corresponde a las model cards originales de cada fuente.

## Capacidades

- Generación de imágenes mediante Z-Image-Turbo (Tongyi-MAI), en cuantización bnb-4bit.
- Composición musical con ACE-Step 1.5, incluyendo embeddings de texto Qwen3-Embedding-0.6B.
- Transcripción de voz a texto con whisper.cpp (GGUF).
- Detección de actividad de voz (Silero VAD) y reconocimiento de hablante (CAM++).
- Clonación de voz con VoxCPM2.
- Clonación facial con LAM-20K y plantilla Audio2Expression.
- Avatar parlante con sincronización labial (Ditto + LivePortrait).
- Descripción de imágenes y razonamiento visual con Qwen3-VL-2B-Instruct.
- Búsqueda semántica de fotos con SigLIP2.
- Reconstrucción corporal 3D a partir de fotos con SAM 3D Body.
- Relleno de texturas no vistas con LaMa.
- Percepción de vídeo y audio con YoloMT, LFM2.5-VL-450M, MiDashengLM, Lighthouse, CLIP y CLAP.
- Lectura y anotación de archivos de ADN en crudo (ClinVar, PharmCAT, Haplogrep, Beagle, PGS, ancestría, YFull, GWAS, PharmGKB, lift-over Ensembl).
- Soporte de tool calling / function calling: no disponible como capacidad propia del repositorio.
- Modo thinking: no disponible.

## Casos de uso

- Reconstrucción corporal 3D desde fotografías: SAM 3D Body genera mallas corporales y LaMa rellena las zonas de textura no visibles, útil en aplicaciones de escaneo corporal o avatares.
- Transcripción y diarización de reuniones: whisper.cpp transcribe, Silero VAD segmenta el habla y CAM++ identifica hablantes, permitiendo actas con atribución de turnos.
- Generación de imágenes bajo demanda: Z-Image-Turbo en bnb-4bit permite crear ilustraciones o assets en local con requisitos de VRAM reducidos.
- Composición musical asistida: ACE-Step 1.5 genera pistas a partir de descripciones textuales, con Qwen3-Embedding para condicionamiento semántico.
- Clonación de voz para doblaje o accesibilidad: VoxCPM2 replica una voz de referencia; el modelo de emociones multilingüe permite ajustar la entonación antes de sintetizar.
- Avatar conversacional con labios sincronizados: el pipeline Ditto/LivePortrait anima una cara estática a partir de audio, adecuado para asistentes virtuales o demos interactivas.
- Búsqueda semántica en fototecas personales: SigLIP2 indexa imágenes por significado y Qwen3-VL-2B describe su contenido en lenguaje natural.
- Análisis genómico personal: el directorio dna/ permite interpretar archivos de ADN en crudo (ancestría, farmacogenómica, variantes GWAS, portadores recesivos) sin enviar datos a servicios externos.
- Percepción multimodal de vídeo: YoloMT, LFM2.5-VL-450M y MiDashengLM permiten detectar objetos, describir escenas y clasificar sonidos en un mismo flujo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio completo ocupa 49,8 GB, por lo que el almacenamiento necesario para una copia local es de al menos 50 GB.
- El consumo de VRAM depende del componente: Z-Image-Turbo en bnb-4bit está pensado para GPUs de consumo; Qwen3-VL-2B en GGUF puede ejecutarse en GPUs de 8-16 GB según cuantización; whisper.cpp funciona en CPU; SAM 3D Body y LAM-20K requieren más memoria y se benefician de GPUs con 16 GB o más.
- GPUs recomendadas: RTX 4090 o superior para los pipelines 3D y de avatar; A100/H100 para despliegues concurrentes o procesamiento por lotes.
- Cabe en GPU de consumo: sí para los componentes cuantizados (GGUF, ONNX, bnb-4bit); no para el pipeline completo simultáneo.
- Opciones de despliegue: llama.cpp/Ollama para los GGUF (whisper, Qwen3-VL), ONNX Runtime para LaMa, SigLIP2, Silero VAD y el modelo de emociones, diffusers para Z-Image-Turbo, y los runtimes específicos de cada componente (Ditto/LivePortrait, ACE-Step, VoxCPM2, Beagle para genómica).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BlackShard models (este repo) | Agregado multimodal | ~1,72 B (suma) | No disponible | Mixta | Hugging Face |
| Qwen3-VL-2B-Instruct (componente) | VLM | 2 B | No disponible en esta ficha | Apache-2.0 | Hugging Face |
| LFM2.5-VL-450M (componente) | VLM | 450 M | No disponible en esta ficha | LFM Open License v1.0 | Hugging Face |
| Z-Image-Turbo (componente) | Difusión texto-imagen | No disponible | No disponible | Apache-2.0 | Hugging Face |

No se dispone de una comparativa directa con otros agregados de dependencias porque el formato es específico de la aplicación BlackShard.

## Limitaciones y advertencias

- No es un modelo único: no debe evaluarse como un LLM ni usarse con una API de chat estándar.
- Licencia mixta: LAM-20K es CC BY-NC 4.0 y prohíbe el uso comercial; los componentes YoloMT y LFM2.5-VL usan la LFM Open License v1.0, que solo permite uso comercial por debajo de 10 millones de USD de ingresos anuales.
- Algunos archivos (ACE-Step 1.5) tienen revisiones de código no registradas, lo que complica la reproducibilidad exacta.
- Riesgo de alucinación: aplica a los componentes generativos (Qwen3-VL, LFM2.5-VL, GPT-2, ACE-Step, Z-Image-Turbo) según sus propias limitaciones.
- El directorio dna/ procesa datos genómicos sensibles; su uso debe cumplir la normativa de protección de datos aplicable.
- Idiomas soportados a nivel de repositorio no documentados; dependen de cada componente.
- El repositorio se actualiza con commits fijados, pero la aplicación puede requerir versiones concretas; verificar los checksums SHA-256 antes de desplegar.
- No hay benchmarks publicados que permitan estimar calidad o latencia agregadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/egedursun/blackshard-models
- Aplicación BlackShard (GitHub): https://github.com/egedursun/blackshard-engram
- SAM 3D Body: https://huggingface.co/facebook/sam-3d-body-dinov3
- LaMa-ONNX: https://huggingface.co/Carve/LaMa-ONNX
- whisper.cpp: https://huggingface.co/ggerganov/whisper.cpp
- Silero VAD: https://huggingface.co/onnx-community/silero-vad
- CAM++ speaker embeddings: https://huggingface.co/csukuangfj/speaker-embedding-models
- Qwen3-VL-2B-Instruct-GGUF: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct-GGUF
- SigLIP2 base patch16-256 ONNX: https://huggingface.co/onnx-community/siglip2-base-patch16-256-ONNX
- VoxCPM2: https://huggingface.co/openbmb/VoxCPM2
- VoxCPM (GitHub): https://github.com/OpenBMB/VoxCPM
- Modelo de emociones multilingüe: https://huggingface.co/Horizon-Labs/multilingual-basic-emotions-base
- Talkinghead (Ditto + LivePortrait): https://huggingface.co/ampixa/talkinghead
- Ditto (GitHub): https://github.com/antgroup/ditto-talkinghead
- LivePortrait (GitHub): https://github.com/KwaiVGI/LivePortrait
- LAM-20K: https://huggingface.co/3DAIGC/LAM-20K
- LAM_audio2exp: https://huggingface.co/3DAIGC/LAM_audio2exp
- Z-Image-Turbo bnb-4bit: https://huggingface.co/unsloth/Z-Image-Turbo-unsloth-bnb-4bit
- Z-Image-Turbo original: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- YoloMT: https://huggingface.co/Nessim/YoloMT
- LFM2.5-VL-450M: https://huggingface.co/LiquidAI/LFM2.5-VL-450M
- MiDashengLM-0.6B: https://huggingface.co/mispeech/midashenglm-0.6b-fp32
- Pesos Lighthouse (Zenodo): https://doi.org/10.5281/zenodo.13960580 y https://doi.org/10.5281/zenodo.17422909
- CLIP (GitHub): https://github.com/openai/CLIP
- MS-CLAP: https://huggingface.co/microsoft/msclap
- GPT-2: https://huggingface.co/openai-community/gpt2
- ACE-Step 1.5: https://huggingface.co/ACE-Music/Ace-Step1.5
