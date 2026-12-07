# egedursun/blackshard-models

## Resumen

BlackShard models (egedursun/blackshard-models) no es un modelo de lenguaje en sí, sino un repositorio espejo que agrupa copias intactas de los archivos de modelos que la aplicación [BlackShard](https://github.com/egedursun/blackshard-engram) descarga en su primer uso. El propósito del repositorio es meramente logístico: garantizar que la aplicación no dependa de repositorios de terceros que podrían quedar fuera de línea, manteniendo los ficheros con sus checksums SHA-256 y el commit de origen fijado.

El conjunto cubre un pipeline multimodal completo: reconstrucción de cuerpo 3D a partir de fotografías (SAM 3D Body de Meta), inpainting de texturas (LaMa), transcripción de voz (Whisper large-v3-turbo en formato ggml), detección de actividad vocal (Silero VAD), reconocimiento de hablante (CAM++, descripción de imágenes (Qwen3-VL-2B-Instruct en GGUF cuantizado), búsqueda semántica de fotos (SigLIP 2), síntesis de voz realista (Audio8 TTS) y clonación facial con animación por audio (LAM-20K y LAM audio2exp). Cada carpeta conserva la licencia del material original, y el fichero LICENSE del repo las recopila todas.

Su relevancia para desarrolladores es doble: por un lado, sirve como referencia de una pila de inferencia local multimodal (voz, visión, avatar 3D) totalmente ejecutable en local; por otro, hay que tener presente que uno de sus componentes clave, LAM-20K, está bajo licencia CC BY-NC 4.0 de uso exclusivamente no comercial, lo que limita el uso del conjunto completo en producción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Colección de modelos heterogéneos (ViT/DINOv3, U-Net inpainting, encoder-decoder ASR, VAD, speaker embedding, VLM Qwen3-VL, CLIP dual encoder, TTS con codec neural, modelo de avatar facial) |
| Parametros totales | 1.720.574.976 (dato real de safetensors; cubre parcialmente el conjunto, el repo completo pesa 12,7 GB) |
| Parametros activos | no disponible (no es un MoE único) |
| Longitud de contexto | no disponible (varía por componente; dominado por Qwen3-VL-2B para la parte conversacional) |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (Qwen3-VL GGUF), q5_0 (Whisper ggml), fp32/f16 (ONNX), f32 (GGUF de TTS) |
| Idiomas soportados | no disponible (Whisper large-v3-turbo cubre multilingüe; CAM++ está entrenado para chino e inglés) |
| Licencia | mixed (SAM License, Apache-2.0, MIT, CC BY-NC 4.0) |
| Formato de pesos | safetensors, GGUF, ONNX, ggml, ckpt (PyTorch), tar |

## Arquitectura y entrenamiento

Al tratarse de un espejo de ficheros, el repositorio no define una arquitectura propia ni un proceso de entrenamiento. Los componentes originales son: SAM 3D Body (basado en DINOv3 según su nombre original `sam-3d-body-dinov3`) para estimación de cuerpo 3D desde foto; LaMa en ONNX para inpainting de zonas no vistas de la textura corporal; Whisper large-v3-turbo cuantizado a q5_0 en formato ggml para whisper.cpp; Silero VAD en ONNX para segmentación de voz; CAM++ (3D-Speaker) en ONNX para embeddings de hablante sobre audio a 16 kHz; Qwen3-VL-2B-Instruct cuantizado a Q4_K_M con proyector visual en Q8_0; SigLIP 2 base con parches de 16 y resolución 256 en ONNX para embeddings imagen-texto; Audio8 TTS en formato GGUF para llama.cpp con variantes fast y slow más un modelo codec; y LAM-20K con su módulo audio2exp para avatares faciales animados por audio.

No hay datos de entrenamiento propios, tokens ni etapas de RLHF/DPO aplicables al repositorio como conjunto; deben consultarse las model cards originales de cada componente. La única innovación técnica del repo en sí es la trazabilidad: cada carpeta indica el commit exacto del repositorio original y se publican checksums SHA-256 de todos los ficheros.

## Capacidades

- Reconstrucción de cuerpo 3D completo a partir de una fotografía (SAM 3D Body).
- Inpainting de texturas corporales para rellenar partes no visibles (LaMa).
- Transcripción de voz a texto multilingüe con Whisper large-v3-turbo cuantizado.
- Detección de segmentos de voz en audio en tiempo real (Silero VAD).
- Identificación y verificación de hablante mediante embeddings (CAM++, entrenado con datos de chino e inglés).
- Descripción conversacional de imágenes con un VLM multimodal (Qwen3-VL-2B-Instruct).
- Búsqueda de fotos por significado semántico con embeddings imagen-texto (SigLIP 2).
- Síntesis de voz realista con dos modos de velocidad (fast/slow) y clonación de voz (Audio8 TTS).
- Clonación facial: generación de avatar animado con movimiento labial y facial sincronizado con audio (LAM-20K + LAM audio2exp en streaming).
- No hay tool calling, agentes ni razonamiento multi-paso a nivel de repositorio; la orquestación corresponde a la aplicación BlackShard.

## Casos de uso

- Construcción de avatares parlantes a partir de una foto: se estima el cuerpo/rostro 3D con SAM 3D Body y LAM-20K, se anima con audio2exp y se le da voz con Audio8 TTS, todo en local.
- Asistente de voz local y privado: Silero VAD segmenta el audio, Whisper lo transcribe, un LLM (externo al repo) procesa la petición y Audio8 responde por voz.
- Buscador semántico de galerías fotográficas: SigLIP 2 genera embeddings de las imágenes y permite consultas en lenguaje natural sin metadatos.
- Descripción automática de imágenes para accesibilidad: Qwen3-VL-2B genera descripciones en texto de fotos para lectores de pantalla o catálogos.
- Indexación de grabaciones por hablante: CAM++ permite agrupar segmentos de audio por persona en reuniones o podcasts, combinado con Whisper para diarización aproximada.
- Digitalización de prendas o personajes 3D: SAM 3D Body + LaMa generan mallas con texturas completas a partir de pocas fotos, útiles para realidad virtual o videojuegos.
- Copias de seguridad reproducibles de modelos: los checksums SHA-256 y los commits fijados permiten verificar integridad en despliegues aislados sin acceso a los repos originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio es un espejo de ficheros y no incluye evaluaciones; los rendimientos individuales deben consultarse en las model cards de origen (facebook/sam-3d-body-dinov3, Qwen/Qwen3-VL-2B-Instruct, etc.).

## Requisitos de hardware

- El repo completo ocupa 12,7 GB de disco; la VRAM necesaria depende del componente activo, no del total.
- Qwen3-VL-2B en Q4_K_M: aproximadamente 1,5-2 GB de VRAM; funciona en GPUs de consumo (RTX 3060 o superior) e incluso en CPU con llama.cpp a costa de latencia.
- Whisper large-v3-turbo en q5_0: aproximadamente 2-3 GB de VRAM, muy manejable en GPUs de consumo y viable en CPU con whisper.cpp.
- Audio8 TTS en f32: los GGUF en precisión completa pueden superar los 4 GB; conviene GPU o buena CPU.
- LAM-20K y SAM 3D Body: no disponible un requisito exacto; los modelos de reconstrucción 3D suelen requerir una GPU con al menos 8-16 GB de VRAM para inferencia cómoda.
- Componentes ONNX pequeños (Silero VAD, CAM++, LaMa, SigLIP 2): ejecutables en CPU o GPU modesta vía ONNX Runtime.
- Despliegue: los GGUF funcionan con llama.cpp (y Ollama para la parte VLM); los ONNX con ONNX Runtime; whisper con whisper.cpp; el resto según las herramientas de sus repos originales. No hay soporte documentado de vLLM o TGI para el conjunto.
- Latencia y throughput: no disponible a nivel de repositorio.

## Comparativa con modelos similares

| Aspecto | blackshard-models | Qwen3-VL-2B-Instruct (origen) | Whisper large-v3-turbo (origen) |
|---|---|---|---|
| Naturaleza | Colección espejo multimodal | VLM conversacional | ASR multilingüe |
| Parametros | 1,72 B (safetensors parciales); conjunto ~12,7 GB | 2 B | 809 M |
| Formato | safetensors, GGUF, ONNX, ggml, ckpt | GGUF | ggml |
| Licencia | mixed (incluye CC BY-NC 4.0) | Apache-2.0 | MIT |
| Caso principal | Pipeline de avatar/voz/visión en local | Visión + lenguaje | Transcripción |

No hay repositorios comparables directos que agrupen el mismo pipeline; la alternativa natural es descargar cada modelo original por separado.

## Limitaciones y advertencias

- La carpeta `lam/lam-20k/` está bajo CC BY-NC 4.0: el clonado facial no puede usarse comercialmente, lo que restringe el uso del pipeline completo en productos de pago.
- La licencia global es "mixed" y remite a un fichero LICENSE; es imprescindible revisarlo antes de cualquier despliegue, ya que el modelo SAM 3D Body usa una licencia propia de Meta (SAM License) con sus propias condiciones.
- Riesgo de alucinación típico de los VLM pequeños: Qwen3-VL-2B puede describir erróneamente detalles de imágenes; conviene validar salidas en usos sensibles.
- CAM++ está orientado a chino e inglés; el reconocimiento de hablante en español o en otros idiomas no está garantizado por su entrenamiento.
- Al ser un espejo con commits fijados, los modelos no recibirán actualizaciones de los repos originales; hay que auditar las versiones fijadas por si contienen vulnerabilidades o errores corregidos posteriormente.
- El repo tiene 0 descargas y 0 likes en el momento de redactar la ficha, sin pipeline asignado ni documentación de inferencia propia: su consumo requiere seguir la aplicación BlackShard o integrar cada componente manualmente.
- El clonado de voz y rostro plantea riesgos de suplantación de identidad y deepfakes; úsalo solo con consentimiento explícito de las personas implicadas.

## Enlaces

- Repositorio: https://huggingface.co/egedursun/blackshard-models
- Aplicación asociada (GitHub): https://github.com/egedursun/blackshard-engram
- Modelos origen referenciados:
  - https://huggingface.co/facebook/sam-3d-body-dinov3
  - https://huggingface.co/Carve/LaMa-ONNX
  - https://huggingface.co/ggerganov/whisper.cpp
  - https://huggingface.co/onnx-community/silero-vad
  - https://huggingface.co/csukuangfj/speaker-embedding-models
  - https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct-GGUF
  - https://huggingface.co/onnx-community/siglip2-base-patch16-256-ONNX
  - https://huggingface.co/Edge0/Audio8-TTS-Realistic-Air
  - https://huggingface.co/3DAIGC/LAM-20K
  - https://huggingface.co/3DAIGC/LAM_audio2exp
- Licencia detallada: fichero LICENSE en el propio repositorio.
