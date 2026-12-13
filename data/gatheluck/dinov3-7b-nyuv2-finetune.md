# gatheluck/dinov3-7b-nyuv2-finetune

## Resumen

DINOv3-7B fine-tuned para estimación de profundidad en NYUv2 es un modelo de visión especializado que adapta el codificador DINOv3-7B (ViT de 7.000 millones de parámetros) a la tarea de predicción de mapas de profundidad monocular sobre el conjunto de datos NYUv2. Lo publica el equipo Vision Model Baselines bajo la organización gatheluck, y consiste en los pesos del codificador afinado junto con una cabeza de tarea específica para profundidad. El modelo no es un modelo generativo ni multimodal de propósito general: es un backbone de visión con una cabeza de regresión de profundidad.

La relevancia de esta ficha es acotada. Se trata de un artefacto de investigación orientado a establecer líneas base reproducibles para fine-tuning de modelos de visión a gran escala, no de un modelo listo para producto. El repositorio ocupa 40,3 GB y contiene tres ejecuciones con semillas distintas (0, 1 y 2), cada una entrenada durante 30 épocas con el protocolo BASIC5_FINETUNE_v1. El resultado principal reportado es un RMSE de 0,392 ± 0,001 metros sobre NYUv2 con entradas de 224 × 224 píxeles.

No hay información sobre idiomas, pipeline de Hugging Face ni parámetros activos; el modelo es denso, no MoE. La licencia es la DINOv3 License, que no es una licencia de código abierto estándar y debe revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv3 ViT-7B/16) con cabeza de regresión de profundidad |
| Parametros totales | 7.000 millones (backbone) más cabeza de tarea; número exacto no disponible |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224 × 224) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | DINOv3 License (license_name: dinov3, license: other) |
| Formato de pesos | safetensors (tres ficheros: seed-0, seed-1, seed-2) |

## Arquitectura y entrenamiento

El modelo parte del codificador DINOv3-7B, un Vision Transformer con parches de 16 × 16 y aproximadamente 7.000 millones de parámetros, preentrenado por Meta (facebook/dinov3-vit7b16-pretrain-lvd1689m). Sobre las características de los parches finales del codificador se añade una cabeza de profundidad que produce un mapa denso de profundidad. El entrenamiento se realizó durante 30 épocas con el protocolo BASIC5_FINETUNE_v1 documentado en el repositorio del proyecto, y se generaron tres ejecuciones independientes con semillas 0, 1 y 2. Cada fichero contiene únicamente los parámetros de visión afinados y la cabeza de tarea guardados por el rango 0; el release excluye imágenes, anotaciones, estado del optimizador y software.

La carga requiere reconstruir la arquitectura de tarea con la base DINOv3 y los nombres de parámetros usados en entrenamiento, inicializar los buffers desde la misma base y restaurar los 689 tensores del state dict (solo parámetros con requires_grad). La model card incluye una función `restore` que verifica la coincidencia exacta de claves y formas. Según el autor, sobre tres imágenes reales por semilla los parámetros exportados y el checkpoint original producen mapas de profundidad idénticos. No se detalla la composición del dataset de entrenamiento más allá de NYUv2, ni si hubo aumento de datos, pérdidas auxiliares o técnicas de regularización.

## Capacidades

- Estimación de profundidad monocular densa a partir de una imagen RGB, con salida en metros.
- Extracción de características visuales de propósito general heredadas del codificador DINOv3-7B.
- Fine-tuning reproducible: tres semillas independientes permiten estimar varianza del entrenamiento.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No incluye modo thinking, audio ni vídeo.
- Entrada fija de 224 × 224 píxeles según el protocolo reportado.

## Casos de uso

- Línea base de investigación en estimación de profundidad: sirve para comparar nuevos métodos de fine-tuning de backbones ViT a gran escala contra un resultado reproducible con RMSE conocido y tres semillas.
- Evaluación de transferencia de DINOv3: permite medir cuánto rinde un codificador de 7B preentrenado en una tarea densa concreta frente a alternativas más pequeñas, usando el protocolo BASIC5_FINETUNE_v1 como referencia.
- Generación de mapas de profundidad en interiores: el modelo está entrenado en NYUv2, un dataset de escenas interiores, por lo que es adecuado para prototipos de reconstrucción 3D de habitaciones y navegación en interiores.
- Estudio de robustez y varianza: las tres semillas publicadas permiten analizar la estabilidad del entrenamiento y la sensibilidad a la inicialización en tareas de regresión densa.
- Punto de partida para fine-tuning en dominios propios: al estar los pesos del codificador y la cabeza separados, se puede reutilizar el backbone y sustituir la cabeza para otras tareas densas (segmentación, normales de superficie) siguiendo el mismo protocolo.
- Verificación de pipelines de exportación: la función de restauración y los checksums del task_config.json permiten validar que un pipeline de carga distribuida reproduce exactamente los resultados del entrenamiento original.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| RMSE NYUv2 (m), semilla 0 | 0,392188 | Media de 3 semillas: 0,392 ± 0,001 |
| RMSE NYUv2 (m), semilla 1 | 0,393867 | Entrada 224 × 224 |
| RMSE NYUv2 (m), semilla 2 | 0,391434 | Entrada 224 × 224 |

Los resultados provienen de las ejecuciones de entrenamiento originales, no de una reevaluación completa de los parámetros exportados del rango 0. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; un ViT de 7.000 millones de parámetros en fp16 requiere del orden de 14 GB solo para pesos, más activaciones y la cabeza de profundidad, por lo que en la práctica se necesitan GPUs de 24 GB o superiores.
- GPU recomendadas: A100 (40/80 GB), H100, o GPUs consumer de gama alta con 24 GB o más (RTX 3090, RTX 4090) para fp16; para fp32 se necesitan aproximadamente 28 GB solo en pesos.
- Cabe en GPU consumer: sí, en RTX 3090/4090 con precisión reducida, aunque el margen para lotes grandes es limitado.
- Opciones de despliegue: carga mediante safetensors y PyTorch según la función `restore` de la model card; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DINOv3-7B NYUv2 (este modelo) | ~7.000 M | Profundidad monocular | 224 × 224 | DINOv3 License | Hugging Face, 3 semillas |
| DINOv3-7B base (facebook) | ~7.000 M | Backbone visual general | 224 × 224 | DINOv3 License | Hugging Face |
| Depth Anything V2 (referencia) | no disponible | Profundidad monocular | variable | licencias variables | Hugging Face |

La comparación con Depth Anything V2 u otros estimadores de profundidad no puede establecerse con datos de esta ficha, ya que no se aportan resultados cruzados ni métricas comparables en la información disponible.

## Limitaciones y advertencias

- Modelo de investigación: no es un modelo generativo ni un asistente; no admite prompts de texto ni conversación.
- Dominio restringido: entrenado exclusivamente en NYUv2 (escenas interiores), por lo que el rendimiento fuera de ese dominio no está caracterizado.
- Resolución fija de 224 × 224, lo que limita el detalle espacial de los mapas de profundidad.
- Riesgo de sobreajuste al dataset y a la distribución de cámara de NYUv2; no se documentan evaluaciones de generalización.
- Los resultados reportados provienen de los entrenamientos originales y no de una reevaluación completa de los pesos exportados; el autor lo advierte explícitamente.
- Licencia DINOv3 License (license: other): no es una licencia de código abierto estándar; es imprescindible revisar LICENSE y NOTICE antes de cualquier uso comercial o redistribución.
- El release excluye imágenes, anotaciones y estado del optimizador, lo que impide reproducir el entrenamiento completo solo con este repositorio.
- Sin datos publicados sobre sesgos, alucinación (no aplica en el sentido generativo) ni comportamiento multilingüe.
- Tamaño del repositorio de 40,3 GB, lo que exige almacenamiento y ancho de banda considerables para su descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/dinov3-7b-nyuv2-finetune
- Proyecto Vision Model Baselines: https://gatheluck.github.io/VisionModelBaselines/
- Protocolo de fine-tuning BASIC5_FINETUNE_v1: https://github.com/gatheluck/VisionModelBaselines/blob/7329a77fa924ad5ad48f38d20e016256da8f87d1/docs/current_protocols/BASIC5_FINETUNE_v1.md
- DINOv3 base en Hugging Face: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m
- Dataset NYU Depth V2: https://cs.nyu.edu/~fergus/datasets/nyu_depth_v2.html
- Paper de referencia (Silberman et al., ECCV 2012): https://cs.nyu.edu/~fergus/datasets/nyu_depth_v2.html
