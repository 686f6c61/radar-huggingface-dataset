# dronefreak/pklot-yolo11n

## Resumen

`dronefreak/pklot-yolo11n` es un detector de objetos YOLO11n (variante nano de Ultralytics) ajustado mediante fine-tuning sobre el conjunto de datos PKLot para la tarea de ocupación de plazas de aparcamiento. El modelo recibe una imagen de una cámara fija de parking y devuelve cajas delimitadoras clasificadas como `vacant` u `occupied` para cada plaza marcada. Lo publica el usuario `dronefreak` como parte de su zoo de modelos PKLot bajo el marco de evaluación DetectionBench.

El modelo es relevante para desarrolladores que necesitan una línea base ligera (2,6 M de parámetros, 14,8 GFLOPs a 960 px) para sistemas de smart parking o vigilancia de infraestructura, con métricas declaradas muy altas (mAP@50 de 99,42 y mAP@50-95 de 94,99 sobre el split de test de PKLot). Su tamaño reducido permite inferencia en tiempo real en GPUs de consumo e incluso en dispositivos de borde, y el repositorio incluye comparativas con otros modelos del mismo zoo (YOLOv8, YOLO26, RF-DETR).

No es un modelo de lenguaje ni un detector genérico de vehículos: la tarea es específica de clasificación por plaza en ubicaciones fijas de cámara, y las métricas deben interpretarse en ese contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (Ultralytics), detector de objetos de una etapa |
| Parametros totales | 2.605.606 (2,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible en la información proporcionada (pesos en safetensors / best.pt) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y PyTorch (`best.pt`) |

## Arquitectura y entrenamiento

El modelo parte de `Ultralytics/YOLO11` en su variante nano y se ajusta sobre el dataset PKLot (`dronefreak/PKLot`). YOLO11 es un detector de una etapa con backbone y cuello convolucionales y cabecera de detección; la variante nano tiene 2,6 M de parámetros y 14,8 GFLOPs a resolución de 960 px. No se ha publicado un paper oficial de YOLO11 por Ultralytics; la model card cita el análisis independiente de Khanam y Hussain (arXiv:2410.17725).

El entrenamiento se realizó durante 60 épocas (con parada temprana en la época 57), paciencia 15, batch automático, resolución de 960 px, optimizador AdamW con learning rate 0,001 y semilla 0. El conjunto PKLot contiene 12.417 fotogramas de tres cámaras fijas (PUCPR, UFPR04 y UFPR05), con unas 56 cajas por imagen de media (mediana 40, máximo 100). Los splits están agrupados por (parking, día de captura), de modo que validación y test miden generalización a días no vistos en cámaras ya vistas, no a parkings o emplazamientos nuevos. La evaluación se realizó con la función `val` de Ultralytics (conf 0,001, IoU 0,7) a 960 px.

## Capacidades

- Detección de objetos en imágenes de parkings con cajas delimitadoras por plaza.
- Clasificación binaria por plaza: `vacant` u `occupied`.
- Detección densa: maneja escenas con hasta 100 cajas por imagen.
- Inferencia sobre imágenes estáticas y, por extensión del pipeline Ultralytics, sobre vídeo o flujos de cámara.
- Integración directa con la librería `ultralytics` (`YOLO(...).predict(...)`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No incluye visión generativa, audio ni modo de razonamiento.

## Casos de uso

- Monitorización de ocupación en parkings con cámaras fijas: el modelo detecta y clasifica cada plaza marcada en la imagen, permitiendo calcular el porcentaje de ocupación en tiempo real a partir de los recuentos de `vacant` y `occupied`. Es adecuado porque el entrenamiento se hizo precisamente sobre cámaras estáticas de PKLot.
- Sistemas de smart parking con paneles informativos: integrado en un pipeline que procesa fotogramas cada pocos segundos, alimenta un contador de plazas libres para señalización dinámica o apps de conductores.
- Análisis histórico de ocupación: procesar grabaciones almacenadas para generar series temporales de ocupación por franja horaria, útil para planificación de infraestructura y estudios de demanda.
- Control de acceso y vigilancia de zonas reservadas: detectar plazas ocupadas indebidamente (minusválidos, carga y descarga) si se dispone de etiquetado por tipo de plaza en la instalación.
- Prototipado rápido en dispositivos de borde: con 2,6 M de parámetros y 14,8 GFLOPs a 960 px, el modelo puede ejecutarse en GPUs de consumo o en hardware embebido con aceleración, sirviendo como línea base antes de invertir en modelos mayores.
- Evaluación comparativa de detectores: el zoo de PKLot publicado por el autor incluye YOLOv8, YOLO26 y RF-DETR con la misma receta, lo que permite usar este modelo como referencia en estudios de benchmarking de detección densa.
- Investigación en visión por computador aplicada: reproducción de experimentos con DetectionBench y comparación de métricas mAP@50 y mAP@50-95 en un dataset público con licencia conocida.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (split de test de PKLot, 960 px, `val` de Ultralytics con conf 0,001 e IoU 0,7; precisión y recall al mejor F1; no verificados):

| Metrica | Valor |
|---|---:|
| mAP@50 | 99,42 |
| mAP@50-95 | 94,99 |
| Precision | 99,78 |
| Recall | 99,92 |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| vacant | 99,49 | 97,02 |
| occupied | 99,36 | 92,95 |

Comparativa del zoo PKLot del autor (misma receta y split):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO11n (este modelo) | 99,42 | 94,99 | 99,78 | 99,92 |
| YOLO26n | 99,42 | 94,6 | 99,66 | 99,37 |
| YOLOv8n | 99,42 | 94,85 | 99,49 | 98,68 |
| YOLO26m | 99,41 | 94,92 | 99,6 | 99,64 |
| YOLOv8s | 99,33 | 95,33 | 99,5 | 96,18 |
| YOLO26s | 99,31 | 94,32 | 99,52 | 92,31 |
| RF-DETR Nano | 98,93 | 91,63 | 99,66 | 99,81 |
| YOLOv8m | 98,41 | 95,4 | 99,55 | 97,67 |

El autor advierte que mAP@50 satura muy rápido por la memorización de la disposición de plazas en cámaras fijas, y que mAP@50-95 discrimina mejor entre modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para el modelo (2,6 M de parámetros) más el coste de activaciones a 960 px; en la práctica cabe holgadamente en cualquier GPU con 2-4 GB.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM; funciona bien en RTX 3060, RTX 4090, A100, H100 y también en GPUs integradas o aceleradores de borde.
- Cabe en GPU de consumo: sí, en prácticamente todas las GPUs de consumo actuales y en muchos SoC con NPU o GPU integrada.
- Opciones de despliegue: `ultralytics` (PyTorch), exportación a ONNX, TensorRT, OpenVINO o TFLite mediante las utilidades de Ultralytics; también es posible servir con TorchServe o FastAPI envolviendo el pipeline.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Con 14,8 GFLOPs a 960 px se espera inferencia en tiempo real en GPU de consumo, pero no hay cifras publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | mAP@50 (PKLot) | mAP@50-95 (PKLot) | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| YOLO11n (este modelo) | 2,6 M | 960 px | 99,42 | 94,99 | AGPL-3.0 | Hugging Face (`dronefreak/pklot-yolo11n`) |
| YOLOv8n | no disponible | 960 px | 99,42 | 94,85 | AGPL-3.0 (Ultralytics) | Zoo PKLot del autor |
| YOLO26n | no disponible | 960 px | 99,42 | 94,6 | no disponible | Zoo PKLot del autor |
| RF-DETR Nano | no disponible | 960 px | 98,93 | 91,63 | no disponible | Zoo PKLot del autor |
| YOLOv8s | no disponible | 960 px | 99,33 | 95,33 | AGPL-3.0 (Ultralytics) | Zoo PKLot del autor |

Los modelos del zoo comparten receta de entrenamiento y evaluación, por lo que la comparación es directa. YOLO11n destaca en mAP@50-95 frente a YOLOv8n y YOLO26n, y queda ligeramente por debajo de YOLOv8s y YOLOv8m en esa métrica, a costa de un tamaño mucho menor.

## Limitaciones y advertencias

- No es un detector genérico de vehículos: la tarea de PKLot es clasificación por plaza en ubicaciones fijas de cámara; las métricas reflejan esa tarea más sencilla y consciente de la ubicación, no la detección general de coches.
- Memorización de cámara fija: los 12.417 fotogramas provienen de tres cámaras estacionarias (PUCPR, UFPR04, UFPR05), de modo que cada plaza ocupa una posición de píxel casi idéntica en todas las imágenes. Los splits están agrupados por (parking, día), así que el rendimiento mide generalización a días nuevos en cámaras vistas, no a parkings o emplazamientos nuevos. En un parking distinto o con otra colocación de cámara el rendimiento puede caer drásticamente.
- Saturación de mAP@50: el autor advierte que mAP@50 se satura muy rápido por la memorización de la disposición; conviene usar mAP@50-95 para discriminar.
- Densidad muy alta: unas 56 cajas por imagen de media (mediana 40, hasta 100), lo que puede afectar a la precisión en escenas con muchas plazas contiguas.
- Cajas más holgadas en un subconjunto: 7.671 plazas etiquetadas (1,1 %, todas en UFPR04) no tienen polígono de contorno en la publicación, solo rectángulo rotado, con un IoU medio de ~0,85 frente a las cajas derivadas de contorno.
- Condiciones meteorológicas: los días soleados y nublados dominan el periodo de captura; los fotogramas con lluvia son comparativamente escasos, por lo que el rendimiento bajo lluvia se mide sobre menos ejemplos.
- Licencia AGPL-3.0: uso comercial permitido solo si se cumple la AGPL (obligación de distribuir el código fuente de la obra derivada y de los servicios en red). Para productos propietarios conviene evaluar una licencia comercial de Ultralytics.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de falsos positivos y negativos en detección, especialmente con oclusiones, sombras o plazas parcialmente visibles.
- Idiomas: no aplica; el modelo no procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/pklot-yolo11n
- Dataset PKLot en Hugging Face: https://huggingface.co/datasets/dronefreak/PKLot
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper de PKLot (de Almeida et al., 2015): https://doi.org/10.1016/j.eswa.2015.02.009
- Análisis arquitectónico de YOLO11 (Khanam y Hussain, 2024): https://arxiv.org/abs/2410.17725
- Modelo base: https://huggingface.co/Ultralytics/YOLO11
