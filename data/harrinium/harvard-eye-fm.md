# harrinium/Harvard-Eye-FM

## Resumen

Harvard-Eye-FM es una colección de dos codificadores de imagen (encoders) especializados en fotografías de fondo de ojo en color, desarrollada por el usuario harrinium y publicada en Hugging Face. El repositorio contiene dos modelos de extracción de características visuales: una variante basada en EVA02 ViT-L/14 con 304 millones de parámetros y entrada de 336 × 336 píxeles, y otra basada en DINOv3 ViT-L/16 con 303 millones de parámetros y entrada de 224 × 224 píxeles. Ambos producen representaciones de 1024 dimensiones.

El modelo aborda la necesidad de encoders de propósito general para imagen médica oftalmológica, concretamente retinografía, que puedan servir como punto de partida para tareas posteriores como clasificación de retinopatías, detección de glaucoma o segmentación de lesiones mediante linear probing o fine-tuning completo. No es un modelo generativo ni multimodal texto-imagen: se trata exclusivamente de extractores de características visuales, lo que lo sitúa en la categoría de foundation models de visión para dominio médico.

La relevancia del proyecto reside en su enfoque de adaptación de arquitecturas de visión de última generación (EVA02-CLIP y DINOv3) al dominio de la retina mediante estadísticas de normalización específicas de fondo de ojo y pesos ajustados. El autor proporciona además un kit de evaluación reproducible para comparar con EVA02-CLIP, DINOv3 y RETFound. La información pública disponible es limitada: la model card no documenta datos de entrenamiento, licencia ni resultados de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | EVA02 ViT-L/14 (variante CLIP) y DINOv3 ViT-L/16 |
| Parámetros totales | 304 M (CLIP) / 303 M (DINOv3) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantización | no disponible (pesos en PyTorch state dict, sin versiones GGUF/ONNX publicadas) |
| Idiomas soportados | no disponible (modelo de visión sin capacidades lingüísticas) |
| Licencia | other (sin especificar en la model card) |
| Formato de pesos | PyTorch state dict (.pth), cargables en timm |
| Resolución de entrada | 336 × 336 (CLIP) / 224 × 224 (DINOv3) |
| Dimensión de salida | 1024 |
| Tamaño del repositorio | 2.4 GB |
| Librería | timm (probado con timm 1.0.30 y PyTorch 2.9) |

## Arquitectura y entrenamiento

El modelo CLIP emplea la arquitectura EVA02 ViT-L/14, un Vision Transformer con atención con sesgo de posición relativa y entrenamiento previo sobre pares imagen-texto (EVA02-CLIP, checkpoint `eva02_large_patch14_clip_336.merged2b`). El modelo DINOv3 se basa en `vit_large_patch16_dinov3.lvd1689m`, un ViT-L/16 entrenado con el paradigma de destilación auto-supervisada de DINOv3. Ambos pesos se adaptan al dominio de fondo de ojo y se normalizan con estadísticas específicas de retinografía (media 0.485, 0.293, 0.196; desviación 0.260, 0.180, 0.142), distintas de las de ImageNet.

La model card indica explícitamente que los datos de entrenamiento están "to be added" (pendientes de añadir), por lo que se desconoce el volumen de imágenes, la composición del dataset, si hubo fine-tuning supervisado o auto-supervisado, y si se aplicaron técnicas de aumento específicas. No se documenta el uso de RLHF/DPO (no aplicable a un encoder) ni innovaciones como decodificación especulativa. Los archivos contienen únicamente pesos del encoder de imagen, sin imágenes, texto ni datos de pacientes.

## Capacidades

- Extracción de características de imágenes de fondo de ojo en color (retinografía), con salida de vector de 1024 dimensiones.
- Soporte de linear probing: las representaciones congeladas pueden alimentar clasificadores lineales para tareas diagnósticas.
- Soporte de fine-tuning completo sobre el encoder para tareas específicas de oftalmología.
- Dos resoluciones de entrada (336 px para CLIP, 224 px para DINOv3) que permiten distintos compromisos entre detalle y coste computacional.
- Compatibilidad con el ecosistema timm, lo que facilita la integración en pipelines de PyTorch existentes.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general (solo retina) ni audio.

## Casos de uso

- Cribado de retinopatía diabética: usar las características extraídas como entrada a un clasificador lineal o MLP entrenado con etiquetas de gradación (por ejemplo, escala ETDRS), aprovechando que el encoder ya está adaptado a estadísticas de fondo de ojo.
- Detección de glaucoma: fine-tuning del encoder sobre imágenes de fondo de ojo con etiquetas de relación copa-disco o diagnóstico clínico, usando la resolución de 336 px del modelo CLIP para capturar detalles del nervio óptico.
- Segmentación de lesiones retinales: congelar el encoder y entrenar un decodificador ligero (por ejemplo, U-Net sobre los mapas de características) para segmentar hemorragias, exudados o microaneurismas.
- Búsqueda por similitud de imágenes retinales: indexar los embeddings de 1024 dimensiones de una base de retinografías para recuperación de casos similares (content-based image retrieval) en sistemas de apoyo al diagnóstico.
- Control de calidad y detección de artefactos: entrenar un clasificador sobre los embeddings para descartar imágenes no válidas (desenfoque, iluminación deficiente, oclusión) antes de pasarlas a un modelo diagnóstico.
- Investigación en representaciones auto-supervisadas: comparar EVA02-CLIP frente a DINOv3 como backbones para transferencia en oftalmología usando el kit de evaluación del autor.
- Preentrenamiento para tareas de clasificación múltiple (multi-etiqueta): detección simultánea de varias patologías (retinopatía diabética, degeneración macular, oclusión venosa) con una sola cabeza de clasificación sobre las características congeladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de AUC, accuracy ni comparaciones cuantitativas con RETFound u otros modelos de referencia en oftalmología.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.2-1.5 GB en FP32 para cada encoder (304 M parámetros × 4 bytes ≈ 1.2 GB, más activaciones). En FP16/BF16, alrededor de 0.6-0.8 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en FP16. Para fine-tuning completo se recomienda A100 (40/80 GB), H100 o RTX 4090 (24 GB) con batch sizes moderados.
- Cabe en GPU de consumo: sí, en RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070/4080/4090 para inferencia e incluso fine-tuning con batch pequeño.
- Opciones de despliegue: al ser pesos de timm/PyTorch, se puede servir con TorchServe, FastAPI + PyTorch, Triton Inference Server o exportar a ONNX/TorchScript. No hay versiones GGUF ni soporte directo en llama.cpp/Ollama (no aplica a un encoder de visión).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Salida | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Harvard-Eye-FM CLIP | 304 M | 336 × 336 | 1024-d | Retina (fondo de ojo) | other (sin especificar) | Hugging Face |
| Harvard-Eye-FM DINOv3 | 303 M | 224 × 224 | 1024-d | Retina (fondo de ojo) | other (sin especificar) | Hugging Face |
| RETFound | no disponible en la información | no disponible | no disponible | Retina (fondo de ojo y OCT) | no disponible | Referenciado en el kit de evaluación del autor |
| EVA02-CLIP (base) | 304 M | 336 × 336 | 1024-d | General (imagen-texto) | no disponible | timm |
| DINOv3 ViT-L/16 (base) | 303 M | 224 × 224 | 1024-d | General (auto-supervisado) | no disponible | timm |

La comparación cuantitativa de rendimiento entre Harvard-Eye-FM, RETFound, EVA02-CLIP y DINOv3 no está disponible en la información proporcionada; el autor remite a su kit de evaluación para realizarla.

## Limitaciones y advertencias

- La licencia figura como "other" sin texto que la concrete; no se puede asumir uso comercial libre hasta que el autor publique los términos. La model card indica "License: To be added".
- No se documentan los datos de entrenamiento, por lo que se desconoce la distribución demográfica, geográfica y étnica de las imágenes, con riesgo de sesgos en poblaciones subrepresentadas.
- Al ser un encoder sin cabeza de clasificación, no produce diagnósticos directamente; cualquier uso clínico requiere entrenamiento supervisado adicional y validación externa.
- Riesgo de sobreajuste al dominio de las imágenes de entrenamiento (si el dataset es limitado o monocéntrico), lo que puede degradar el rendimiento en otros equipos de retinografía o protocolos de captura.
- No soporta texto ni otros idiomas; no es adecuado para tareas multimodales fuera de la visión.
- No hay resultados de benchmarks publicados que permitan estimar su rendimiento frente a alternativas como RETFound.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- No se especifica si los pesos están sujetos a restricciones de uso clínico o de investigación; se recomienda contactar con el autor antes de cualquier despliegue en producción sanitaria.
- Los archivos son state dicts planos que requieren cargar la arquitectura timm correspondiente; no hay versiones empaquetadas para despliegue directo (ONNX, TensorRT, GGUF).

## Enlaces

- Hugging Face: https://huggingface.co/harrinium/Harvard-Eye-FM
- Kit de evaluación: https://github.com/suziccc/Harvard_FM_eval
- Arquitectura EVA02-CLIP en timm: https://huggingface.co/timm/eva02_large_patch14_clip_336.merged2b
- Arquitectura DINOv3 en timm: https://huggingface.co/timm/vit_large_patch16_dinov3.lvd1689m
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
