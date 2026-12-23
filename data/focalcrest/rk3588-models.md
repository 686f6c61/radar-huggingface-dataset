# Focalcrest/RK3588-Models

## Resumen

Focalcrest/RK3588-Models es un repositorio de Hugging Face que agrupa 52 paquetes de modelos precompilados y cuantizados específicamente para el SoC Rockchip RK3588, una plataforma ampliamente utilizada en placas de desarrollo, edge computing y dispositivos embebidos. No se trata de un modelo único, sino de una colección curada de grafos listos para ejecutar en la NPU del RK3588 mediante los runtimes RKNN (visión y voz), RKLLM (modelos de lenguaje) y ONNX Runtime (encoder de Piper).

El repositorio cubre un espectro funcional amplio: reconocimiento automático de habla (Paraformer, SenseVoice Small, Zipformer, Whisper large-v3-turbo), síntesis de voz (Piper Lessac), embeddings de texto (MiniLM L6 v2), modelos de lenguaje de 0,5B a 4B parámetros (Qwen2.5, Qwen3, Qwen3.5), modelos visión-lenguaje (Qwen3.5-0.8B Vision), clasificación de imágenes, estimación de profundidad y una familia extensa de detectores de objetos (YOLOv5 a YOLOv11). El tamaño total del repositorio es de 31,9 GB.

Su relevancia radica en que ofrece un catálogo reproducible con hashes SHA-256 y recuentos de bytes en `catalog.json`, lo que facilita el despliegue determinista de pipelines de IA multimodal en hardware embebido sin necesidad de recompilar modelos desde cero. El repositorio no dispone de pipeline, licencia, idiomas ni descargas declarados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Colección de 52 paquetes: transformers (LLM/VLM), CNN (visión), ASR y TTS; compilados a RKNN, RKLLM y ONNX |
| Parámetros totales | Variable según paquete: desde ~0,5B (Qwen2.5-0.5B) hasta 4B (Qwen3-4B-Instruct-2507) en LLM; VLM Qwen3.5-0.8B |
| Parámetros activos | No disponible (no se indica que ningún paquete sea MoE) |
| Longitud de contexto | 1024, 2048 y 16384 tokens según variante de los LLM (p. ej. Qwen3-4B-Instruct-2507 en ctx1024, ctx2048 y ctx16384); Whisper large-v3-turbo en chunks de 10 s |
| Tipos de cuantización | w8a8 (INT8 peso y activación), fp16, INT8 para vídeo; nomenclatura `w8a8-3-<ctx>` en los LLM |
| Idiomas soportados | No disponible (Zipformer bilingual sugiere bilingüe; el resto no lo declara) |
| Licencia | No disponible |
| Formato de pesos | RKNN (visión y voz), RKLLM (LLM), ONNX (encoder Piper) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: empaqueta y compila modelos de terceros para el RK3588. Los grafos de visión y voz se exportan a RKNN, los modelos de lenguaje a RKLLM y el encoder de Piper a ONNX Runtime, según indica la model card. Los LLM incluidos (Qwen2.5-0.5B, Qwen2.5-1.5B-Instruct, Qwen3-0.6B, Qwen3-1.7B, Qwen3-4B-Instruct-2507, Qwen3.5-2B) son transformers densos cuantizados a INT8 con la convención `w8a8-3-<contexto>`, donde el sufijo numérico indica la longitud de contexto compilada (1024, 2048 o 16384 tokens). Los modelos de visión incluyen clasificadores CNN (MobileNetV2, ResNet50-v2, FastViT-SA12), estimación de profundidad (Depth Anything V2 Small) y una batería de detectores YOLO (v5, v6, v7, v8, v10, v11 en variantes n/s/m y YOLOv8n-OBB).

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO, ya que el repositorio redistribuye artefactos compilados y no documenta el entrenamiento de los modelos base. La innovación técnica destacable es la compilación específica para la NPU del RK3588 con cuantización INT8 y la provisión de `catalog.json` con hashes SHA-256 y recuentos de bytes para verificación de integridad.

## Capacidades

- Generación de texto y razonamiento mediante los paquetes LLM (Qwen2.5-0.5B, Qwen2.5-1.5B-Instruct, Qwen3-0.6B, Qwen3-1.7B, Qwen3-4B-Instruct-2507, Qwen3.5-2B).
- Reconocimiento automático de habla con Paraformer (fp16, dinámico y estático), SenseVoice Small, Zipformer bilingual y Whisper large-v3-turbo (chunks de 10 s).
- Síntesis de voz con Piper Lessac (encoder ONNX).
- Embeddings de texto con MiniLM L6 v2.
- Comprensión visión-lenguaje con Qwen3.5-0.8B Vision.
- Clasificación de imágenes con MobileNetV2, ResNet50-v2 y FastViT-SA12.
- Estimación de profundidad monocular con Depth Anything V2 Small.
- Detección de objetos con YOLOv5, v6, v7, v8, v10 y v11, incluyendo YOLOv8n-OBB (cajas orientadas).
- Ejecución en NPU del RK3588 mediante runtimes RKNN, RKLLM y ONNX Runtime.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking en la información disponible.

## Casos de uso

- Asistente de voz embebido en placa RK3588: combinar Zipformer bilingual o SenseVoice Small para ASR, Qwen2.5-1.5B-Instruct para generar respuesta y Piper Lessac para TTS, todo en la NPU sin conexión a la nube.
- Transcripción de audio en dispositivos edge: Whisper large-v3-turbo en chunks de 10 s permite transcribir grabaciones de reuniones o notas de voz en local, con 1,79 GB de peso.
- Detección de objetos en tiempo real en cámaras IP o robótica: YOLOv8n (4,4 MB) o YOLO11s (11,3 MB) en INT8 ofrecen inferencia de baja latencia sobre vídeo 640x640 en la NPU.
- Análisis de escena con profundidad y detección combinadas: Depth Anything V2 Small (29,6 MB) más YOLO11m (22,7 MB) para robótica móvil o drones que necesitan estimar distancias y localizar obstáculos.
- Búsqueda semántica local: MiniLM L6 v2 (47,2 MB) para indexar y recuperar documentos en un dispositivo sin conexión.
- Asistente visual en kioscos o paneles industriales: Qwen3.5-0.8B Vision (1,56 GB) para responder preguntas sobre imágenes capturadas por cámara.
- Clasificación de imágenes en producción industrial: ResNet50-v2 o FastViT-SA12 para control de calidad en líneas de fabricación.
- OCR en documentos: PP-OCRv4 incluido en la carpeta `vision/ocr` para digitalización de formularios en dispositivos portátiles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: SoC Rockchip RK3588 con NPU integrada; los grafos están compilados para RKNN, RKLLM y ONNX Runtime, no para GPU convencional.
- VRAM/RAM estimada: variable por paquete; los LLM van de 788,8 MB (Qwen2.5-0.5B) a 4,88 GB (Qwen3-4B-Instruct-2507 ctx16384). El VLM Qwen3.5-0.8B Vision ocupa 1,56 GB. Whisper large-v3-turbo ocupa 1,79 GB.
- GPU recomendadas: no aplica; el despliegue está pensado para la NPU del RK3588. No se documenta ejecución en A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no disponible; el formato RKNN/RKLLM no es ejecutable en GPU de consumo sin reconversión.
- Opciones de despliegue: runtime RKNN para visión y voz, RKLLM para modelos de lenguaje y ONNX Runtime para el encoder de Piper, según la model card.
- Latencia y throughput: no disponibles.
- Descarga selectiva: la model card muestra el comando `hf download Focalcrest/RK3588-Models --include "vision/ocr/PP-OCRv4/*" --local-dir ./rk3588` para bajar solo los paquetes necesarios.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Focalcrest/RK3588-Models | 0,5B–4B (LLM) y varios CNN/ASR | 1024–16384 tokens | RKNN, RKLLM, ONNX | No disponible | Hugging Face, 31,9 GB |
| Qwen2.5-1.5B-Instruct (original) | 1,5B | 32768 tokens | safetensors, GGUF | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (original) | 4B | 262144 tokens | safetensors, GGUF | Apache 2.0 | Hugging Face |
| Whisper large-v3-turbo (original) | ~809M | 30 s por ventana | safetensors | MIT | Hugging Face |

La comparativa se limita a los modelos base redistribuidos, ya que el repositorio no define un modelo propio con métricas propias. Los originales ofrecen contextos mayores y licencias explícitas; el paquete de Focalcrest prioriza ejecución en NPU RK3588 con cuantización INT8 y contextos reducidos.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica licencia para el repositorio ni para los paquetes redistribuidos, lo que impide confirmar el uso comercial sin consultar a los autores originales de cada modelo.
- Idiomas no declarados: solo Zipformer bilingual sugiere soporte bilingüe; el resto no documenta idiomas.
- Contexto limitado en los LLM: las variantes más pequeñas están compiladas a 1024 tokens, lo que restringe conversaciones multi-turno largas.
- Dependencia de hardware: los grafos RKNN y RKLLM no son portables a GPU convencional; requieren el runtime específico del RK3588.
- Sin benchmarks publicados: no hay datos de precisión ni de latencia que permitan comparar frente a los modelos originales.
- Riesgo de alucinación: los LLM incluidos son modelos pequeños (0,5B–4B) y no se documenta ningún ajuste o evaluación adicional.
- Repositorio sin descargas ni likes: no hay evidencia de uso en producción ni soporte de la comunidad.
- Tamaño del repo (31,9 GB): la descarga completa es pesada; conviene usar descarga selectiva por carpeta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Focalcrest/RK3588-Models
- Catálogo con hashes: https://huggingface.co/Focalcrest/RK3588-Models/blob/main/catalog.json
- Carpeta de LLM Qwen3-4B-Instruct-2507: https://huggingface.co/Focalcrest/RK3588-Models/tree/main/language/llm/Qwen3-4B-Instruct-2507
- Carpeta de VLM Qwen3.5-0.8B Vision: https://huggingface.co/Focalcrest/RK3588-Models/tree/main/language/vlm/Qwen3.5-0.8B
- Carpeta de ASR Whisper large-v3-turbo: https://huggingface.co/Focalcrest/RK3588-Models/tree/main/audio/asr/whisper-large-v3-turbo
- Carpeta de detección YOLO11: https://huggingface.co/Focalcrest/RK3588-Models/tree/main/vision/detection/YOLO11m
