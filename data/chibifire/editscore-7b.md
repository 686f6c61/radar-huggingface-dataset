# chibifire/EditScore-7B

## Resumen

EditScore-7B es un adaptador LoRA de tipo PEFT construido sobre el modelo base Qwen2.5-VL-7B-Instruct, publicado por el usuario chibifire como espejo del modelo original EditScore/EditScore-7B, desarrollado por el equipo de VectorSpaceLab. No es un modelo generativo al uso, sino un modelo de recompensa (reward model) especializado en evaluar la calidad de ediciones de imagen guiadas por instrucciones en lenguaje natural: recibe una imagen de entrada, una imagen editada y la instrucción de edición, y devuelve una puntuación de calidad.

Su relevancia práctica radica en dos usos principales: el reranking de candidatos en pipelines de edición (selección best-of-N) y como señal de recompensa para aprendizaje por refuerzo sobre modelos de edición de imagen. El adaptador hereda la arquitectura multimodal del Qwen2.5-VL-7B-Instruct, con 7 mil millones de parámetros en el backbone y una ventana de contexto de 128 000 tokens, aunque el adaptador en sí ocupa solo 0,3 GB en el repositorio.

El proyecto se acompaña de un artículo (arXiv 2509.23909), una página de proyecto y un benchmark específico denominado EditReward-Bench, lo que lo sitúa como una pieza de infraestructura para evaluar y alinear modelos de edición de imagen más que como un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer multimodal Qwen2.5-VL-7B-Instruct |
| Parametros totales | 7B en el modelo base; el adaptador LoRA se distribuye como pesos separados (repo de 0,3 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 000 tokens (heredada del modelo base Qwen2.5-VL-7B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del backbone) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors y adapter_config.json) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre el backbone Qwen2.5-VL-7B-Instruct, un transformer multimodal que procesa texto e imágenes. El adaptador no modifica la arquitectura del backbone: se carga junto al modelo base mediante PEFT y ajusta un subconjunto de pesos para la tarea de puntuación de ediciones. La salida del sistema es una puntuación de calidad (el ejemplo de uso configura `score_range=25` y `num_pass=1`), no texto libre.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El modelo se presenta como un reward model entrenado específicamente para la tarea de instrucción-edición de imagen, y el artículo asociado (arXiv 2509.23909) y el benchmark EditReward-Bench son las referencias para conocer el proceso de entrenamiento y evaluación. No se documentan innovaciones técnicas adicionales en la model card.

## Capacidades

- Evaluación de ediciones de imagen guiadas por instrucciones: recibe imagen de entrada, imagen editada e instrucción, y devuelve una puntuación de calidad.
- Reranking best-of-N: permite ordenar múltiples candidatos de edición y seleccionar el mejor según la puntuación.
- Señal de recompensa para RL: puede emplearse como reward model en el entrenamiento de modelos de edición de imagen.
- Procesamiento multimodal: hereda la capacidad de Qwen2.5-VL-7B-Instruct para manejar entradas de texto e imagen.
- Integración vía paquete `editscore`: la API expone un objeto `EditScore` con parámetros de backbone, ruta LoRA, rango de puntuación y número de pasadas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Reranking de ediciones en producción: dado un modelo de edición de imagen que genera N candidatos por instrucción, EditScore puntúa cada par entrada-salida y permite seleccionar el mejor, mejorando la calidad percibida sin reentrenar el generador.
- Entrenamiento por refuerzo de modelos de edición: el modelo actúa como función de recompensa en un bucle RL, donde las ediciones generadas se puntúan y la señal se usa para actualizar el modelo de edición.
- Control de calidad automatizado: en un pipeline de edición por lotes, se filtran las salidas con puntuación baja antes de publicarlas, reduciendo la revisión manual.
- Evaluación comparativa de modelos de edición: sirve para medir de forma objetiva qué modelo de edición respeta mejor las instrucciones sobre un conjunto de pares imagen-entrada/imagen-salida.
- Ajuste fino de instrucciones: permite iterar sobre la redacción de las instrucciones de edición, comparando puntuaciones para identificar formulaciones que producen mejores resultados.
- Investigación en alineación multimodal: el benchmark EditReward-Bench y el modelo permiten reproducir experimentos de evaluación de recompensas en edición de imagen.
- Selección de datos para entrenamiento: las puntuaciones pueden usarse para curar datasets de pares edición-instruction de alta calidad antes de entrenar un modelo generativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al artículo arXiv 2509.23909 y al benchmark EditReward-Bench para los datos de evaluación, pero no incluye cifras concretas.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB, pero requiere cargar el backbone Qwen2.5-VL-7B-Instruct completo para la inferencia.
- VRAM estimada para inferencia en precisión completa (bf16/fp16): en torno a 16-18 GB para el backbone de 7B más overhead de activaciones e imágenes; con cuantización de 8 bits, aproximadamente 9-10 GB; con 4 bits, en torno a 5-6 GB.
- GPU recomendadas: A100 40/80 GB o H100 para lotes grandes y evaluación por lotes; RTX 4090 (24 GB) para inferencia en bf16 con lotes moderados.
- Cabe en GPU de consumo: sí, en RTX 4090 en bf16; en GPUs de 8-12 GB requiere cuantización del backbone.
- Opciones de despliegue: el paquete `editscore` sobre transformers y PEFT; el backbone puede servirse con vLLM o TGI, aunque la integración de recompensa específica se hace a través del paquete oficial.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del backbone, del tamaño de imagen y del número de pasadas (`num_pass`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EditScore-7B (este) | 7B (backbone) + LoRA | 128 000 tokens | Reward model para edición de imagen | Apache 2.0 | Hugging Face (espejo) |
| EditScore/EditScore-7B (upstream) | 7B (backbone) + LoRA | 128 000 tokens | Reward model para edición de imagen | Apache 2.0 | Hugging Face |
| Qwen2.5-VL-7B-Instruct | 7B | 128 000 tokens | Modelo multimodal generativo | Apache 2.0 | Hugging Face |

La información disponible no permite comparar rendimiento numérico con otros reward models de edición de imagen; no disponible.

## Limitaciones y advertencias

- Es un espejo de un modelo upstream: conviene verificar que los pesos y la configuración coinciden con EditScore/EditScore-7B antes de usarlo en producción.
- No es un modelo generativo: no produce texto ni imágenes, solo puntuaciones; usarlo fuera de esa tarea no es adecuado.
- Sesgos conocidos: no documentados en la información disponible; al heredar el backbone Qwen2.5-VL, puede arrastrar sesgos de sus datos de entrenamiento.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la puntuación puede no correlacionar con la calidad percibida por humanos en dominios fuera de distribución.
- Limitaciones de contexto o idioma: los idiomas soportados no están documentados; el rendimiento en instrucciones en idiomas distintos del inglés no está verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe respetarse también la licencia del backbone Qwen2.5-VL-7B-Instruct.
- Requiere el paquete `editscore` del repositorio upstream y la carga del backbone completo, lo que añade complejidad de despliegue frente a un modelo único.
- Con solo 13 descargas y 0 likes, el soporte de la comunidad es mínimo; el mantenimiento depende del proyecto upstream.

## Enlaces

- Hugging Face (este espejo): https://huggingface.co/chibifire/EditScore-7B
- Modelo upstream: https://huggingface.co/EditScore/EditScore-7B
- Colección EditScore: https://huggingface.co/collections/EditScore/editscore-68d8e27ee676981221db3cfe
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Código: https://github.com/VectorSpaceLab/EditScore
- Artículo: https://arxiv.org/abs/2509.23909
- Página del proyecto: https://vectorspacelab.github.io/EditScore
- Benchmark: https://huggingface.co/datasets/EditScore/EditReward-Bench
- Licencia: https://github.com/VectorSpaceLab/EditScore/blob/main/LICENSE
