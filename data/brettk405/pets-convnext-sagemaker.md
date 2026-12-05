# BrettK405/pets-convnext-sagemaker

## Resumen

El modelo `BrettK405/pets-convnext-sagemaker` es un clasificador de imagenes de razas de perros y gatos (37 clases) obtenido mediante fine-tuning de `facebook/convnext-tiny-224` sobre el dataset Oxford-IIIT Pet. Lo desarrolla el usuario BrettK405 como demostracion para una clase de computacion distribuida, empleando un trabajo de entrenamiento de Amazon SageMaker sobre una instancia ml.g6.xlarge. Es, por tanto, un modelo de proposito educativo y acotado, no un modelo de produccion general.

La arquitectura subyacente es ConvNeXt en su variante tiny a resolucion 224x224, una red convolucional pura de estilo moderno que compite con vision transformers en tareas de vision. Cuenta con 27.848.581 parametros totales y un repositorio de 0,2 GB, lo que lo situa en el rango de modelos ligeros que caben holgadamente en GPU de consumo. El entrenamiento fue de solo 5 epocas y alcanzo un 93,2 % de exactitud en validacion sobre 370 imagenes.

Su relevancia practica es limitada pero concreta: sirve como ejemplo reproducible de un pipeline de clasificacion de imagenes desplegado en SageMaker, con exportacion a ONNX y compatibilidad con transformers.js, util para quien quiera estudiar el flujo completo desde el fine-tuning hasta el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (variante tiny, 224x224) |
| Parametros totales | 27.848.581 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (el autor menciona exportacion ONNX y safetensors) |
| Idiomas soportados | no disponible |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de `facebook/convnext-tiny-224`, una red convolucional ConvNeXt con bloques residuales, normalizacion por capas y capas de convolucion depthwise, disenada para imitar el diseno de los vision transformers manteniendo la eficiencia de las CNN. La cabeza de clasificacion original se sustituyo por una de 37 clases correspondientes a las razas del dataset Oxford-IIIT Pet.

El fine-tuning se realizo durante 5 epocas sobre 1.480 imagenes de entrenamiento y 370 de validacion, con un split estratificado 80/20 del dataset Oxford-IIIT Pet (Parkhi et al., CVPR 2012). La ejecucion se llevo a cabo en un trabajo de SageMaker sobre una instancia ml.g6.xlarge, con 215 segundos facturables. No se documentan en la informacion disponible detalles sobre la funcion de perdida, el optimizador, la tasa de aprendizaje ni el uso de aumento de datos; tampoco se menciona RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de clasificacion.

## Capacidades

- Clasificacion de imagenes en 37 clases de razas de perros y gatos (12 razas felinas y 25 caninas).
- Salida de etiquetas con puntuaciones de confianza a traves del pipeline `image-classification` de transformers.
- Uso directo con la API `pipeline` de Hugging Face.
- Compatibilidad con transformers.js para inferencia en el navegador.
- Exportacion a ONNX para despliegue en entornos con runtime ONNX.
- Integracion con endpoints de SageMaker (tag `endpoints_compatible`).
- No soporta tool calling, agentes, razonamiento multi-paso, vision general mas alla de clasificacion, audio ni generacion de texto.

## Casos de uso

- Clasificacion de fotos de mascotas en aplicaciones de consumo: el modelo puede etiquetar automaticamente una imagen subida por el usuario con la raza probable, aprovechando su tamano reducido (0,2 GB) para inferencia en el navegador via transformers.js.
- Demostracion docente de pipelines MLOps: sirve como ejemplo completo de fine-tuning en SageMaker, exportacion a ONNX y despliegue en endpoint, adecuado para cursos de computacion distribuida o cloud.
- Prototipado rapido de clasificadores de imagen: al estar basado en ConvNeXt-tiny, puede reutilizarse como punto de partida para fine-tuning en otros dominios con conjuntos de datos pequenos.
- Filtrado y organizacion de galerias fotograficas: permite separar imagenes de perros y gatos por raza en herramientas de gestion de fotos, con la salvedad de que solo cubre las 37 razas del dataset.
- Benchmark de referencia para experimentos de cuantizacion y despliegue: su tamano permite comparar latencia y precision entre safetensors, ONNX y formatos cuantizados en hardware modesto.
- Validacion de integracion con SageMaker: util para verificar que un endpoint responde correctamente antes de desplegar modelos mayores, dado su bajo coste de inferencia.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Exactitud de validacion (Oxford-IIIT Pet, 370 imagenes) | 93,2 % |
| Epocas de entrenamiento | 5 |
| Imagenes de entrenamiento | 1.480 |
| Imagenes de validacion | 370 |
| Segundos facturables en SageMaker | 215 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo de clasificacion de imagenes.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32, dado el tamano de 27,8 millones de parametros (unos 111 MB en FP32) mas el overhead de activaciones.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo se entreno en una instancia ml.g6.xlarge (GPU NVIDIA L4). Tambien funciona en CPU para inferencia por lotes pequenos.
- Cabe en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU y en el navegador via transformers.js.
- Opciones de despliegue: pipeline de transformers (PyTorch), runtime ONNX, transformers.js, endpoints de SageMaker, y potencialmente llama.cpp no aplica por ser modelo de vision.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el bajo numero de parametros sugiere inferencia en decenas de milisegundos por imagen en GPU moderna, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Exactitud | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BrettK405/pets-convnext-sagemaker | 27,8 M | Clasificacion 37 razas | 93,2 % (val.) | cc-by-sa-4.0 | Hugging Face |
| facebook/convnext-tiny-224 | 28,6 M | Clasificacion ImageNet-1k | no disponible en esta ficha | cc-by-nc-4.0 (uso no comercial) | Hugging Face |
| Modelos ViT-base fine-tuned en Oxford-Pets | variable | Clasificacion 37 razas | no disponible | variable | Hugging Face |

La comparativa se limita a estos referentes porque no se dispone de datos de benchmarks de alternativas en la informacion proporcionada. Conviene senalar que el modelo base de Facebook tiene licencia cc-by-nc-4.0, mientras que este fine-tuning se publica bajo cc-by-sa-4.0, lo que puede generar ambiguedad sobre el uso comercial.

## Limitaciones y advertencias

- Modelo de proposito educativo: desarrollado para una clase, sin validacion exhaustiva ni pruebas en produccion.
- Cobertura limitada a 37 razas concretas; cualquier raza fuera de esa lista se clasificara erroneamente entre las disponibles.
- Entrenamiento corto (5 epocas) y dataset pequeno (1.480 imagenes), lo que limita la robustez ante variaciones de iluminacion, angulo, oclusion o imagenes de baja calidad.
- Riesgo de sobreajuste a las condiciones del dataset Oxford-IIIT Pet; el 93,2 % de validacion no garantiza generalizacion a fotos reales de usuarios.
- Sesgos potenciales derivados del dataset original (distribucion de razas, calidad fotografica, posible sesgo geografico o de estilo).
- Licencia cc-by-sa-4.0: permite uso comercial con atribucion y compartir igual, pero el modelo base facebook/convnext-tiny-224 tiene licencia cc-by-nc-4.0, lo que puede restringir el uso comercial del derivado. Conviene verificar la compatibilidad antes de desplegar en produccion.
- No apto para generacion de texto, razonamiento, codigo ni tareas multimodales generales.
- Sin datos publicados sobre cuantizacion, latencia o throughput, lo que dificulta planificar un despliegue a escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BrettK405/pets-convnext-sagemaker
- Modelo base: https://huggingface.co/facebook/convnext-tiny-224
- Dataset Oxford-IIIT Pet: https://www.robots.ox.ac.uk/~vgg/data/pets/
- Dataset en Hugging Face: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Paper original del dataset (Parkhi et al., CVPR 2012): https://www.robots.ox.ac.uk/~vgg/publications/2012/parkhi12a/parkhi12a.pdf
- Documentacion de ConvNeXt en transformers: https://huggingface.co/docs/transformers/model_doc/convnext
- Documentacion de transformers.js: https://huggingface.co/docs/transformers.js
