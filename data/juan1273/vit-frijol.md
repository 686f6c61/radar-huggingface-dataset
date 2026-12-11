# Juan1273/vit-frijol

## Resumen

`Juan1273/vit-frijol` es un modelo de clasificación de imágenes desarrollado por el usuario Juan1273 que identifica tres estados en hojas de fríjol: hoja sana, mancha angular (angular leaf spot) y roya (bean rust). Se trata de un ajuste fino mediante transfer learning del modelo `google/vit-base-patch16-224-in21k`, un Vision Transformer preentrenado por Google, adaptado a la tarea agronómica concreta de diagnóstico foliar en cultivos de fríjol.

El modelo emplea la arquitectura Vision Transformer estándar con parches de 16x16 píxeles y resolución de entrada de 224x224. Cuenta con 85,8 millones de parámetros totales y un tamaño de repositorio de 0,3 GB. Es un modelo de propósito muy específico, orientado a la clasificación de tres clases cerradas, y no soporta generación de texto, razonamiento ni capacidades multimodales más allá de la clasificación de imágenes.

Su relevancia es acotada: se trata de un experimento de transfer learning reproducible, entrenado en apenas 52 segundos sobre una GPU Tesla T4 en Google Colab, con un conjunto de datos público pequeño (1.295 imágenes). Resulta útil como ejemplo de ajuste fino de ViT para tareas de visión aplicada a agricultura, pero no está pensado para uso en producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT), parches 16x16, resolución 224x224 |
| Parametros totales | 85.800.963 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificación de imágenes, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer (ViT) de tipo base, derivado de `google/vit-base-patch16-224-in21k`. La arquitectura divide la imagen de entrada en parches de 16x16 píxeles, los proyecta a una secuencia de embeddings y aplica capas de auto-atención para extraer características visuales. La cabeza de clasificación original se sustituye por una nueva de tres clases: `angular_leaf_spot`, `bean_rust` y `healthy`.

El entrenamiento consistió en un ajuste fino con transfer learning sobre el dataset público `AI-Lab-Makerere/beans`, compuesto por 1.295 imágenes (1.034 de entrenamiento, 133 de validación y 128 de prueba). Se emplearon 3 épocas, batch size de 16, learning rate de 0,0002, precisión FP16 y el optimizador por defecto de Trainer. El preprocesado convierte las imágenes a RGB y aplica el procesador del modelo base. El entrenamiento completo duró aproximadamente 52 segundos en una Tesla T4. No se documenta uso de RLHF, DPO ni técnicas de aumento de datos o regularización adicionales.

## Capacidades

- Clasificación de imágenes de hojas de fríjol en tres categorías cerradas: hoja sana, mancha angular y roya.
- Extracción de características visuales mediante atención (ViT), aprovechando el preentrenamiento en ImageNet-21k del modelo base.
- Inferencia directa a través del pipeline `image-classification` de Transformers.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo de razonamiento (thinking), visión general, audio ni otras capacidades especiales más allá de la clasificación de imágenes.
- No genera texto descriptivo ni informes: únicamente devuelve etiquetas y puntuaciones de probabilidad.

## Casos de uso

- Diagnóstico asistido en campo: un técnico agrícola fotografía una hoja de fríjol y el modelo devuelve la categoría probable, sirviendo como primera criba antes de la inspección humana.
- Triaje en aplicaciones móviles agrícolas: integrado en una app que envía la imagen al endpoint del modelo y muestra al agricultor la clase detectada con su probabilidad.
- Filtrado de imágenes en bases de datos agrícolas: clasificación automática de lotes de fotografías de hojas para organizar archivos por estado fitosanitario.
- Material educativo y demostraciones: ejemplo reproducible de transfer learning con ViT para cursos de visión por computador o machine learning aplicado.
- Investigación preliminar en fitopatología: generación de etiquetas iniciales sobre imágenes de fríjol para su posterior revisión por especialistas.
- Prototipado de sistemas de alerta temprana: combinado con captura periódica de imágenes, puede señalar la presencia de roya o mancha angular en parcelas experimentales, siempre con validación humana.
- Benchmark de pipelines de clasificación: útil como referencia para comparar configuraciones de preprocesado, cuantización o despliegue en tareas de visión de dominio específico.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el conjunto de prueba de 128 imágenes del dataset `AI-Lab-Makerere/beans`:

| Conjunto | Metrica | Valor |
|---|---|---|
| Validación (época 1) | Exactitud | 98,50 % |
| Validación (época 1) | Loss | 0,076882 |
| Validación (época 2) | Exactitud | 97,74 % |
| Validación (época 2) | Loss | 0,062945 |
| Validación (época 3) | Exactitud | 98,50 % |
| Validación (época 3) | Loss | 0,036485 |
| Prueba | Exactitud | 98,44 % |
| Prueba | Loss | 0,073626 |

No se han publicado comparaciones con otros modelos ni resultados en benchmarks estándar (MMLU, HumanEval, GSM8K u otros), ya que no aplican a esta tarea de clasificación de imágenes.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,4-0,8 GB en FP32 para un único lote pequeño; en FP16 aproximadamente la mitad. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entrenó en una NVIDIA Tesla T4. Funciona también en CPU para inferencia puntual.
- Cabe en GPU consumer: sí, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: pipeline de Transformers, TorchServe, ONNX Runtime, endpoints de Hugging Face (el modelo tiene la etiqueta `endpoints_compatible`) y exportación a otros runtimes de inferencia.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamaño del modelo (85,8 M de parámetros) se espera una latencia de decenas de milisegundos por imagen en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Juan1273/vit-frijol | 85,8 M | Clasificación de 3 clases en hojas de fríjol | Imagen 224x224 | no disponible | Hugging Face |
| google/vit-base-patch16-224-in21k | 85,8 M | Clasificación de imágenes genérica (ImageNet-21k) | Imagen 224x224 | Apache 2.0 (modelo base de Google) | Hugging Face |
| Modelos ViT ajustados al dataset beans (otros autores) | ~85,8 M | Clasificación de 3 clases en hojas de fríjol | Imagen 224x224 | variable | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada. El modelo base de Google sirve como referencia arquitectónica, pero su licencia y la del ajuste fino deben verificarse por separado, ya que la licencia de `Juan1273/vit-frijol` no está declarada.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrenó con un conjunto pequeño y específico de imágenes; puede fallar ante condiciones de iluminación, fondo, calidad o variedades de fríjol distintas a las del dataset original.
- Riesgo de alucinación: en clasificación, el equivalente es la asignación errónea de una clase con alta confianza; una predicción incorrecta podría llevar a interpretar mal el estado de una planta.
- Limitaciones de contexto o idioma: solo reconoce tres categorías (`angular_leaf_spot`, `bean_rust`, `healthy`); no identifica otras enfermedades ni estados. No procesa texto ni admite instrucciones en lenguaje natural.
- Restricciones de licencia: la licencia no está declarada en la información disponible, por lo que el uso comercial no está garantizado y debe consultarse con el autor.
- Caveats para producción: el autor recomienda usar fotografías claras, revisar los resultados y complementar con la evaluación de un especialista agrícola. No debe sustituir un diagnóstico profesional. El modelo tiene 0 descargas y 0 likes, sin validación externa conocida.
- El conjunto de prueba es muy reducido (128 imágenes), por lo que la exactitud del 98,44 % debe interpretarse con cautela y no extrapolarse a dominios distintos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Juan1273/vit-frijol
- Dataset AI-Lab-Makerere/beans: https://huggingface.co/datasets/AI-Lab-Makerere/beans
- Modelo base google/vit-base-patch16-224-in21k: https://huggingface.co/google/vit-base-patch16-224-in21k
