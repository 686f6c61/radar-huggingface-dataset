# finetunes/resnet18_scratch-seed_12-pets

## Resumen

`resnet18_scratch-seed_12-pets` es un modelo de clasificación de imágenes basado en la arquitectura ResNet-18 (`microsoft/resnet-18`), entrenado desde cero (inicialización aleatoria) sobre el conjunto de datos `timm/oxford-iiit-pet`, con 37 clases de razas de perros y gatos. Lo publica el usuario `finetunes` y forma parte de una serie de 20 ejecuciones (semillas 0-19) con idéntica arquitectura, datos e hiperparámetros que difieren únicamente en la semilla de entrenamiento.

El objetivo declarado del modelo no es alcanzar el mejor rendimiento posible, sino servir como pieza de un estudio de multiplicidad predictiva (predictive multiplicity): los modelos reentrenados con distinto seed sobre los mismos datos producen predicciones divergentes. Este checkpoint concreto usa la semilla 12 y obtiene una precisión de 0,631 y un macro F1 de 0,63 en el split de test.

El modelo consta de 11.205.093 parámetros, recibe imágenes de 128 px y se distribuye en formato safetensors con licencia Apache 2.0. Su valor reside en la reproducibilidad: la model card documenta versiones exactas de commits, paquetes, hardware y semilla, e incluye logits y embeddings de test como arrays NumPy para análisis posteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN residual, `microsoft/resnet-18` @ `65a5785d9156231087c481e0c7dd33a5ff6f7e3e`, config sin pesos preentrenados) |
| Parametros totales | 11.205.093 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de 128 px) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en safetensors; se pueden aplicar cuantizaciones estándar de PyTorch) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ResNet-18 es una red convolucional residual de 18 capas (17 convolucionales y 1 lineal) con bloques residuales de tipo BasicBlock. En este caso se parte únicamente de la configuración de `microsoft/resnet-18`, sin cargar pesos preentrenados: la inicialización es aleatoria. La capa final es una lineal que clasifica en 37 categorías del dataset `timm/oxford-iiit-pet` (versión `089695c834a7deb60505b7cc506672db1c31a6aa`).

El entrenamiento se realizó a 128 px de resolución durante 60 épocas, con batch 64, optimizador AdamW con learning rate 0,001 y weight decay 0,05 (no aplicado a sesgos ni normalizaciones), 10 % de warmup seguido de decaimiento coseno, gradient clipping de 1,0 y autocast en bf16. El aumento de datos consistió en RandomResizedCrop con escala [0,35, 1,0] y volteo horizontal; en evaluación, redimensionado a 146 y recorte central. No hubo selección de modelo: se publica el resultado de la última época. El entrenamiento completo duró 2,5 minutos en una NVIDIA GeForce RTX 5070 Ti. La semilla de entrenamiento (inicialización, aumento de datos, dropout y orden de datos) fue 12, con algoritmos deterministas habilitados. Junto a los pesos se incluyen `eval_logits.npy` (logits de cada ejemplo de test en orden del dataset) y `eval_embeddings.npy` (activaciones de entrada de la capa lineal final, en float16).

## Capacidades

- Clasificación de imágenes en 37 clases de razas de perros y gatos del dataset Oxford-IIIT Pet.
- Inferencia de imagen única mediante el pipeline `image-classification` de Transformers.
- Extracción de características: los embeddings de la penúltima capa (entrada de la capa lineal) se distribuyen precalculados para el split de test y pueden servir para análisis de similitud o clustering.
- Análisis de multiplicidad predictiva: al existir 20 checkpoints con la misma receta y distinta semilla, permite comparar decisiones entre modelos equivalentes usando los logits de test.
- Reproducibilidad verificable: la model card incluye hashes de commits, versiones de paquetes y detalles de hardware.
- No soporta tool calling, agentes, razonamiento multi-turno ni generación de texto: es un clasificador de imágenes.

## Casos de uso

- Investigación sobre multiplicidad predictiva y consistencia de modelos: comparar los logits de `eval_logits.npy` de este seed 12 frente a los de los otros 19 checkpoints para medir cuántos ejemplos de test cambian de etiqueta entre ejecuciones equivalentes.
- Línea base (baseline) en experimentos de clasificación de razas de mascotas: un ResNet-18 entrenado desde cero con precisión 0,631 sirve como referencia para cuantificar la ganancia de transfer learning con pesos ImageNet frente a entrenar desde cero.
- Docencia y prototipado de IA: el entrenamiento completo dura 2,5 minutos en una GPU de consumo, lo que lo hace práctico para aulas o talleres donde se demuestre el ciclo completo de entrenamiento y evaluación.
- Pruebas de determinismo y reproducibilidad en pipelines de MLOps: ejecutar de nuevo la receta y comprobar la igualdad bit a bit en el mismo modelo de GPU y pila de software (las versiones exactas de torch, transformers y CUDA están documentadas).
- Clasificación rápida de imágenes en entornos con recursos limitados: 11,2 M de parámetros y entrada de 128 px implican poca memoria y baja latencia, adecuado para demos locales o scripts exploratorios sobre fotos de mascotas.
- Análisis de características visuales: usar `eval_embeddings.npy` (float16) para estudiar la separabilidad de las 37 clases en el espacio de la penúltima capa o entrenar un clasificador lineal ligero sobre esos embeddings.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Valor | Split | Dataset |
|---|---|---|---|
| Accuracy | 0,631 | test | timm/oxford-iiit-pet (37 clases) |
| Macro F1 | 0,63 | test | timm/oxford-iiit-pet (37 clases) |

No se han publicado en la información disponible otros resultados de benchmarks ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 11,2 M de parámetros; en fp32 los pesos ocupan aproximadamente 45 MB y en fp16/bf16 unos 22 MB, por lo que la inferencia cabe cómodamente en cualquier GPU con 1-2 GB de VRAM libre.
- GPU recomendadas: cualquier GPU moderna sirve; el autor entrenó con una NVIDIA GeForce RTX 5070 Ti (2,5 minutos por ejecución completa). Para solo inferencia, también una GPU integrada o incluso CPU es viable.
- Cabe en GPU de consumo: sí, en prácticamente cualquier tarjeta de consumo actual (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en iGPU.
- Opciones de despliegue: pipeline `image-classification` de Transformers con PyTorch; exportación a ONNX o TorchScript; integración en servicios de inferencia estándar de PyTorch. No se especifican despliegues con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo CNN de visión de este tamaño).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño (17 convoluciones y 128 px de entrada) se espera una inferencia de pocos milisegundos por imagen en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / entrada | Rendimiento (test pets) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `resnet18_scratch-seed_12-pets` | 11,2 M | Clasificación de imágenes (37 clases) | Imagen 128 px | Accuracy 0,631; macro F1 0,63 | Apache 2.0 | Hugging Face |
| `microsoft/resnet-18` (ImageNet) | 11,7 M | Clasificación de imágenes (ImageNet-1k) | Imagen | No disponible en la información | Apache 2.0 | Hugging Face |
| Otros seeds de la serie `finetunes` (0-19) | 11,2 M | Clasificación de imágenes (37 clases) | Imagen 128 px | No disponible (misma receta, distinta semilla) | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de resultados comparables de otros modelos sobre `timm/oxford-iiit-pet` (por ejemplo, redes preentrenadas en ImageNet afinadas en este dataset), por lo que la comparativa cuantitativa queda limitada a las métricas declaradas para este checkpoint.

## Limitaciones y advertencias

- Entrenado desde cero con 60 épocas y sin selección de modelo: la precisión de 0,631 sobre 37 clases es baja en términos absolutos frente a lo esperable con pesos preentrenados en ImageNet, y el modelo no debe usarse en producción para reconocimiento fiable de razas.
- Sesgos del dataset: `oxford-iiit-pet` contiene 37 razas muy desbalanceadas y con predominio de imágenes de perros y gatos de calidad fotográfica; el modelo hereda esos sesgos y puede fallar en otras especies, condiciones de iluminación o razas no representadas.
- Riesgo de alucinación en sentido metafórico: un clasificador siempre asigna una de las 37 clases con cierta probabilidad, incluso a imágenes que no son mascotas; es necesario aplicar umbrales de confianza o rechazo.
- Métricas no verificadas: los valores del model-index están marcados como `verified: false`; proceden del propio autor y no han sido reproducidos de forma independiente.
- Reproducibilidad bit a bit limitada: la igualdad exacta solo se espera en el mismo modelo de GPU y pila de software documentada (CUDA 13.2, cuDNN 92801, torch 2.16.0, transformers 5.27.1).
- Licencia Apache 2.0: permite uso comercial con atribución y conservación del aviso de licencia; aun así, el bajo rendimiento desaconseja su uso en aplicaciones reales de identificación de razas.
- Entrada fija de 128 px: cualquier uso con resoluciones mayores requiere redimensionado según la receta de evaluación (resize 146, center crop), lo que reduce el detalle disponible.
- No es un modelo de lenguaje: no soporta texto, idiomas, tool calling ni agentes; los campos de idiomas y contexto no aplican.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_12-pets
- Arquitectura base: https://huggingface.co/microsoft/resnet-18
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Código de entrenamiento: carpeta `training/` del repositorio del modelo
- Paper de ResNet (Deep Residual Learning for Image Recognition): no disponible en la información proporcionada
- Otros enlaces (papers, blogs, demos): no disponibles en la información proporcionada
