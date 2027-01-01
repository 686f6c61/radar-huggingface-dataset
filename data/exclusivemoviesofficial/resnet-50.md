# ExclusiveMoviesOfficial/resnet-50

## Resumen

`ExclusiveMoviesOfficial/resnet-50` es una recopia de los pesos de `microsoft/resnet-50`, la implementación de ResNet-50 v1.5 publicada por el equipo de Hugging Face en el Hub. ResNet-50 es una red neuronal convolucional (CNN) con bloques residuales y conexiones de salto, introducida por He et al. en 2015 en el artículo "Deep Residual Learning for Image Recognition", y preentrenada sobre ImageNet-1k a resolución 224x224 para clasificación de imágenes en 1.000 clases.

El repositorio no ha entrenado, ajustado ni evaluado nada: su model card declara que todos los archivos compartidos con el origen son idénticos byte a byte (6 archivos verificados por sha256 y por LFS object id el 2026-12-09). La única diferencia es la model card y un archivo de licencia añadido. Es, por tanto, un espejo de pesos con fines de redistribución, no un modelo nuevo.

Es relevante como referencia canónica de CNN de 25,6 millones de parámetros para clasificación de imágenes: sirve como backbone preentrenado para fine-tuning, como línea base de comparación frente a arquitecturas basadas en transformers de visión y como modelo ligero desplegable en hardware modesto. Su licencia Apache-2.0 permite uso comercial sin restricciones de atribución más allá de las condiciones habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con bloques residuales (ResNet-50 v1.5, bottleneck blocks) |
| Parametros totales | 25.610.152 |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible (solo se documentan pesos en safetensors; no se listan cuantizaciones publicadas) |
| Idiomas soportados | no aplica / no disponible (tarea de visión; no hay idiomas declarados en el Hub) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo con soporte declarado para PyTorch, TensorFlow y JAX) |

Otros datos del Hub: pipeline `image-classification`, revisión de origen `34c2154c194f829b11125337b98c8f5f9965ff19`, tamaño del repositorio 0,4 GB, 175 descargas y 1 like a fecha de la consulta.

## Arquitectura y entrenamiento

ResNet-50 v1.5 es una red convolucional profunda de 50 capas construida con bloques residuales de tipo bottleneck (1x1, 3x3, 1x1) y conexiones de salto que permiten entrenar profundidades donde las redes sin residuos degradan su precisión. La diferencia de la v1.5 frente a la v1 original está en los bloques bottleneck que hacen downsampling: la v1 aplica stride = 2 en la primera convolución 1x1, mientras que la v1.5 lo aplica en la convolución 3x3. Según Nvidia, este cambio aporta aproximadamente 0,5 % de top-1 adicional a costa de una pérdida de rendimiento de en torno al 5 % en imágenes por segundo.

El preentrenamiento se realizó sobre ImageNet-1k a resolución 224x224; la model card de origen no detalla el número de tokens, épocas, composición exacta del dataset ni si hubo fases de ajuste fino supervisado adicionales. No se documenta RLHF, DPO ni ninguna técnica de alineación, algo esperable en un clasificador de imágenes. Tampoco se recoge en la información disponible innovación técnica más allá del propio diseño residual.

Conviene señalar dos advertencias de procedencia que la propia ficha del repositorio recoge: el backbone no tiene procedencia registrada y la verificación por descarga y carga no se ha ejecutado todavía ("not yet verified"). El dataset citado, `imagenet-1k`, resuelve en el Hub a `ILSVRC/imagenet-1k`, que está *gated* y declara una licencia de tipo "other" con términos de acceso, distinta de la Apache-2.0 del modelo.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k a partir de entradas de 224x224 píxeles.
- Extracción de características visuales como backbone preentrenado para tareas posteriores (detección, segmentación, búsqueda por similitud) mediante fine-tuning.
- Producción de logits por clase y probabilidades asociadas vía `ResNetForImageClassification` en Transformers.
- Exportación y ejecución en PyTorch, TensorFlow y JAX según las etiquetas del repositorio.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento ni de capacidades de audio o vídeo documentadas.

## Casos de uso

- Línea base de clasificación de imágenes: útil para comparar el rendimiento de nuevos modelos de visión frente a una CNN clásica bien conocida, con un protocolo de evaluación sencillo (ImageNet-1k a 224x224).
- Fine-tuning para clasificación de dominio específico: ajustar las 50 capas convolucionales a conjuntos propios (defectos de fabricación, especies, documentos) cuando el volumen de datos es limitado y se parte de un backbone ya entrenado.
- Extracción de embeddings para búsqueda visual: usar la penúltima capa como vector de características para indexar un catálogo de imágenes y recuperar por similitud coseno, un patrón habitual en motores de búsqueda visual internos.
- Moderación o filtrado automático de contenido: clasificación de imágenes entrantes en categorías amplias como paso previo a revisión humana, desplegando el modelo en una GPU de gama media.
- Etiquetado asistido de grandes corpus de imágenes: preclasificar lotes para reducir el trabajo manual de anotación, aprovechando el coste de inferencia bajo de una CNN de 25,6 millones de parámetros.
- Servicio de inferencia en el borde (edge): el tamaño reducido del modelo permite ejecutarlo en dispositivos con recursos limitados o en CPU para casos de baja latencia y moderado throughput, por ejemplo en cámaras de clasificación de escenas.
- Docencia y prototipado: ejemplo de referencia para enseñar bloques residuales, normalización por lotes y el flujo completo de `AutoImageProcessor` + `ResNetForImageClassification`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de origen no incluye tabla de métricas (top-1, top-5 ni latencias) y el repositorio recopia solo afirma que los pesos son idénticos a los de `microsoft/resnet-50`; además, advierte de que no existe un registro de ejecución que respalde ninguna medición y de que no se ha indicado si las mediciones se hicieron en modo `eval()` o `train()`, lo que afecta de forma material a un modelo con normalización por lotes.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: alrededor de 100 MB para los pesos (25,6 millones de parámetros × 4 bytes) más los activaciones, holgadamente por debajo de 1 GB por imagen.
- VRAM estimada en fp16/bf16: aproximadamente 50 MB de pesos, también inferior a 1 GB incluyendo activaciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; las tarjetas de consumo como RTX 3060, RTX 4070 o RTX 4090 lo ejecutan con margen amplio, y también es viable en T4, L4, A10, A100 o H100 si se busca throughput masivo.
- Cabe en GPU de consumo y en CPU: para lotes pequeños, una CPU moderna puede servir inferencia en tiempos de milisegundos a decenas de milisegundos por imagen, sin GPU.
- Opciones de despliegue: Transformers (PyTorch/TensorFlow/JAX), exportación a ONNX y ejecución con ONNX Runtime, TorchScript o TensorRT; también puede servirse con TorchServe o con un contenedor de inferencia propio. No se documenta soporte de llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La única referencia cuantitativa es la nota de Nvidia de que la v1.5 rinde en torno a un 5 % menos de imágenes por segundo que la v1 original.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto / entrada | Licencia | Notas |
|---|---|---|---|---|---|
| ExclusiveMoviesOfficial/resnet-50 (esta recopia) | ResNet-50 v1.5, CNN | 25,6 M | imagen 224x224 | Apache-2.0 | Copia byte a byte de microsoft/resnet-50; sin verificación de carga |
| microsoft/resnet-50 | ResNet-50 v1.5, CNN | 25,6 M | imagen 224x224 | Apache-2.0 | Origen upstream de esta recopia; es el artefacto de referencia |
| ResNet-101 (Hugging Face) | ResNet-101, CNN | ~44,5 M (no disponible en la información dada) | imagen 224x224 | Apache-2.0 (no disponible en la información dada) | Mayor profundidad y coste; mejores prestaciones esperadas a cambio de más cómputo |
| ViT-base (google/vit-base-patch16-224) | Vision Transformer | ~86 M (no disponible en la información dada) | imagen 224x224 | Apache-2.0 (no disponible en la información dada) | Alternativa transformer con más parámetros y mayor coste de inferencia |

Los datos de parámetros de ResNet-101 y ViT-base son valores de referencia aproximados y no provienen de la información proporcionada; la comparativa de rendimiento numérico no está disponible.

## Limitaciones y advertencias

- Es una recopia, no un modelo entrenado por el publicador: no hay garantía de mantenimiento ni de soporte por parte de ExclusiveMoviesOfficial.
- La verificación por descarga y carga está marcada como no ejecutada ("not yet verified"); conviene comprobar los hashes contra `microsoft/resnet-50` antes de desplegarlo.
- El backbone no tiene procedencia registrada en la model card.
- El dataset de entrenamiento citado, `imagenet-1k`, resuelve a `ILSVRC/imagenet-1k`, que está *gated* y declara licencia "other" con términos de acceso; la Apache-2.0 del modelo no cubre automáticamente esos datos.
- No se documenta en qué modo (`eval()` o `train()`) se midió cualquier métrica, algo crítico en una red con normalización por lotes.
- Riesgo de sesgo y de falsos positivos heredado de ImageNet-1k: las clases son las 1.000 de la competición, con posible desequilibrio y etiquetas culturalmente sesgadas; el modelo no está pensado para decisiones sensibles sin validación adicional.
- No es un modelo de lenguaje: no genera texto, no sigue instrucciones y no tiene capacidad multilingüe ni de razonamiento simbólico.
- Calibración de probabilidades no verificada y ausencia de umbrales recomendados; en producción conviene aplicar calibración y validación sobre datos propios.
- La licencia Apache-2.0 permite uso comercial, pero exige conservar avisos de copyright y el texto de la licencia; el repositorio incluye `LICENSE-APACHE-2.0.txt` a tal efecto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/resnet-50
- Modelo de origen: https://huggingface.co/microsoft/resnet-50
- Artículo original (He et al., 2015): https://arxiv.org/abs/1512.03385
- Documentación de ResNet en Transformers: https://huggingface.co/docs/transformers/main/en/model_doc/resnet
- Dataset citado en el Hub: https://huggingface.co/datasets/ILSVRC/imagenet-1k
- Catálogo de modelos ResNet en el Hub: https://huggingface.co/models?search=resnet
- Nota de Nvidia sobre ResNet-50 v1.5: https://catalog.ngc.nvidia.com/orgs/nvidia/resources/resnet_50_v1_5_for_pytorch
- Imagen de la arquitectura referenciada en la model card: https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/resnet_architecture.png
