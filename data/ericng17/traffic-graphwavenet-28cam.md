# ericng17/traffic-graphwavenet-28cam

## Resumen

Graph WaveNet — YOLOv8, 28 cámaras de HCMC es un repositorio de Hugging Face publicado por el usuario ericng17 que contiene una adaptación del modelo Graph WaveNet (Wu et al., IJCAI 2019) para pronóstico de tráfico sobre 28 cámaras de la ciudad de Ho Chi Minh. El modelo predice la presencia media de vehículos en las regiones de interés (ROI) de cada cámara en una rejilla de un minuto, para cuatro clases de vehículos, a partir de 60 minutos de histórico. Las etiquetas de entrenamiento provienen de detecciones YOLOv8 y no son ground truth verificado manualmente.

El repositorio se publica en estado "prepared-not-trained": el dataset está preparado y verificado, el entrenamiento en GPU se inició el 3 de diciembre de 2026 y el primer checkpoint completo se ha respaldado, pero el entrenamiento sigue en curso y no hay resultados finales de test disponibles. El modelo tiene 566.112 parámetros, un campo receptivo de 61 minutos y combina un grafo kNN4 fijo basado en distancia de caminata con una adyacencia adaptativa aprendida.

Es relevante como ejemplo reproducible de adaptación de Graph WaveNet a un dominio concreto (forecasting de tráfico multivariante con grafo), con dataset inmutable identificado por hash y particiones cronológicas 70/15/15, pensado para comparación con STGCN y DCRNN sobre los mismos datos. No debe interpretarse como un modelo listo para producción ni como una reproducción exacta de los experimentos originales sobre METR-LA/PEMS.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Graph WaveNet (convoluciones dilatadas causales + graph convolution con adyacencia adaptativa aprendida) |
| Parámetros totales | 566.112 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 60 minutos de histórico de entrada; campo receptivo de 61 minutos; horizonte de predicción de 60 minutos (se reportan 15/30/60) |
| Tipos de cuantización | no disponible (entrenamiento en FP32; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (modelo de series temporales, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (checkpoints nativos; el repo incluye ZIP portable preparado, no pesos entrenados finales) |

## Arquitectura y entrenamiento

Graph WaveNet combina dos componentes: convoluciones dilatadas causales sobre la dimensión temporal, que capturan dependencias de largo alcance con un campo receptivo de 61 minutos, y una graph convolution que mezcla información entre cámaras. La matriz de adyacencia es la suma de un grafo kNN4 fijo basado en distancia de caminata entre cámaras y una adyacencia adaptativa aprendida durante el entrenamiento. El modelo tiene 566.112 parámetros y opera sobre 28 series (una por cámara) con cuatro clases de vehículos como objetivos.

El dataset preparado contiene 39.650 pasos de un minuto y 28 cámaras, con particiones cronológicas 70/15/15. Las etiquetas se derivan de detecciones YOLOv8 y solo se puntúan los objetivos originalmente observados y elegibles; las etiquetas imputadas se excluyen y los ceros reales se conservan. La configuración de entrenamiento es semilla 42, batch 32, optimizador Adam, FP32, máximo 100 épocas y paciencia 15, seleccionando el checkpoint por MAE de vehículos totales en validación y evaluando una sola vez sobre test. El dataset es el mismo inmutable usado por las ejecuciones comparativas de STGCN y DCRNN (ID `3ff01b6a916b9243ece0cff19eb44fac5b47626fa442a846bc3e8bf23cd0a081`). Se trata de adaptaciones de la tarea, no de una reproducción exacta del experimento original sobre METR-LA/PEMS, y el autor no presume ventaja de precisión.

## Capacidades

- Pronóstico de tráfico multivariante: predicción de presencia media de vehículos en ROI de cámara en rejilla de un minuto.
- Predicción multi-horizonte: minutos 1–60, con reporte específico a 15, 30 y 60 minutos.
- Modelado de dependencias espaciales entre cámaras mediante grafo kNN4 fijo más adyacencia adaptativa aprendida.
- Clasificación por cuatro clases de vehículos.
- Manejo de etiquetas parcialmente observadas: exclusión de objetivos imputados y retención de ceros reales en la evaluación.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo thinking, visión ni audio como capacidad de inferencia; la visión (YOLOv8) se usa solo en la generación de etiquetas del dataset.

## Casos de uso

- Pronóstico de congestión a corto plazo en 28 cámaras: el modelo puede estimar la presencia media de vehículos a 15, 30 y 60 minutos para alimentar paneles de operación de tráfico, aprovechando su campo receptivo de 61 minutos sobre datos de un minuto.
- Comparación de arquitecturas de forecasting: sirve como referencia Graph WaveNet frente a STGCN y DCRNN sobre el mismo dataset inmutable, útil para investigación reproducible en series temporales con estructura de grafo.
- Planificación de capacidad en corredores urbanos: agregando las predicciones por cámara y clase de vehículo se pueden identificar tramos con aumento previsto de presencia de vehículos pesados o ligeros.
- Detección de anomalías en la red de cámaras: comparar la predicción del modelo con la observación real permite señalar caídas de detección o eventos atípicos en ROIs concretas.
- Prototipado de sistemas de alerta temprana: con horizonte de 60 minutos, el modelo puede integrarse en pipelines que disparen avisos cuando la presencia prevista supere umbrales por cámara.
- Base para transferencia a otras ciudades: la receta de preparación (dataset con hash, splits cronológicos, grafo kNN4 por distancia) es reutilizable para adaptar Graph WaveNet a nuevas redes de cámaras.
- Evaluación de etiquetado automático con YOLOv8: el repositorio documenta el uso de detecciones YOLOv8 como etiquetas, útil para estudiar el impacto de etiquetas no verificadas manualmente en el rendimiento del forecasting.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que el entrenamiento sigue en curso y que no hay resultado final de test de Graph WaveNet. La única métrica operativa documentada es de preflight: una pasada forward/backward con batch 32 en una RTX 2000 Ada de 16 GB con PyTorch 2.8.0+cu129 alcanzó 952 MiB de memoria reservada en pico. La selección de checkpoint se hace por MAE de vehículos totales en validación, pero no se reportan valores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el preflight de entrenamiento con batch 32 requiere 952 MiB de memoria reservada en pico, por lo que la inferencia con lotes pequeños cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con CUDA; el autor validó una RTX 2000 Ada de 16 GB. Para entrenamiento completo se exige runtime CUDA.
- Cabe en GPU de consumo: sí, con amplio margen dado el tamaño del modelo (566.112 parámetros) y el pico de 952 MiB en entrenamiento con batch 32.
- Opciones de despliegue: PyTorch nativo (el repo es de librería pytorch); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Graph WaveNet (este repo) | 566.112 | 60 min histórico, horizonte 60 min | Forecasting de tráfico en 28 cámaras | MIT | Pesos finales no disponibles (entrenamiento en curso) |
| STGCN | no disponible en la información | mismo dataset 28 cámaras | Forecasting de tráfico | no disponible | Ejecución comparativa sobre el mismo dataset mencionada, sin resultados publicados |
| DCRNN | no disponible en la información | mismo dataset 28 cámaras | Forecasting de tráfico | no disponible | Ejecución comparativa sobre el mismo dataset mencionada, sin resultados publicados |
| Graph WaveNet original (Wu et al., 2019) | no disponible en la información | experimentos METR-LA/PEMS | Forecasting de tráfico | código de autor con aviso de atribución | Código en GitHub |

No se dispone de resultados numéricos comparativos entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo no está entrenado de forma final: el entrenamiento sigue en curso y no hay checkpoint de test verificado ni métricas finales; no debe usarse en producción.
- Las etiquetas provienen de detecciones YOLOv8 y no son ground truth verificado manualmente ni mediciones de flujo de cruce; los objetivos son presencia media en ROI, no conteos de tráfico.
- Solo se puntúan objetivos originalmente observados y elegibles; las etiquetas imputadas se excluyen, lo que puede sesgar la evaluación hacia cámaras con mejor cobertura de detección.
- El autor advierte que son adaptaciones de la tarea y no una reproducción exacta de los experimentos originales sobre METR-LA/PEMS, y que no se presume ventaja de precisión.
- Dominio muy específico (28 cámaras de Ho Chi Minh); la generalización a otras ciudades o configuraciones de cámara no está validada.
- Licencia MIT: permite uso comercial, pero el aviso de licencia incluido preserva la atribución al trabajo original de Wu et al.; conviene revisar la atribución del código de autor de Graph WaveNet.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de predicciones erróneas ante cambios de distribución (obras, eventos, fallos de cámara) no representados en el dataset.
- El repositorio incluye un ZIP portable preparado y snapshots de código, no pesos entrenados finales; verificar hashes antes de reutilizar el bundle.

## Enlaces

- Hugging Face: https://huggingface.co/ericng17/traffic-graphwavenet-28cam
- Paper de referencia (Graph WaveNet, IJCAI 2019): https://arxiv.org/abs/1906.00121
- Código del autor original: https://github.com/nnzhan/Graph-WaveNet
- Bundle de preparación en el repo: preparation/graphwavenet-yolov8-28cam-1min-v1
- Punto de recuperación de entrenamiento: runs/graphwavenet-knn4-seed42-v1/latest.json
