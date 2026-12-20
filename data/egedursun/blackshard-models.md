# egedursun/blackshard-models

## Resumen

BlackShard models no es un modelo de IA generativa unico, sino un repositorio agregador que contiene copias sin modificar de los archivos de pesos que la aplicacion BlackShard (desarrollada por el usuario egedursun) descarga en su primer uso. El objetivo declarado es evitar que la aplicacion dependa de que repositorios de terceros sigan disponibles en linea, empaquetando en un solo lugar todos los modelos auxiliares que necesita.

El repositorio agrupa modelos de muy distintas categorias: vision 3D (SAM 3D Body), relleno de texturas (LaMa), reconocimiento de voz (Whisper, Silero VAD, CAM++), descripcion de imagenes (Qwen3-VL-2B-Instruct), busqueda semantica de fotos (SigLIP2), clonacion de voz (VoxCPM2), deteccion de emociones, generacion de avatares parlantes (talkinghead), generacion de imagenes (Z-Image-Turbo en cuantizacion BnB 4-bit), percepcion de video y audio (YoloMT, LFM2.5-VL-450M, MiDashengLM), composicion musical (ACE-Step 1.5), analisis de ADN (ClinVar, PharmCAT, Beagle, etc.) y el binario llama.cpp para ejecutar el modelo de descripcion de fotos.

El metadato del Hub indica 1.720.574.976 parametros totales y un tamano de repositorio de 50,1 GB, pero esta cifra agregada no corresponde a un unico modelo: es la suma aproximada de todos los componentes. La licencia es "mixed" (cada carpeta conserva la licencia de sus archivos originales), con restricciones relevantes como CC BY-NC 4.0 en el clonador facial LAM-20K y la LFM Open License v1.0 en algunos modelos de percepcion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio agregador de multiples arquitecturas: difusion, transformers, ONNX, CoreML, GGUF) |
| Parametros totales | 1.720.574.976 (metadato agregado del Hub, suma de todos los componentes) |
| Parametros activos | No disponible (no es un modelo MoE unico) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BnB 4-bit (Z-Image-Turbo), ONNX cuantizado (modelo de emociones), FP32 (MiDashengLM), GGUF (Qwen3-VL-2B) |
| Idiomas soportados | No disponible (multilingue en algunos componentes como Whisper y el modelo de emociones) |
| Licencia | Mixed: SAM License, Apache-2.0, MIT, CC BY-NC 4.0, LFM Open License v1.0, GPL-3.0, CC BY 4.0, CC BY-SA 4.0, MS-PL, MPL-2.0, entre otras |
| Formato de pesos | safetensors, ONNX, CoreML, GGUF, PyTorch (.pt, .tar), binarios llama.cpp |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo propio: redistribuye copias exactas (con commit fijado) de pesos de terceros. Cada carpeta corresponde a un componente funcional de la aplicacion BlackShard:

- `sam-3d-body/`: SAM 3D Body (DINOv3 backbone) para reconstruccion corporal 3D a partir de fotos.
- `lama/`: LaMa-ONNX para inpainting de texturas.
- `whisper/`: Whisper.cpp para transcripcion de voz.
- `silero-vad/`: deteccion de actividad vocal.
- `campplus/`: embeddings de hablante.
- `qwen3-vl/`: Qwen3-VL-2B-Instruct en GGUF para descripcion de fotos.
- `siglip2/`: SigLIP2 base patch16-256 en ONNX para busqueda semantica de imagenes.
- `voxcpm2/`: VoxCPM2 para clonacion de voz.
- `emotion/`: clasificador multilingue de emociones basicas en ONNX cuantizado.
- `talkinghead/`: avatar parlante con sincronizacion labial (derivado de Ditto y LivePortrait).
- `lam/lam-20k/` y `lam/audio2exp/`: clonacion facial 3D (LAM-20K, licencia no comercial).
- `z-image-turbo-bnb4/`: Z-Image-Turbo en 4-bit (unsloth) para generacion de imagenes.
- `perception/`: YoloMT, LFM2.5-VL-450M, MiDashengLM-0.6B, Lighthouse, CLIP ViT-B/32, msclap, GPT-2.
- `ace-step-1.5/`: ACE-Step 1.5 para composicion musical, con Qwen3-Embedding-0.6B incluido.
- `dna/`: recursos de datos geneticos (ClinVar, PharmCAT, Haplogrep, Beagle, 1000 Genomes, PGS Catalog, AADR, FLARE, YFull, GWAS Catalog, GenCC, PharmGKB, Ensembl).
- `llama.cpp/`: binarios de llama-server (release b12971) para ejecutar el modelo de descripcion de fotos.

No se dispone de informacion sobre datos de entrenamiento, tokens consumidos, tecnicas de alineacion (RLHF/DPO) ni innovaciones propias, ya que todos los modelos provienen de terceros y se copian sin modificaciones.

## Capacidades

- Generacion de texto y descripcion de imagenes mediante Qwen3-VL-2B-Instruct (GGUF).
- Busqueda semantica de fotos con SigLIP2.
- Reconstruccion corporal 3D a partir de fotografias (SAM 3D Body).
- Inpainting de texturas (LaMa).
- Transcripcion de voz (Whisper) y deteccion de actividad vocal (Silero VAD).
- Reconocimiento de hablante (CAM++) y clonacion de voz (VoxCPM2).
- Deteccion de emociones en texto antes de la sintesis de voz.
- Generacion de avatares parlantes con sincronizacion labial (talkinghead).
- Clonacion facial 3D (LAM-20K, solo uso no comercial).
- Generacion de imagenes (Z-Image-Turbo 4-bit).
- Percepcion de video y audio (YoloMT, LFM2.5-VL-450M, MiDashengLM, CLIP, CLAP).
- Composicion musical (ACE-Step 1.5).
- Analisis de archivos de ADN en bruto: anotaciones ClinVar, PharmCAT, Haplogrep 3, imputacion Beagle con 1000 Genomes, puntuaciones poligenicas, ancestria continental y regional (FLARE), arbol Y de YFull, proporcion neandertal, variantes GWAS, genes recesivos, anotaciones PharmGKB y lift-over de Ensembl.
- Ejecucion local del modelo de descripcion de fotos mediante llama-server.

## Casos de uso

- Aplicacion de escritorio todo-en-uno para analisis personal de fotos y voz: el repositorio permite que BlackShard funcione sin depender de que los repositorios originales sigan en linea, descargando todos los componentes desde un unico punto.
- Descripcion automatica de fotos en local: Qwen3-VL-2B-Instruct en GGUF se ejecuta con llama-server (binarios incluidos) sin necesidad de GPU dedicada, adecuado para etiquetado y accesibilidad.
- Busqueda semantica de una fototeca personal: SigLIP2 en ONNX permite indexar imagenes por significado y recuperarlas mediante consultas en lenguaje natural.
- Reconstruccion 3D del cuerpo a partir de fotos: SAM 3D Body con backbone DINOv3 genera mallas corporales utilizables en aplicaciones de fitness, prueba virtual o animacion.
- Clonacion de voz y avatares parlantes: VoxCPM2, CAM++, el modelo de emociones y talkinghead se combinan para generar un avatar con voz clonada y sincronizacion labial, util en asistentes personales o creacion de contenido.
- Generacion de imagenes y musica: Z-Image-Turbo 4-bit y ACE-Step 1.5 permiten crear ilustraciones y canciones en local dentro de la misma aplicacion.
- Analisis genetico personal: la carpeta `dna/` incluye recursos de ClinVar, PharmCAT, Beagle, 1000 Genomes, PGS Catalog y FLARE para interpretar archivos de ADN en bruto (ancestria, farmacogenetica, puntuaciones poligenicas) sin enviar datos a la nube.
- Percepcion multimodal de video y audio: YoloMT, LFM2.5-VL-450M y MiDashengLM permiten detectar objetos, describir video y analizar audio en pipelines locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada. El repositorio ocupa 50,1 GB en disco, pero cada componente tiene requisitos distintos: Qwen3-VL-2B en GGUF cabe en CPU o GPU consumer; Z-Image-Turbo en 4-bit requiere aproximadamente 4-8 GB de VRAM; SAM 3D Body y LAM-20K requieren GPU con varios GB de VRAM; Whisper, Silero VAD, CAM++ y el modelo de emociones funcionan en CPU.
- GPU recomendadas: no disponible. Por el tipo de componentes (ONNX, CoreML, GGUF, 4-bit), el conjunto esta disenado para ejecutarse en equipos consumer; los componentes 3D (SAM 3D Body, talkinghead, LAM-20K) se benefician de GPU dedicada.
- Cabe en GPU consumer: si, los componentes de inferencia de texto/voz/imagen en cuantizacion baja; no hay datos concretos de VRAM para los modelos 3D.
- Opciones de despliegue: llama.cpp (binarios incluidos, release b12971), ONNX Runtime, CoreML, diffusers (libreria declarada en el Hub), PyTorch para los pesos .pt/.tar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo unico, sino una agregacion de componentes de terceros; compararlo con un modelo concreto carece de sentido. Cada carpeta puede compararse con su fuente original (por ejemplo, `qwen3-vl/` con Qwen3-VL-2B-Instruct, `z-image-turbo-bnb4/` con Z-Image-Turbo, `voxcpm2/` con VoxCPM2), pero en todos los casos el contenido es identico al repositorio de origen con commit fijado.

## Limitaciones y advertencias

- No es un modelo entrenado por el autor: cualquier mejora o correccion debe buscarse en los repositorios originales.
- Licencia mixta: cada carpeta tiene su propia licencia. Destaca `lam/lam-20k/` con CC BY-NC 4.0 (solo uso no comercial) y `perception/` con YoloMT y LFM2.5-VL bajo LFM Open License v1.0 (uso comercial solo por debajo de 10 millones de USD de ingresos anuales). El uso comercial del conjunto completo requiere revisar `LICENSE` carpeta por carpeta.
- Componentes GPL-3.0 (Beagle en `dna/`, posiciones Yleaf) y MPL-2.0 (PharmCAT) imponen obligaciones de distribucion de codigo fuente.
- El modelo FLAME 2023 (MPI) presente en `LAM_human_model.tar` y `thirdparty_models.tar` de LAM-assets no se copia por su licencia academica, lo que puede afectar a la clonacion facial.
- `ace-step-1.5/` incluye dos archivos Python (`configuration_acestep_v15.py` y `modeling_acestep_v15_turbo.py`) cuya revision de origen no se registro; el resto de pesos coincide con el commit `19671f40`.
- Riesgo de alucinacion y sesgos: no disponibles de forma especifica; dependen de cada modelo original (por ejemplo, Qwen3-VL-2B puede alucinar descripciones, Whisper puede inventar texto en silencios).
- Idiomas soportados: no disponibles de forma agregada; algunos componentes son multilingues (Whisper, modelo de emociones), otros estan orientados al ingles.
- El metadato de 1.720.574.976 parametros es una suma agregada y no debe interpretarse como el tamano de un unico modelo.
- La aplicacion depende de descargas de 50,1 GB, lo que puede ser inviable en entornos con poco almacenamiento o ancho de banda limitado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/egedursun/blackshard-models
- Proyecto BlackShard (GitHub): https://github.com/egedursun/blackshard-engram
- SAM 3D Body: https://huggingface.co/facebook/sam-3d-body-dinov3
- LaMa-ONNX: https://huggingface.co/Carve/LaMa-ONNX
- Whisper.cpp: https://huggingface.co/ggerganov/whisper.cpp
- Silero VAD: https://huggingface.co/onnx-community/silero-vad
- Speaker embedding models: https://huggingface.co/csukuangfj/speaker-embedding-models
- Qwen3-VL-2B-Instruct-GGUF: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct-GGUF
- SigLIP2 ONNX: https://huggingface.co/onnx-community/siglip2-base-patch16-256-ONNX
- VoxCPM2: https://huggingface.co/openbmb/VoxCPM2
- VoxCPM (GitHub): https://github.com/OpenBMB/VoxCPM
- Modelo de emociones: https://huggingface.co/Horizon-Labs/multilingual-basic-emotions-base
- Talkinghead: https://huggingface.co/ampixa/talkinghead
- Ditto: https://github.com/antgroup/ditto-talkinghead
- LivePortrait: https://github.com/KwaiVGI/LivePortrait
- LAM-20K: https://huggingface.co/3DAIGC/LAM-20K
- LAM_audio2exp: https://huggingface.co/3DAIGC/LAM_audio2exp
- LAM-assets: https://huggingface.co/3DAIGC/LAM-assets
- Z-Image-Turbo (unsloth 4-bit): https://huggingface.co/unsloth/Z-Image-Turbo-unsloth-bnb-4bit
- Z-Image-Turbo: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- YoloMT: https://huggingface.co/Nessim/YoloMT
- LFM2.5-VL-450M: https://huggingface.co/LiquidAI/LFM2.5-VL-450M
- MiDashengLM: https://huggingface.co/mispeech/midashenglm-0.6b-fp32
- Lighthouse (Zenodo): https://doi.org/10.5281/zenodo.13960580 y https://doi.org/10.5281/zenodo.17422909
- CLIP: https://github.com/openai/CLIP
- msclap: https://huggingface.co/microsoft/msclap
- GPT-2: https://huggingface.co/openai-community/gpt2
- ACE-Step 1.5: https://huggingface.co/ACE-Music/Ace-Step1.5
- llama.cpp (release b12971): https://github.com/ggml-org/llama.cpp
