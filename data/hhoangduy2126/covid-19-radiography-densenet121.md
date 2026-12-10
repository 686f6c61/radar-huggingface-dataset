# hhoangduy2126/covid-19-radiography-densenet121

## Resumen

El modelo `covid-19-radiography-densenet121` es un clasificador de imágenes de radiografía de tórax desarrollado por el usuario hhoangduy2126 en el marco de la asignatura de Inteligencia Artificial (INT3401) de la Universidad de Tecnología de Hanói (VNU-UET). Se trata de un fine-tune de DenseNet-121, una red convolucional clásica de torchvision, adaptada para clasificar radiografías de tórax en cuatro categorías: COVID-19, opacidad pulmonar no COVID, pulmón normal y neumonía viral. El modelo resuelve una tarea de clasificación de imágenes médicas de cuatro clases sobre el dataset público COVID-19 Radiography Database.

Con 7.041.604 parámetros totales y un peso de repositorio de 0,1 GB, es un modelo compacto y ligero, orientado a inferencia rápida incluso en CPU. Se distribuye en formatos safetensors (PyTorch) y ONNX (opset 17, con batch dinámico), lo que facilita su despliegue tanto en servidores como en navegador. La licencia Apache 2.0 permite uso comercial, aunque el autor restringe explícitamente el propósito a fines académicos y de investigación, sin validez diagnóstica clínica.

Su relevancia actual es limitada pero concreta: sirve como referencia reproducible para pipelines de clasificación de imágenes médicas, como ejemplo de fine-tuning en dos fases con AMP y balanceo de clases, y como base para demos web de inferencia ONNX. No es un modelo de lenguaje ni un sistema multimodal general; es un clasificador de visión especializado y acotado a una única tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (torchvision), red convolucional densamente conectada |
| Parametros totales | 7.041.604 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224 × 224 × 3) |
| Tipos de cuantizacion | no disponible (solo pesos FP32 en safetensors y ONNX; el autor no publica variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de imagen, sin capacidades de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) y ONNX (opset 17, batch dinámico) |

## Arquitectura y entrenamiento

DenseNet-121 es una red convolucional con conexiones densas entre bloques: cada capa recibe como entrada las salidas de todas las capas anteriores del mismo bloque, lo que favorece la reutilización de características y reduce el número de parámetros frente a arquitecturas más profundas. El modelo base procede de torchvision y se ha sustituido la capa clasificadora final por una `nn.Linear` de 4 salidas. La entrada son imágenes RGB de 224 × 224 normalizadas con la media y desviación estándar de ImageNet.

El entrenamiento se realizó en dos fases sobre el dataset COVID-19 Radiography Database. En la primera, se congeló el backbone durante 2 épocas y solo se entrenó la cabeza clasificadora con `lr = 0.001`. En la segunda, se descongeló toda la red y se entrenó hasta 8 épocas con `lr = 0.0001`, programador `CosineAnnealingLR` y parada temprana con `patience = 3`. Se usó batch size de 32, precisión mixta FP16 AMP, `label_smoothing = 0.05` y pesos de clase para compensar el desbalance entre categorías (por ejemplo, 201 muestras de neumonía viral frente a 1529 de pulmón normal). No se documenta el número total de tokens ni composición del dataset más allá de la referencia al repositorio de Kaggle, ni se menciona RLHF, DPO ni técnicas de alineación, que no aplican a este tipo de modelo.

## Capacidades

- Clasificación de radiografías de tórax en cuatro clases: COVID, Lung_Opacity, Normal y Viral Pneumonia.
- Inferencia sobre imágenes RGB de 224 × 224 con normalización ImageNet.
- Exportación a ONNX con batch dinámico, lo que permite procesar lotes de tamaño variable.
- Ejecución en CPU mediante ONNX Runtime y en navegador a través de demos web estáticas.
- Explicabilidad mediante Grad-CAM, con mapas de calor publicados en la model card.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, capacidades multilingües ni modos de pensamiento.
- No soporta visión general más allá de la clasificación de radiografías de tórax en las cuatro clases entrenadas.

## Casos de uso

- Triaje preliminar en entornos de investigación: el modelo puede preclasificar radiografías de tórax en las cuatro categorías con una accuracy de test del 96,21 %, sirviendo como filtro inicial en estudios retrospectivos, nunca como diagnóstico.
- Docencia y demostración de pipelines de visión médica: su tamaño reducido (7 millones de parámetros) y su licencia Apache 2.0 lo hacen idóneo para prácticas universitarias de fine-tuning, evaluación con métricas por clase y visualización con Grad-CAM.
- Despliegue web de bajo coste: al exportarse a ONNX con batch dinámico, puede ejecutarse en el navegador o en una CPU sin GPU, lo que permite demos interactivas de clasificación de imágenes sin infraestructura dedicada.
- Benchmark de referencia para comparativas de arquitecturas: sirve como línea base reproducible (DenseNet-121 con dos fases de entrenamiento y AMP) frente a otras CNN o transformers de visión en la misma tarea.
- Integración en pipelines de preprocesado por lotes: con ONNX Runtime y batch dinámico se puede procesar un conjunto de radiografías en un solo paso, etiquetando cada imagen para su revisión posterior por un especialista.
- Investigación sobre desbalance de clases: el uso de pesos de clase y label smoothing documentado permite estudiar el efecto de estas técnicas en clases minoritarias como Viral Pneumonia (201 muestras), con métricas por clase ya publicadas.

## Benchmarks y rendimiento

Los datos de evaluación publicados en la model card son los siguientes, medidos sobre un conjunto de test de 3.167 imágenes:

| Metrica | Valor |
|---|---|
| Validation Macro-F1 (mejor) | 0,9600 |
| Test Accuracy | 0,9621 (96,21 %) |
| Test Macro-F1 | 0,9711 |

| Clase | Precision | Recall | F1-Score | Support |
|---|---|---|---|---|
| COVID | 0,9870 | 0,9907 | 0,9888 | 535 |
| Lung_Opacity | 0,9489 | 0,9268 | 0,9377 | 902 |
| Normal | 0,9567 | 0,9686 | 0,9626 | 1529 |
| Viral Pneumonia | 0,9950 | 0,9950 | 0,9950 | 201 |

No se han publicado comparaciones con otros modelos en la información disponible. Los resultados corresponden exclusivamente al conjunto de test del dataset COVID-19 Radiography Database y no deben extrapolarse a otras poblaciones o equipos de rayos X.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32; el modelo completo ocupa aproximadamente 28 MB en safetensors (7 millones de parámetros × 4 bytes), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM, incluidas GTX 1050, RTX 2060, RTX 3060, RTX 4090, A100 o H100; el modelo no aprovecha la capacidad de GPUs de gama alta por su reducido tamaño.
- Cabe en cualquier GPU consumer e incluso en CPU: la inferencia en CPU con ONNX Runtime es viable para imágenes individuales o lotes pequeños.
- Opciones de despliegue: PyTorch con safetensors, ONNX Runtime (CPU o GPU), y demos web estáticas con ONNX; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de visión de este tipo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos por imagen en GPU y de decenas de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia cualitativa, se puede comparar con otras arquitecturas de clasificación de imágenes médicas, pero sin cifras verificadas no es posible establecer una comparativa rigurosa:

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| covid-19-radiography-densenet121 | 7.041.604 | 224 × 224 × 3 | Apache 2.0 | Hugging Face |
| Otras CNN de clasificación de radiografías | no disponible | no disponible | no disponible | no disponible |
| Vision transformers para imagen médica | no disponible | no disponible | no disponible | no disponible |

No disponible para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Modelo con fines exclusivamente académicos y de investigación; el autor indica explícitamente que las predicciones son de referencia y no sustituyen el diagnóstico clínico de un especialista.
- Entrenado sobre un único dataset público (COVID-19 Radiography Database); puede no generalizar a otras poblaciones, equipos de rayos X o protocolos de adquisición.
- Riesgo de sesgo por desbalance de clases: la clase Viral Pneumonia solo tiene 201 muestras en test frente a 1529 de Normal, lo que puede inflar métricas en clases minoritarias.
- Confusión documentada entre Lung_Opacity y Normal (F1 de 0,9377 y 0,9626 respectivamente), debido a la dificultad de separar opacidades leves del fondo pulmonar normal.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes, y no tiene capacidades multilingües.
- Licencia Apache 2.0 permite uso comercial, pero el contexto académico y la ausencia de validación clínica desaconsejan cualquier aplicación médica real sin supervisión profesional y aprobación regulatoria.
- No se publican variantes cuantizadas ni datos de latencia o throughput, lo que limita la planificación de despliegues en producción.
- El repositorio tiene 44 descargas y 0 likes, sin validación independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hhoangduy2126/covid-19-radiography-densenet121
- Dataset COVID-19 Radiography Database en Kaggle: https://www.kaggle.com/datasets/tawsifurrahman/covid19-radiography-database
- Referencia de DenseNet-121 en torchvision: https://pytorch.org/vision/stable/models/densenet.html
- Documentación de ONNX Runtime: https://onnxruntime.ai/
- Documentación de safetensors: https://huggingface.co/docs/safetensors
