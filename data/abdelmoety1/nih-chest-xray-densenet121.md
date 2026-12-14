# AbdelMoety1/nih-chest-xray-densenet121

## Resumen

`AbdelMoety1/nih-chest-xray-densenet121` es un clasificador de imagen médica multi-etiqueta basado en DenseNet-121, ajustado para detectar 14 anomalías torácicas en radiografías de tórax en proyección frontal. Lo desarrolla el usuario AbdelMoety1 y se distribuye en Hugging Face bajo licencia MIT, con el código de entrenamiento y el cuaderno asociado publicados en GitHub.

El modelo parte de un backbone DenseNet-121 preentrenado en ImageNet (`torchvision.models.densenet121`) y sustituye la cabeza clasificadora original por una capa lineal de 14 salidas con activación sigmoide independiente, de modo que una misma radiografía puede ser positiva en varias patologías a la vez. Se entrenó sobre el conjunto NIH ChestX-ray14 (112.120 radiografías frontales de 30.805 pacientes) con etiquetas extraídas mediante PLN de informes radiológicos.

Su relevancia es fundamentalmente metodológica: sirve como implementación de referencia para clasificación multi-etiqueta con desbalanceo severo, incluyendo pérdida focal con `pos_weight`, aprendizaje discriminativo por capas y partición de datos por paciente para evitar fuga de información. El propio autor advierte explícitamente de que no es una herramienta clínica ni diagnóstica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (backbone preentrenado en ImageNet) con cabeza lineal de 14 logits sigmoides |
| Parametros totales | no disponible (DenseNet-121 estándar, del orden de 8 millones; no confirmado en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224×224 RGB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de imagen; sin capacidades de texto) |
| Licencia | MIT |
| Formato de pesos | checkpoint PyTorch `.pt` (`NIH Chest X-Ray model.pt`), cargado con `torch.load` y `state_dict` |
| Framework | PyTorch |
| Pipeline | image-classification |
| Tamaño del repositorio | 0,1 GB |
| Entrada | Imagen RGB redimensionada a 224×224, normalizada con media y desviación estándar de ImageNet |
| Salida | 14 probabilidades sigmoides independientes |
| Etiquetas | Atelectasis, Cardiomegaly, Consolidation, Edema, Effusion, Emphysema, Fibrosis, Hernia, Infiltration, Mass, Nodule, Pleural_Thickening, Pneumonia, Pneumothorax |
| Métricas declaradas | ROC-AUC, PR-AUC, F1, precisión, recall |

## Arquitectura y entrenamiento

La red es una DenseNet-121 convencional con conexiones densas entre bloques convolucionales; el clasificador original se reemplaza por `nn.Linear(model.classifier.in_features, 14)`. La salida es multi-etiqueta con sigmoide por clase, no softmax, lo que permite co-ocurrencia de hallazgos. La entrada esperada es un tensor de 224×224 normalizado con estadísticas de ImageNet.

El entrenamiento se realizó en dos fases. Primero, un calentamiento de 2 épocas con el backbone congelado y solo la cabeza entrenable (`lr=1e-3`). Después, ajuste fino completo con tasas de aprendizaje discriminativas (backbone `lr=1e-5`, cabeza `lr=1e-4`), optimizador AdamW con `weight_decay=1e-4` y parada temprana sobre Macro AUROC de validación (paciencia de 5). La pérdida es una focal loss multi-etiqueta personalizada que combina `pos_weight` por clase (para el desbalanceo) con modulación focal (`γ=2.0`). Se empleó precisión mixta (`torch.amp`), entrenamiento multi-GPU con `DataParallel` sobre 2× T4 y aumentos de datos solo en entrenamiento: rotación aleatoria de ±10°, traslación aleatoria de ±5% y variación de brillo y contraste.

La partición de datos respeta la división oficial de NIH entre entrenamiento/validación y test, y subdivide el bloque de entrenamiento/validación en 75/25 por identificador de paciente, de forma que las imágenes de un mismo paciente no aparecen en ambos conjuntos. El conjunto de test no se usó ni para entrenar ni para seleccionar el modelo.

## Capacidades

- Clasificación multi-etiqueta de 14 hallazgos torácicos en radiografías de tórax frontales.
- Predicción independiente por clase mediante sigmoides, permitiendo múltiples positivos simultáneos.
- Extracción de características visuales mediante backbone DenseNet-121 preentrenado en ImageNet.
- Inferencia en CPU o GPU con PyTorch estándar.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión generalista, tool calling, agentes ni capacidades multilingües.
- No incluye modo de razonamiento ni etiquetas think.
- No es un modelo multimodal: solo procesa imagen y devuelve probabilidades numéricas.

## Casos de uso

- Implementación de referencia para clasificación multi-etiqueta médica: el repositorio incluye cuaderno y código de entrenamiento que muestran cómo gestionar desbalanceo extremo con pérdida focal y `pos_weight`, útil para investigadores que replican pipelines similares en otros conjuntos.
- Docencia en aprendizaje profundo aplicado a imagen médica: el modelo permite ilustrar transfer learning desde ImageNet, ajuste fino con tasas discriminativas y evaluación con AUROC y AUPRC por clase.
- Generación de etiquetas preliminares para curación de datasets: las 14 probabilidades pueden usarse como señal de pre-anotación en conjuntos no etiquetados, siempre con revisión humana posterior.
- Estudio de calibración de umbrales: el modelo publica umbrales por clase ajustados en validación para maximizar F1, lo que sirve como ejemplo práctico de selección de umbrales en problemas desbalanceados.
- Comparación de estrategias de división de datos: la partición por paciente implementada permite analizar el impacto de la fuga de información en conjuntos con múltiples imágenes por sujeto.
- Análisis de co-ocurrencia de hallazgos: al ser multi-etiqueta, permite estudiar correlaciones entre patologías (por ejemplo, Effusion y Atelectasis) en el conjunto NIH ChestX-ray14.
- Evaluación de métricas en clases raras: las clases con prevalencia inferior al 1% (Hernia, Fibrosis, Pneumonia) permiten estudiar la diferencia entre AUROC y AUPRC en escenarios de desbalanceo severo.

## Benchmarks y rendimiento

Resultados evaluados una única vez sobre el conjunto de test reservado de NIH ChestX-ray14. Precisión, recall y F1 usan umbrales por clase ajustados para maximizar F1 en validación (no en test) y aplicados sin cambios en test.

| Clase | AUROC | Precision | Recall | F1 | AUPRC | Prevalencia |
|---|---|---|---|---|---|---|
| Atelectasis | 0,7357 | 0,2527 | 0,5965 | 0,3550 | 0,2936 | 0,1281 |
| Cardiomegaly | 0,8626 | 0,3303 | 0,4060 | 0,3642 | 0,2950 | 0,0418 |
| Consolidation | 0,7048 | 0,1314 | 0,5383 | 0,2113 | 0,1340 | 0,0709 |
| Edema | 0,8277 | 0,1540 | 0,4151 | 0,2246 | 0,1445 | 0,0361 |
| Effusion | 0,7949 | 0,3706 | 0,7005 | 0,4848 | 0,4469 | 0,1820 |
| Emphysema | 0,8604 | 0,2974 | 0,4465 | 0,3570 | 0,2877 | 0,0427 |
| Fibrosis | 0,7779 | 0,0906 | 0,1149 | 0,1013 | 0,0636 | 0,0170 |
| Hernia | 0,8907 | 0,7500 | 0,1744 | 0,2830 | 0,2950 | 0,0034 |
| Infiltration | 0,6795 | 0,3044 | 0,8084 | 0,4423 | 0,3736 | 0,2388 |
| Mass | 0,7469 | 0,2223 | 0,3484 | 0,2715 | 0,2069 | 0,0683 |
| Nodule | 0,7081 | 0,2188 | 0,2502 | 0,2334 | 0,1813 | 0,0634 |
| Pleural_Thickening | 0,7336 | 0,1207 | 0,3963 | 0,1850 | 0,1105 | 0,0447 |
| Pneumonia | 0,6703 | 0,0603 | 0,0937 | 0,0734 | 0,0416 | 0,0217 |
| Pneumothorax | 0,8321 | 0,4035 | 0,4473 | 0,4243 | 0,3663 | 0,1041 |
| **Macro** | **0,7732** | **0,2648** | **0,4098** | **0,2865** | **0,2315** | — |

Resumen agregado: Macro AUROC 0,7732; Macro AUPRC 0,2315; Macro F1 0,2865. El autor señala que el AUPRC es bajo en hallazgos raros (Hernia, Pneumonia) porque la línea base de un clasificador aleatorio en AUPRC equivale a la prevalencia de la clase, no por un fallo del modelo. El repositorio de GitHub incluye resultados adicionales con umbral fijo de 0,5.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del checkpoint (repositorio de 0,1 GB) y la arquitectura DenseNet-121, la inferencia cabe holgadamente en GPU consumer.
- GPU recomendadas: no se especifican para inferencia. El entrenamiento se realizó con 2× NVIDIA T4 mediante `DataParallel` y precisión mixta.
- Compatibilidad con GPU consumer: sí, cualquier GPU con al menos unos pocos GB de VRAM; también es viable en CPU para lotes pequeños.
- Opciones de despliegue: PyTorch nativo (`torch.load` + `torchvision.models.densenet121`), exportación a TorchScript u ONNX no documentada en la información disponible. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AbdelMoety1/nih-chest-xray-densenet121 | DenseNet-121 multi-etiqueta (14 clases) | no disponible | Imagen 224×224 RGB | Macro AUROC 0,7732; Macro F1 0,2865 en NIH test | MIT | Hugging Face, checkpoint `.pt` |
| DenseNet-121 ImageNet (torchvision) | DenseNet-121 clasificación 1000 clases | no disponible | Imagen 224×224 RGB | No aplica a tórax | BSD-3-Clause | torchvision |
| Otros clasificadores NIH ChestX-ray14 | no disponible | no disponible | Imagen | no disponible | no disponible | no disponible |

La información proporcionada no incluye comparativas con otros modelos entrenados sobre NIH ChestX-ray14, por lo que no se dispone de cifras de referencia de alternativas.

## Limitaciones y advertencias

- No es una herramienta clínica ni diagnóstica: el autor indica explícitamente que no debe usarse para informar decisiones médicas reales, triaje ni atención a pacientes.
- Las etiquetas del conjunto NIH ChestX-ray14 se extrajeron mediante PLN de informes radiológicos y no fueron verificadas individualmente por radiólogos, lo que introduce ruido en las anotaciones.
- El rendimiento es modesto en términos absolutos: Macro F1 de 0,2865 y Macro AUPRC de 0,2315, con precisión muy baja en clases raras (Pneumonia 0,0603; Fibrosis 0,0906).
- Desbalanceo severo de clases: prevalencias desde 0,0034 (Hernia) hasta 0,2388 (Infiltration), lo que afecta a la fiabilidad de las predicciones en clases minoritarias.
- Sesgos conocidos: no documentados en la información proporcionada; el conjunto NIH tiene sesgos demográficos y de adquisición conocidos en la literatura, pero no se detallan aquí.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos con impacto potencial si se interpretan sin supervisión.
- Limitaciones de contexto o idioma: no aplica; el modelo solo procesa imágenes y no maneja texto.
- Restricciones de licencia: MIT permite uso comercial, pero la advertencia del autor sobre uso no clínico debe respetarse por responsabilidad.
- Caveat para producción: el modelo no ha sido validado clínicamente, no incluye calibración formal de probabilidades y los umbrales publicados se ajustaron en validación, no en test.

## Enlaces

- Hugging Face: https://huggingface.co/AbdelMoety1/nih-chest-xray-densenet121
- Repositorio GitHub (código, cuaderno y resultados completos): https://github.com/AbdelMoety/NIH-Chest-X-rays-Classification
- Dataset NIH ChestX-ray14 en Kaggle: https://www.kaggle.com/datasets/nih-chest-xrays/data
