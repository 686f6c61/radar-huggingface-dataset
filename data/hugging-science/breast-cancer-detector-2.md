# hugging-science/breast-cancer-detector-2

## Resumen

Breast-cancer-detector-2 es un modelo de clasificación de imágenes medicas basado en Vision Transformer (ViT), desarrollado originalmente por el autor Parveshiiii y donado a la organizacion hugging-science para impulsar la investigacion abierta en IA medica. El modelo clasifica imagenes de ecografia mamaria en tres categorias: benigno, maligno y normal, actuando como herramienta de apoyo al diagnostico para radiologos y oncologos.

Tecnicamente se trata de un fine-tuning de google/vit-base-patch16-224-in21k, un ViT base con parches de 16x16 y resolucion de entrada de 224x224 pixeles, preentrenado en ImageNet-21k. El checkpoint resultante tiene 85,8 millones de parametros y un tamano de repositorio de 0,7 GB en formato safetensors. Su relevancia actual radica en la escasez de modelos medicos abiertos con licencia permisiva (Apache 2.0) y en la documentacion relativamente detallada de su proceso de entrenamiento y evaluacion externa.

El modelo esta pensado exclusivamente como herramienta asistencial: el propio autor insiste en que no sustituye el criterio clinico profesional y que debe usarse siempre junto a la revision de un especialista. No soporta otras modalidades de imagen (mamografia, MRI, CT) ni imagenes con anotaciones, calibradores o artefactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base, patch 16, resolucion 224x224) |
| Parametros totales | 85.800.963 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (clasificacion de imagen, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer base con parches de 16x16 sobre imagenes de 224x224 pixeles, derivado de google/vit-base-patch16-224-in21k mediante fine-tuning sobre un dataset de ecografias mamarias. La cabeza de clasificacion se reconfigura para tres clases (benigno, maligno, normal). El entrenamiento se realizo durante 12 epocas sobre aproximadamente 1.500 muestras del dataset gymprathap/Breast-Cancer-Ultrasound-Images-Dataset, que contiene alrededor de 1.578 imagenes PNG de ecografias mamarias de mujeres de entre 25 y 75 anos.

Como innovacion destacable, se anadio un 20% de ruido a los datos de entrenamiento para mejorar la generalizacion y la robustez frente a variaciones en la calidad y las condiciones de adquisicion de las imagenes. El modelo converge de forma estable: la perdida de validacion baja de 0,6462 en la epoca 1 a 0,2248 en la epoca 12, alcanzando una precision de validacion del 94,46%. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, algo esperable en un modelo de clasificacion de imagen.

## Capacidades

- Clasificacion de imagenes de ecografia mamaria en tres clases: benigno (0), maligno (1) y normal (2).
- Deteccion de hallazgos sospechosos o cancerosos con precision del 94,26% y sensibilidad del 93,81% para la clase maligna en evaluacion externa.
- Generalizacion a datos no vistos: 96,12% de precision en un dataset externo de 647 imagenes (as-cle-bert/breastcanc-ultrasound-class).
- Robustez frente a variaciones de calidad de imagen gracias al aumento de datos con ruido al 20%.
- Capacidad de segunda opinion rapida en flujos de cribado y diagnostico.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No soporta modalidades distintas de la ecografia (mamografia, MRI, CT) ni imagenes con anotaciones o artefactos.

## Casos de uso

- Apoyo al cribado de cancer de mama: el modelo clasifica ecografias en benigno, maligno o normal, permitiendo priorizar casos sospechosos en la cola de revision de un servicio de radiologia y reducir el tiempo hasta el diagnostico.
- Segunda opinion automatizada: un radiologo puede contrastar su lectura con la prediccion del modelo; la sensibilidad del 93,81% para la clase maligna en datos externos lo hace util como verificacion adicional en casos ambiguos.
- Investigacion en IA medica: al tener licencia Apache 2.0 y pesos en safetensors, sirve como punto de partida para fine-tuning sobre datasets propios o para experimentos de comparacion de arquitecturas ViT en imagen medica.
- Integracion en demos web y prototipos: el modelo se puede desplegar con Gradio o Streamlit y la Inference API de Hugging Face, como demuestra la demo publica del autor, para validar flujos de producto sanitario antes de invertir en infraestructura.
- Formacion y docencia: util en entornos academicos para ilustrar pipelines de clasificacion de imagen medica, aumento de datos con ruido y evaluacion con metricas de sensibilidad y especificidad.
- Triaje en entornos con escasez de especialistas: en contextos donde el acceso a radiologos es limitado, el modelo puede actuar como filtro preliminar que marque imagenes para revision prioritaria, siempre con supervision clinica.
- Analisis de cohortes retrospectivas: procesar lotes de ecografias historicas para etiquetar automaticamente y facilitar estudios epidemiologicos o de seguimiento.

## Benchmarks y rendimiento

Resultados de validacion interna durante el entrenamiento (12 epocas):

| Epoca | Perdida entrenamiento | Perdida validacion | Precision |
|---|---|---|---|
| 1 | 0,8091 | 0,6462 | 81,27% |
| 4 | 0,5662 | 0,3808 | 87,07% |
| 8 | 0,3428 | 0,2442 | 94,46% |
| 12 | 0,2707 | 0,2248 | 94,46% |

Evaluacion externa sobre as-cle-bert/breastcanc-ultrasound-class (647 imagenes, solo clases benigno y maligno; 3 predicciones "normal" excluidas, 0,46%):

| Metrica | Valor |
|---|---|
| Precision (accuracy) | 96,12% |
| Precision (clase maligna) | 94,26% |
| Sensibilidad / recall (clase maligna) | 93,81% |
| F1-score (clase maligna) | no disponible (truncado en la model card) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) por tratarse de un modelo de vision medica. No se dispone de comparacion con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en fp32 para los 85,8 millones de parametros, mas el overhead de activaciones; en la practica cabe en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo es tan pequeno que no aprovecha GPUs de gama alta.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas de los ultimos anos, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: PyTorch nativo, Hugging Face Transformers (pipeline image-classification), Hugging Face Inference API, ONNX Runtime, TorchScript. No se documenta soporte especifico para vLLM, llama.cpp u Ollama, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; dado el tamano del modelo, se espera latencia de milisegundos por imagen en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hugging-science/breast-cancer-detector-2 | 85,8 M | Clasificacion ecografia mamaria (3 clases) | Imagen 224x224 | Apache 2.0 | Hugging Face |
| Parveshiiii/breast-cancer-detector | no disponible | Clasificacion ecografia mamaria | Imagen 224x224 | no disponible | Hugging Face |
| google/vit-base-patch16-224-in21k | 86 M | Clasificacion de imagen generica (ImageNet-21k) | Imagen 224x224 | Apache 2.0 | Hugging Face |

El modelo base Parveshiiii/breast-cancer-detector es el predecesor directo del checkpoint donado; la model card indica que este ultimo es una nueva version (new_version: hugging-science/Breast-Cancer-Detector-v2). No se dispone de datos de rendimiento del predecesor para comparar. Frente al ViT base original de Google, la diferencia es la especializacion en imagen medica y la cabeza de tres clases, a costa de perder generalidad fuera del dominio de ecografia mamaria.

## Limitaciones y advertencias

- No es un dispositivo medico ni sustituye el diagnostico profesional: el autor insiste en usarlo solo como herramienta asistencial junto a un radiologo o clinico cualificado.
- Riesgo de alucinacion y falsos negativos: aunque la sensibilidad para maligno es del 93,81% en evaluacion externa, existe un porcentaje de casos malignos no detectados que en un contexto clinico real es inaceptable sin revision humana.
- Sesgos de dataset: entrenado con aproximadamente 1.500 imagenes de mujeres de 25 a 75 anos de un unico dataset; puede no generalizar a otras poblaciones, equipos de ecografia o protocolos de adquisicion.
- Fuera de alcance: no debe usarse con mamografia, MRI, CT ni otras modalidades; tampoco con imagenes que contengan texto, anotaciones, calibradores o artefactos.
- Limitacion de clases: el dataset externo de evaluacion solo tenia dos clases, por lo que las metricas de la clase "normal" no estan validadas externamente.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad regulatoria (marcado CE, FDA) recae en quien despliegue el modelo en un producto sanitario.
- No dispone de soporte multilingue ni de texto: es exclusivamente un clasificador de imagen.
- Documentacion incompleta: el F1-score de la clase maligna aparece truncado en la model card y no se detallan hiperparametros de entrenamiento, optimizador ni estrategia de validacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hugging-science/breast-cancer-detector-2
- Modelo base en Hugging Face: https://huggingface.co/Parveshiiii/breast-cancer-detector
- Modelo original de Google: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset de entrenamiento: https://huggingface.co/datasets/gymprathap/Breast-Cancer-Ultrasound-Images-Dataset
- Dataset de evaluacion externa: https://huggingface.co/datasets/as-cle-bert/breastcanc-ultrasound-class
- Blog del autor: https://parveshiiii.github.io/blogs/breast-cancer-detector/
- Demo en vivo: https://huggingface.co/spaces/Parveshiiii/breast-cancer-detection
