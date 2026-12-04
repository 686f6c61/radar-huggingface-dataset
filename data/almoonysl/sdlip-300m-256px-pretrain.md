# almoonysl/SdLIP-300M-256px-pretrain

## Resumen

SdLIP (Side-Decoupled Language-Image Pre-Training) es un codificador visual desarrollado por el grupo de investigación de Hengshuang Zhao en la Universidad de Hong Kong. Su propuesta consiste en desacoplar la representación visual en dos conjuntos de tokens que conviven en un mismo transformer: los *composer tokens*, alineados con lenguaje mediante supervisión de captioning (la información semántica, el "qué"), y los *patch tokens*, preservados mediante alineación espacial con un backbone SSL preentrenado DINOv3 (la estructura espacial, el "dónde").

El modelo resuelve un problema concreto de los MLLM actuales: los codificadores tipo CLIP priorizan semántica global y pierden información espacial, lo que limita tareas de inteligencia física, robótica y razonamiento 3D. SdLIP demuestra que ambos ejes pueden reforzarse mutuamente mediante self-attention compartida en lugar de entrar en compromiso. El checkpoint publicado aquí es la variante de 300M de parámetros a 256 píxeles en fase de preentrenamiento.

La relevancia actual reside en que se distribuye como codificador congelado (*frozen*) que transfiere a 32 benchmarks de comprensión multimodal, inteligencia espacial, manipulación robótica, estimación de profundidad y segmentación semántica, compitiendo con SigLIP2 y DINOv3 sin reentrenamiento del encoder.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer visual con tokens desacoplados (patch tokens + composer tokens) y self-attention compartida |
| Parámetros totales | 303.162.368 (aproximadamente 300M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (resolución de entrada 256 px) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (el encoder se alinea con lenguaje, pero no se especifican idiomas) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SdLIP sigue un diseño inspirado en las vías ventral ("qué") y dorsal ("dónde") del cerebro. Sobre un transformer visual se concatenan un conjunto reducido de composer tokens, inicializados por clase, con la secuencia completa de patch tokens. La self-attention es compartida, de modo que ambos conjuntos intercambian información bidireccionalmente, pero cada uno recibe una supervisión distinta. Los composer tokens se proyectan mediante una cabeza de captioning congelada y se alinean con lenguaje a través de supervisión generativa de descripciones. Los patch tokens se anclan a un profesor SSL congelado (DINOv3) mediante un proyector superficial, lo que preserva la estructura espacial sin arrastrar los patches hacia semántica global.

El resultado es un encoder congelado que, según la model card, iguala a SigLIP2 en comprensión multimodal (59,0 frente a 59,3 de media) y supera a SigLIP2, DINOv3 y WebSSL en los ejes espacial (53,6 de media) y robótico (85,3 de media), manteniendo el nivel de DINOv3 en predicción densa. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset; la model card menciona comparaciones controladas sobre 32 benchmarks y, para la variante 8B, un ajuste fino con 800K datos espaciales.

## Capacidades

- Extracción de características visuales con doble representación: semántica (composer tokens) y espacial (patch tokens).
- Transferencia como encoder congelado a tareas de comprensión multimodal en MLLM.
- Razonamiento espacial: estimación de relaciones 3D, orientación y estructura de escenas.
- Predicción densa: estimación de profundidad y segmentación semántica a nivel de DINOv3.
- Soporte para inteligencia robótica y manipulación (evaluado en el eje robótico).
- Alineación visión-lenguaje mediante supervisión de captioning.
- No se documentan en la información disponible capacidades de tool calling, agentes, audio ni modo de razonamiento explícito, al tratarse de un encoder visual y no de un modelo generativo de texto.

## Casos de uso

- Comprensión multimodal en MLLM: se integra como encoder congelado en un modelo de lenguaje visual para tareas de VQA y captioning, aprovechando que los composer tokens ya están alineados con lenguaje.
- Robótica de manipulación: el eje espacial preservado por los patch tokens permite al modelo razonar sobre posiciones y geometría de objetos para planificación de agarre y navegación.
- Razonamiento espacial 3D: útil en aplicaciones de realidad aumentada o mapas interiores donde se necesita estimar relaciones entre objetos (VSI-Bench, MindCube, ViewSpatial).
- Segmentación semántica en producción: al retener el nivel de predicción densa de DINOv3, sirve como backbone para pipelines de segmentación con encoder congelado.
- Estimación de profundidad monocular: para conducción asistida, drones o reconstrucción de escenas.
- Sistemas de inspección visual industrial: la doble representación permite detectar tanto qué objeto es como dónde está dentro de una línea de producción.
- Indexación y búsqueda visual: los composer tokens alineados con lenguaje facilitan el retrieval imagen-texto sin ajuste adicional.

## Benchmarks y rendimiento

Los datos publicados corresponden a la comparación controlada de encoders congelados y a la variante 8B tras SFT espacial. No se aportan resultados específicos del checkpoint de 300M.

Comparación controlada de encoders congelados (inteligencia espacial):

| Benchmark | SigLIP2 | DINOv3 | WebSSL | SdLIP |
|---|---:|---:|---:|---:|
| VSI-Bench | 51,2 | 54,9 | 53,7 | 61,1 |
| 3DSRBench | 47,0 | 49,0 | 48,4 | 52,4 |
| EmbSpatial | 67,2 | 65,9 | 67,4 | 73,6 |

SdLIP-8B tras SFT espacial (800K datos) frente a modelos comparables:

| Benchmark | SdLIP-8B | SenseNova-SI-Qwen3-VL-8B | Cambrian-S-7B |
|---|---:|---:|---:|
| VSI-Bench | 71,4 | 64,8 | 62,9 |
| 3DSRBench | 54,9 | 53,2 | 45,0 |
| EmbSpatial | 71,6 | 72,5 | 72,8 |
| MMSI | 38,2 | 38,1 | 27,1 |
| MindCube | 92,9 | 73,8 | 37,9 |
| ViewSpatial | 59,6 | 51,2 | 41,3 |
| BLINK | 54,1 | 61,9 | 37,9 |
| SITE | 33,0 | 49,6 | 36,1 |

Según la model card, SdLIP iguala a SigLIP2 en comprensión multimodal (59,0 frente a 59,3 de media) y alcanza 53,6 de media en el eje espacial y 85,3 en el robótico. No se han publicado resultados de benchmarks específicos del checkpoint de 300M en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,6 GB de pesos, más activaciones; cómodo por debajo de 2 GB en la mayoría de configuraciones.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, así como en Apple Silicon y CPU.
- GPU recomendadas para producción: A100 o H100 si se procesan lotes grandes o se integra como encoder en un MLLM mayor; RTX 4090 suficiente para inferencia interactiva.
- Despliegue: al ser un encoder visual con pesos safetensors, se puede cargar con PyTorch y Transformers; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI (orientados a modelos generativos de texto).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SdLIP-300M | 303M | 256 px | Doble token (semántica + espacial) | no disponible | Hugging Face |
| SigLIP2 | no disponible | no disponible | Semántica tipo CLIP | no disponible | Disponible |
| DINOv3 | no disponible | no disponible | SSL espacial | no disponible | Disponible |
| WebSSL | no disponible | no disponible | SSL web | no disponible | Disponible |

En la comparación controlada, SdLIP supera a los tres en los benchmarks espaciales citados y mantiene el nivel de DINOv3 en predicción densa, con paridad aproximada frente a SigLIP2 en comprensión multimodal.

## Limitaciones y advertencias

- La información disponible no especifica la licencia, lo que impide confirmar si el uso comercial está permitido; debe consultarse la model card original antes de producción.
- Es un encoder visual, no un modelo generativo: no produce texto ni responde instrucciones por sí mismo; requiere un cabezal o un MLLM que lo acompañe.
- El checkpoint publicado es de preentrenamiento a 256 px; los resultados destacados de la model card (VSI-Bench 71,4, MindCube 92,9) corresponden a la variante 8B con SFT espacial, no a este checkpoint.
- Riesgo de sesgos heredados de los datos de captioning y del profesor DINOv3, no cuantificado en la información disponible.
- No se documentan idiomas soportados ni cobertura multilingüe del alineamiento semántico.
- Solo 39 descargas y ningún "like" en el momento de la consulta: ecosistema pequeño, poca validación comunitaria independiente.
- No se detallan los datos de entrenamiento ni el número de tokens, lo que dificulta evaluar la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/almoonysl/SdLIP-300M-256px-pretrain
- Paper (arXiv): https://arxiv.org/abs/2612.02243
- Página del proyecto: https://almoonysl.github.io/projects/sdlip
- Perfil del autor: https://almoonysl.github.io
- Colección de modelos SdLIP: https://huggingface.co/almoonysl/collections
