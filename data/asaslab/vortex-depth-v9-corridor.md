# ASASLab/vortex-depth-v9-corridor

## Resumen

Vortex-Depth-V9-Corridor (nombre en clave Lighthouse) es un modelo de estimacion de profundidad monocular y segmentacion semantica de 6 clases, especializado en entornos interiores de tipo pasillo. Lo desarrolla ASASLab y forma parte de la linea Vortex-Depth, siendo el checkpoint de produccion para corredores. Con 5,31 millones de parametros, emplea una arquitectura EfficientViT-B1 como encoder y dos decodificadores de convolucion transpuesta para producir mapas de profundidad en metros y logits de segmentacion a partir de imagenes RGB de 240x320.

El modelo se obtiene por destilacion de conocimiento desde el profesor DA3-Metric-Large y se afina desde el checkpoint multi-dominio vortex-depth-v6-pretrained sobre el corpus de pasillos LILocBench dynamics_0, capturado con una Intel RealSense D455 (unas 5.000 imagenes). Su relevancia practica radica en que alcanza un RMSE de 0,382 m en el benchmark de pasillos LILocBench y una latencia de aproximadamente 5 ms en Jetson Orin Nano con TensorRT FP16, lo que lo hace apto para navegacion robotica en tiempo real con ROS2.

La ficha se completa con los datos disponibles en la model card y el model-index oficiales; los campos no documentados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientViT-B1 encoder + dual transposed-convolution decoder (profundidad + segmentacion) |
| Parametros totales | 5,31 x 10^6 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; entrada RGB de 240 x 320) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (la model card menciona inferencia TensorRT FP16) |
| Idiomas soportados | No disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Checkpoint PyTorch (`best_depth_v9.pt`), cargado con `torch.load` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de dos cabezas sobre un backbone EfficientViT-B1: un decodificador de convolucion transpuesta genera profundidad en metros con forma `[B, 1, 240, 320]` y otro produce logits de segmentacion de 6 clases con forma `[B, 6, 240, 320]`. La entrada es RGB a 240x320, con normalizacion ImageNet aplicada dentro del propio forward pass. La inicializacion parte de vortex-depth-v6-pretrained (Cornerstone), un checkpoint multi-dominio preentrenado.

El afinado se realizo sobre LILocBench `dynamics_0` (Intel RealSense D455, aproximadamente 5.000 frames de pasillo) durante 50 epocas, con optimizador AdamW, learning rate de 3 x 10^-5 para el encoder y 3 x 10^-4 para el decoder, cosine annealing y batch size 16. La funcion de perdida combina berHu para profundidad, entropia cruzada para segmentacion y suavizado edge-aware, ponderados con Kendall y `log sigma^2` limitado a `[-2, 2]`. El proceso de destilacion usa DA3-Metric-Large como profesor. El pipeline completo de entrenamiento de la linea consta de cuatro etapas secuenciales, de las cuales la model card describe la primera (preentrenamiento ImageNet con timm, ~1,3 x 10^6 etiquetas de clasificacion) y la segunda (preentrenamiento multi-dominio), quedando el resto truncado en la informacion disponible.

## Capacidades

- Estimacion de profundidad monocular en metros a partir de una unica imagen RGB de 240x320.
- Segmentacion semantica densa de 6 clases en paralelo a la profundidad.
- Inferencia de baja latencia (~5 ms en Jetson Orin Nano con TensorRT FP16), adecuada para bucles de control robotico.
- Integracion con ROS2 y con un nodo de fusion por confianza que combina lecturas ToF y salida del modelo por pixel, con anclaje de escala mediana por frame.
- Validacion en bucle cerrado en simulacion (Gazebo Fortress) con paridad de navegacion frente a profundidad ground-truth.
- No dispone de capacidades de generacion de texto, tool calling, agentes ni procesamiento multilingue, al ser un modelo puramente visual.

## Casos de uso

- Navegacion autonoma en pasillos institucionales: el modelo proporciona profundidad estructurada a 5 ms por frame, lo que permite alimentar planificadores locales en robots moviles con requisitos de tiempo real y sin necesidad de GPU de datacenter.
- Fusion sensorial ToF + profundidad aprendida: el nodo de fusion descrito en la model card usa la prediccion V9 como respaldo cuando la confianza del sensor ToF cae por debajo de 0,5 o la lectura queda fuera del rango 0,05-10 m, anclando la escala por frame con la mediana de los pixeles ToF validos.
- Percepcion para robots de servicio en plantas de oficina o hospitales: la segmentacion de 6 clases permite separar paredes, suelo y obstaculos en pasillos con iluminacion uniforme o fluorescente, el dominio de entrenamiento declarado.
- Despliegue embebido en Jetson Orin Nano: el checkpoint en FP16 con TensorRT cabe en el presupuesto termico de plataformas embebidas y mantiene la tasa de exito de navegacion (9/10 semillas) frente a ground-truth.
- Validacion en simulacion Gazebo Fortress: el modelo se ha probado en bucle cerrado con tiempos hasta objetivo de 17,99 +/- 0,45 s y cero colisiones, lo que permite usarlo como sustituto de sensores de profundidad en pruebas de planificadores.
- Ahorro de sensores en flotas de robotica: al sustituir o respaldar sensores de profundidad dedicados en rutas fijas de pasillo, reduce el coste por unidad y el peso del robot.
- Generacion de mapas de ocupacion 2D: la profundidad en metros y la segmentacion permiten construir rejillas de ocupacion locales para SLAM en entornos de corredor.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Corridor Depth Estimation | LILocBench dynamics_0 (RealSense D455) | RMSE (m) | 0,382 |
| Monocular Indoor Depth Estimation | NYU Depth V2 (val) | RMSE (m) | 1,553 |

Resultados de navegacion en bucle cerrado (Gazebo Fortress, 10 semillas):

| Fuente de profundidad | Tasa de exito | Tiempo hasta objetivo | Colisiones |
|---|---|---|---|
| Ground-truth depth | 9 / 10 | 17,77 +/- 0,90 s | 0 |
| V9 (TensorRT FP16) | 9 / 10 | 17,99 +/- 0,45 s | 0 |

La model card indica tambien que el mIoU de segmentacion en NYU val cae a 31,6 % frente al 63,7 % de V5 (Atlas) como consecuencia del afinado en un unico dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5,31 millones de parametros y entrada 240x320, el modelo es muy ligero y cabe en cualquier GPU consumer, pero no se publica una cifra de VRAM.
- GPU recomendadas: Jetson Orin Nano (referencia del autor, ~5 ms con TensorRT FP16). No se documentan otras GPU.
- Cabe en GPU consumer: si, por tamano del modelo, aunque no se especifican modelos concretos.
- Opciones de despliegue: PyTorch (`torch.load` + `build_student`), TensorRT FP16; integracion con ROS2 mediante nodo de fusion ToF + modelo. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision).
- Latencia y throughput: ~5 ms por inferencia en Jetson Orin Nano con TensorRT FP16 (equivalente a ~200 FPS teoricos en esa plataforma, segun la latencia declarada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vortex-Depth-V9-Corridor (Lighthouse) | 5,31 x 10^6 | RGB 240x320 | RMSE 0,382 m en LILocBench pasillos; 1,553 m en NYU val | MIT | Hugging Face (ASASLab) |
| Vortex-Depth-V5-General (Atlas) | No disponible | No disponible | mIoU NYU 63,7 %; profundidad indoor general | No disponible | Hugging Face (ASASLab) |
| Vortex-Depth-V6-Pretrained (Cornerstone) | No disponible | No disponible | Base multi-dominio para afinado | No disponible | Hugging Face (ASASLab) |
| DA3-Metric-Large | No disponible | No disponible | Profesor de destilacion de la linea | No disponible | No disponible |
| DA3-Small | No disponible | No disponible | Referencia zero-shot para superficies reflectantes | No disponible | No disponible |

## Limitaciones y advertencias

- Especializacion extrema en pasillos: en salas abiertas o espacios sin pared trasera en el rango 6-15 m las predicciones se vuelven estructuralmente inconsistentes; el autor recomienda V5 o V6 en esos casos.
- Superficies reflectantes fuera de distribucion (granito, metal pulido, agua, espejos grandes): el modelo solo ha visto vidrio en LILocBench y no generaliza a otras superficies especulares; se recomienda DA3-Small zero-shot.
- Escenas exteriores: fuera de distribucion, no recomendado.
- Segmentacion general degradada: mIoU de 31,6 % en NYU val frente a 63,7 % de V5, consecuencia del afinado en un unico dominio.
- Escala absoluta: el modelo no necesita precision absoluta de escala porque el runtime la ancla por frame con la mediana de pixeles ToF validos; usarlo sin ese nodo de fusion puede introducir deriva de escala.
- Sesgos conocidos: no se documentan sesgos especificos; al entrenarse solo con datos de pasillos de Bonn (LILocBench) puede tener sesgo de dominio hacia ese tipo de arquitectura y condiciones de iluminacion.
- Riesgo de alucinacion: no aplica en el sentido de texto; en profundidad se traduce en predicciones estructuralmente inconsistentes fuera de distribucion.
- Licencia MIT: permite uso comercial sin restricciones declaradas, pero el autor no ofrece garantias de rendimiento fuera del dominio de pasillos.
- Caveat de produccion: el fallo unico en las pruebas de navegacion (1/10) es compartido con la configuracion ground-truth, lo que sugiere un modo de fallo del planificador, no del modelo; aun asi, conviene validar en el entorno real antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/ASASLab/vortex-depth-v9-corridor
- Modelo base: https://huggingface.co/ASASLab/vortex-depth-v6-pretrained
- Modelo general recomendado para otros entornos: https://huggingface.co/ASASLab/vortex-depth-v5-general
- Dataset LILocBench: no disponible como enlace directo en la informacion proporcionada
- Dataset NYU Depth V2: https://huggingface.co/datasets/sayakpaul/nyu_depth_v2
