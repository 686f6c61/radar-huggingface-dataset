# Intel/fire-and-smoke-detection

## Resumen

Fire and Smoke Detection es un paquete de demostración publicado por Intel que implementa un caso de uso de alerta visual basado en un modelo de lenguaje y visión (VLM). No se trata de un modelo entrenado desde cero, sino de una integración lista para ejecutar sobre Qwen3.5-2B, el VLM de 2.000 millones de parámetros de Alibaba, exportado a formato OpenVINO IR y cuantizado a INT4. El repositorio incluye scripts de descarga, ejemplos de inferencia con OpenVINO GenAI y un pipeline para DLStreamer, orientados a detectar llamas y penachos de humo en imágenes y secuencias de vídeo.

El modelo responde a una pregunta en lenguaje natural ("Is there fire or smoke in this image?") con un sí o un no, y las muestras superponen la respuesta como banner de alerta sobre cada fotograma. Al ser un VLM genérico, el mismo caso de uso puede redirigirse a otros peligros (vapor, chispas, neblina densa) simplemente editando el prompt, sin reentrenamiento. Está pensado para despliegues de analítica urbana y ferroviaria: cocheras, túneles, vegetación junto a la vía, subestaciones y recintos industriales.

La relevancia actual reside en que demuestra un patrón de despliegue local de un VLM pequeño sobre CPU o GPU integrada mediante OpenVINO, con cuantización INT4 y latencia controlada mediante muestreo de fotogramas. El autor advierte explícitamente de que la demo no sustituye a sistemas certificados de detección de incendios ni de alerta de emergencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model transformer (base Qwen3.5-2B) |
| Parametros totales | 2.000 millones (modelo base Qwen3.5-2B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (única precisión soportada) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (pre-cuantizado, distribuido vía script de descarga) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-2B, un VLM de tipo transformer con codificador de imagen y decodificador de lenguaje, desarrollado por Alibaba bajo licencia Apache-2.0. Intel no aporta detalles sobre el entrenamiento del modelo base en esta model card: no se especifican tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. La aportación de Intel se limita a la exportación a OpenVINO IR, la cuantización a INT4 y los scripts de integración con OpenVINO GenAI y DLStreamer.

La innovación técnica del paquete es de despliegue, no de modelado: inferencia local en CPU o GPU integrada mediante OpenVINO GenAI, pipeline `VLMPipeline` con configuración de generación restringida a `max_new_tokens = 8` para forzar respuestas de una sola palabra, y muestreo de un fotograma cada `FRAME_STRIDE` (15 por defecto) manteniendo la alerta entre inferencias para reducir coste computacional. El NPU no está soportado. Se requiere OpenVINO 2026.4.1 con GenAI y Tokenizers 2026.4.1.0, o DLStreamer 2026.2.0 nativo enlazado a ese stack; la imagen oficial de DLStreamer 2026.2.0 incluye librerías más antiguas y no es compatible.

## Capacidades

- Respuesta visual a preguntas (image-text-to-text) sobre presencia de fuego y humo en un fotograma.
- Salida restringida a formato sí/no mediante prompt y límite de tokens de generación.
- Detección de clases `fire` y `smoke` definidas por prompt en lenguaje natural, sin cabeceras de clasificación entrenadas.
- Redirección a otros peligros visuales (vapor, chispas, neblina) editando el prompt, sin reentrenamiento.
- Procesamiento de vídeo con muestreo de fotogramas y persistencia de la alerta entre inferencias.
- Integración con OpenVINO GenAI (`VLMPipeline`) y con pipelines de DLStreamer.
- Ejecución en CPU y GPU; no soporta NPU.
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso, agentes, audio ni modo thinking.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Seguridad en cocheras y túneles ferroviarios: el modelo se ejecuta sobre el flujo de cámaras del recinto y responde a la pregunta de fuego/humo cada 15 fotogramas, generando un banner de alerta temprana cuando aparece llama abierta o humo en una zona de mantenimiento.
- Incendios de vegetación junto a la vía: se despliega en equipos de borde conectados a cámaras trackside para detectar matorral o incendio forestal antes de que alcance la infraestructura, aprovechando la inferencia local en CPU sin dependencia de la nube.
- Vigilancia de instalaciones: monitorización continua de subestaciones, patios de almacenamiento y andenes, con captura automática de vídeo en el momento en que se confirma una detección.
- Escalado automatizado de incidentes: el pipeline DLStreamer puede disparar alertas y grabaciones cuando la respuesta del VLM es afirmativa, integrándose en sistemas de gestión de incidentes existentes.
- Reutilización para otros peligros industriales: al ser un VLM genérico, el mismo binario sirve para detectar vapor, chispas o neblina densa cambiando únicamente la cadena de prompt, lo que evita mantener varios modelos especializados.
- Prototipado y evaluación de VLM en borde: sirve como referencia para medir latencia y consumo de un VLM de 2B en INT4 sobre CPU o GPU integrada antes de comprometerse con hardware dedicado.
- Verificación humana asistida: el banner "NO MODEL DECISION" cuando la respuesta no encaja en sí/no permite derivar los fotogramas ambiguos a un operador en lugar de forzar una clasificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de un modelo de 2B en INT4, la huella de pesos ronda los 1-1,5 GB, pero la información proporcionada no confirma cifras de memoria en ejecución.
- Hardware soportado: CPU y GPU (GPU integrada según el ejemplo, que cambia `DEVICE` a `"GPU"`). NPU no soportado.
- GPU dedicadas: no se documentan modelos concretos (A100, H100, RTX 4090) en la información disponible.
- GPU de consumo: no confirmado; el diseño apunta a CPU y GPU integrada Intel, no a aceleradores discretos de gama alta.
- Despliegue: OpenVINO GenAI (`VLMPipeline`) y DLStreamer 2026.2.0 nativo. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Versiones requeridas: OpenVINO 2026.4.1 con GenAI y Tokenizers 2026.4.1.0; Python 3.11+; FFmpeg para transcribir el vídeo de muestra.
- Latencia y throughput: no disponibles; el diseño mitiga el coste ejecutando el VLM solo cada `FRAME_STRIDE` fotogramas y manteniendo la alerta entre inferencias.
- Tamaño del repositorio: 0,1 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / despliegue | Licencia | Enfoque |
|---|---|---|---|---|---|
| Intel/fire-and-smoke-detection (Qwen3.5-2B INT4) | 2B | no disponible | OpenVINO IR, OpenVINO GenAI, DLStreamer | MIT | VLM genérico con prompt de fuego/humo |
| Qwen/Qwen3.5-2B | 2B | no disponible | PyTorch / Transformers | Apache-2.0 | Modelo base sin cuantizar ni integrar |
| OpenVINO/Qwen3.5-2B-int4-ov | 2B | no disponible | OpenVINO IR INT4 | Apache-2.0 (modelo base) | Exportación oficial pre-cuantizada |
| Clasificadores CNN dedicados de fuego/humo | no disponible | no aplica | varía | varía | Detección por clases entrenadas, sin lenguaje natural |

La diferencia principal frente a un clasificador CNN dedicado es que aquí la clase se define por prompt, lo que permite reutilizar el mismo artefacto para varios peligros a costa de una latencia mayor y de una salida menos calibrada.

## Limitaciones y advertencias

- La model card declara explícitamente que la demo no sustituye a sistemas certificados de detección de incendios ni de alerta de emergencias.
- No se dibujan cajas delimitadoras: la salida es una etiqueta global por fotograma, sin localización del fuego o el humo.
- El muestreo cada 15 fotogramas puede retrasar la detección de eventos breves entre muestras.
- La respuesta se valida contra el conjunto {yes, no}; cualquier otra salida se marca como "NO MODEL DECISION" y no se interpreta.
- Solo idioma inglés en prompts y respuestas.
- Solo cuantización INT4; no se distribuyen pesos en otras precisiones ni se exportan localmente desde el script.
- NPU no soportado; solo CPU y GPU.
- La imagen oficial de DLStreamer 2026.2.0 no es compatible por incluir librerías más antiguas; hay que usar el stack OpenVINO 2026.4.1 enlazado manualmente.
- Riesgo de alucinación y de falsos positivos/negativos inherente a un VLM de 2B sin ajuste específico sobre el dominio; no se documentan métricas de precisión o recall.
- Sesgos: no documentados en la información disponible.
- Licencia MIT para el paquete de integración; el modelo base Qwen3.5-2B se distribuye bajo Apache-2.0, por lo que conviene revisar ambas condiciones en uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Intel/fire-and-smoke-detection
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Versión pre-cuantizada OpenVINO: https://huggingface.co/OpenVINO/Qwen3.5-2B-int4-ov
- Documentación de OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- FFmpeg: https://ffmpeg.org/
- Página corporativa de Intel: https://www.intel.com/content/www/us/en/homepage.html
