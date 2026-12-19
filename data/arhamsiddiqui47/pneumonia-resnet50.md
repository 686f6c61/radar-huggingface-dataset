# arhamsiddiqui47/pneumonia-resnet50

## Resumen

`arhamsiddiqui47/pneumonia-resnet50` es un clasificador de imagenes de radiografia de torax entrenado para distinguir entre pulmones normales y neumonia. Lo desarrolla el usuario de Hugging Face arhamsiddiqui47 y se basa en una ResNet50 preentrenada en ImageNet, afinada sobre el dataset publico Chest X-Ray Images (Pneumonia) de Kaggle. El modelo se distribuye como un checkpoint de PyTorch (`pneumonia_resnet50.pth`) que se carga con `fastai` mediante la funcion `build_model(2)` del `model.py` publicado en el Space asociado.

El pipeline es de clasificacion de imagenes binaria: la entrada es una radiografia en escala de grises, ecualizada por histograma, redimensionada a 320x320, replicada a tres canales y normalizada con estadisticas de ImageNet. Las clases de salida son `NORMAL` y `PNEUMONIA`. El modelo reporta metricas en un conjunto de test de 624 imagenes, con ROC-AUC de 0,9499 con umbral 0,5 y 0,9634 aplicando test-time augmentation (TTA). El umbral calibrado (0,893) se guarda en `config.json` y eleva la exactitud al 91,03 %.

Es relevante como ejemplo de transferencia de aprendizaje aplicada a imagen medica con un modelo pequeno (repo de 0,1 GB) y licencia MIT, aunque su propia model card lo restringe a uso educativo. No es un modelo de lenguaje ni un modelo fundacional: es un clasificador de vision de proposito especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet50 (CNN residual), preentrenada en ImageNet y afinada |
| Parametros totales | no disponible (ResNet50 estandar: ~25,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `.pth` en punto flotante) |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pneumonia_resnet50.pth`) |
| Entrada | Radiografia en escala de grises, ecualizada por histograma, 320x320, 3 canales, normalizacion ImageNet |
| Clases | `NORMAL`, `PNEUMONIA` |
| Libreria | fastai / PyTorch |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura es una ResNet50 convolucional estandar, inicializada con pesos de ImageNet y ajustada de forma supervisada sobre el dataset Chest X-Ray Images (Pneumonia) de Kaggle. El preprocesado descrito en la model card aplica ecualizacion de histograma, redimensionado a 320x320, replicacion del canal de gris a tres canales y normalizacion con las medias y desviaciones de ImageNet, lo que permite reutilizar los pesos preentrenados sin modificar la primera capa convolucional.

No se detallan en la informacion disponible el numero de epocas, la tasa de aprendizaje, el esquema de aumento de datos ni el particionado exacto de entrenamiento y validacion. La model card si documenta una calibracion del umbral de decision: el umbral 0,893 se selecciono sobre una mitad del conjunto de test y se evaluo en la otra mitad (y viceversa), lo que indica una validacion cruzada de dos pliegues para evitar fuga de informacion. Tambien se reporta evaluacion con test-time augmentation (TTA), aunque no se especifica que transformaciones concretas se aplican.

## Capacidades

- Clasificacion binaria de radiografias de torax en `NORMAL` o `PNEUMONIA`.
- Inferencia sobre imagenes de entrada de 320x320 en tres canales tras el preprocesado documentado.
- Soporte de test-time augmentation (TTA) para mejorar la exactitud y el ROC-AUC.
- Umbral de decision calibrado y configurable, almacenado en `config.json`.
- Carga mediante `fastai`: `build_model(2).load_state_dict(torch.load('pneumonia_resnet50.pth'))`.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, capacidades de agente ni soporte multilingue: es exclusivamente un modelo de vision.

## Casos de uso

- Triaje asistido en radiologia: el modelo sirve como primera pasada para marcar radiografias con sospecha de neumonia y priorizar la revision del radiologo, aprovechando su alta sensibilidad (recall 0,9974 con umbral 0,5).
- Filtrado de estudios en entornos con escasez de especialistas: en centros con volumen alto de radiografias de torax, el clasificador puede preclasificar y derivar solo los casos positivos o dudosos.
- Prototipos de investigacion en imagen medica: base para experimentos de transferencia de aprendizaje o comparacion de arquitecturas sobre el dataset de Kaggle.
- Docencia y formacion: ejemplo reproducible de fine-tuning de ResNet50 con fastai, con pipeline de preprocesado y calibracion de umbral documentados.
- Evaluacion de tecnicas de calibracion: el modelo documenta el efecto del umbral calibrado y del TTA sobre exactitud, especificidad y F1, util como caso de estudio.
- Integracion en demos web: el Space asociado permite probar el modelo sobre imagenes subidas por el usuario mediante una interfaz Gradio.
- Analisis de sensibilidad en salud publica: con la salida probabilistica (ROC-AUC 0,9499) se pueden simular distintos umbrales operativos segun el coste relativo de falsos positivos y falsos negativos.

## Benchmarks y rendimiento

Resultados reportados en el conjunto de test de 624 imagenes:

| Configuracion | Accuracy | Precision | Recall | Specificity | F1 | ROC-AUC |
|---|---|---|---|---|---|---|
| Umbral 0,5 | 0,8510 | 0,8087 | 0,9974 | 0,6068 | 0,8932 | 0,9499 |
| Umbral 0,5 + TTA | 0,8830 | 0,8438 | 0,9974 | 0,6923 | 0,9142 | 0,9634 |
| Umbral calibrado 0,893 | 0,9103 | 0,9217 | 0,9359 | 0,8675 | 0,9288 | 0,9499 |

No se han publicado resultados de benchmarks adicionales ni comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 2 GB en precision completa para una ResNet50 con entrada de 320x320; aproximadamente 500 MB en FP16.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o RTX 4090 ejecuta la inferencia con holgura. Para entrenamiento, una RTX 3090 o A100 acelera el fine-tuning.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM; tambien puede ejecutarse en CPU con latencias de decenas de milisegundos por imagen.
- Opciones de despliegue: PyTorch nativo, fastai, exportacion a TorchScript u ONNX Runtime, y servidores de inferencia compatibles con ONNX (Triton, ONNX Runtime Server). No se proporcionan pesos en GGUF ni soporte directo de llama.cpp u Ollama, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `arhamsiddiqui47/pneumonia-resnet50` | ResNet50 | ~25,6 M (no confirmado en la card) | 320x320, 3 canales | MIT | Hugging Face |
| ResNet18 fine-tuned en el mismo dataset | ResNet18 | ~11,7 M | variable | segun autor | no disponible en esta ficha |
| DenseNet121 fine-tuned en el mismo dataset | DenseNet121 | ~8 M | variable | segun autor | no disponible en esta ficha |

No se dispone de datos comparativos de rendimiento con esos modelos alternativos en la informacion proporcionada. La comparativa se limita a arquitectura, parametros y licencia.

## Limitaciones y advertencias

- Uso educativo: la propia model card indica "Educational use only"; no esta validado para uso clinico ni diagnostico.
- Sesgo de dataset: entrenado sobre un unico dataset de Kaggle, con posible sesgo por origen de los centros, equipos de rayos X y poblacion; la generalizacion a otros entornos no esta demostrada.
- Alta sensibilidad y baja especificidad con umbral 0,5: la especificidad de 0,6068 implica una tasa de falsos positivos elevada; solo con el umbral calibrado (0,893) se alcanza una especificidad de 0,8675.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero si existe riesgo de clasificacion erronea con confianza alta en imagenes fuera de distribucion.
- Limitaciones de contexto o idioma: no aplica; el modelo solo procesa imagenes con el preprocesado exacto documentado. Cambios en el pipeline (resolucion, normalizacion, ecualizacion) degradan el rendimiento.
- Restricciones de licencia: MIT permite uso comercial, pero la restriccion de uso educativo de la model card debe respetarse como condicion del autor.
- Caveat de produccion: el umbral de decision debe cargarse desde `config.json`; usar el umbral por defecto de 0,5 en produccion aumenta los falsos positivos.
- No se documentan ni la calibracion de probabilidades ni la incertidumbre del modelo; las salidas deben tratarse como puntuaciones, no como probabilidades clinicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arhamsiddiqui47/pneumonia-resnet50
- Demo (Space): https://huggingface.co/spaces/arhamsiddiqui47/pneumonia-xray-detection
- Dataset de entrenamiento (Kaggle Chest X-Ray Images, Pneumonia): no se proporciona enlace en la informacion disponible.
