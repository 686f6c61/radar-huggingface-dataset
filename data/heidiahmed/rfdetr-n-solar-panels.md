# HeidiAhmed/rfdetr-n-solar-panels

## Resumen

RF-DETR-N 384 es un detector de objetos de una sola clase especializado en localizar paneles solares en teselas de imagenes aereas de alta resolucion. Lo desarrolla HeidiAhmed en el contexto del proyecto HOT fAIr (Humanitarian OpenStreetMap Team), y es el modelo que hay detras del paquete `rfdetr_n_solar_panels` de la plataforma fAIr. El trabajo de modelado, los entrenamientos y las evaluaciones estan documentados en el repositorio publico OmdenaAI/HOTOSM-fAIr-Solar-Panels.

Tecnicamente es un RF-DETR-N (variante nano) con encoder DINOv2-small con atencion en ventanas, 2 capas de decodificador y 300 queries, con entrada fija de 384 x 384 pixeles. Parte de los pesos COCO de Roboflow (Apache-2.0) y se ha afinado sobre el conjunto de paneles solares de Freetown (Sierra Leona), con teselas aereas de 256 px a zoom 21 y una caja por conjunto de paneles.

Su relevancia practica esta en el despliegue: con 30,1 M parametros y una exportacion ONNX estatica de lote 1, corre en CPU a unos 193 ms por tesela de extremo a extremo (170 ms solo la inferencia) en un portatil de 12 nucleos, lo que lo hace viable en el objetivo de servicio de fAIr (2 vCPU, 4 GB). La licencia es Apache-2.0, provisional a la espera de confirmacion por parte de HOT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR-N (DINOv2-small con encoder en ventanas, 2 capas de decodificador, 300 queries) |
| Parametros totales | 30,1 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (deteccion de objetos, entrada fija 384 x 384) |
| Tipos de cuantizacion | no disponible (se distribuye checkpoint PyTorch y ONNX float32) |
| Idiomas soportados | no aplica (vision; sin capacidades de texto) |
| Licencia | Apache-2.0 (provisional, pendiente de confirmacion por HOT) |
| Formato de pesos | `.pth` (PyTorch, pesos EMA, rfdetr 1.12.1) y `.onnx` (opset 17, lote estatico 1, entrada `[1, 3, 384, 384]` float32 NCHW RGB) |

## Arquitectura y entrenamiento

El modelo es un detector DETR-like con backbone DINOv2-small de atencion en ventanas, dos capas de decodificador y 300 queries de objeto. La salida son cajas axis-aligned normalizadas respecto a la entrada y una unica clase (`solar_panel`), sin mascaras ni poligonos. La exportacion ONNX produce dos tensores: `dets [1, 300, 4]` y `labels [1, 300, 2]`, donde la primera columna de `labels` es el logit de la clase y se aplica sigmoide para obtener la puntuacion.

El entrenamiento parte de los pesos COCO de RF-DETR-N publicados por Roboflow. Se uso el split de entrenamiento del conjunto de Freetown (teselas aereas de 256 px a zoom 21, una caja por conjunto de paneles) y el split de validacion para todas las decisiones (epoca, umbral de confianza); el split de test se leyo una sola vez. La receta fue un schedule coseno de 40 epocas con EMA y early stopping sobre el mAP de validacion EMA (paciencia 10; la ejecucion se detuvo tras 12 epocas), lote 4 con 4 pasos de acumulacion, AdamW, semilla 0, entrenamiento multi-escala, volteos horizontal y vertical, y degradacion de zoom en linea (cada epoca cada tesela se submuestrea por 2, 4 u 8 y se reescala, de modo que el modelo ve imagenes equivalentes a zoom 20, 19 y 18).

La exportacion ONNX se verifico contra el checkpoint PyTorch sobre el split de test completo de Freetown en cuatro niveles de zoom: todas las cajas coincidieron a IoU 0,8, con AP50 y F1 identicos hasta tres decimales y una diferencia media de puntuacion inferior a 0,001.

## Capacidades

- Deteccion de objetos de una sola clase: localiza paneles solares (conjuntos de paneles) en teselas aereas de alta resolucion.
- Salida de cajas axis-aligned normalizadas, con puntuacion de confianza por deteccion.
- Robustez parcial a cambios de zoom: entrenado con degradacion sintetica para operar en zoom 21, 20 y 19.
- Inferencia en CPU mediante ONNX Runtime, sin GPU, con entrada fija de 384 x 384.
- Fine-tuning disponible a partir del checkpoint PyTorch (requiere `rfdetr==1.12.1`).
- Transferencia a nuevas areas geograficas mediante ajuste fino con pocas teselas etiquetadas.
- No soporta tool calling, agentes, razonamiento multi-paso, texto ni capacidades multilingues: es exclusivamente un modelo de vision para deteccion.

## Casos de uso

- Mapeo de infraestructura solar a escala urbana: procesar lotes de teselas aereas de zoom 21 o 20 para generar inventarios de paneles solares en una ciudad, con precision y recall en torno a 0,80 a umbral 0,5.
- Integracion en la plataforma HOT fAIr: el modelo es el motor del paquete `rfdetr_n_solar_panels`, por lo que se usa directamente para asistir a mapeadores humanitarios en la digitalizacion de tejados con paneles.
- Despliegue en servidores modestos: gracias a sus 30,1 M parametros y a la exportacion ONNX, puede servirse en el objetivo de fAIr de 2 vCPU y 4 GB, sin GPU.
- Analisis de imagenes mas gruesas (zoom 19): para fuentes de imagenes con menor resolucion, mantiene AP50 de 0,864 y F1 de 0,772, aceptable para inventarios aproximados.
- Adaptacion a nuevas regiones: con 150 a 170 teselas etiquetadas de una zona nueva y 10 epocas de ajuste fino a learning rate 2e-5, se pasa de AP50 0,753 en zero-shot a 0,947 (caso de Kakuma, Kenia).
- Estimacion de adopcion solar y planificacion energetica: contar y localizar conjuntos de paneles por zona para estudios de penetracion fotovoltaica.
- Filtrado previo en pipelines de anotacion: usar el modelo para pre-anotar cajas y reducir el trabajo manual de etiquetado, dado su bajo coste de inferencia en CPU.

## Benchmarks y rendimiento

Split de test de Freetown (960 teselas, 383 con paneles, 657 cajas, 577 teselas vacias), umbral de confianza 0,5 elegido en validacion. Los niveles de zoom 20 a 18 son las mismas teselas degradadas por 2, 4 y 8.

| Zoom | AP50 | F1 | Precision | Recall |
|---|---|---|---|---|
| 21 (nativo) | 0,894 | 0,802 | 0,80 | 0,80 |
| 20 | 0,897 | 0,801 | 0,80 | 0,80 |
| 19 | 0,864 | 0,772 | 0,82 | 0,73 |
| 18 | 0,714 | 0,603 | 0,81 | 0,48 |

Otros datos reportados:

| Metrica | Valor |
|---|---|
| Falsos positivos en 577 teselas vacias (zoom 21) | 14,6 por km2 |
| Recall en paneles menores de 16 px | 0,31 (casi todas cajas cortadas por el borde de tesela) |
| Transferencia zero-shot a Kakuma, Kenia (4,97 cm/px) | AP50 0,753; F1 0,705 |
| Tras fine-tuning de 10 epocas (lr 2e-5, 150-170 teselas) | AP50 0,947; F1 0,925 |
| Inferencia CPU ONNX Runtime 1.23, lote 1, tesela 256 px extremo a extremo | 193 ms de mediana (12 nucleos, 8 hilos, en reposo); `session.run` solo 170 ms |

No se han publicado comparaciones con otros detectores en la informacion disponible, aunque la model card remite al repositorio OmdenaAI/HOTOSM-fAIr-Solar-Panels para la comparativa con otros detectores.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso CPU; con 30,1 M parametros en float32 el modelo ocupa del orden de 120 MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer (menos de 1 GB de VRAM en la practica).
- GPU recomendadas: cualquier GPU moderna sirve; no se han publicado cifras de latencia en GPU. Para CPU, un procesador de 12 nucleos con 8 hilos rinde los 193 ms por tesela reportados.
- Cabe en GPU consumer: si, en cualquier RTX o equivalente; el caso de uso declarado es CPU.
- Opciones de despliegue: ONNX Runtime (CPU, proveedor `CPUExecutionProvider`), PyTorch con `rfdetr==1.12.1`, y la plataforma HOT fAIr. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 193 ms por tesela de 256 px de extremo a extremo en CPU (lectura, redimensionado, inferencia y decodificacion); 170 ms solo `session.run`. Cifras para el objetivo de servicio de fAIr (2 vCPU, 4 GB) estan en el paquete de modelo de fAIr.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada. La model card indica que la comparacion con otros detectores esta en el repositorio OmdenaAI/HOTOSM-fAIr-Solar-Panels, pero no se incluyen sus cifras.

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| RF-DETR-N 384 solar panels | 30,1 M | 384 x 384 | Apache-2.0 (provisional) | Hugging Face (`.pth`, `.onnx`) |
| Alternativas de deteccion | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado en una sola ciudad y a una sola resolucion de suelo; la precision zero-shot en otras zonas baja (AP50 0,753 en Kakuma frente a 0,894 en Freetown), aunque unas pocas teselas etiquetadas recuperan la mayor parte del rendimiento.
- Las imagenes mas gruesas que zoom 19 pierden recall (0,48 a zoom 18); la degradacion usada en entrenamiento y evaluacion es sintetica (submuestreo de teselas de zoom 21), no imagen gruesa real.
- Una sola semilla de entrenamiento; el ruido de semilla medido en esta familia de modelos es de aproximadamente 0,01 AP50 y 0,05 F1 a zoom nativo.
- Salida de cajas, no poligonos: una caja axis-aligned por conjunto de paneles, sin segmentacion.
- Recall bajo en paneles de menos de 16 px (0,31), en su mayoria cajas cortadas por el borde de la tesela.
- Tasa de falsos positivos de 14,6 por km2 en teselas vacias a zoom 21, relevante para inventarios donde la precision importe.
- Licencia Apache-2.0 provisional, pendiente de confirmacion por HOT; los datos de entrenamiento (conjunto de Freetown del proyecto HOT fAIr) tienen sus propias licencias de imagen y etiquetas, que deben revisarse por separado para uso comercial.
- No es un modelo de lenguaje: no genera texto, no admite instrucciones ni razonamiento, y no tiene capacidades multilingues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HeidiAhmed/rfdetr-n-solar-panels
- Repositorio del proyecto (OmdenaAI/HOTOSM-fAIr-Solar-Panels): https://github.com/OmdenaAI/HOTOSM-fAIr-Solar-Panels
- Plataforma HOT fAIr (modelos): https://github.com/hotosm/fAIr-models
