# gatheluck/dinov3-7b-animalclue-footprint-probes

## Resumen

DINOv3-7B AnimalCLUE Footprint Probes es un conjunto de sondas de clasificación lineal (linear probes) construidas sobre el backbone de visión `facebook/dinov3-vit7b16-pretrain-lvd1689m`, el ViT de 7.000 millones de parámetros de Meta. El autor del repositorio es el usuario `gatheluck` y el modelo se publica dentro del ecosistema de evaluación AnimalCLUE, orientado a tareas de reconocimiento de animales a partir de huellas (footprints). No se trata de un modelo generativo ni de un modelo afinado de forma completa, sino de cabezales de clasificación entrenados sobre las representaciones congeladas del ViT base.

El propósito es servir como línea base (baseline) reproducible para medir la calidad de las representaciones de DINOv3 en una tarea de clasificación de imágenes muy específica: identificar especies animales por la huella. Al mantener congelado el backbone y entrenar solo un clasificador ligero, el repositorio permite comparar de forma aislada la calidad de los embeddings de DINOv3 frente a otros extractores de características.

La relevancia es doble: por un lado, ofrece una referencia práctica para investigadores que trabajan en visión aplicada a fauna y conservación; por otro, documenta el comportamiento de un ViT de escala 7B en una tarea de dominio estrecho. El acceso está restringido (gated) y el repositorio no contiene pesos visibles en el momento de la consulta (tamaño 0.0 GB), por lo que su uso requiere aceptar las condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (Vision Transformer) base DINOv3 + cabezal de clasificación lineal (probes) |
| Parametros totales | 7B en el backbone (facebook/dinov3-vit7b16-pretrain-lvd1689m); tamaño exacto de las probes no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; resolución de entrada no especificada en la información) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | dinov3 (licencia específica de DINOv3; ver restricciones en el repositorio) |
| Formato de pesos | no disponible (repo de 0.0 GB en la consulta; presumiblemente safetensors) |

## Arquitectura y entrenamiento

El backbone es DINOv3, un Vision Transformer de Meta entrenado con auto-supervisión (self-distillation con teacher-student, estilo DINO) sobre el dataset LVD-1689M. La variante `vit7b16` corresponde a un ViT con parches de 16x16 y aproximadamente 7.000 millones de parámetros. DINOv3 se caracteriza por producir representaciones densas de alta calidad que funcionan bien como extractor congelado en tareas downstream, sin necesidad de fine-tuning completo.

Sobre ese backbone, el repositorio añade sondas de clasificación (probes) para la tarea de huellas de AnimalCLUE. El enfoque habitual en este tipo de artefactos es entrenar un clasificador lineal o una cabeza ligera sobre los embeddings congelados del ViT, lo que permite evaluar la separabilidad de las representaciones. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset de huellas, ni si se aplicaron técnicas de aumento de datos o regularización. Tampoco se documenta si hubo ajuste fino parcial del backbone.

## Capacidades

- Clasificación de imágenes: identificación de especies animales a partir de imágenes de huellas (footprints).
- Extracción de características visuales de propósito general mediante el backbone DINOv3 subyacente.
- Evaluación de representaciones: sirve como baseline para medir la calidad de embeddings de DINOv3 en tareas de clasificación de dominio específico.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- No soporta procesamiento de lenguaje ni capacidades multilingües.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales más allá de la clasificación visual.

## Casos de uso

- Monitorización de fauna en conservación: clasificar imágenes de huellas recogidas en campo para estimar la presencia de especies en un territorio, usando las probes como clasificador rápido sobre el extractor DINOv3.
- Línea base en investigación: comparar el rendimiento de DINOv3 frente a otros backbones (CLIP, SigLIP, ViT clásicos) en la tarea de identificación de huellas, manteniendo el mismo protocolo de evaluación.
- Filtrado previo en pipelines de cámaras trampa: descartar o etiquetar imágenes con huellas antes de un análisis más costoso, aprovechando la inferencia de un clasificador ligero sobre embeddings congelados.
- Docencia y experimentación: ejemplo reproducible de cómo construir probes sobre un ViT de gran escala sin reentrenar el backbone, útil en cursos de visión por computador.
- Validación de datasets: detectar clases de huellas mal etiquetadas o imágenes atípicas midiendo la confianza de las probes sobre el conjunto de evaluación.
- Prototipado rápido de clasificadores de dominio estrecho: reutilizar el backbone congelado y sustituir únicamente la cabeza para nuevas categorías de huellas o especies.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone de 7B parámetros en precisión FP16 requiere aproximadamente 14 GB solo para los pesos, más memoria para activaciones; en FP32 ascendería a unos 28 GB. Las probes en sí son ligeras.
- GPU recomendadas: A100 (40/80 GB) o H100 para inferencia cómoda del backbone completo; en consumer, una RTX 4090 (24 GB) podría alojar los pesos en FP16 con margen ajustado.
- Cabe en consumer GPU: sí, en GPUs con 24 GB o más (RTX 3090, RTX 4090) usando FP16; en GPUs de 16 GB requeriría cuantización o procesamiento por lotes pequeños.
- Opciones de despliegue: PyTorch nativo con `transformers` o `timm` para cargar el backbone DINOv3; para clasificación por lotes, un script de inferencia propio. No se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DINOv3-7B AnimalCLUE Footprint Probes | 7B (backbone) | no disponible | Clasificación de huellas | dinov3 | Gated en HF |
| facebook/dinov3-vit7b16-pretrain-lvd1689m | 7B | no disponible | Backbone visual auto-supervisado | dinov3 | Público en HF |
| Otros extractores visuales (CLIP ViT-L/14, SigLIP) | ~300M–400M | 224 px típico | Embeddings imagen-texto | MIT / Apache-2.0 (según variante) | Públicos en HF |

La comparativa directa con modelos de la misma categoría (probes sobre backbones visuales) no está disponible en la información proporcionada. La diferencia principal frente a CLIP o SigLIP es que DINOv3 no está alineado con texto y está optimizado para representaciones visuales densas, lo que suele favorecer tareas de clasificación fina como la identificación de huellas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un modelo de visión entrenado con datos web a gran escala, puede heredar sesgos de representación de especies y condiciones de captura.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- Limitaciones de contexto o idioma: no procesa lenguaje; su ámbito es exclusivamente visual y la tarea concreta de huellas.
- Restricciones de licencia: la licencia `dinov3` puede imponer condiciones de uso comercial; es necesario revisar los términos del repositorio y de Meta antes de un despliegue en producción. El acceso es gated y requiere aceptar condiciones.
- Caveat para producción: el repositorio figura con 0.0 GB y 0 descargas, lo que sugiere que los pesos pueden no estar publicados o no ser accesibles; verificar la disponibilidad real antes de integrarlo en un pipeline.
- El rendimiento en especies o condiciones no representadas en el dataset de entrenamiento de las probes puede degradarse notablemente.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/dinov3-7b-animalclue-footprint-probes
- Modelo base: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m
- Repositorio DINOv3 de Meta: no disponible en la información proporcionada
- Paper de DINOv3: no disponible en la información proporcionada
- Dataset AnimalCLUE: no disponible en la información proporcionada
