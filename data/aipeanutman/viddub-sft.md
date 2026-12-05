# AIPeanutman/VidDub-SFT

## Resumen

VidDub-SFT es un modelo de doblaje de vídeo (video dubbing) con sincronización labial desarrollado por AIPeanutman, basado en una puesta a punto (SFT) del modelo Wan2.1-VACE-1.3B de Wan-AI. El modelo genera vídeo a partir de un vídeo de entrada y un audio objetivo, modificando los movimientos de la boca de la persona del vídeo para que coincidan con el audio nuevo, lo que resuelve el problema clásico del doblaje: la falta de sincronía labial cuando se sustituye la banda sonora original. La contribución técnica principal, descrita en el paper asociado, es una supervisión consciente del reemplazo (replacement-aware) aplicada a un proceso de doblaje en dos pasos.

Este repositorio contiene el checkpoint del profesor (teacher) con contexto completo, identificado como `r2a EMA@200`, en modo SFT bidireccional. Existe también una versión destilada de dos pasos (AIPeanutman/VidDub) para inferencia más rápida. El pipeline completo depende del modelo base Wan2.1-VACE-1.3B, del VAE y T5 de Wan, y de un codificador Whisper-small para procesar el audio a 16 kHz. El conjunto de componentes entrenados publicados suma 2.440.958.285 parámetros. El ecosistema incluye código de entrenamiento, aplicación OpenDub, nodo de ComfyUI y un benchmark público (VidDub-Bench).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) sobre Wan2.1-VACE, con adaptador de audio VidDub |
| Parametros totales | 2.440.958.285 (componentes entrenados publicados) |
| Parametros activos | no disponible |
| Longitud de contexto | Ventana de 81 frames (stride 64, solapamiento 17 frames para vídeos largos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el audio de entrada se remuestrea a 16 kHz mono) |
| Licencia | viddub-individual-commercial-research-1.0 (other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre Wan2.1-VACE-1.3B, un transformer de difusión (DiT) para edición de vídeo. El repositorio publicado contiene el DiT entrenado, el módulo VACE y el adaptador de audio VidDub; el VAE base, el T5/tokenizador y el checkpoint de Whisper-small no se duplican y deben descargarse por separado. El audio se codifica mediante Whisper-small y se inyecta en el modelo de difusión a través del adaptador de audio, con guía por CFG sobre el audio (audio CFG).

El entrenamiento emplea una supervisión "replacement-aware" en un esquema de doblaje en dos pasos, según el paper de arXiv (2611.03404). El checkpoint publicado es un profesor con contexto completo en modo SFT bidireccional, entrenado con EMA (checkpoint r2a EMA@200). Los datos de entrenamiento curados se han publicado abiertamente (VidDub-Training-Data y VidDub-Training-Clips). Para vídeo largo se utiliza un protocolo de ventanas solapadas de 81 frames con stride 64 y 17 frames compartidos, mezcla lineal de solapamientos y armonización de color en la mitad inferior de la cara. No se ha documentado el uso de RLHF/DPO ni el número de tokens de entrenamiento.

## Capacidades

- Doblaje de vídeo con sincronización labial: genera vídeo que sincroniza la boca del hablante con un audio objetivo.
- Procesamiento de vídeo completo: soporta vídeos de 81 frames exactos en una sola llamada con contexto completo, y vídeos más largos mediante ventanas solapadas.
- Preservación del vídeo original: la salida conserva la tasa de frames y la resolución de entrada; la generación se pega de vuelta sobre el vídeo fuente con feather en la región de la boca.
- Armonización de color en la mitad inferior de la cara (corrección Lab) para integrar la región generada.
- Control de muestreo: número de pasos de denoising configurable (30 por defecto, 48 para el ajuste Teacher-48 del paper), CFG de audio configurable, semilla por ventana.
- Funcionamiento como profesor para destilación: sirve de base para el modelo destilado de 2 pasos AIPeanutman/VidDub.
- Integración con ComfyUI mediante el nodo oficial ComfyUI-VidDub.

## Casos de uso

- Doblaje de contenido audiovisual: sincronizar labialmente un vídeo tras sustituir el audio por una traducción doblada, ideal para creadores que localizan sus vídeos a otros idiomas.
- Producción de contenido educativo y formativo: regrabar la narración de tutoriales o cursos manteniendo al presentador original con sincronía labial creíble.
- Postproducción de corrección de diálogo: sustituir líneas de diálogo defectuosas (ruido, mala toma de sonido) sin volver a rodar, regenerando solo los movimientos bucales.
- Creación de avatares o contenido con presentadores virtuales: ajustar vídeos de archivo para que encajen con nuevas locuciones.
- Localización de campañas de marketing: adaptar vídeos promocionales a varios mercados reutilizando el metraje original con audios traducidos.
- Investigación en generación de vídeo guiada por audio: el checkpoint de profesor, el código de entrenamiento y VidDub-Bench permiten reproducir experimentos y desarrollar nuevas técnicas de supervisión o destilación.
- Integración en flujos ComfyUI: composición de pipelines de doblaje dentro de nodos gráficos para estudios de producción pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El proyecto ofrece VidDub-Bench, un benchmark congelado de 256 fuentes con condiciones same/cross audio, ejecutable mediante `scripts/run_benchmark.py` del repositorio de código, pero no se incluyen cifras concretas (métricas ni comparativas) en la model card.

## Requisitos de hardware

- Requisito explícito: GPU NVIDIA con CUDA, Linux, Python 3.10+, Git y FFmpeg.
- VRAM estimada: no disponible; dado el tamaño del repo (5,5 GB) y los ~2,44 mil millones de parámetros de los componentes entrenados más las dependencias (Wan2.1-VACE-1.3B completo, VAE, T5 y Whisper-small), se recomienda una GPU con al menos 16-24 GB de VRAM para inferencia cómoda.
- GPU recomendadas: no disponible explícitamente; opciones razonables serían RTX 4090 (24 GB) para estaciones de trabajo o A100/H100 en entornos de servidor.
- Consumer GPU: probablemente viable en RTX 4090; no confirmado oficialmente.
- Despliegue: mediante el CLI oficial (`scripts/infer.py`) con pesos descargados vía `huggingface-cli`; también nodo ComfyUI (ComfyUI-VidDub). No se menciona soporte para vLLM, llama.cpp, Ollama o TGI (no aplicables a este pipeline de difusión).
- Latencia y throughput: no disponibles; el profesor por defecto usa 30 pasos de muestreo (o 48 en la configuración Teacher-48), mientras que el modelo destilado de 2 pasos reduce drásticamente el coste de muestreo.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parámetros (componentes entrenados) | Muestreo | Licencia |
|---|---|---|---|---|---|
| VidDub-SFT (este) | Profesor SFT full-context, video-to-video | Wan2.1-VACE-1.3B | 2.440.958.285 | 30 pasos (48 opcional), audio CFG 1.0-2.0 | viddub-individual-commercial-research-1.0 |
| AIPeanutman/VidDub | Estudiante destilado de 2 pasos | Wan2.1-VACE-1.3B | no disponible | 2 pasos | no disponible |
| Wan-AI/Wan2.1-VACE-1.3B | Edición de vídeo general | Wan2.1 | ~1.3B (referencia base) | no disponible | no disponible |

No hay alternativas de doblaje con lip-sync de terceros documentadas en la informacion disponible.

## Limitaciones y advertencias

- Restricciones de licencia: la licencia viddub-individual-commercial-research-1.0 exige permiso escrito aparte para acceso de terceros mediante servicio alojado, sitio web, API, bot o despliegue gestionado; el uso comercial individual está regulado por los términos del archivo LICENSE. OpenDub (Apache-2.0) no incluye ni envuelve la pila de inferencia de VidDub.
- Requisitos de entrada: el vídeo fuente debe contener una cara detectable y mayormente frontal, y tener al menos 81 frames.
- Procesamiento por ventanas: vídeos largos se generan por ventanas de 81 frames con stride 64; las costuras se mitigan con mezcla lineal y armonización de color, pero pueden presentar artefactos.
- El audio objetivo se remuestrea automáticamente a 16 kHz mono, lo que limita la fidelidad de audio procesado.
- Sesgos conocidos, riesgo de alucinación y limitaciones de idioma: no disponibles; al ser un modelo de generación visual, conviene validar la fidelidad a la identidad del hablante en cada caso.
- El repositorio no incluye el VAE base, T5/tokenizador ni Whisper-small; deben descargarse de Wan-AI/Wan2.1-VACE-1.3B y openai/whisper-small.
- Solo se documenta inferencia en Linux con GPU NVIDIA; no hay soporte documentado para CPU ni macOS.
- Descargas muy bajas (114) y sin likes: adopción comunitaria aún limitada y menos validación en producción.

## Enlaces

- Model card: https://huggingface.co/AIPeanutman/VidDub-SFT
- Paper (arXiv): https://arxiv.org/abs/2611.03404
- Página del proyecto: https://law1223.github.io/viddub-project-page/
- Código (GitHub): https://github.com/LAW1223/VidDub
- Modelo destilado de 2 pasos: https://huggingface.co/AIPeanutman/VidDub
- Demo comunitaria (Spaces): https://huggingface.co/spaces/hugging-apps/viddub-2611
- Aplicación OpenDub: https://github.com/LAW1223/OpenDub
- Nodo ComfyUI: https://github.com/LAW1223/ComfyUI-VidDub
- Benchmark VidDub-Bench: https://huggingface.co/datasets/AIPeanutman/VidDub-Bench
- Datos de entrenamiento: https://huggingface.co/datasets/AIPeanutman/VidDub-Training-Data
- Clips de entrenamiento: https://huggingface.co/datasets/AIPeanutman/VidDub-Training-Clips
- Guía de benchmark: https://github.com/LAW1223/VidDub/blob/main/docs/BENCHMARK.md
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-VACE-1.3B
- Dependencia de audio: https://huggingface.co/openai/whisper-small
