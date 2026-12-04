# LordVader09/brisc-resnet50

## Resumen

brisc-resnet50 es un modelo de clasificación de imágenes basado en ResNet50, preentrenado en ImageNet y ajustado (fine-tuning) sobre el conjunto de datos BRISC, compuesto por imágenes de resonancia magnética (MRI) cerebral a 224x224 píxeles. Lo desarrolla el usuario LordVader09 y su propósito es la clasificación de tumores cerebrales en cuatro categorías: glioma, meningioma, no_tumor y pituitary. El modelo resuelve una tarea de diagnóstico asistido por imagen médica, un ámbito donde la clasificación automática puede acelerar el triaje radiológico.

El modelo tiene 23.569.348 parámetros totales, un tamaño de repositorio de 0,2 GB y se distribuye bajo licencia MIT, lo que permite uso comercial y modificación sin restricciones significativas. Se publica en formato PyTorch (safetensors y un checkpoint `best_model.pth`), con la librería `torchvision` como dependencia principal.

Es relevante ahora porque demuestra que un backbone clásico (ResNet50) con un ajuste fino sobre un dataset médico específico puede alcanzar métricas muy altas (accuracy de test 0,9910, F1 macro 0,9920, ROC-AUC macro 0,9999) con un coste computacional bajo y despliegue sencillo en entornos con GPU de consumo. No obstante, el dataset de test es reducido (1000 imágenes) y el modelo no incorpora capacidades generativas ni de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet50 (red neuronal convolucional residual, 50 capas) |
| Parametros totales | 23.569.348 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones oficiales; al ser PyTorch, admite cuantización dinámica/estática vía PyTorch) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`best_model.pth`), safetensors en el repo |

## Arquitectura y entrenamiento

La arquitectura es una ResNet50 estándar de `torchvision`, con un backbone convolucional residual de 50 capas. La cabeza de clasificación original se sustituye por `nn.Sequential(nn.Dropout(0.3), nn.Linear(2048, 4))`, es decir, una capa de dropout con probabilidad 0,3 seguida de una capa lineal que proyecta las 2048 características del pooled global a las 4 clases del problema (glioma, meningioma, no_tumor, pituitary). El modelo parte de pesos preentrenados en ImageNet y se ajusta sobre el conjunto `brisc_resized_224`, con imágenes redimensionadas a 224x224.

El split documentado es de 3824 imágenes de entrenamiento, 675 de validación y 1000 de test. No se especifica en la información disponible el número de épocas, la función de pérdida, el optimizador, el learning rate ni si se aplicaron técnicas de aumento de datos o regularización adicionales más allá del dropout. Tampoco se documenta el uso de RLHF/DPO (no aplica a un clasificador de imágenes) ni innovaciones técnicas destacables como atención lineal o decodificación especulativa; se trata de un ajuste fino convencional de un backbone convolucional.

## Capacidades

- Clasificación de imágenes de MRI cerebral en cuatro clases: glioma, meningioma, no_tumor y pituitary.
- Salida de probabilidades por clase (4 logits), lo que permite umbrales de decisión ajustables y análisis ROC.
- Extracción de características: al ser una ResNet50, el backbone puede reutilizarse como extractor de embeddings visuales para otras tareas de imagen médica.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-step.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión generativa, audio ni otras capacidades especiales.
- Inferencia determinista y ligera, adecuada para pipelines de clasificación por lotes.

## Casos de uso

- Triaje radiológico automatizado: el modelo clasifica imágenes de MRI cerebral en las cuatro categorías con una accuracy de test de 0,9910, lo que permite priorizar casos sospechosos de glioma o meningioma para revisión por un radiólogo, reduciendo el tiempo de lectura inicial.
- Segunda opinión en diagnóstico asistido: integrado como herramienta de apoyo, el modelo puede señalar discrepancias entre su predicción y el informe del especialista, aprovechando su ROC-AUC macro de 0,9999 para ordenar casos por confianza.
- Preprocesado en pipelines de investigación: al ser un backbone ResNet50, puede usarse para extraer embeddings de 2048 dimensiones de imágenes MRI y alimentar clasificadores posteriores o análisis de clustering en estudios de neuroimagen.
- Detección de "no_tumor" para filtrado: la clase no_tumor permite descartar automáticamente imágenes sin hallazgos en grandes volúmenes de datos, reduciendo la carga de revisión manual en cohortes de screening.
- Despliegue en entornos con recursos limitados: con 23,5 millones de parámetros y 0,2 GB de repo, el modelo cabe en GPU de consumo (por ejemplo, RTX 3060/4090) y puede ejecutarse en CPU para inferencia por lotes, lo que facilita su uso en hospitales con infraestructura modesta.
- Docencia y validación de metodologías: sirve como referencia reproducible (licencia MIT, pesos públicos) para comparar técnicas de fine-tuning en clasificación de imágenes médicas, dado que el autor publica informes de matriz de confusión, curva ROC y métricas de test.
- Integración en aplicaciones de etiquetado asistido: el modelo puede preetiquetar datasets de MRI cerebral para acelerar la anotación humana, con revisión posterior de las predicciones de baja confianza.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card del autor y corresponden al conjunto de test de 1000 imágenes del split BRISC:

| Metrica | Valor |
|---|---|
| Test accuracy | 0,9910 |
| Macro precision | 0,9920 |
| Macro recall | 0,9919 |
| Macro F1 | 0,9920 |
| Macro ROC-AUC | 0,9999 |

No se han publicado resultados comparativos con otros modelos en la información disponible. No se documentan métricas por clase ni intervalos de confianza.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para el modelo (23,5 M de parámetros, ~94 MB de pesos) más el espacio de activaciones para lotes de imágenes 224x224; en la práctica, menos de 2 GB para lotes moderados.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobradamente suficientes. El modelo no requiere GPU de datacenter.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: PyTorch nativo (carga vía `torch.load` y `torchvision.models.resnet50`), exportación a TorchScript u ONNX para servir con ONNX Runtime, y contenedores con FastAPI/TorchServe. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes).
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser una ResNet50, la latencia por imagen en GPU moderna es del orden de milisegundos, pero no se aportan cifras medidas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. A continuación se comparan alternativas genéricas de la misma categoría (clasificadores de imágenes médicas basados en CNN), indicando solo lo que se conoce:

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| brisc-resnet50 | 23,5 M | imagen 224x224 | accuracy test 0,9910; F1 0,9920 | MIT | Hugging Face |
| ResNet50 ImageNet (base) | 25,6 M | imagen 224x224 | no aplica a esta tarea | BSD-3 (torchvision) | torchvision |
| Otros clasificadores MRI publicos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han encontrado en la información disponible comparativas directas con otros modelos ajustados sobre BRISC u otros datasets de tumores cerebrales.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo por sexo, edad, etnia ni procedencia del equipo de MRI; el dataset BRISC puede no ser representativo de otras poblaciones o protocolos de adquisición.
- Riesgo de alucinación: no aplica en el sentido generativo, pero existe riesgo de falsos positivos y falsos negativos; las métricas agregadas (accuracy 0,9910) no garantizan buen rendimiento en subgrupos ni en imágenes fuera de distribución.
- Limitaciones de contexto o idioma: el modelo solo acepta imágenes de 224x224; no procesa texto ni otros idiomas. Imágenes con resoluciones o modalidades distintas a las del entrenamiento pueden degradar el rendimiento.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución y sin garantía. Aun así, el uso clínico real requiere validación regulatoria independiente (marcado CE/FDA) que el modelo no posee.
- Caveat para producción: el conjunto de test es de solo 1000 imágenes y no se documentan métricas por clase, intervalos de confianza ni validación externa; no debe usarse como diagnóstico autónomo sin supervisión médica.
- No se documentan el proceso de entrenamiento completo (épocas, optimizador, aumento de datos), lo que dificulta la reproducibilidad exacta.
- El repositorio tiene muy pocas descargas (23) y ningún "like", lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/LordVader09/brisc-resnet50
- Checkpoint de pesos: https://huggingface.co/LordVader09/brisc-resnet50/blob/main/best_model.pth
- Informes del autor (en el repo): `confusion_matrix.png`, `roc_curve.png`, `classification_report.txt`, `test_metrics.json`, `training_curves.png`
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
