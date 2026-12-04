# LordVader09/sartaj-cnn-brain-tumor

## Resumen

sartaj-cnn-brain-tumor es una red neuronal convolucional implementada íntegramente en NumPy, sin dependencias de PyTorch ni TensorFlow, para la clasificación de imágenes de resonancia magnética cerebral en cuatro clases: glioma, meningioma, ausencia de tumor y tumor hipofisario. Lo desarrolla el usuario LordVader09 como proyecto de aprendizaje, y su interés reside precisamente en su carácter didáctico: demuestra que es posible entrenar y servir un clasificador de imágenes completo usando solo operaciones matriciales de NumPy, lo que lo convierte en una referencia útil para quienes quieren entender el funcionamiento interno de una CNN sin las abstracciones de un framework.

La arquitectura es una CNN pequeña de cuatro capas convolucionales (32-32-64-128 canales) con pooling global promedio y tres capas densas, sumando 192.548 parámetros. Se entrenó con tres semillas (42, 43, 44) durante 25 épocas, con Adam y tasa de aprendizaje 0.001 con decaimiento coseno, sobre imágenes de 224 píxeles. Los pesos se distribuyen en ficheros NPZ, no en safetensors ni GGUF, y el repositorio ocupa aproximadamente 0.1 GB.

Es relevante ahora como ejemplo de implementación "from scratch" y como caso de estudio de rendimiento: los resultados publicados por el propio autor (60,24 % de exactitud y ROC-AUC macro de 0,828 en el conjunto de test) son deliberadamente modestos y el autor los califica de débiles, con la advertencia explícita de que no debe usarse para diagnóstico médico real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN pura en NumPy: 4x Conv(4x4, stride 2, pad 1)+ReLU (32-32-64-128) -> Global Avg Pool -> Dense(128->64, sin bias)+BatchNorm1D+ReLU+Dropout(0.3) -> Dense(64->32)+ReLU -> Dense(32->4)+Softmax |
| Parametros totales | 192.548 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible (pesos en NPZ, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | NPZ (NumPy); checkpoints por época en `checkpoints/seed<S>/epoch_<NN>.npz` |

## Arquitectura y entrenamiento

La red es una CNN secuencial de cuatro bloques convolucionales con kernel 4x4, stride 2 y padding 1, con 32, 32, 64 y 128 filtros respectivamente y activación ReLU. Tras un pooling global promedio, pasa por una capa densa de 128 a 64 sin bias, normalización por lotes 1D, ReLU y dropout de 0.3; después una densa de 64 a 32 con ReLU y una capa final de 32 a 4 con softmax. La implementación completa reside en `brain_tumor_master.py`, que contiene la clase CNN necesaria para cargar los pesos.

El entrenamiento usó las semillas 42, 43 y 44, 25 épocas, tamaño de lote 32, optimizador Adam con tasa de aprendizaje 0.001 y decaimiento coseno, e imágenes de 224 píxeles. El mejor checkpoint de cada semilla se seleccionó según la partición de validación, no sobre test. El repositorio incluye trazabilidad completa: pesos de cada época, logs JSON con pérdida, exactitud, precisión, recall, F1, ROC-AUC, métricas por clase y matrices de confusión, además de un CSV plano con todos los resultados y las probabilidades softmax sobre test tras cada época. No se documenta el número de tokens ni la composición exacta del dataset, ni el uso de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Clasificación de imágenes de resonancia magnética cerebral en cuatro clases: glioma, meningioma, sin tumor y tumor hipofisario.
- Salida de probabilidades softmax por clase, útil para umbrales ajustables y análisis ROC.
- Inferencia sin frameworks de deep learning: solo requiere NumPy para ejecutar el forward pass.
- Reproducibilidad: pesos y métricas por semilla y por época permiten replicar resultados y estudiar la curva de aprendizaje.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo de razonamiento, visión general, audio ni otras modalidades más allá de la clasificación de imágenes MRI.

## Casos de uso

- Docencia y formación en deep learning: sirve para explicar paso a paso convolución, batch norm, dropout y softmax sin la capa de abstracción de un framework, ya que todo el forward y backward están en NumPy.
- Prototipado de pipelines de clasificación médica: permite montar un clasificador de cuatro clases como línea base antes de invertir en modelos mayores, con métricas por clase ya calculadas.
- Estudio de estabilidad entre semillas: los tres entrenamientos completos con logs por época permiten analizar varianza de resultados y sensibilidad a la inicialización.
- Análisis de errores y matrices de confusión: la confusión publicada (por ejemplo, glioma confundido con no_tumor en 47,3 de 100 casos) sirve como caso práctico para enseñar a interpretar fallos por clase.
- Investigación sobre calibración y umbrales: las probabilidades softmax guardadas por época permiten experimentar con curvas ROC y umbrales de decisión sin reentrenar.
- Despliegue ligero en entornos sin GPU: al ser NumPy puro y 192.548 parámetros, puede ejecutarse en CPU en entornos restringidos, útil para demos educativas o pruebas de integración.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test, media ± desviación estándar sobre las semillas 42, 43 y 44:

| Metrica | Media ± std | Por semilla |
|---|---|---|
| Exactitud (%) | 60,237 ± 1,905 | [62,183, 58,376, 60,152] |
| Precision macro (%) | 71,906 ± 1,840 | [71,856, 70,092, 73,77] |
| Recall macro (%) | 59,271 ± 2,366 | [61,665, 56,935, 59,212] |
| F1 macro (%) | 56,889 ± 2,515 | [59,237, 54,234, 57,194] |
| ROC-AUC macro (OvR) | 0,828 ± 0,010 | [0,817, 0,83, 0,837] |

Metricas por clase (media ± std sobre semillas):

| Clase | Precision (%) | Recall (%) | F1 (%) | ROC-AUC | Soporte |
|---|---|---|---|---|---|
| glioma_tumor | 93,55 ± 2,29 | 19,00 ± 1,00 | 31,57 ± 1,27 | 0,6278 ± 0,0345 | 100 |
| meningioma_tumor | 65,94 ± 3,28 | 65,22 ± 1,51 | 65,52 ± 1,02 | 0,8636 ± 0,0082 | 115 |
| no_tumor | 49,42 ± 3,03 | 97,46 ± 1,10 | 65,53 ± 2,38 | 0,9028 ± 0,0066 | 105 |
| pituitary_tumor | 78,71 ± 6,44 | 55,41 ± 8,11 | 64,93 ± 7,31 | 0,9167 ± 0,0078 | 74 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo tiene 192.548 parámetros y los pesos NPZ caben holgadamente en memoria de CPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU con soporte NumPy/CUDA (por ejemplo, RTX 3060 o superior) aceleraría operaciones matriciales, pero no es necesario.
- Cabe en cualquier GPU consumer y en entornos sin GPU dedicada.
- Opciones de despliegue: ejecución directa con NumPy cargando los NPZ mediante la clase CNN de `brain_tumor_master.py`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia cualitativa, este modelo se sitúa en la categoría de clasificadores CNN pequeños para imágenes médicas, donde alternativas habituales serían ResNet-18 o EfficientNet-B0 preentrenados y ajustados, con recuentos de parámetros muy superiores y rendimiento típicamente mayor en tareas de clasificación de tumores. No se aportan cifras de dichos modelos en la información disponible, por lo que no se incluye tabla comparativa con números.

## Limitaciones y advertencias

- Rendimiento débil reconocido por el propio autor: 60,24 % de exactitud y ROC-AUC macro de 0,828; el recall de glioma es solo del 19,00 %, lo que implica que la mayoría de gliomas se clasifican erróneamente.
- El autor advierte explícitamente que es un proyecto de aprendizaje y no debe usarse para diagnóstico médico real.
- Alta confusión entre clases: en la matriz de confusión media, 47,3 de 100 gliomas se predicen como no_tumor y 36,3 de 115 meningiomas también se clasifican como no_tumor.
- Sesgos conocidos: no documentados; el dataset no se describe en detalle, por lo que no puede evaluarse la representatividad demográfica ni la procedencia de las imágenes.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos negativos graves por el bajo recall en glioma.
- Limitaciones de contexto o idioma: no procesa texto ni secuencias; la entrada es una imagen de 224x224 y no admite otras modalidades.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificación con atribución; aun así, el uso clínico queda desaconsejado por el propio autor.
- Caveat para producción: los pesos se distribuyen en NPZ y requieren la clase CNN del script del autor; no hay versiones cuantizadas, ONNX ni integraciones con servidores de inferencia estándar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/LordVader09/sartaj-cnn-brain-tumor
- Script de referencia con la clase CNN: `brain_tumor_master.py` (incluido en el repositorio del modelo)
- Resultados completos: `results.json`, `final_report.txt`, `epoch_results.csv` (incluidos en el repositorio)
- Visualizaciones: `confusion_matrix.png`, `roc_curves.png`, `training_curves.png` (incluidas en el repositorio)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la búsqueda web.
