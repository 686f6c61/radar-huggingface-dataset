# Elykdez/vexelflux-models

## Resumen

VexelFlux es un repositorio agregador publicado por el usuario Elykdez en Hugging Face que no contiene un modelo único, sino un conjunto de paquetes de modelos heterogéneos empaquetados para su descarga por parte de la aplicación VexelFlux. El repositorio incluye componentes tan dispares como un modelo de lenguaje instruido (Gemma 4 E4B), un modelo de visión-lenguaje (Gemma 4 E4B vision), un upscaler de imagen (Real-ESRGAN x4plus), un estimador de geometría (MoGe-2 ViT-B), utilidades de visión por computador de MediaPipe (detección de personas, pose y segmentación selfie), un pipeline de segmentación (Grounding DINO-B y SAM 2.1 Small) y un componente propietario llamado VisionNext bajo licencia VOSR 2.0.

El dato de parámetros totales disponible (7.463.013.674, aproximadamente 7,5 mil millones) corresponde al conjunto agregado de pesos en formato safetensors del repositorio, no a un único transformer monolítico. El tamaño del repositorio es de 10,4 GB y la librería declarada es ONNX, aunque el autor también etiqueta el contenido como GGUF. La licencia es mixta: cada subcarpeta incluye su propio archivo LICENSE.txt con las condiciones específicas del paquete correspondiente.

La relevancia de este repositorio es fundamentalmente práctica: actúa como espejo de distribución con verificación de integridad por SHA-256 de los archivos que la aplicación VexelFlux consume. No se trata de un modelo entrenado por el autor, sino de un catálogo de dependencias de inferencia. Cualquier evaluación de capacidades debe hacerse sobre los modelos originales subyacentes (Gemma 4 E4B, Real-ESRGAN, MoGe-2, Grounding DINO, SAM 2.1, MediaPipe), no sobre el repositorio en su conjunto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agregado heterogeneo: transformer (Gemma 4 E4B), GAN (Real-ESRGAN), ViT (MoGe-2), detectores y segmentadores (Grounding DINO-B, SAM 2.1 Small, MediaPipe), componente propietario VisionNext |
| Parametros totales | 7.463.013.674 (suma de pesos safetensors del repo, no de un unico modelo) |
| Parametros activos | no disponible (no es un MoE unico) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se mencionan formatos ONNX y GGUF, sin detallar variantes) |
| Idiomas soportados | no disponible |
| Licencia | mixta (other / mixed); cada paquete con su LICENSE.txt (VOSR 2.0 para VisionNext, licencias propias de Gemma 4 E4B, Real-ESRGAN, MoGe-2, MediaPipe, Grounding DINO y SAM 2.1) |
| Formato de pesos | ONNX, GGUF y safetensors (segun paquete) |

## Arquitectura y entrenamiento

El repositorio no documenta un proceso de entrenamiento propio. Se limita a empaquetar artefactos de inferencia de terceros con sus revisiones fijadas por commit: VisionNext (3,34 GB, 12 archivos), Real-ESRGAN (0,03 GB, 5 archivos), MoGe-2 (0,42 GB, 3 archivos), Gemma 4 E4B (4,59 GB, 3 archivos), Gemma 4 E4B vision (0,23 GB, 3 archivos), MediaPipe (0,02 GB, 5 archivos) y Object Mask (1,12 GB, 6 archivos). Cada paquete incluye su LICENSE.txt con avisos de terceros.

La innovación técnica del repositorio es de empaquetado y distribución: VexelFlux verifica cada archivo contra el SHA-256 fijado en su catálogo antes de usarlo, lo que aporta integridad reproducible en la cadena de suministro de modelos. No hay información sobre datasets, número de tokens de entrenamiento, RLHF/DPO ni técnicas de decodificación específicas en la model card proporcionada.

## Capacidades

- Generación de texto y razonamiento conversacional a través del paquete Gemma 4 E4B (instruction-tuned), según la descripción del propio paquete.
- Procesamiento de visión-lenguaje mediante el paquete Gemma 4 E4B vision (instruction-tuned).
- Superresolución de imagen x4 con Real-ESRGAN x4plus.
- Estimación de geometría y normales de superficie con MoGe-2 ViT-B (variante normal).
- Detección de personas, estimación de pose y segmentación selfie con MediaPipe.
- Segmentación guiada por texto con Grounding DINO-B y SAM 2.1 Small en el paquete Object Mask.
- Componente propietario VisionNext (VOSR 2.0), cuyas capacidades concretas no se detallan en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, audio): no disponible.

## Casos de uso

- Pipeline de superresolución por lotes: usar Real-ESRGAN x4plus para escalar imágenes 4x en flujos de restauración fotográfica o preparación de assets, aprovechando que el paquete es pequeño (0,03 GB) y desplegable en CPU/GPU consumer.
- Segmentación guiada por texto en edición de imagen: emplear Object Mask (Grounding DINO-B + SAM 2.1 Small) para aislar objetos descritos en lenguaje natural y alimentar herramientas de retoque o composición.
- Análisis de pose y detección de personas en vídeo: usar MediaPipe (person detection, pose, selfie segmentation) para aplicaciones de fitness, telepresencia o efectos en tiempo real, dado su reducido tamaño (0,02 GB) y baja latencia esperada.
- Reconstrucción geométrica para visión 3D: emplear MoGe-2 ViT-B para estimar normales y geometría a partir de una sola imagen en tareas de modelado, robótica o RA.
- Asistente multimodal conversacional: desplegar Gemma 4 E4B junto con Gemma 4 E4B vision para diálogo con soporte de imágenes en aplicaciones de atención al usuario o documentación técnica.
- Distribución reproducible de modelos en aplicaciones de escritorio: usar el mecanismo de verificación SHA-256 de VexelFlux como referencia para integrar los paquetes en un instalador con integridad comprobada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; el repositorio completo ocupa 10,4 GB en disco y los pesos suman aproximadamente 7,5 mil millones de parámetros, por lo que la inferencia conjunta requeriría más de 15 GB en FP16 en el escenario teórico de cargar todo a la vez.
- Componentes individuales: Gemma 4 E4B (4,59 GB) y su variante vision (0,23 GB) pueden caber en GPU consumer con 8-16 GB de VRAM según cuantización; Real-ESRGAN, MoGe-2 y MediaPipe son ligeros y aptos para GPU de gama media o incluso CPU.
- GPU recomendadas: no disponible en la model card. Por tamaño de componente, una RTX 4090 o A100 no son necesarias para los paquetes ligeros; para Gemma 4 E4B se requeriría al menos una GPU con 8 GB o más.
- Opciones de despliegue: ONNX Runtime (librería declarada), llama.cpp/Ollama para los artefactos GGUF, y los runtimes propios de cada componente (MediaPipe, segmentadores). vLLM y TGI no están documentados para este repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VexelFlux (este repo) | Agregado de paquetes | ~7,5 B en total | no disponible | Mixta | Hugging Face (419 descargas) |
| Gemma original (Google) | LLM | 2B / 7B / 9B | hasta 8K en variantes publicas | Gemma Terms | Hugging Face oficial |
| Real-ESRGAN (xinntao) | Superresolucion | ~17 M (x4plus) | n/a | BSD-3 | GitHub / Hugging Face |
| SAM 2.1 (Meta) | Segmentacion | variantes Small a Large | n/a | Apache 2.0 (variantes) | Meta AI / Hugging Face |

La comparación directa no es homogénea porque VexelFlux no es un modelo entrenado, sino un contenedor de modelos de terceros. La referencia válida es cada componente original, cuyas licencias y condiciones pueden diferir de las del paquete agregado.

## Limitaciones y advertencias

- El repositorio no es un modelo entrenado por el autor; no debe citarse como modelo original en trabajos académicos ni evaluaciones de capacidad.
- Licencia mixta: cada paquete tiene su propio LICENSE.txt y algunas licencias (Gemma Terms, VOSR 2.0 de VisionNext) imponen restricciones de uso comercial o de redistribución que deben revisarse antes de producción.
- El componente VisionNext está bajo VOSR 2.0, licencia propietaria cuyos términos no se detallan en la información disponible.
- No hay información sobre idiomas soportados, sesgos, tasas de alucinación ni evaluación de seguridad.
- El pipeline no está declarado y la librería (onnx) no cubre todos los paquetes (hay GGUF y safetensors), lo que puede complicar la integración automatizada.
- El repositorio tiene 419 descargas y 1 like, con actividad reciente (creado y actualizado en noviembre de 2026); la madurez y el mantenimiento a largo plazo no están garantizados.
- La verificación SHA-256 es una garantía de integridad, no de calidad ni de seguridad del contenido de los modelos subyacentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Elykdez/vexelflux-models
- Real-ESRGAN (proyecto original): https://github.com/xinntao/Real-ESRGAN
- MoGe-2 (proyecto original): https://github.com/microsoft/MoGe
- MediaPipe (Google): https://github.com/google-ai-edge/mediapipe
- Grounding DINO: https://github.com/IDEA-Research/GroundingDINO
- SAM 2 (Meta): https://github.com/facebookresearch/sam2
- Gemma (Google): https://huggingface.co/google
- No se han encontrado en la información proporcionada enlaces a papers, blogs o demos específicos de VexelFlux o VisionNext.
