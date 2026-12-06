# canvit/canvitb16-add-vpe-finetune-g128px-s512px-in1k-2026-04-06-mlx

## Resumen

CanViT (Canvas Vision Transformer) es un modelo fundacional de visión activa desarrollado por el equipo de investigación de Yohaï-Eliel Berreby, Sabrina Du, Audrey Durand y B. Suresh Krishna, presentado en NeurIPS 2026. A diferencia de los transformers de visión convencionales que procesan una imagen completa en una sola pasada, CanViT observa una escena a través de una secuencia de "vistas" (glimpses) y acumula la información en un lienzo (canvas) de memoria de escena. Este checkpoint concreto es la variante de clasificación de imagen ajustada sobre ImageNet-1k, con escenas de 512 px, vistas de 128 px y un canvas de 32 × 32.

El modelo que nos ocupa es la conversión al formato MLX del checkpoint original `canvitb16-add-vpe-finetune-g128px-s512px-in1k-2026-04-06`, lo que permite su ejecución nativa en hardware Apple Silicon. Cuenta con 95.928.936 parámetros, una licencia MIT y una única cabeza de clasificación de 1000 clases.

Su relevancia radica en que propone un paradigma distinto al de los ViT estándar: la visión activa permite procesar escenas de alta resolución de forma eficiente mediante muestreo selectivo de regiones, y el estado persistente del canvas habilita razonamiento sobre la escena a lo largo de múltiples pasos. Este checkpoint MLX está pensado para desarrolladores que quieran experimentar con este paradigma en un Mac sin depender de CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer con visión activa (Canvas Vision Transformer) |
| Parametros totales | 95.928.936 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (canvas de 32 × 32 posiciones; escenas de 512 px, vistas de 128 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato canvit-mlx) |

## Arquitectura y entrenamiento

CanViT es un transformer de visión de tipo "active vision". En lugar de codificar la imagen completa en un único forward pass, el modelo recibe una secuencia de glimpses (parches muestreados en posiciones concretas de la escena) junto con su viewpoint asociado, y mantiene un estado de canvas de tamaño 32 × 32 que actúa como memoria de escena. Cada paso actualiza el canvas con la información de la nueva vista, de modo que el modelo puede reconstruir y razonar sobre la escena completa aunque nunca la haya visto entera de una sola vez. El checkpoint usa un backbone ViT-B/16 (de ahí el "b16" en el nombre) con codificación de posición de viewpoint añadida ("add-vpe").

El entrenamiento parte de una destilación desde DINOv3 (modelo de Meta publicado bajo la DINOv3 License) y posteriormente se ajusta de forma supervisada sobre ImageNet-1k para la tarea de clasificación. El checkpoint está calibrado para escenas de 512 px con vistas de 128 px y canvas de 32 × 32. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset más allá de ImageNet-1k, ni sobre el uso de RLHF o DPO, que no aplican a un modelo de clasificación de imagen.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k mediante un pipeline de visión activa.
- Procesamiento de escenas de alta resolución (512 px) mediante muestreo de vistas de 128 px, lo que reduce el coste computacional frente a codificar la imagen completa.
- Mantenimiento de un estado de escena persistente (canvas de 32 × 32) que permite acumular información a lo largo de múltiples pasos.
- Selección de viewpoints: el modelo acepta posiciones concretas de muestreo, lo que permite estrategias de exploración activa de la imagen.
- Inferencia nativa en Apple Silicon mediante la librería `canvit-mlx` y el framework MLX.
- No soporta tool calling, function calling, agentes de texto, razonamiento multi-paso en lenguaje natural ni capacidades multilingües, al ser un modelo puramente visual.

## Casos de uso

- Clasificación de imágenes en entornos Apple Silicon: integración directa en aplicaciones macOS o iOS mediante MLX, sin necesidad de GPU NVIDIA, usando el checkpoint ya convertido.
- Investigación en visión activa: base para experimentar con políticas de muestreo de glimpses (qué regiones mirar y en qué orden) sobre escenas de alta resolución.
- Procesamiento de imágenes de alta resolución con presupuesto computacional limitado: en lugar de codificar una escena de 512 px completa, se pueden muestrear vistas de 128 px en las regiones de interés.
- Prototipado de pipelines de clasificación con estado: el canvas persistente permite construir clasificadores que refinan su predicción a medida que reciben más vistas de la escena.
- Benchmarking de conversiones MLX: sirve como referencia para validar que la conversión de checkpoints CanViT a MLX reproduce el comportamiento del modelo original.
- Educación y divulgación: ejemplo práctico de un modelo de visión activa con código de uso mínimo para demostraciones en cursos o charlas sobre arquitecturas de visión no convencionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 95,9 M de parámetros en safetensors el peso de los pesos ronda los 0,4 GB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: el checkpoint está diseñado para MLX, es decir, Apple Silicon (series M1, M2, M3, M4). No se proporcionan recomendaciones para GPU NVIDIA.
- Cabe en GPU consumer: sí, por tamaño (menos de 100 M de parámetros); en el ecosistema MLX cabe holgadamente en cualquier Mac con Apple Silicon.
- Opciones de despliegue: librería `canvit-mlx` (instalable con `uv add canvit-mlx`) sobre el framework MLX. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CanViT ViT-B/16 (este checkpoint) | 95,9 M | escenas 512 px, vistas 128 px, canvas 32 × 32 | Clasificación ImageNet-1k con visión activa | MIT | Hugging Face, formato MLX |
| ViT-B/16 estándar (referencia) | ~86 M | imagen completa 224 px | Clasificación ImageNet-1k | variable según checkpoint | Amplia |
| DINOv3 (modelo base de destilación) | no disponible | no disponible | Representaciones visuales auto-supervisadas | DINOv3 License | Hugging Face / GitHub |

La comparación con ViT-B/16 estándar es la más directa por tamaño de backbone, pero CanViT introduce el paradigma de visión activa y un canvas de memoria que no existe en los ViT convencionales. No se dispone de datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de visión: no procesa texto ni lenguaje natural, por lo que no sirve para tareas de generación, razonamiento lingüístico ni agentes conversacionales.
- Especializado en clasificación de ImageNet-1k (1000 clases): su uso fuera de ese conjunto de clases requiere reentrenamiento de la cabeza de clasificación.
- La conversión a MLX solo se ha verificado para escenas de 512 px, vistas de 128 px y canvas de 32 × 32; otros regímenes de resolución no están validados.
- Aunque la licencia del checkpoint es MIT, el modelo se preentrena por destilación desde DINOv3, publicado bajo la DINOv3 License; conviene revisar esa licencia para usos comerciales derivados.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; al entrenarse sobre ImageNet-1k hereda los sesgos de ese dataset (desequilibrios de clase, sesgos culturales y de representación).
- No se documentan limitaciones idiomáticas ni de contexto porque el modelo no opera sobre lenguaje.
- Para producción en hardware no Apple, no hay soporte indicado; sería necesario usar el checkpoint original (no MLX) y su librería correspondiente.

## Enlaces

- Hugging Face (este checkpoint MLX): https://huggingface.co/canvit/canvitb16-add-vpe-finetune-g128px-s512px-in1k-2026-04-06-mlx
- Modelo base original: https://huggingface.co/canvit/canvitb16-add-vpe-finetune-g128px-s512px-in1k-2026-04-06
- Paper (NeurIPS 2026, OpenReview): https://openreview.net/forum?id=cnV9GA4pKU
- arXiv: https://arxiv.org/abs/2603.22570
- Código: https://github.com/m2b3/CanViT
- Página del proyecto: https://m2b3.github.io/CanViT/
- Todos los checkpoints: https://huggingface.co/canvit
- DINOv3 (modelo base de destilación): https://github.com/facebookresearch/dinov3
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
