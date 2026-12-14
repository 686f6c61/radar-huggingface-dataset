# gatheluck/dinov3-7b-stanford-cars-probes

## Resumen

`gatheluck/dinov3-7b-stanford-cars-probes` es un modelo de visión por computador para clasificación de imágenes, publicado por el usuario gatheluck en Hugging Face. Se trata de un fine-tuning del modelo base `facebook/dinov3-vit7b16-pretrain-lvd1689m`, un Vision Transformer de aproximadamente 7.000 millones de parámetros de la familia DINOv3 de Meta, adaptado específicamente al conjunto de datos Stanford Cars.

El modelo está etiquetado como "vision-model-baselines" y su propósito declarado es servir como línea base de clasificación de imágenes sobre Stanford Cars, un dataset de 196 clases de vehículos. Su relevancia es limitada: el repositorio no presenta descargas ni interacciones, tiene un tamaño de 0,0 GB (lo que sugiere que los pesos no están realmente alojados o son meramente referenciales) y el acceso está restringido mediante gating en Hugging Face.

No se dispone de información sobre arquitectura interna detallada, datos de entrenamiento, proceso de ajuste ni resultados de evaluación en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT), derivado de `facebook/dinov3-vit7b16-pretrain-lvd1689m` |
| Parametros totales | Aproximadamente 7.000 millones (según el nombre del modelo y el modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; no disponible) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de visión; no disponible) |
| Licencia | DINOv3 (etiquetada como "other" con identificador `dinov3`) |
| Formato de pesos | No disponible (tamaño del repo: 0,0 GB) |

## Arquitectura y entrenamiento

El modelo se basa en `facebook/dinov3-vit7b16-pretrain-lvd1689m`, un Vision Transformer de la familia DINOv3 con parche de 16x16 y aproximadamente 7.000 millones de parámetros, preentrenado por Meta con el dataset LVD-1689M. Sobre esa base se ha realizado un ajuste específico (fine-tuning) para la tarea de clasificación de imágenes del dataset Stanford Cars, que contiene 196 clases de vehículos.

No se proporciona información sobre el número de tokens o imágenes de entrenamiento, la composición del dataset de ajuste, el uso de técnicas de regularización, ni detalles del procedimiento de entrenamiento (épocas, optimizador, learning rate, congelación de capas). Tampoco se documenta si se emplearon cabezas de clasificación lineales tipo probe o un ajuste completo del backbone.

## Capacidades

- Clasificación de imágenes en 196 clases de vehículos (Stanford Cars).
- Extracción de características visuales mediante el backbone DINOv3 ViT-7B.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe (es un modelo de visión).
- No se documentan capacidades especiales adicionales (visión generativa, audio, modo thinking, etc.).

## Casos de uso

- Clasificación de vehículos en catálogos de automoción: el modelo puede asignar una imagen de un coche a una de las 196 clases de Stanford Cars, útil para etiquetado automático de inventarios o bases de datos de vehículos.
- Línea base de investigación en visión: sirve como referencia para comparar métodos de clasificación fina de vehículos frente a otros backbones ViT o CNN.
- Evaluación de técnicas de fine-tuning: al derivar de un backbone DINOv3 de 7B, permite estudiar el efecto de probes lineales o ajustes completos sobre un dataset estándar.
- Filtrado y moderación de contenido visual en marketplaces: detección de la categoría de vehículo en anuncios para validar que la imagen corresponde a la categoría declarada.
- Sistemas de búsqueda visual por similitud: las representaciones del backbone pueden usarse para recuperar imágenes de coches similares en un índice vectorial.
- Análisis de flotas o aseguradoras: clasificación automática de vehículos a partir de fotografías para siniestros o inventario, siempre que la categoría coincida con las 196 clases de Stanford Cars.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia general, un ViT de 7B en precisión completa requiere del orden de decenas de GB de VRAM, y en cuantización de 8 o 4 bits se reduce sustancialmente, pero no se confirman datos concretos para este modelo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se documentan integraciones con vLLM, llama.cpp, Ollama, TGI ni similares; al ser un modelo de visión, las opciones habituales serían frameworks de inferencia de transformers).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de rendimiento ni de modelos comparables en la información recibida.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar el modelo.
- Tamaño del repositorio de 0,0 GB: no está claro que los pesos estén realmente disponibles; podría tratarse de un repositorio vacío o referencial.
- Licencia DINOv3 (etiquetada como "other"): es necesario revisar los términos específicos de la licencia DINOv3 antes de cualquier uso comercial.
- Dominio muy restringido: el modelo está ajustado exclusivamente a 196 clases de vehículos de Stanford Cars; no generaliza a otras categorías visuales.
- Sin métricas publicadas: no hay evidencia de precisión, recall ni comparativas frente a alternativas.
- Sin documentación de sesgos: no se describe el sesgo del dataset Stanford Cars ni del preentrenamiento LVD-1689M.
- Riesgo de alucinación en clasificación: como todo clasificador, puede asignar una clase incorrecta con alta confianza cuando la imagen está fuera de distribución.
- Sin información sobre cuantización ni formatos de pesos: dificulta planificar el despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/dinov3-7b-stanford-cars-probes
- Modelo base: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m
