# hhoangduy2126/covid-19-radiography-densenet169

## Resumen

El modelo `covid-19-radiography-densenet169` es un clasificador de imágenes de radiografía de tórax desarrollado por el autor de Hugging Face `hhoangduy2126` en el marco de la asignatura de Inteligencia Artificial (INT3401) de la Universidad de Tecnología de la Universidad Nacional de Vietnam en Hanói (VNU-UET). Se trata de un fine-tune de DenseNet-169 de torchvision sobre el dataset público COVID-19 Radiography Database, orientado a distinguir cuatro clases: COVID, opacidad pulmonar, normal y neumonía viral.

El modelo resuelve una tarea de clasificación de imagen médica en cuatro categorías mediante una red convolucional densamente conectada. Con 12.649.540 parámetros y un peso de repositorio de 0,1 GB, es un modelo compacto que puede desplegarse en CPU o GPU de consumo. Su relevancia es fundamentalmente académica y de investigación reproducible: demuestra un pipeline completo de fine-tuning en dos fases con métricas de validación y test documentadas.

La model card reporta un Macro-F1 de validación de 0,9612 y una precisión de test de 0,9608 sobre 3.167 imágenes. El autor advierte explícitamente que el modelo es de uso educativo y que sus predicciones no sustituyen el diagnóstico clínico. No es un modelo de lenguaje ni un modelo generativo: es un clasificador de imagen puro, por lo que las secciones de contexto, tool calling o agentes no aplican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-169 (torchvision) con clasificador lineal de 4 clases |
| Parametros totales | 12.649.540 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224 x 224 RGB) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors y ONNX en fp32; admite conversion externa a fp16/int8) |
| Idiomas soportados | no disponible (no es modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (opset 17, batch dinamico) |

## Arquitectura y entrenamiento

La arquitectura es una DenseNet-169 estándar de torchvision, con backbone convolucional densamente conectado y una cabeza de clasificación lineal reemplazada por una capa de 4 salidas. La entrada son imágenes RGB de 224 x 224 normalizadas con media `[0.485, 0.456, 0.406]` y desviación `[0.229, 0.224, 0.225]` (estadísticas de ImageNet). El entrenamiento se realizó en dos fases: una fase de warmup de 2 épocas con el backbone congelado y `lr = 0.001`, seguida de un fine-tune completo de hasta 8 épocas con `lr = 0.0001`, scheduler `CosineAnnealingLR` y early stopping con `patience = 3`.

El dataset de entrenamiento es el COVID-19 Radiography Database de Kaggle, con cuatro clases (COVID, Lung_Opacity, Normal y Viral Pneumonia). Se empleó batch size de 32, precisión mixta FP16 AMP, `label_smoothing = 0.05` y pesos de clase para compensar el desbalance entre categorías (la clase Viral Pneumonia tiene solo 201 muestras de test frente a 1.529 de Normal). No se documenta el número exacto de tokens ni composición detallada del split de entrenamiento, ni el uso de RLHF/DPO (no aplica a clasificación de imagen).

## Capacidades

- Clasificación de imágenes de radiografía de tórax en cuatro clases: COVID, Lung_Opacity, Normal y Viral Pneumonia.
- Salida de probabilidades por clase mediante softmax, apta para umbralización o análisis de confianza.
- Inferencia en PyTorch (safetensors) y en ONNX Runtime con batch dinámico.
- Exportación ONNX que permite ejecución en navegador y en plataformas sin PyTorch.
- Explicabilidad mediante Grad-CAM documentada en la model card (mapas de calor por clase).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador de imagen puro.
- No tiene capacidades multilingües ni de generación de texto.

## Casos de uso

- Triaje asistido en investigación: uso del clasificador como primer filtro sobre lotes de radiografías para separar casos sospechosos de COVID de imágenes normales, con revisión humana posterior. Adecuado por su alta recall en COVID (0,9888) y su bajo coste computacional.
- Docencia y reproducibilidad académica: servir de referencia para prácticas de fine-tuning de CNNs en imagen médica, dado que la model card documenta hiperparámetros, curvas y matriz de confusión.
- Prototipado de pipelines de visión médica: integración del modelo ONNX en aplicaciones de demostración o notebooks para validar preprocesado y despliegue antes de escalar a modelos mayores.
- Análisis de sensibilidad y calibración: uso de las probabilidades de salida para estudiar umbrales de decisión y curvas ROC en las cuatro clases sobre el dataset público.
- Evaluación comparativa de arquitecturas: servir como baseline DenseNet-169 frente a ResNet, EfficientNet o ViT en tareas de clasificación de radiografía torácica.
- Generación de mapas de explicabilidad: empleo de Grad-CAM para auditar qué regiones pulmonares activan la predicción, útil en estudios de interpretabilidad y sesgo.
- Despliegue en entornos con recursos limitados: inferencia en CPU o GPU de consumo gracias a sus 12,6 millones de parámetros y pesos de 0,1 GB.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validation Macro-F1 (mejor) | 0,9612 |
| Test Accuracy | 0,9608 |
| Test Macro-F1 | 0,9692 |

Resultados por clase en test (3.167 imagenes):

| Clase | Precision | Recall | F1-Score | Support |
|---|---|---|---|---|
| COVID | 0,9869 | 0,9888 | 0,9879 | 535 |
| Lung_Opacity | 0,9399 | 0,9357 | 0,9378 | 902 |
| Normal | 0,9602 | 0,9621 | 0,9611 | 1529 |
| Viral Pneumonia | 0,9900 | 0,9900 | 0,9900 | 201 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para batch pequeno (12,6 M de parametros, ~50 MB de pesos); en fp16 aproximadamente 25 MB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 y tambien en CPU.
- Cabe en cualquier GPU de consumo e incluso en Raspberry Pi o movil mediante ONNX Runtime.
- Opciones de despliegue: PyTorch nativo, ONNX Runtime (CPU o GPU), TorchScript, y servidores de inferencia como Triton o BentoML con backend ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos por imagen en GPU moderna y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| covid-19-radiography-densenet169 | 12,6 M | 224 x 224 RGB | 4 clases X-ray torax | apache-2.0 | Hugging Face |
| ResNet-50 fine-tune (generico) | ~25,6 M | 224 x 224 RGB | clasificacion imagen | variable | amplia |
| EfficientNet-B0 fine-tune (generico) | ~5,3 M | 224 x 224 RGB | clasificacion imagen | variable | amplia |
| ViT-B/16 fine-tune (generico) | ~86 M | 224 x 224 RGB | clasificacion imagen | variable | amplia |

No se dispone de resultados de benchmarks comparativos directos con estos modelos en la informacion proporcionada. La comparativa se limita a parametros, entrada y licencia.

## Limitaciones y advertencias

- Modelo desarrollado con fines academicos y de investigacion; no sustituye el diagnostico clinico de un radiologo.
- Entrenado sobre un unico dataset publico (COVID-19 Radiography Database); puede no generalizar a otras poblaciones, equipos de rayos X o protocolos de adquisicion.
- Riesgo de sesgo por desbalance de clases: Viral Pneumonia tiene solo 201 muestras de test, lo que limita la fiabilidad estadistica de sus metricas.
- Riesgo de sobreajuste al dataset y de falsos positivos/negativos en imagenes fuera de distribucion.
- No es un modelo de lenguaje: no admite prompts, tool calling ni razonamiento multi-paso.
- Licencia apache-2.0 permite uso comercial, pero el autor no garantiza idoneidad clinica; cualquier uso en produccion sanitaria requiere validacion regulatoria adicional.
- No se documentan sesgos demograficos (edad, sexo, etnia) ni composicion del dataset por subgrupos.
- El repositorio tiene 42 descargas y 0 likes, sin validacion externa por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/hhoangduy2126/covid-19-radiography-densenet169
- Dataset COVID-19 Radiography Database: https://www.kaggle.com/datasets/tawsifurrahman/covid19-radiography-database
- Repositorio torchvision (DenseNet-169): https://github.com/pytorch/vision
- Documentacion ONNX Runtime: https://onnxruntime.ai/
