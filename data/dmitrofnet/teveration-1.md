# DmitrofNET/Teveration-1

## Resumen

Teveration 1 es una cuantización de tipo ternario del modelo generativo de imágenes Jeveration, desarrollada por el usuario DmitrofNET. El modelo original, Jeveration (linlinlinlinsdada/Jeveration), se distribuye como un stack de 19,08 GB que incluye Qwen3.5-4B, el checkpoint `jeveration.pt`, dos decodificadores, CLIP y TA-TiTok. Teveration 1 comprime ese stack completo en un único archivo GGUF de entre 2,59 y 3,08 GB, manteniendo todas las capacidades del original sin reentrenamiento.

La relevancia del modelo radica en su estrategia de compresión: el backbone lingüístico se cuantiza a ternario (1,75 bits por peso) y la parte generativa de imagen se mantiene en una ruta de bajo rango con precisión configurable (4 u 8 bits). El resultado es un modelo multimodal que cubre text-to-image, image-to-image (mapas de bordes, mapas de profundidad, colorización, estilos anime/Ghibli/acuarela) y predicción densa (segmentación de 13 clases, profundidad y normales de superficie) en un espacio de 3,6 a 4,0 GB de VRAM.

El modelo requiere un motor propio, el Teveration engine, distribuido a través de GitHub, ya que los archivos GGUF emplean el tipo de tensor ternario de PrismML y una arquitectura de imagen propia que no es compatible con llama.cpp, Ollama ni LM Studio. Está publicado bajo licencia CC-BY-4.0 y solo declara soporte para inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone lingüístico ternario (Qwen3.5-4B cuantizado) + ruta de bajo rango + cabezal de imagen + cabezales densos + decodificador + torre de texto CLIP + torre de visión |
| Parámetros totales | 1 (dato reportado en safetensors; no representativo del modelo completo) |
| Parámetros activos | No disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Ternario (1,75 bits/peso) en el backbone; ruta de bajo rango en 4 bits (small), 8 y 4 bits (balanced), 8 bits (high) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (archivos Teveration-1-small/balanced/high.gguf); también safetensors y diffusers |
| Tamaño en disco | 2,59 GB (small), 2,79 GB (balanced), 3,08 GB (high) |
| VRAM en uso | 3,6 GB (small), 3,7 GB (balanced), 4,0 GB (high) |
| Tareas soportadas | Text-to-image, image-to-image (hed, depth, colorize, anime, ghibli, watercolor), dense prediction (seg, depth, normal) |
| Modelo base | linlinlinlinsdada/Jeveration |
| Repo total | 15,5 GB |

## Arquitectura y entrenamiento

Teveration 1 no es un modelo entrenado desde cero, sino una cuantización del stack Jeveration sin reentrenamiento. El autor indica explícitamente que se construyó "without any retraining". La arquitectura combina un backbone lingüístico basado en Qwen3.5-4B cuantizado a formato ternario (1,75 bits por peso), una ruta de bajo rango cuya precisión varía según la variante, un cabezal de imagen, cabezales densos para predicción por píxel, un decodificador y una torre de texto CLIP junto con una torre de visión.

La innovación técnica principal es la compresión extrema del stack completo (de 19,08 GB a menos de 3,1 GB) manteniendo todas las funcionalidades del modelo original. Los pesos se leen directamente en memoria de GPU en unos 3 segundos y ocupan el mismo espacio que en disco. El motor Teveration mantiene los pesos empaquetados en memoria y no requiere PyTorch para la inferencia. No se proporcionan datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) con resolución de 512 px.
- Image-to-image con múltiples tareas: mapas de bordes (hed), mapas de profundidad (depth), colorización, estilos anime, Ghibli y acuarela.
- Predicción densa: segmentación de 13 clases, estimación de profundidad y normales de superficie.
- Ejecución en GPU (CUDA, Vulkan, Metal) y CPU.
- Integración con diffusers mediante `DiffusionPipeline` con `custom_pipeline` y `trust_remote_code`.
- Integración con transformers mediante `AutoModel` con `trust_remote_code`.
- Nodos para ComfyUI (loader, text to image, image to image, dense prediction).
- Servidor con API compatible con OpenAI images en el puerto 8188.
- Interfaz web integrada en el puerto 7860.
- Soporte de CLI mediante `python -m teveration`.
- No se menciona soporte de tool calling, agentes ni razonamiento multi-paso; es un modelo generativo de imágenes, no conversacional.

## Casos de uso

- Generación de ilustraciones para prototipado rápido: con 0,2 s por imagen de 512 px en una RTX 4070, el modelo permite iterar sobre prompts en tiempo real durante sesiones de diseño, sin necesidad de infraestructura de servidor.
- Colorización automática de fotografías históricas o en blanco y negro: la tarea `colorize` de image-to-image permite procesar lotes de imágenes en pipelines de archivo o digitalización.
- Generación de mapas de profundidad para pipelines de visión por computador: la tarea `depth` produce mapas de profundidad que pueden alimentar sistemas de reconstrucción 3D o efectos de postprocesado.
- Segmentación semántica de 13 clases para preprocesado de datasets: la tarea `seg` de dense prediction permite etiquetar imágenes automáticamente antes de entrenar otros modelos.
- Estilización artística por lotes: las tareas `anime`, `ghibli` y `watercolor` permiten transformar catálogos de imágenes con un estilo consistente, útil en marketing o contenido editorial.
- Despliegue en entornos con VRAM limitada: con 3,6-4,0 GB de VRAM, el modelo cabe en GPUs de consumo como la RTX 4070 y permite servir una API de imágenes compatible con OpenAI en hardware modesto.
- Integración en flujos de ComfyUI: los cuatro nodos permiten incorporar generación y análisis de imágenes en grafos de ComfyUI existentes sin cambiar de herramienta.
- Inferencia en CPU para entornos sin GPU: con `--device cpu` y unos 9 s por imagen, es viable para procesamiento por lotes no interactivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor menciona 32 imágenes de benchmark comparando el original con Teveration 1 balanced usando el mismo prompt, estado aleatorio y muestreo, pero no se proporcionan métricas numéricas (FID, CLIP score, etc.).

Datos de rendimiento declarados por el autor:

| Métrica | Valor |
|---|---|
| Tiempo por imagen 512 px (RTX 4070) | ~0,2 s |
| Tiempo por imagen en CPU | ~9 s |
| Tiempo de carga en GPU | ~3 s |
| VRAM en uso (small) | 3,6 GB |
| VRAM en uso (balanced) | 3,7 GB |
| VRAM en uso (high) | 4,0 GB |

## Requisitos de hardware

- VRAM estimada para inferencia: 3,6 GB (small), 3,7 GB (balanced), 4,0 GB (high). Con el motor 1.0.0, unos 1 GB adicional por el archivado en `~/.cache/teveration/parts`.
- GPU recomendadas: RTX 4070 (referencia del autor, ~0,2 s por imagen). Cualquier GPU con al menos 4 GB de VRAM libre debería ser suficiente.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4070, etc.).
- Opciones de despliegue: motor Teveration propio (Windows, Linux, macOS; CUDA, Vulkan, Metal o CPU), diffusers con `custom_pipeline`, transformers con `AutoModel`, nodos de ComfyUI, CLI `python -m teveration`, servidor con API OpenAI images en puerto 8188 y WebUI en puerto 7860.
- No compatible con llama.cpp, Ollama ni LM Studio por el tipo de tensor ternario de PrismML y la arquitectura de imagen propia.
- Latencia: ~0,2 s por imagen de 512 px en RTX 4070; ~9 s en CPU.
- Throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo original Jeveration ni de alternativas comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa rigurosa. A continuación se comparan características estructurales con el modelo base:

| Modelo | Tamaño | Tareas | Licencia | Formato | Motor |
|---|---|---|---|---|---|
| Teveration 1 | 2,59-3,08 GB | T2I, I2I, dense prediction | CC-BY-4.0 | GGUF | Teveration engine |
| Jeveration (base) | 19,08 GB | T2I, I2I, dense prediction | No disponible | No disponible | PyTorch/diffusers |
| Alternativas de difusión de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo soporta inglés; no se declara soporte multilingüe.
- El modelo es una cuantización sin reentrenamiento: la fidelidad respecto al original depende de la variante elegida (small, balanced, high), y el autor reconoce que "bigger is slightly closer to the original".
- Los archivos GGUF no son compatibles con llama.cpp, Ollama ni LM Studio; requieren el motor Teveration, lo que limita la portabilidad y añade dependencia de un proyecto de GitHub.
- El campo de parámetros totales en safetensors reporta 1, un dato no representativo del modelo completo que puede confundir a herramientas automáticas.
- Riesgo de alucinación visual: como modelo generativo, puede producir imágenes incoherentes o no fieles al prompt, especialmente en escenas complejas.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al entrenarse sobre datos no especificados, puede heredar sesgos de representación del dataset original.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero el modelo base Jeveration no declara licencia en la información disponible, lo que puede afectar a la cadena de derechos.
- El repo tiene 15,5 GB aunque los GGUF individuales son pequeños; conviene descargar solo el archivo necesario.
- La compatibilidad con `trust_remote_code=True` implica ejecutar código del autor, con el riesgo de seguridad asociado.
- No se documentan limitaciones de contexto porque el modelo no es conversacional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DmitrofNET/Teveration-1
- Modelo base Jeveration: https://huggingface.co/linlinlinlinsdada/Jeveration
- Paper: https://arxiv.org/abs/2611.24738
- Repositorio GitHub (motor, bindings, nodos ComfyUI, scripts, tests, benchmarks): https://github.com/DmitrofNETDev/Teveration-1
- Releases del motor: https://github.com/DmitrofNETDev/Teveration-1/releases
- Nodos ComfyUI: https://github.com/DmitrofNETDev/Teveration-1/tree/main/comfyui
- Descarga Teveration-1-small.gguf: https://huggingface.co/DmitrofNET/Teveration-1/resolve/main/Teveration-1-small.gguf?download=true
- Descarga Teveration-1-balanced.gguf: https://huggingface.co/DmitrofNET/Teveration-1/resolve/main/Teveration-1-balanced.gguf?download=true
- Descarga Teveration-1-high.gguf: https://huggingface.co/DmitrofNET/Teveration-1/resolve/main/Teveration-1-high.gguf?download=true
