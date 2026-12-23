# LilBroWhoLovesToCode/Real-vs-Deepfake-Detector

## Resumen

Real-vs-Deepfake-Detector es un clasificador de imagenes basado en ResNet-101, ajustado por el usuario LilBroWhoLovesToCode sobre un conjunto de aproximadamente 10 000 imagenes reales y deepfake procedentes de un dataset publico de Kaggle. Su proposito es distinguir imagenes autenticas de imagenes manipuladas mediante tecnicas de generacion profunda (deepfakes), una tarea de creciente relevancia dada la proliferacion de contenido sintetico en redes sociales, medios y contextos de verificacion.

El modelo se distribuye como pesos de PyTorch/torchvision con una licencia MIT permisiva y un tamano de repositorio de 0,2 GB, coherente con el peso de una ResNet-101 estandar (unos 44 millones de parametros en su configuracion original). El autor reporta precisiones de test del 99,25 % y 99,75 %, aunque no se especifica a que metrica o particion corresponde cada cifra.

Es un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, sin model card detallada ni pipeline declarado. Resulta relevante como punto de partida para prototipos de deteccion de deepfakes, pero su escasa documentacion y la ausencia de evaluacion independiente exigen cautela antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-101 (red neuronal convolucional residual, torchvision) |
| Parametros totales | no disponible (ResNet-101 estandar: aproximadamente 44,5 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta declarada; el modelo procesa imagenes, no texto) |
| Licencia | MIT |
| Formato de pesos | no disponible (se infiere PyTorch/state_dict por los tags pytorch y torchvision) |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-101, una red convolucional residual de 101 capas con bloques de conexiones residuales que facilitan el entrenamiento de redes profundas. El autor indica que realizo un ajuste fino (fine-tuning) sobre un dataset de Kaggle con aproximadamente 10 000 imagenes reales y deepfake, extraido de un conjunto mayor denominado "deepfake-vs-real-20k".

No se documenta el numero de epocas, la tasa de aprendizaje, el tamano de lote, el preprocesado de imagenes ni si se congelaron capas. Tampoco se especifica si el ajuste fino se realizo sobre el backbone completo o solo sobre la cabeza de clasificacion. No hay informacion sobre tecnicas de aumento de datos, regularizacion ni validacion cruzada.

## Capacidades

- Clasificacion binaria de imagenes: distingue entre imagenes reales y deepfakes.
- Procesamiento de imagenes RGB mediante backbone convolucional ResNet-101.
- Inferencia con PyTorch y torchvision.
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agentes ni de razonamiento multi-paso.
- No dispone de capacidades multilingues (el modelo no procesa texto).
- No dispone de modo de razonamiento (thinking mode), vision generativa, audio ni generacion de texto.

## Casos de uso

- Verificacion de imagenes en redes sociales: el modelo puede clasificar imagenes subidas por usuarios para marcar posibles deepfakes antes de su difusion, aprovechando su tarea binaria de deteccion.
- Moderacion de contenido en plataformas: integrado en un pipeline de revision automatica, permite priorizar imagenes sospechosas para revision humana, reduciendo la carga manual.
- Prototipado de sistemas antifraude: en escenarios de verificacion de identidad (KYC), puede actuar como primera capa de filtrado de imagenes manipuladas, aunque requeriria validacion adicional.
- Investigacion academica en deteccion de deepfakes: sirve como linea base (baseline) de ResNet-101 para comparar con arquitecturas mas modernas o modelos especializados.
- Educacion y demostraciones: util para mostrar en cursos o talleres como se entrena un clasificador de deepfakes con torchvision y un dataset publico.
- Analisis forense preliminar: en flujos de peritaje digital, puede filtrar rapidamente grandes volumenes de imagenes y senalar candidatas a analisis forense detallado.
- Integracion en herramientas de verificacion periodistica: como componente de un sistema de fact-checking que marque imagenes potencialmente sinteticas para revision editorial.

## Benchmarks y rendimiento

El autor reporta en la model card dos cifras de precision de test: 99,25 % y 99,75 %. No se especifica a que metrica corresponden (accuracy, precision, recall, F1) ni a que particion o configuracion. No se han publicado resultados de benchmarks estandar (como MMLU, HumanEval o GSM8K, no aplicables a un clasificador de vision) ni comparativas con otros detectores de deepfakes en la informacion disponible.

| Metrica | Valor reportado | Notas |
|---|---|---|
| Precision de test | 99,25 % | Metrica y particion no especificadas |
| Precision de test | 99,75 % | Metrica y particion no especificadas |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en FP32 para una ResNet-101 con imagenes de 224x224; inferior en FP16 (unos 0,3-0,5 GB).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090). Tambien funciona en CPU con latencia aceptable para lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: PyTorch nativo, TorchServe, ONNX Runtime (tras exportacion), FastAPI con torchvision. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador convolucional.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; para una ResNet-101 en GPU consumer se esperan decenas de milisegundos por imagen en lotes pequenos.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. A modo de referencia estructural, se comparan arquitecturas de clasificacion de imagenes de proposito general, aunque ninguna esta especializada en deteccion de deepfakes:

| Modelo | Arquitectura | Parametros | Licencia | Especializacion |
|---|---|---|---|---|
| Real-vs-Deepfake-Detector | ResNet-101 | no disponible (aprox. 44,5 M) | MIT | Deteccion de deepfakes |
| ResNet-101 (torchvision) | ResNet-101 | aprox. 44,5 M | BSD-3-Clause | Clasificacion ImageNet |
| EfficientNet-B4 (torchvision) | EfficientNet | aprox. 19 M | BSD-3-Clause | Clasificacion ImageNet |
| ViT-B/16 (torchvision) | Vision Transformer | aprox. 86 M | BSD-3-Clause | Clasificacion ImageNet |

La comparativa de rendimiento especifico en deteccion de deepfakes no esta disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. El entrenamiento con un unico dataset de Kaggle puede introducir sesgos de dominio (tipo de deepfakes, resolucion, compresion, demografia de las caras).
- Riesgo de alucinacion: no aplica en sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion; las cifras del 99 % no han sido validadas de forma independiente.
- Limitaciones de contexto o idioma: el modelo solo procesa imagenes; la etiqueta de idioma "en" es informativa y no implica capacidades linguisticas.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, modificacion y redistribucion, con la obligacion de incluir el aviso de copyright.
- Caveats para produccion: documentacion muy escasa (sin hiperparametros, sin detalles de preprocesado, sin evaluacion en conjuntos externos); cero descargas y cero likes sugieren ausencia de validacion comunitaria; el modelo puede degradarse frente a deepfakes generados con tecnicas mas recientes (difusion, GANs de nueva generacion) no presentes en el dataset de entrenamiento; se recomienda validacion exhaustiva en el dominio objetivo antes de cualquier despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LilBroWhoLovesToCode/Real-vs-Deepfake-Detector
- Dataset utilizado (Kaggle): https://www.kaggle.com/datasets/prithivsakthiur/deepfake-vs-real-20k/data
