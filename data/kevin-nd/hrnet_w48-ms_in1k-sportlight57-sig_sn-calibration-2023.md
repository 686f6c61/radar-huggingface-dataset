# kevin-nd/hrnet_w48-ms_in1k-sportlight57-sig_sn-calibration-2023

## Resumen

El modelo `kevin-nd/hrnet_w48-ms_in1k-sportlight57-sig_sn-calibration-2023` es una red de deteccion de puntos clave (keypoint detection) basada en la arquitectura HRNet-W48, inicializada con pesos preentrenados de `hrnet_w48.ms_in1k` y ajustada especificamente sobre el conjunto de datos SoccerNet/SN-Calibration-2023 para la tarea de calibracion de camaras en retransmisiones de futbol. Lo desarrolla el usuario kevin-nd mediante el framework propio `cv_101` (PyTorch + PyTorch Lightning + TorchMetrics).

El modelo predice 57 puntos clave (modo `sportlight57`) sobre imagenes de 960x540 pixeles, que posteriormente se utilizan para estimar la geometria de la camara mediante una homografia (`solver_method: homography`). Con 68,46 millones de parametros y una salida de mapas de calor con stride de salida 2, resuelve el problema de recuperar la pose de camara en imagenes de campo de futbol sin necesidad de marcadores fisicos adicionales, un paso previo habitual en tareas de analitica deportiva como la homografia de campo o el tracking de jugadores.

Su relevancia actual es acotada pero concreta: se trata de un checkpoint especializado de un solo dominio (deportes, en concreto retransmisiones de futbol) que obtiene una puntuacion EvalAI de 0,4826 en la tarea de calibracion de SoccerNet 2023, con un error de reproyecion de lineas de 15,30 px y una precision de camara de 0,6696. Es una referencia util para quienes trabajan en vision por computador aplicada a deportes o quieran reproducir o comparar resultados en el benchmark SN-Calibration-2023.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HRNet-W48 (High-Resolution Network) con backbone `hrnet_w48.ms_in1k` y cabeza de 256 canales, stride de salida 2 |
| Parametros totales | 68.458.233 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de 960x540 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles, etiqueta de la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |
| Tarea | keypoint-detection (calibracion de camara) |
| Numero de puntos clave | 57 (`target_mode: sportlight57`) |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

La arquitectura es HRNet-W48, una red que mantiene representaciones de alta resolucion en paralelo a lo largo de todo el tronco mediante ramas multirresolucion conectadas por fusiones cruzadas. El modelo parte del backbone `hrnet_w48.ms_in1k` (preentrenado en ImageNet-1k) y anade una cabeza de deteccion de mapas de calor de 256 canales con `output_stride` 2 y 10 clases de salida (`num_classes: 10`) sobre 57 puntos clave. La entrada se redimensiona a 960x540 con `pad_multiple` 32, y las etiquetas se generan como Gaussianas con `sigma` 3,0 y sin fondo (`background: False`).

El entrenamiento se realizo con PyTorch Lightning y TorchMetrics en precision mixta `bf16-mixed`, con optimizador AdamW (weight decay 0,01), scheduler coseno, warmup ratio 0,05, learning rate inicial 3e-4, batch size 8 y hasta 50 epocas con early stopping (paciencia 8, min_delta 0,002) y reduccion de LR en meseta (factor 0,5, paciencia 8). El backbone se entreno a un 0,1 del LR base (`backbone_lr_mult: 0.1`), se aplicaron `use_compile` y EMA con decay 0,999, y se empleo aumento geometrico con probabilidad 0,5 y `pos_weight` 5,0. El entrenamiento usa imagenes del conjunto SoccerNet/SN-Calibration-2023, con la tarea `calibration-2023` y la solucion de homografia para derivar la calibracion de camara.

## Capacidades

- Deteccion de 57 puntos clave sobre imagenes de campo de futbol a 960x540 px.
- Estimacion de la geometria de la camara mediante homografia a partir de los puntos clave predichos.
- Localizacion de lineas y puntos de referencia del campo, con mapas de calor de resolucion fina (stride de salida 2).
- Produccion de metricas de calibracion (error de reproyecion de lineas, ratio de completitud, precision/recall de lineas).
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni razonamiento simbologico.
- No dispone de modo de pensamiento ni etiquetas think ni capacidades multimodales de texto-vision.
- Salida en formato tensorial de mapas de calor (10 canales) compatible con pipelines de PyTorch.

## Casos de uso

- Calibracion automatica de camaras en retransmisiones de futbol: el modelo predice los 57 puntos clave del campo y una homografia estimada a partir de ellos permite obtener la matriz de proyeccion camara-suelo para cada plano de una retransmision, necesaria para homografias posteriores de campo.
- Analitica deportiva y estadisticas avanzadas: la calibracion es el paso previo para ubicar jugadores y eventos en coordenadas canonicas del campo, de modo que el modelo actua como primer eslabon de un pipeline que luego mide distancias recorridas o zonas de actividad.
- Generacion de datos etiquetados de calibracion: al producir mapas de calor y homografias, se puede usar para preetiquetar automaticamente fotogramas nuevos y acelerar el etiquetado manual de nuevos conjuntos de datos de calibracion.
- Investigacion y reproduccion de benchmarks: sirve como linea base en SN-Calibration-2023 (EvalAI Score 0,4826) para contrastar arquitecturas o tecnicas de augmentation en la misma tarea.
- Integracion en retransmisiones aumentadas: los puntos predichos alimentan sistemas de graficos virtuales (lineas de fuera de juego, realidad aumentada sobre el campo) que requieren conocer la pose de camara en cada fotograma.
- Deteccion de lineas y puntos de campo para aplicaciones de video arbitraje o analisis de jugadas: la precision de lineas (0,6569) y el recall de lineas (0,9649) resultan utiles cuando se busca priorizar no perder lineas visibles aunque aumente el numero de falsos positivos.
- Prototipado de soluciones de vision deportiva: al estar disponible en safetensors y bajo licencia MIT, se puede cargar en un servicio PyTorch propio para validar flujos experimentales sin coste de licencia.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card sobre el conjunto de test de SoccerNet/SN-Calibration-2023 (no verificados):

| Metrica | Valor |
|---|---|
| Loss | 0,0000 |
| Keypoint L2 Error (px) | 6,8016 |
| test/accuracy | 0,8296 |
| Keypoint Precision | 0,8912 |
| Keypoint Recall | 0,9230 |
| PCK@2px | 0,5064 |
| PCK@5px | 0,8047 |
| PCK@10px | 0,8765 |
| PCK@50px | 0,9061 |
| Line Reprojection Error (px) | 15,3018 |
| Completeness Ratio (CR) | 0,7208 |
| Line Reproj. Precision | 0,6569 |
| Line Reproj. Recall | 0,9649 |
| Camera Accuracy | 0,6696 |
| EvalAI Score (CR x Acc) | 0,4826 |

Resultados de validacion (mejor checkpoint):

| Metrica | Valor |
|---|---|
| val/loss | 0,0000 |
| Keypoint L2 Error (px) | 7,9762 |
| val/accuracy | 0,8320 |
| Keypoint Precision | 0,8916 |
| Keypoint Recall | 0,9255 |
| PCK@2px | 0,4893 |
| PCK@5px | 0,7990 |
| PCK@10px | 0,8757 |
| PCK@50px | 0,9076 |
| Line Reprojection Error (px) | 14,6133 |
| Completeness Ratio (CR) | 0,7276 |
| Line Reproj. Precision | 0,6471 |
| Line Reproj. Recall | 0,9612 |
| Camera Accuracy | 0,6598 |
| EvalAI Score (CR x Acc) | 0,4800 |

Campo receptivo efectivo (ERF):

| Metrica | Valor |
|---|---|
| erf/stride_4_area50 | 0,0462 |
| erf/stride_4_area90 | 0,3432 |
| erf/stride_8_area50 | 0,0593 |
| erf/stride_8_area90 | 0,3897 |
| erf/stride_16_area50 | 0,0705 |
| erf/stride_16_area90 | 0,3819 |
| erf/stride_32_area50 | 0,1171 |
| erf/stride_32_area90 | 0,4650 |

No se han publicado en la informacion disponible comparaciones directas con otros modelos en el mismo benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada; con 68,46 millones de parametros en precision fp16/bf16 la huella de pesos ronda los 0,14 GB, aunque el pico de memoria depende de la resolucion de entrada (960x540) y del tamano de lote, que no se detalla.
- GPU recomendadas: no disponible; el entrenamiento se realizo en `bf16-mixed`, lo que sugiere GPU con soporte de bf16 (familia Ampere o superior).
- Encaje en GPU de consumo: no disponible de forma verificada; por tamano de pesos (0,3 GB el repositorio) es previsible que quepa en GPUs de consumo con al menos 4-8 GB de VRAM, pero no hay datos publicados en la model card.
- Opciones de despliegue: PyTorch y PyTorch Lightning (framework declarado). No se indica soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada con otros modelos de deteccion de puntos clave o calibracion de camaras (por ejemplo, variantes HRNet-W32, HRFormer u otros checkpoints de SN-Calibration-2023).

| Modelo | Parametros | Contexto/Entrada | Licencia | Disponibilidad | Rendimiento en SN-Calibration-2023 |
|---|---|---|---|---|---|
| kevin-nd/hrnet_w48-ms_in1k-sportlight57-sig_sn-calibration-2023 | 68,46 M | 960x540 px | MIT | Hugging Face | EvalAI 0,4826 (declarado) |
| Alternativa 1 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativa 2 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativa 3 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente sobre SoccerNet/SN-Calibration-2023; su rendimiento fuera de retransmisiones de futbol o de condiciones visuales similares no esta documentado y previsiblemente se degrada.
- Los resultados de los benchmarks son declarados por el autor y aparecen como no verificados (`verified: false` en el model-index); conviene reproducirlos antes de usarlos como referencia en produccion.
- El valor Loss 0,0000 en validacion y test es sospechoso de redondeo o de una metrica no informativa, por lo que no debe interpretarse como ausencia de error.
- Precision de lineas moderada (0,6569 en test) frente a un recall alto (0,9649): el modelo tiende a detectar mas lineas de las correctas, lo que puede generar falsos positivos en la estimacion de homografia.
- Accuracy de camara de 0,6696: aproximadamente un tercio de las estimaciones no alcanza el umbral de acierto, segun la definicion del benchmark.
- Sin cuantizaciones publicadas; no se han documentado variantes GGUF, ONNX ni formatos de despliegue ligero.
- Licencia MIT: permite uso comercial y modificacion, pero exige mantener el aviso de copyright y la licencia; no hay clausulas de uso responsable adicionales conocidas en la informacion disponible.
- No hay informacion sobre sesgos, alucinacion ni comportamiento fuera de distribucion, dado que es un modelo de vision y no generativo.
- Cero descargas y cero likes en el momento de la consulta, lo que indica que el modelo no cuenta con validacion comunitaria.
- La model card esta en ingles aunque el autor y la comunidad son mayoritariamente hispanohablantes; el campo `language: en` se refiere al idioma de la documentacion, no a capacidades linguisticas del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kevin-nd/hrnet_w48-ms_in1k-sportlight57-sig_sn-calibration-2023
- Conjunto de datos: https://huggingface.co/datasets/SoccerNet/SN-Calibration-2023
- Framework de entrenamiento cv_101: https://github.com/K-bNd/cv_101
