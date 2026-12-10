# egedursun/blackshard-models

## Resumen

BlackShard models es un repositorio de distribución que empaqueta copias sin modificar de los pesos que la aplicación BlackShard descarga en su primer uso. No se trata de un modelo entrenado por el autor, sino de un agregado de más de una decena de modelos independientes de terceros (visión, voz, imagen, música, genómica y percepción) que dan soporte a las funciones de la aplicación. El autor, egedursun, publica este paquete para que la app no dependa de que los repositorios originales sigan en línea.

El repositorio mezcla arquitecturas muy distintas: un modelo de reconstrucción de cuerpo 3D (SAM 3D Body, basado en DINOv3), un modelo de inpainting (LaMa), reconocimiento de voz (whisper.cpp), detección de actividad vocal (Silero VAD), embeddings de hablante (CAM++), un VLM de 2B parámetros (Qwen3-VL-2B-Instruct), búsqueda semántica de imágenes (SigLIP2), clonación de voz (Audio8-TTS), clonación facial (LAM-20K), generación de imágenes (Z-Image-Turbo en cuantización bnb-4bit), percepción de vídeo y audio (YoloMT, LFM2.5-VL-450M, MiDashengLM-0.6B, CLIP, CLAP, GPT-2), composición musical (ACE-Step 1.5) y análisis de ADN en crudo.

Es relevante ahora como ejemplo de patrón de empaquetado reproducible para aplicaciones de IA local: el autor fija commits concretos, incluye sumas de comprobación SHA-256 y documenta la licencia de cada carpeta. El dato de parámetros totales reportado por Hugging Face (1.720.574.976) corresponde a la suma agregada de los tensores safetensors del repo, no a un único modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agregado heterogeneo: transformers (Qwen3-VL, LFM2.5-VL, MiDashengLM, GPT-2, SigLIP2, CLIP, CLAP), difusion (Z-Image-Turbo, ACE-Step), ONNX (LaMa, CAM++, Silero VAD, SigLIP2), GGUF (whisper.cpp, Qwen3-VL, Audio8), modelos 3D (SAM 3D Body, LAM-20K) |
| Parametros totales | 1.720.574.976 (suma agregada de safetensors del repo) |
| Parametros activos | no disponible (no es un modelo MoE unico) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bnb-4bit (Z-Image-Turbo), GGUF (whisper, Qwen3-VL, Audio8), ONNX fp32 (LaMa), fp32 (MiDashengLM) |
| Idiomas soportados | no disponible a nivel de repo; whisper.cpp y CAM++ cubren zh/en segun nombre de fichero; Qwen3-VL multilingue |
| Licencia | mixta (ver detalle por carpeta en la model card); incluye CC BY-NC 4.0 solo no comercial en `lam/lam-20k/` y LFM Open License v1.0 con umbral de 10 M USD de facturacion |
| Formato de pesos | safetensors, ONNX, GGUF, ckpt, tar, binarios varios |

## Arquitectura y entrenamiento

Este repositorio no entrena ningún modelo: es un espejo de pesos de terceros con commits fijados. Cada carpeta conserva la arquitectura de su origen. `sam-3d-body/` contiene el checkpoint oficial de SAM 3D Body (DINOv3 como backbone visual) para reconstrucción de cuerpo 3D a partir de fotos. `qwen3-vl/` es Qwen3-VL-2B-Instruct en GGUF, un transformer multimodal para descripción de imágenes. `siglip2/` es SigLIP2 base patch16-256 en ONNX para búsqueda semántica. `whisper/` son los pesos de whisper.cpp para ASR, `silero-vad/` un detector de voz en ONNX, `campplus/` un extractor de embeddings de hablante. `audio8/` es un TTS de clonación de voz en GGUF con codec y embeddings. `lam/` incluye LAM-20K (clonación facial, pesos CC BY-NC 4.0) y LAM audio2exp (movimiento facial a partir de audio). `z-image-turbo-bnb4/` es Z-Image-Turbo cuantizado a 4 bits para generación de imágenes. `ace-step-1.5/` es ACE-Step 1.5 para composición musical, con Qwen3-Embedding-0.6B incluido. `perception/` agrupa YoloMT, LFM2.5-VL-450M, MiDashengLM-0.6B, pesos Lighthouse, CLIP ViT-B/32, CLAP y GPT-2 para percepción de vídeo y audio. `dna/` no son pesos neuronales sino recursos de referencia genómica (ClinVar, PharmCAT, Haplogrep, Beagle, 1000 Genomes, PGS Catalog, AADR, FLARE, YFull, GWAS Catalog, GenCC, PharmGKB, Ensembl).

No hay información sobre datasets de entrenamiento, número de tokens, RLHF o DPO, porque el autor no entrena nada: remite a las fuentes originales. La innovación técnica del repo es de ingeniería de distribución: fijado de commits, checksums SHA-256 por fichero y trazabilidad de licencias por carpeta.

## Capacidades

- Reconstrucción de cuerpo 3D a partir de fotos (SAM 3D Body).
- Inpainting de texturas corporales (LaMa).
- Reconocimiento de voz a texto (whisper.cpp).
- Detección de actividad vocal (Silero VAD).
- Reconocimiento de hablante mediante embeddings (CAM++).
- Descripción de imágenes con un VLM de 2B (Qwen3-VL-2B-Instruct).
- Búsqueda de imágenes por significado (SigLIP2).
- Clonación de voz (Audio8-TTS).
- Clonación facial y animación labial desde audio (LAM-20K y LAM audio2exp).
- Generación de imágenes (Z-Image-Turbo, 4 bits).
- Composición musical (ACE-Step 1.5).
- Percepción de vídeo y audio (YoloMT, LFM2.5-VL-450M, MiDashengLM, CLIP, CLAP).
- Análisis de ADN en crudo: variantes ClinVar, farmacogenómica, haplotipos, imputación, ascendencia, puntuaciones poligénicas.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso a nivel de repo.

## Casos de uso

- Aplicación de captura 3D personal: usar `sam-3d-body/` para reconstruir el cuerpo del usuario desde fotos y `lama/` para rellenar texturas no observadas, con la ventaja de que los pesos están fijados por commit y checksum.
- Transcripción y diarización de reuniones: encadenar `whisper/` (ASR), `silero-vad/` (segmentación de habla) y `campplus/` (embeddings de hablante) para separar interlocutores en local sin dependencias externas.
- Búsqueda semántica en fototeca personal: indexar imágenes con `siglip2/` y describirlas con `qwen3-vl/`, permitiendo consultas en lenguaje natural sobre un catálogo local.
- Generación de avatares parlantes: combinar `lam/lam-20k/` (identidad facial), `lam/audio2exp/` (movimiento labial desde audio) y `audio8/` (clonación de voz) para producir vídeo sintético; atención a la licencia no comercial de LAM-20K.
- Creación de contenido musical asistida: usar `ace-step-1.5/` para generar canciones a partir de indicaciones, con Qwen3-Embedding para condicionamiento semántico.
- Generación de ilustraciones en local: desplegar `z-image-turbo-bnb4/` en una GPU de consumo gracias a la cuantización 4 bits.
- Análisis genómico personal: procesar ficheros de ADN en crudo con `dna/` (ClinVar, PharmCAT, ascendencia, puntuaciones poligénicas) sin enviar datos a servicios externos.
- Percepción multimodal en dispositivos: usar `perception/` (LFM2.5-VL-450M, MiDashengLM-0.6B, CLAP) para etiquetar vídeo y audio en pipelines de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: muy variable por submodelo. `qwen3-vl/` (2B en GGUF) cabe en 4-8 GB según cuantización; `z-image-turbo-bnb4/` requiere una GPU con al menos 8-12 GB; `ace-step-1.5/` y `lam/lam-20k/` son los componentes más pesados y probablemente necesiten 16-24 GB.
- GPU recomendadas: RTX 4090 o superior para los componentes generativos (Z-Image-Turbo, ACE-Step, LAM); A100/H100 para servir varios submodelos en paralelo.
- Cabe en GPU de consumo: sí para whisper.cpp, Silero VAD, CAM++, SigLIP2, CLIP, CLAP, GPT-2, LFM2.5-VL-450M y MiDashengLM-0.6B. Los modelos generativos requieren gama alta.
- Opciones de despliegue: llama.cpp/Ollama para los GGUF, ONNX Runtime para los ONNX, diffusers para Z-Image-Turbo y ACE-Step, y vLLM/TGI para los transformers en fp16.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BlackShard models (este repo) | 1.720.574.976 agregados | no disponible | mixta | Hugging Face, 261 descargas |
| Qwen3-VL-2B-Instruct (fuente de `qwen3-vl/`) | 2B | 256K (según model card oficial) | Apache-2.0 | Hugging Face |
| LFM2.5-VL-450M (fuente de `perception/`) | 450M | no disponible | LFM Open License v1.0 (comercial bajo 10 M USD) | Hugging Face |
| SAM 3D Body (fuente de `sam-3d-body/`) | no disponible | no disponible | SAM License | Hugging Face (facebook) |

La comparativa directa con "modelos similares" no aplica porque el repo no es un modelo, sino un agregado. Cada carpeta debe compararse con su fuente original, que suele ser idéntica bit a bit.

## Limitaciones y advertencias

- No es un modelo entrenado: cualquier evaluación de calidad debe hacerse sobre el modelo original de cada carpeta.
- Licencia mixta: `lam/lam-20k/` es CC BY-NC 4.0 y prohíbe uso comercial; `perception/` incluye YoloMT y LFM2.5-VL bajo LFM Open License v1.0, con uso comercial permitido solo por debajo de 10 M USD de facturación anual; el resto varía entre Apache-2.0, MIT, GPL-3.0, CC BY 4.0, CC BY-SA 4.0, MS-PL y términos de EMBL-EBI. Revisar LICENSE antes de producción.
- `ace-step-1.5/` incluye dos ficheros Python cuya revisión de origen no está registrada, lo que rompe la reproducibilidad estricta de esa carpeta.
- Riesgo de alucinación en los componentes generativos (Qwen3-VL, LFM2.5-VL, GPT-2) y en las descripciones automáticas de imágenes.
- El análisis genómico (`dna/`) usa referencias poblacionales que pueden no representar a todos los grupos; no sustituye consejo médico.
- Tamaño del repo (43,5 GB) y dependencia de múltiples runtimes (ONNX, GGUF, diffusers, PyTorch) complican el despliegue unificado.
- Idiomas soportados no documentados de forma agregada; verificar por submodelo.
- No se documentan sesgos, límites de contexto ni latencias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/egedursun/blackshard-models
- Proyecto BlackShard: https://github.com/egedursun/blackshard-engram
- SAM 3D Body: https://huggingface.co/facebook/sam-3d-body-dinov3
- LaMa ONNX: https://huggingface.co/Carve/LaMa-ONNX
- whisper.cpp: https://huggingface.co/ggerganov/whisper.cpp
- Silero VAD: https://huggingface.co/onnx-community/silero-vad
- CAM++ speaker embeddings: https://huggingface.co/csukuangfj/speaker-embedding-models
- Qwen3-VL-2B-Instruct GGUF: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct-GGUF
- SigLIP2 ONNX: https://huggingface.co/onnx-community/siglip2-base-patch16-256-ONNX
- Audio8 TTS: https://huggingface.co/Edge0/Audio8-TTS-Realistic-Air
- LAM-20K: https://huggingface.co/3DAIGC/LAM-20K
- LAM audio2exp: https://huggingface.co/3DAIGC/LAM_audio2exp
- Z-Image-Turbo bnb4: https://huggingface.co/unsloth/Z-Image-Turbo-unsloth-bnb-4bit
- Z-Image-Turbo original: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- YoloMT: https://huggingface.co/Nessim/YoloMT
- LFM2.5-VL-450M: https://huggingface.co/LiquidAI/LFM2.5-VL-450M
- MiDashengLM-0.6B: https://huggingface.co/mispeech/midashenglm-0.6b-fp32
- Lighthouse weights: https://doi.org/10.5281/zenodo.13960580 y https://doi.org/10.5281/zenodo.17422909
- CLIP: https://github.com/openai/CLIP
- MS-CLAP: https://huggingface.co/microsoft/msclap
- GPT-2: https://huggingface.co/openai-community/gpt2
- ACE-Step 1.5: https://huggingface.co/ACE-Music/Ace-Step1.5
