# Johnyquest7/resnet18-tn5000-thyroid-nodule-classifier

## Resumen

El modelo `Johnyquest7/resnet18-tn5000-thyroid-nodule-classifier` es un clasificador binario de imagenes de ecografia tiroidea desarrollado por el usuario Johnyquest7, pensado para distinguir nodulos tiroideos benignos de malignos. Se basa en una ResNet-18 preentrenada en ImageNet y ajustada sobre imagenes recortadas de 224x224 pixeles procedentes del conjunto de datos TN5000.

El modelo no es un modelo de lenguaje, sino un clasificador de vision por computador de proposito especifico. Su relevancia radica en que ofrece un punto de partida reproducible y ligero (ResNet-18, unos 11,7 millones de parametros) para tareas de apoyo al diagnostico en imagen medica, con un protocolo de entrenamiento documentado y metricas de evaluacion sobre un conjunto de test independiente.

La ficha refleja que se trata de un modelo pequeno, con licencia CC-BY-4.0, orientado a investigacion y prototipado, y con resultados publicados en AUC-ROC de 0,9332 sobre 1.000 imagenes de test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (red neuronal convolucional residual), preentrenada en ImageNet |
| Parametros totales | Aproximadamente 11,7 millones (ResNet-18 estandar con capa final de 1 salida) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de imagen 224x224 RGB) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de imagen, sin componente de texto) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `pytorch_model.bin` (PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-18 estandar de torchvision, con la capa totalmente conectada final sustituida por una capa lineal de una sola salida (`torch.nn.Linear(model.fc.in_features, 1)`), lo que produce una probabilidad de malignidad tras aplicar sigmoide. La entrada son imagenes de ecografia tiroidea recortadas y redimensionadas a 224x224 pixeles en RGB, normalizadas con la media y desviacion estandar de ImageNet.

El entrenamiento se documento en dos fases. En la fase 1 se entreno sobre el split de entrenamiento (3.500 imagenes) con parada temprana segun el AUC de validacion, obteniendo la mejor epoca en la epoca 2 con un AUC de validacion de 0,9684; el umbral de decision (0,681) se selecciono sobre validacion mediante el indice de Youden. En la fase 2 se reentreno desde cero sobre la union de entrenamiento y validacion (4.000 imagenes) durante 2 epocas. La evaluacion final se realizo sobre el split de test no tocado (1.000 imagenes). Se emplearon pesos preentrenados de ImageNet, muestreo aleatorio ponderado para compensar el desequilibrio de clases (aproximadamente 70 % malignos), aumento de datos con volteos, rotacion y cambios de brillo y contraste, optimizador AdamW con programacion coseno y precision mixta.

## Capacidades

- Clasificacion binaria de imagenes de ecografia tiroidea en benigno o maligno.
- Salida de una probabilidad continua de malignidad (sigmoide) y umbral de decision calibrado en 0,681.
- Procesamiento de imagenes RGB de 224x224 pixeles.
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues.
- No dispone de modo de razonamiento (etiquetas think) ni de capacidades de vision generalista mas alla de la clasificacion entrenada.

## Casos de uso

- Apoyo a la triaje de nodulos tiroideos en investigacion: el modelo puede asignar una probabilidad de malignidad a cada recorte de ecografia para priorizar la revision por parte de un especialista, gracias a su sensibilidad del 83,17 % y especificidad del 86,25 % en el conjunto de test.
- Prototipado de pipelines de imagen medica: al ser una ResNet-18 ligera y con pesos en formato PyTorch, se integra facilmente en scripts de investigacion para validar la viabilidad de un flujo de clasificacion antes de escalar a modelos mayores.
- Generacion de conjuntos de datos etiquetados de forma asistida: el modelo puede usarse para preetiquetar grandes volumenes de recortes de ecografia y reducir el coste de anotacion manual, revisando posteriormente las predicciones con umbral ajustado.
- Educacion y demostracion de tecnicas de aprendizaje profundo en imagen medica: el protocolo documentado (dos fases, umbral por indice de Youden, aumento de datos, precision mixta) sirve como ejemplo reproducible para cursos y talleres.
- Comparacion de arquitecturas en investigacion: el modelo actua como linea base ligera frente a arquitecturas mas grandes o modelos especializados en imagen medica, permitiendo medir la ganancia de rendimiento frente al coste computacional.
- Despliegue en entornos con recursos limitados: al requerir poca memoria y ser una CNN pequena, puede ejecutarse en CPU o en GPU de gama baja para pruebas de concepto en consultas o laboratorios con infraestructura modesta.

## Benchmarks y rendimiento

Resultados en el conjunto de test (n = 1.000; 269 benignos y 731 malignos), con umbral 0,681:

| Metrica | Valor |
|---|---:|
| AUC-ROC | 0,9332 |
| Sensibilidad (Recall) | 0,8317 |
| Especificidad | 0,8625 |
| VPP (Precision) | 0,9426 |
| VPN | 0,6535 |

Matriz de confusion con umbral 0,681: TP = 608, FP = 37, TN = 232, FN = 123.

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (modelo de aproximadamente 11,7 millones de parametros, unos 45 MB en float32); en la practica, el consumo depende del tamano de lote y del framework.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Funciona en RTX 4090, RTX 3090, RTX 2080, T4 y similares.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: PyTorch nativo (como muestra el ejemplo de la model card), TorchScript, ONNX Runtime, o exportacion a TensorRT. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imagen.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ResNet-18 TN5000 (este modelo) | Aproximadamente 11,7 M | Imagen 224x224 RGB | AUC-ROC 0,9332 en test (n=1.000) | CC-BY-4.0 | Hugging Face |
| ResNet-50 (ImageNet) | Aproximadamente 25,6 M | Imagen 224x224 RGB | No disponible para esta tarea | Licencia de torchvision | torchvision |
| Modelos especializados en imagen medica (p. ej. arquitecturas tipo EfficientNet o ViT medicos) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos publicados frente a alternativas especificas para clasificacion de nodulos tiroideos en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: no aplica en sentido generativo, pero el modelo puede producir falsos negativos (123 casos en test) y falsos positivos (37 casos), con un VPN de 0,6535 que indica una capacidad limitada para descartar malignidad con confianza.
- Sesgos conocidos: el conjunto de entrenamiento presenta un desequilibrio de aproximadamente 70 % malignos, compensado con muestreo ponderado, pero puede afectar a la calibracion en poblaciones con prevalencia distinta.
- Limitaciones de contexto o idioma: no aplica; el modelo solo procesa imagenes de 224x224 RGB y no acepta texto.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion, pero no se documentan garantias ni validacion clinica.
- Caveat para produccion: el modelo no ha sido validado clinicamente ni regulado como dispositivo medico; no debe usarse para decisiones diagnosticas sin supervision profesional. El rendimiento se ha medido sobre un unico conjunto de test de 1.000 imagenes y puede no generalizar a otros equipos de ecografia, protocolos de adquisicion o poblaciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion externa por parte de la comunidad.
- El tamano del repositorio se indica como 0,0 GB, por lo que no se dispone de informacion detallada sobre los artefactos incluidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Johnyquest7/resnet18-tn5000-thyroid-nodule-classifier
- Conjunto de datos TN5000: https://huggingface.co/datasets/Johnyquest7/TN5000-thyroid-nodule-classification
- ML Intern (herramienta citada en la model card): https://hf.co/chat?mode=ml-intern
