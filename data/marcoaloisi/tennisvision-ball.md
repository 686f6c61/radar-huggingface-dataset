# marcoaloisi/tennisvision-ball

## Resumen

tennisvision-ball es un detector de objetos de una sola clase (`ball`) especializado en localizar la pelota de tenis en vídeo de retransmisión. Lo desarrolla Marco Aloisi como componente del pipeline open source tennisvision, que convierte un punto de tenis en analítica de jugadores, pelota y golpeo. El modelo es un ajuste fino de YOLO26x de Ultralytics a resolución de entrada de 1280 px, con pesos base preentrenados en COCO.

La relevancia técnica del modelo está en la resolución: en retransmisiones profesionales una pelota ocupa apenas 3-8 píxeles de ancho, y la versión de 2024 entrenada a 640 px nunca convergió porque el 43 % de las pelotas de entrenamiento caían por debajo del stride mínimo de los anchors. Entrenar a 1280 px resuelve ese cuello de botella y eleva el mAP50 a 0,901 en el split de test.

Es un modelo muy pequeño en propósito y en datos: 578 imágenes de entrenamiento, 100 épocas y 37 minutos en una A100. Su valor no está en la generalidad, sino en servir como pieza concreta y reproducible de un pipeline de visión deportiva, con evaluación honesta en vídeo real de broadcast y una limitación explícita: necesita un filtro de movimiento posterior para descartar marcas de pista y motas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26x (Ultralytics), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen a 1280 px) |
| Tipos de cuantizacion | no disponible (checkpoint en PyTorch `.pt`; no se documentan variantes GGUF, ONNX ni TensorRT) |
| Idiomas soportados | no aplica (modelo de visión sin componente de texto) |
| Licencia | AGPL-3.0 (heredada de los pesos base de Ultralytics YOLO26) |
| Formato de pesos | PyTorch `.pt` (`ball_v2_1280.pt`), cargable con la librería `ultralytics` |

## Arquitectura y entrenamiento

Arquitectura YOLO26x de Ultralytics, un detector de objetos de una etapa con backbone y cabeza de detección estándar de la familia YOLO. El modelo tiene una única clase de salida, `ball`, y se ejecuta a tamaño de imagen 1280 px, resolución que queda fijada en el propio checkpoint (`imgsz=1280`).

Los pesos base son `yolo26x.pt` preentrenado en COCO. El ajuste fino se hizo sobre el dataset "tennis ball detection v6" de Viren Dhanwani en Roboflow Universe: 578 imágenes en total, 428 de entrenamiento y 100 de validación. Se entrenó durante 100 épocas con batch 8, aumentaciones por defecto de Ultralytics, ultralytics 8.4.235, en una única A100 de Google Colab durante 37 minutos. La receta completa está en `training/colab/train.ipynb` del repositorio tennisvision. No se documenta uso de RLHF, DPO ni técnicas de decodificación especulativa; no aplica en un detector.

La innovación destacable es puramente de resolución de entrada: pasar de 640 px a 1280 px para que los objetos de 3-8 píxeles de ancho queden por encima del stride mínimo de los anchors. El autor reporta que el mismo recetario a 1280 px con YOLO11x obtiene mAP50 0,916, mientras que a 640 px YOLO11x obtiene 0,000.

## Capacidades

- Detección de objetos de una sola clase: localiza la pelota de tenis con caja delimitadora y puntuación de confianza.
- Procesamiento de imagen a 1280 px, adecuado para objetos pequeños en planos de retransmisión.
- Inferencia por fotograma individual (sin memoria temporal propia).
- Compatible con la API de `ultralytics` (`YOLO(...).predict(...)`), incluyendo umbral de confianza configurable (el autor recomienda `conf=0.12`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un detector de visión, no un modelo de lenguaje.
- No tiene capacidades multilingües ni de generación de texto.
- Capacidad especial implícita: se combina con un filtro de movimiento externo (`tennisvision.detection.moving_ball`) que exige que el candidato difiera de los fotogramas 2 anteriores y 2 posteriores.

## Casos de uso

- Análisis de retransmisiones de tenis profesional: el modelo localiza la pelota fotograma a fotograma a 1280 px, donde una pelota de broadcast mide 3-8 px, y alimenta el pipeline tennisvision para reconstruir trayectorias. Es adecuado porque está ajustado específicamente a esa escala de objeto.
- Detección de pelota en tiempo real con filtro de movimiento: combinado con `moving_ball`, alcanza F1 0,920 en vídeo de broadcast real, suficiente para seguir la pelota durante el punto y descartar marcas de pista estáticas.
- Etiquetado asistido de nuevos datasets: usar el detector para preanotar fotogramas de partidos y revisar manualmente, reduciendo el coste de anotación de pelotas pequeñas.
- Analítica de golpeo y estadísticas de punto: integrado en tennisvision, la posición de la pelota por fotograma permite calcular trayectorias, botes y tiempos de vuelo para generar métricas de jugador y de golpeo.
- Investigación en visión deportiva: punto de partida reproducible (receta de entrenamiento pública, dataset CC BY 4.0) para experimentar con detección de objetos pequeños en vídeo deportivo.
- Control de calidad de pipelines de visión: servir como detector de referencia para comparar resoluciones de entrada (640 vs 1280 px) y demostrar el impacto del stride en objetos sub-10 px.
- Demo o prototipo de análisis de partidos amateur: aunque el autor advierte de menor rendimiento fuera de broadcast profesional, el modelo es lo bastante ligero para prototipos en una sola GPU.

## Benchmarks y rendimiento

Evaluación en el split de validación del dataset (100 imágenes, 101 pelotas). El mejor epoch se eligió sobre este split:

| Precision | Recall | mAP50 | mAP50-95 |
|---|---|---|---|
| 0,988 | 0,829 | 0,906 | 0,488 |

Evaluación en el split de test del dataset (50 imágenes, 50 pelotas), sin participación en entrenamiento ni en la selección de epoch:

| Precision | Recall | mAP50 | mAP50-95 |
|---|---|---|---|
| 0,931 | 0,880 | 0,901 | 0,500 |

El autor advierte de que Ultralytics reporta precision y recall en el umbral que maximiza F1 sobre el propio split, por lo que esos dos valores son ligeramente optimistas. Con 50 pelotas, el intervalo de confianza al 95 % del recall es amplio: [0,76, 0,94]. En el mismo split, el mismo recetario a 1280 px con YOLO11x obtiene mAP50 0,916, dentro del ruido; a 640 px, YOLO11x obtiene 0,000.

Evaluación en vídeo de broadcast propio: 129 fotogramas de 11 puntos de un partido profesional de 2026, con 115 pelotas visibles. Una detección cuenta si está a menos de 10 px del centro etiquetado. El material no es público.

| Configuracion | Precision | Recall | F1 [IC 95 %] |
|---|---|---|---|
| Modelo solo, conf >= 0,12 | 0,766 | 0,852 | 0,807 [0,708, 0,864] |
| Modelo + filtro de movimiento (conf >= 0,12, motion >= 25) | 0,937 | 0,904 | 0,920 [0,870, 0,951] |

Los umbrales se eligieron sobre 11 puntos distintos del mismo partido, no sobre los fotogramas de test. Los intervalos se obtienen remuestreando puntos completos, ya que los fotogramas de un mismo punto están correlacionados. La ganancia del filtro de movimiento, emparejada sobre los mismos puntos, es de +0,11 F1 [+0,07, +0,17].

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Al ser un YOLO26x a 1280 px, el consumo es moderado, pero no se publica cifra concreta.
- GPU de entrenamiento reportada: 1 × A100 (Google Colab), 37 minutos para 100 épocas con batch 8.
- GPU recomendadas para inferencia: no disponible. Por tamaño de la familia YOLO26x y resolución 1280 px, cabe previsiblemente en GPUs de consumo como RTX 4090 o superiores, pero no hay medición publicada.
- Cabe en consumer GPU: no confirmado en la información disponible.
- Opciones de despliegue: la model card solo documenta la API de `ultralytics` (`YOLO(hf_hub_download(...)).predict(...)`). No se documentan exportaciones a ONNX, TensorRT, OpenVINO ni integración con vLLM, llama.cpp, Ollama o TGI (ninguno aplica a un detector de visión).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tennisvision-ball (YOLO26x, 1280 px) | no disponible | imagen 1280 px | mAP50 0,901 en test; F1 0,920 con filtro de movimiento en broadcast | AGPL-3.0 | Hugging Face (`marcoaloisi/tennisvision-ball`) |
| YOLO11x a 1280 px, mismo recetario | no disponible | imagen 1280 px | mAP50 0,916 en el mismo split (dentro del ruido) | AGPL-3.0 (Ultralytics) | Pesos base Ultralytics |
| YOLO11x a 640 px, mismo recetario | no disponible | imagen 640 px | mAP50 0,000 (la mayoría de pelotas caen por debajo del stride mínimo) | AGPL-3.0 (Ultralytics) | Pesos base Ultralytics |
| Versión 2024 del mismo modelo (640 px) | no disponible | imagen 640 px | no convergió, el 43 % de las pelotas quedaban por debajo del stride mínimo | AGPL-3.0 | no disponible |

No se han identificado en la información proporcionada otros detectores de pelota de tenis open source comparables.

## Limitaciones y advertencias

- El modelo analiza un único fotograma: una pelota quieta (antes del saque o muerta tras el punto) es difícil de distinguir de las marcas de pista sin el filtro de movimiento, y el filtro la rechaza deliberadamente.
- El modelo solo dispara correctamente con el filtro de movimiento: por sí solo también activa sobre marcas de pista y motas con aspecto de pelota. Sin `tennisvision.detection.moving_ball` la precisión en broadcast cae de 0,937 a 0,766.
- Entrenado con un dataset pequeño (578 imágenes) y evaluado en un único partido y un único ángulo de cámara. Se esperan números inferiores en otras pistas, otras retransmisiones y vídeo amateur.
- Las métricas de precision y recall del split de validación y test son ligeramente optimistas por la forma en que Ultralytics elige el umbral de confianza.
- El intervalo de confianza del recall en test es amplio ([0,76, 0,94]) por contar solo con 50 pelotas.
- Licencia AGPL-3.0 heredada de los pesos base de Ultralytics: impone obligaciones de copyleft para uso en red y puede ser incompatible con productos comerciales cerrados. Verificar antes de uso en producción.
- Los datos de entrenamiento ("tennis ball detection" de Viren Dhanwani) están bajo CC BY 4.0, por lo que se requiere atribución.
- No se documentan sesgos específicos más allá de la limitación de dominio (un solo partido y ángulo).
- Riesgo de alucinación no aplica en el sentido de LLM, pero sí existe riesgo de falsos positivos sobre elementos estáticos de la pista si no se aplica el filtro de movimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marcoaloisi/tennisvision-ball
- Repositorio tennisvision: https://github.com/MarcoAloisi/tennisvision
- Receta de entrenamiento (notebook de Colab): https://github.com/MarcoAloisi/tennisvision/blob/main/training/colab/train.ipynb
- Dataset "tennis ball detection v6" (Viren Dhanwani, Roboflow Universe): https://universe.roboflow.com/viren-dhanwani/tennis-ball-detection/dataset/6
- Licencia CC BY 4.0 del dataset: https://creativecommons.org/licenses/by/4.0/
- Ultralytics (librería y pesos base YOLO26): https://github.com/ultralytics/ultralytics
