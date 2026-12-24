# ExclusiveMoviesOfficial/resnet-50

## Resumen

ResNet-50 v1.5 es una red neuronal convolucional (CNN) de 25.610.152 parámetros, preentrenada en ImageNet-1k a resolución 224x224, introducida por He et al. en el artículo "Deep Residual Learning for Image Recognition" (2015/2016). El artefacto aquí documentado es una réplica sin modificaciones de los pesos de `microsoft/resnet-50` en la revisión `34c2154c194f829b11125337b98c8f5f9965ff19`, republicada por EXCLUSIVE MOVIES LTD. (ID `ExclusiveMoviesOfficial/resnet-50`), sin entrenamiento, fine-tuning ni evaluación propios.

La relevancia de esta ficha es acotada: el modelo no añade innovación técnica sobre el original, pero sirve como referencia de una arquitectura clásica de clasificación de imágenes de 1.000 clases con licencia Apache-2.0, pesos en safetensors/PyTorch/TF/JAX y consumo hardware moderado (repo de 0,4 GB). Su valor práctico reside en su uso como extractor de características visuales y base para fine-tuning, no como modelo generativo.

La model card advierte de que la procedencia del backbone no está registrada y que el artefacto no ha sido verificado con una prueba de descarga y carga. La licencia pertenece al publicador original, no a esta copia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional (CNN) residual, ResNet-50 v1.5, con bloques bottleneck y conexiones residuales (skip connections) |
| Parámetros totales | 25.610.152 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (modelo de visión; entrada de imagen 224x224 píxeles, sin ventana de tokens de texto) |
| Tipos de cuantización | No disponible en la información proporcionada (pesos safetensors en precisión completa/estándar) |
| Idiomas soportados | No disponible (clasificación de imágenes de ImageNet-1k, sin texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, PyTorch, TensorFlow, JAX |

## Arquitectura y entrenamiento

ResNet-50 es una CNN de 50 capas con bloques residuales tipo bottleneck (convoluciones 1x1, 3x3 y 1x1) y conexiones skip que permiten entrenar redes más profundas mitigando el problema de degradación. La variante v1.5 se diferencia de la v1 en que, en los bloques bottleneck con downsampling, aplica stride = 2 en la convolución 3x3 en lugar de en la primera 1x1. Según NVIDIA, esto mejora la precisión top-1 aproximadamente un 0,5 % a costa de una ligera pérdida de rendimiento (~5 % imágenes/seg). El modelo original fue desarrollado por He, Zhang, Ren y Sun y entrenado sobre ImageNet-1k a 224x224.

La model card de esta copia indica explícitamente que no se realizó entrenamiento, fine-tuning, evaluación ni modificación por parte de EXCLUSIVE MOVIES LTD., y que los archivos (excepto la tarjeta) son idénticos byte a byte a los del repositorio fuente. No se documenta información sobre composición del dataset de entrenamiento, proceso de RLHF/DPO (no aplicable a un modelo de visión de esta arquitectura) ni innovaciones técnicas propias.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Extracción de características visuales (embeddings) mediante las activaciones intermedias de la red, útil para transfer learning.
- Base para fine-tuning en tareas de visión concretas (clasificación de dominio, detección de patologías visuales, etc.).
- Soporte de inferencia en PyTorch, TensorFlow y JAX, con pesos en safetensors.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo "thinking", visión generativa ni procesamiento de audio (la capa de pensamiento no existe en este modelo).

## Casos de uso

- Filtrado y moderación de imágenes en plataformas: clasificar imágenes subidas por usuarios en las 1.000 categorías de ImageNet para detectar contenido no deseado; el modelo es ligero y ejecutable en CPU/GPU consumer con latencia baja.
- Extracción de features para búsqueda visual: usar los embeddings de la penúltima capa como vector de características para indexar imágenes y construir un motor de búsqueda por similitud visual.
- Fine-tuning para clasificación de dominio: adaptar la red a tareas como clasificación de plantas, defectos industriales o radiology, partiendo de pesos preentrenados en ImageNet-1k para reducir coste de entrenamiento.
- Preprocesado en pipelines de CI/CD de visión: clasificar rápidamente lotes de imágenes en un pipeline automatizado (p. ej. validar que las imágenes de test corresponden a la categoría esperada) antes de entrenar modelos mayores.
- Clasificación en dispositivos con recursos limitados: 25,6 M de parámetros y 0,4 GB de repo permiten desplegar en Raspberry Pi/jetson o CPU, útil para cámaras de vigilancia con clasificación básica de escenas.
- Prototipado rápido de modelos de visión: servir de baseline reproducible y de licencia permisiva (Apache-2.0) para experimentos de investigación y comparaciones de arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo cita la mejora aproximada de ~0,5 % en top-1 de la variante v1.5 frente a v1 y una pérdida de ~5 % imgs/sec según NVIDIA, pero no aporta cifras absolutas (top-1/top-5) ni resultados de MMLU, HumanEval, GSM8K u otros (no aplicables a un modelo de clasificación de imágenes).

## Requisitos de hardware

- VRAM estimada: ~0,1 GB en precisión de 32 bits para una sola imagen (25,6 M parámetros × 4 bytes ≈ 102 MB de pesos); la activación con batch moderado añade VRAM adicional. El repo completo pesa 0,4 GB.
- GPU recomendadas: cualquier GPU con ≥1 GB de VRAM para inferencia de una imagen; NVIDIA RTX 4090, A100 o H100 sobredimensionadas para esta tarea, útiles solo para lotes grandes o fine-tuning.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (incluso integradas) y en CPU, gracias a su tamaño reducido.
- Opciones de despliegue: PyTorch con `transformers` (`ResNetForImageClassification`), TensorFlow/Keras, JAX, y exportación a ONNX para servidores; también ejecutable con TorchScript. No se documenta soporte GGUF/llama.cpp (orientado a LLM).
- Latencia y throughput estimados: no disponible en la información proporcionada; la pérdida relativa de ~5 % imgs/sec (v1.5 vs v1) es la única referencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ExclusiveMoviesOfficial/resnet-50 | 25.610.152 | Imagen 224x224 | ~0,5 % top-1 mejor que ResNet-50 v1 según NVIDIA | Apache-2.0 | HF Hub (135 descargas, 0 likes) |
| microsoft/resnet-50 (fuente original) | 25.610.152 | Imagen 224x224 | Idéntico (copia byte a byte) | Apache-2.0 | HF Hub (referencia canónica) |
| ResNet-50 v1 (variante original) | 25.610.152 | Imagen 224x224 | ~0,5 % top-1 inferior a v1.5, ~5 % más rápido | Apache-2.0 (según repo) | Múltiples fuentes (NVIDIA NGC, torchvision) |
| Otras arquitecturas de clasificación (p. ej. ViT, EfficientNet) | No disponible en la información | Entrada variable | No disponible | Variable (no documentada aquí) | No documentado en esta búsqueda |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al estar preentrenado en ImageNet-1k, hereda sus sesgos de muestreo y etiquetado.
- Riesgo de alucinación: no aplica en sentido generativo, pero puede producir clasificaciones erróneas en imágenes fuera de las 1.000 clases de ImageNet-1k (toda imagen se asignará forzosamente a una de las 1.000 clases).
- Limitaciones de contexto o idioma: no maneja texto ni idiomas; solo clasificación visual cerrada de 1.000 categorías.
- Restricción de licencia: Apache-2.0 permite uso comercial, pero la licencia pertenece al publicador original; esta copia no es un respaldo oficial de Microsoft.
- Procedencia del backbone no registrada y artefacto no verificado con prueba de carga según la propia model card.
- La actualización reciente (2026-12-23) y el escaso interés (0 likes, 135 descargas) sugieren que debe preferirse la fuente canónica `microsoft/resnet-50` en producción.
- No hay garantía de soporte a largo plazo por parte del repositorio espejo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/resnet-50
- Repositorio fuente (Microsoft): https://huggingface.co/microsoft/resnet-50
- Artículo original (arXiv:1512.03385): https://arxiv.org/abs/1512.03385
- Documentación de ResNet en Transformers: https://huggingface.co/docs/transformers/main/en/model_doc/resnet
- Referencia de NVIDIA sobre ResNet-50 v1.5: https://catalog.ngc.nvidia.com/orgs/nvidia/resources/resnet_50_v1_5_for_pytorch
- Imagen de arquitectura citada en la model card: https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/resnet_architecture.png
