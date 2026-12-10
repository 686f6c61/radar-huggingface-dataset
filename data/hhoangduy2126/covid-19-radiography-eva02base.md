# hhoangduy2126/covid-19-radiography-eva02base

## Resumen

El modelo `covid-19-radiography-eva02base` es un clasificador de imágenes de radiografía de tórax desarrollado por el usuario hhoangduy2126 en el marco de la asignatura de Inteligencia Artificial (INT3401) de la Universidad de Tecnología de la Universidad Nacional de Vietnam en Hanói (VNU-UET). Se trata de un fine-tune del backbone EVA-02 Base, un Vision Transformer con parches de 14×14 píxeles y 85,7 millones de parámetros, adaptado para clasificar radiografías de tórax en cuatro categorías: COVID-19, opacidad pulmonar, normal y neumonía viral.

El modelo resuelve un problema de clasificación de imágenes médicas de cuatro clases sobre el dataset público COVID-19 Radiography Database. Su relevancia es fundamentalmente académica y de investigación: demuestra cómo un backbone ViT preentrenado y ajustado con una estrategia de dos fases (calentamiento de la cabeza de clasificación y fine-tune completo) alcanza un Macro-F1 de 0,9690 en un conjunto de test de 3.167 imágenes.

El modelo se distribuye en formatos safetensors (compatible con timm) y ONNX (opset 17, con batch dinámico), lo que facilita su despliegue tanto en entornos Python como en navegador o runtime ONNX. La licencia Apache 2.0 permite uso comercial, aunque el autor restringe explícitamente su uso a fines educativos y de investigación, sin validez clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (EVA-02 Base, `eva02_base_patch14_224`), parches 14×14 |
| Parametros totales | 85.761.796 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224×224 píxeles) |
| Tipos de cuantizacion | no disponible (solo se publican safetensors FP32 y ONNX) |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (opset 17, batch dinámico) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura EVA-02 Base, un Vision Transformer con parches de 14×14 píxeles y resolución de entrada de 224×224. La imagen se normaliza con la media y desviación estándar de ImageNet (`mean = [0.485, 0.456, 0.406]`, `std = [0.229, 0.224, 0.225]`) y se procesa en RGB. La cabeza de clasificación se sustituye por una capa lineal de 4 salidas correspondientes a las clases COVID, Lung_Opacity, Normal y Viral Pneumonia.

El entrenamiento se realizó en dos fases sobre el dataset COVID-19 Radiography Database. En la primera fase se congeló el backbone durante 2 épocas y solo se entrenó la cabeza clasificadora con `lr = 0.001`. En la segunda se desbloqueó toda la red y se ajustó hasta 8 épocas con `lr = 3e-05`, `CosineAnnealingLR` y parada temprana con `patience = 3`. Se usó batch efectivo de 32 (16 por GPU con acumulación de gradiente de 2 pasos), precisión mixta FP16 AMP, `label_smoothing = 0.05` y pesos de clase para compensar el desbalanceo entre categorías.

## Capacidades

- Clasificación de radiografías de tórax en cuatro clases: COVID, Lung_Opacity, Normal y Viral Pneumonia.
- Salida de probabilidades por clase mediante softmax sobre los logits del clasificador.
- Procesamiento de imágenes RGB de 224×224 píxeles con normalización ImageNet.
- Inferencia en PyTorch mediante `timm` y en ONNX Runtime con soporte de batch dinámico.
- Visualización de atención mediante Grad-CAM mapeando los tokens de parche a una rejilla 2D.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso ni generación de texto.
- No dispone de capacidades multilingües ni de procesamiento de audio o vídeo.

## Casos de uso

- Triaje asistido en investigación radiológica: el modelo puede preclasificar radiografías de tórax en las cuatro categorías para priorizar la revisión por parte de radiólogos en estudios retrospectivos, gracias a su Macro-F1 de 0,9690 en test.
- Docencia y demostración de visión artificial médica: sirve como ejemplo reproducible de fine-tune de un ViT sobre datos médicos, con curvas de entrenamiento, matriz de confusión y Grad-CAM incluidos en la model card.
- Despliegue en navegador o entornos sin GPU: el archivo ONNX con opset 17 y batch dinámico permite ejecutar la inferencia en el runtime de ONNX en CPU o en el navegador mediante una demo estática.
- Validación de pipelines de clasificación médica: puede integrarse como baseline en comparativas de modelos de clasificación de radiografías, dado que el autor publica métricas por clase con soporte muestral detallado.
- Investigación sobre desbalanceo de clases: el entrenamiento con pesos de clase y `label_smoothing` documentado permite estudiar el efecto de estas técnicas en un dataset con fuerte desbalanceo (201 muestras de neumonía viral frente a 1.529 de normal).
- Explicabilidad de modelos médicos: la integración de Grad-CAM sobre los tokens de parche del ViT facilita estudiar qué regiones pulmonares activan la decisión, útil en trabajos sobre interpretabilidad.
- Prototipado de herramientas de apoyo a la decisión: puede servir como componente de un sistema de segunda opinión en entornos de investigación, siempre con supervisión médica y sin valor diagnóstico.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validation Macro-F1 (mejor) | 0,9598 |
| Test Accuracy | 0,9615 (96,15 %) |
| Test Macro-F1 | 0,9690 |

| Clase | Precision | Recall | F1-Score | Soporte |
|---|---|---|---|---|
| COVID | 0,9851 | 0,9888 | 0,9869 | 535 |
| Lung_Opacity | 0,9351 | 0,9424 | 0,9387 | 902 |
| Normal | 0,9658 | 0,9595 | 0,9626 | 1529 |
| Viral Pneumonia | 0,9851 | 0,9900 | 0,9876 | 201 |

El conjunto de test consta de 3.167 imágenes independientes. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 350 MB para los pesos (85,7 M de parámetros) más el espacio de activaciones para un batch pequeño; en la práctica, menos de 1 GB para batch 1.
- VRAM estimada en FP16: aproximadamente 175 MB para los pesos, más activaciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una NVIDIA RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650, RTX 3050, RTX 4060, etc.) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch con `timm`, ONNX Runtime (CPU o GPU), y cualquier servidor compatible con ONNX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Clases | Test Macro-F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| covid-19-radiography-eva02base | 85,7 M | 224×224 | 4 | 0,9690 | Apache 2.0 | Hugging Face |
| ViT-Base (ImageNet) fine-tune | ~86 M | 224×224 | variable | no disponible | según checkpoint | amplia |
| ResNet-50 fine-tune | ~25,6 M | 224×224 | variable | no disponible | según checkpoint | amplia |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros, entrada y licencia.

## Limitaciones y advertencias

- Modelo desarrollado con fines exclusivamente académicos y de investigación; el autor indica explícitamente que las predicciones no sustituyen el diagnóstico clínico de un especialista.
- Entrenado sobre un único dataset (COVID-19 Radiography Database); el rendimiento puede degradarse en imágenes de otras fuentes, equipos o protocolos de adquisición.
- El conjunto de test tiene 3.167 imágenes, con solo 201 muestras de neumonía viral, lo que limita la robustez estadística de esa clase.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de falsos negativos y falsos positivos en la clasificación, con implicaciones clínicas si se usa sin supervisión.
- No se documentan sesgos demográficos, de género ni de etnia en el dataset de entrenamiento; se desconoce su composición poblacional.
- El modelo no procesa texto ni mantiene conversaciones; cualquier uso que requiera contexto lingüístico está fuera de su alcance.
- La licencia Apache 2.0 permite uso comercial, pero la model card restringe el uso a fines educativos y de investigación; conviene verificar la procedencia y licencia del dataset subyacente antes de un uso comercial.
- No se publican curvas de calibración ni análisis de incertidumbre; las probabilidades de salida no deben interpretarse como confianza clínica calibrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hhoangduy2126/covid-19-radiography-eva02base
- Dataset COVID-19 Radiography Database: https://www.kaggle.com/datasets/tawsifurrahman/covid19-radiography-database
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Documentación de EVA-02 en timm: https://huggingface.co/docs/timm/model_architectures
