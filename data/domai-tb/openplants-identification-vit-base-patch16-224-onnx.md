# domai-tb/OpenPlants-Identification-ViT-Base-Patch16-224-ONNX

## Resumen

OpenPlants-Identification-ViT-Base-Patch16-224-ONNX es la exportación a formato ONNX de un clasificador de imágenes de plantas a nivel de especie, desarrollado por domai-tb como componente del proyecto OpenPlants, una aplicación de código abierto y centrada en la privacidad para el cuidado de plantas. El modelo parte de la arquitectura ViT-Base (Vision Transformer) de Google, concretamente `google/vit-base-patch16-224`, y ha sido ajustado (fine-tuning) sobre imágenes de plantas procedentes de los conjuntos de datos de GBIF e iNaturalist.

Su relevancia radica en que permite la identificación de especies vegetales directamente en el dispositivo del usuario (on-device), sin necesidad de enviar fotografías a servidores externos, lo que encaja con el enfoque de privacidad del proyecto. La exportación a ONNX facilita la integración en aplicaciones móviles y de escritorio mediante ONNX Runtime, con un tamaño de repositorio de aproximadamente 0,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base, patch 16, resolución 224) |
| Parametros totales | no disponible (arquitectura base ViT-Base, ~86 M en el modelo original) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes) |
| Tipos de cuantizacion | no disponible (el tag indica `base_model:quantized:google/vit-base-patch16-224`, sin detalle del esquema) |
| Idiomas soportados | inglés (etiqueta `en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`, con posible `model.onnx.data` para pesos externos) |

## Arquitectura y entrenamiento

El modelo se basa en un Vision Transformer de tipo ViT-Base con parches de 16x16 píxeles y entrada de 224x224 píxeles, la arquitectura estándar de `google/vit-base-patch16-224`. La entrada esperada es `pixel_values` con forma `[batch, 3, 224, 224]` y tipo `float32`, y la salida es `logits`, sobre los que debe aplicarse softmax para obtener probabilidades.

El ajuste fino se realizó para clasificación de especies de plantas sobre el conjunto de imágenes de plantas de GBIF / iNaturalist. No se dispone en la información proporcionada de detalles sobre el número de tokens, composición exacta del dataset, técnicas de regularización, ni si hubo etapas de RLHF/DPO (poco habituales en clasificación de imágenes). Tampoco se especifica el número de clases ni el esquema de cuantización aplicado, aunque el tag `base_model:quantized:google/vit-base-patch16-224` sugiere que se partió de una versión cuantizada del modelo base.

## Capacidades

- Clasificación de imágenes de plantas a nivel de especie (pipeline `image-classification`).
- Inferencia local on-device mediante ONNX Runtime, sin dependencia de servicios en la nube.
- Mapeo de índices de salida a nombres de especies mediante `labels.json`.
- Procesamiento de imágenes RGB de 224x224 píxeles con el preprocesador incluido (`preprocessor_config.json`).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No incluye modo de visión generativo ni audio; es exclusivamente un clasificador discriminativo.

## Casos de uso

- Identificación de plantas en aplicaciones móviles: el modelo se ejecuta con ONNX Runtime en el dispositivo, permitiendo al usuario fotografiar una planta y obtener la especie sin conexión a internet, lo que preserva la privacidad.
- Asistente de jardinería doméstica: integrado en una app de cuidado de plantas, clasifica la especie para recuperar fichas de cuidados (riego, luz, temperatura) asociadas a cada especie.
- Catalogación de flora en trabajo de campo: investigadores o aficionados a la botánica pueden clasificar fotografías in situ en dispositivos sin conectividad, gracias a la inferencia local.
- Etiquetado asistido de colecciones de imágenes: preclasificación automática de lotes de fotografías de plantas para acelerar la anotación manual posterior.
- Educación y divulgación: aplicaciones educativas que identifican especies vegetales a partir de fotos tomadas por estudiantes, con procesamiento local que evita subir imágenes de menores a servidores.
- Control de especies en entornos agrícolas o de jardinería: detección de especies concretas en fotografías para tareas de seguimiento o inventario, siempre que las especies de interés estén representadas en el conjunto de etiquetas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño del repositorio (0,4 GB) y la arquitectura ViT-Base, es esperable que quepa en memoria de cualquier GPU consumer, aunque no se confirma con datos del autor.
- GPU recomendadas: no disponible. El modelo está exportado a ONNX y la model card muestra inferencia con `CPUExecutionProvider`, por lo que el autor contempla ejecución en CPU.
- Compatibilidad con GPU consumer: no confirmada explícitamente; por tamaño del modelo es plausible en RTX 3060 o superiores, pero no hay dato oficial.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integrable en aplicaciones de escritorio y móviles; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de imágenes).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenPlants-Identification-ViT-Base-Patch16-224-ONNX | no disponible (~86 M en ViT-Base) | no aplica | sin benchmarks publicados | Apache 2.0 | Hugging Face (ONNX) |
| google/vit-base-patch16-224 | ~86 M | no aplica | benchmarks públicos de ImageNet en su model card original | Apache 2.0 | Hugging Face |
| Otros clasificadores de plantas basados en ViT o ResNet | no disponible | no aplica | no disponible | variable | variable |

La comparación se limita al modelo base del que deriva, ya que no se dispone de datos de rendimiento ni de otros clasificadores de plantas comparables en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte de que el rendimiento puede variar en fotografías domésticas y en especies visualmente similares, ya que el ajuste se hizo sobre imágenes de GBIF / iNaturalist.
- Riesgo de clasificación errónea entre especies morfológicamente parecidas; no se proporcionan métricas de precisión ni matrices de confusión.
- No se especifica el número de especies cubiertas ni la cobertura geográfica del conjunto de etiquetas.
- La model card está en inglés y el tag de idioma es `en`; no hay evidencia de soporte multilingüe en etiquetas u otras salidas.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; conviene revisar las obligaciones de la licencia del modelo base `google/vit-base-patch16-224`.
- Al ser un clasificador discriminativo, no genera explicaciones ni texto; cualquier funcionalidad conversacional debe añadirse en la capa de aplicación.
- El esquema de cuantización no está detallado, lo que puede afectar a la precisión respecto al modelo original en safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/domai-tb/OpenPlants-Identification-ViT-Base-Patch16-224-ONNX
- Versión en safetensors: https://huggingface.co/domai-tb/OpenPlants-Identification-ViT-Base-Patch16-224
- Repositorio del proyecto OpenPlants: https://github.com/domai-tb/OpenPlants
- Modelo base: https://huggingface.co/google/vit-base-patch16-224
