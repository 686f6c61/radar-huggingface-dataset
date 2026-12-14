# marcoaloisi/tennisvision-ball

## Resumen

Tennisvision-ball es un detector de objetos de una sola clase (`ball`) especializado en localizar la pelota de tenis en retransmisiones televisivas. Lo desarrolla Marco Aloisi como componente del pipeline open source tennisvision, que convierte un punto de tenis en analiticas de jugadores, pelota y golpeos. El modelo es un YOLO26x de Ultralytics afinado a 1280 px sobre el checkpoint COCO `yolo26x.pt`, y se distribuye en formato PyTorch (`.pt`) para su uso con la libreria Ultralytics.

La relevancia tecnica del modelo esta en el problema que aborda: en una retransmision profesional, la pelota ocupa entre 3 y 8 px de ancho, por lo que la version de 2024, entrenada a 640 px, no llegaba a aprender (el 43% de las pelotas de entrenamiento caian por debajo del stride del ancla mas pequena). La version actual sube la resolucion de entrada a 1280 px y anade, en el pipeline, un filtro de movimiento temporal que descarta candidatos estaticos y marcas de pista.

El modelo es deliberadamente pequeno en alcance: un unico objeto, un unico dominio (video de tenis) y un dataset de entrenamiento de 578 imagenes. No es un modelo de lenguaje ni un detector generalista; es una pieza de vision por computador para analitica deportiva, con licencia AGPL-3.0 heredada de los pesos base de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26x (Ultralytics), detector de objetos de una etapa, una clase |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 1280 px) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en `.pt`; Ultralytics soporta exportacion a ONNX, TensorRT, etc., pero no se documenta en la model card) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 (heredada de los pesos base YOLO26 de Ultralytics) |
| Formato de pesos | PyTorch (`.pt`, checkpoint `ball_v2_1280.pt`) |

## Arquitectura y entrenamiento

Se trata de un detector YOLO26x de Ultralytics, una arquitectura de deteccion de objetos de una etapa basada en CNN con cabeza de prediccion densa. El modelo parte de los pesos preentrenados en COCO (`yolo26x.pt`) y se afina con una unica clase, `ball`, a una resolucion de entrada de 1280 px, que el checkpoint conserva como `imgsz` por defecto. El ajuste fino se realizo durante 100 epocas con batch 8, aumentaciones por defecto de Ultralytics y una sola GPU A100 (Google Colab), con un tiempo de entrenamiento de 37 minutos.

Los datos de entrenamiento proceden del dataset publico "tennis ball detection v6" de Viren Dhanwani en Roboflow Universe: 578 imagenes en total, de las cuales 428 son de entrenamiento y 100 de validacion. No se documenta el numero de tokens ni composicion adicional porque no aplica; tampoco se menciona RLHF, DPO ni tecnicas de alineacion, al no ser un modelo generativo. La innovacion tecnica destacable es el aumento de resolucion a 1280 px para capturar objetos de 3-8 px, combinado en el pipeline con un filtro de movimiento temporal (`tennisvision.detection.moving_ball`) que exige que el candidato difiera de los fotogramas 2 anteriores y 2 posteriores.

## Capacidades

- Deteccion de la pelota de tenis en fotogramas individuales de video de retransmision, con una unica clase de salida (`ball`).
- Localizacion precisa de objetos de pequeno tamano (3-8 px) gracias a la resolucion de entrada de 1280 px.
- Integracion con el pipeline tennisvision para analitica de puntos, jugadores y golpeos.
- Filtrado de falsos positivos mediante el filtro de movimiento temporal del pipeline (no integrado en el modelo).
- Inferencia mediante la libreria Ultralytics (`YOLO.predict`), con umbral de confianza configurable (se recomienda `conf=0.12` con filtro de movimiento, o `conf>=0.15` sin el).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision general, audio ni capacidades multilingues; es exclusivamente un detector de objetos de dominio especifico.

## Casos de uso

- Analitica de retransmisiones de tenis: el modelo localiza la pelota en cada fotograma y, combinado con el filtro de movimiento, permite reconstruir la trayectoria del punto para generar estadisticas de golpeo y posicionamiento.
- Seguimiento de trayectoria de la pelota: al detectar la pelota a 1280 px en fotogramas consecutivos, se puede alimentar un tracker para estimar velocidad y direccion del golpe.
- Generacion automatica de clips y resumenes: la deteccion de la pelota en movimiento permite segmentar puntos y extraer momentos clave de un partido sin intervencion manual.
- Arbitraje asistido y revision de jugadas: la localizacion de la pelota en el fotograma permite comprobar si impacto dentro o fuera de la pista en puntos dudosos.
- Investigacion en vision deportiva: sirve como baseline reproducible para experimentos de deteccion de objetos pequenos en video, con metricas publicadas sobre validacion y sobre footage propio.
- Integracion en pipelines de analitica deportiva open source: al ser un componente del proyecto tennisvision, se puede desplegar junto al resto del pipeline para procesar partidos completos de forma automatizada.
- Prototipado de sistemas de entrenamiento: permite a entrenadores y analistas revisar la colocacion de la pelota en sesiones grabadas, aunque con las cautelas de dominio indicadas en limitaciones.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de validacion del dataset (100 imagenes, 101 pelotas):

| Precision | Recall | mAP50 | mAP50-95 |
|---|---|---|---|
| 0.988 | 0.829 | 0.906 | 0.488 |

Resultados sobre footage propio de retransmision (129 fotogramas de 11 puntos de un partido profesional de 2026, 115 pelotas visibles; se cuenta una deteccion si esta a menos de 10 px del centro etiquetado):

| Configuracion | Precision | Recall | F1 |
|---|---|---|---|
| Modelo solo, conf >= 0.15 | 0.766 | 0.852 | 0.807 |
| Modelo + filtro de movimiento (conf >= 0.12, motion >= 25) | 0.937 | 0.904 | 0.920 |

Los umbrales se eligieron sobre 11 puntos distintos del mismo partido, no sobre los fotogramas de test. Con 115 pelotas, diferencias de aproximadamente 0.03 F1 estan dentro del ruido. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un YOLO26x a 1280 px, se espera un consumo moderado, pero no se documenta en la model card.
- GPU recomendadas: el entrenamiento se realizo en una A100 (Google Colab); para inferencia se puede usar cualquier GPU compatible con PyTorch y Ultralytics.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del repositorio (0.1 GB) y la naturaleza del modelo, aunque no se confirma en la documentacion.
- Opciones de despliegue: libreria Ultralytics (PyTorch); el ecosistema Ultralytics permite exportar a otros formatos (ONNX, TensorRT, etc.), pero no se detalla en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones directas con otros detectores de pelota de tenis en la informacion proporcionada. Como referencia de categoria, se podria comparar con otros detectores YOLO de Ultralytics afinados para deportes, pero no se aportan numeros que permitan una comparativa rigurosa.

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tennisvision-ball (YOLO26x) | no disponible | 1280 px | mAP50 0.906 (val); F1 0.920 (footage propio con filtro) | AGPL-3.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo analiza un unico fotograma: una pelota estatica (antes de un saque o muerta tras el punto) es dificil de distinguir de marcas de pista sin el filtro de movimiento, y el filtro la rechaza deliberadamente.
- Entrenado con un dataset pequeno (578 imagenes) y evaluado en un unico partido y un unico angulo de camara; se esperan numeros inferiores en otras pistas, otras retransmisiones y footage amateur.
- El modelo por si solo genera falsos positivos en marcas de pista y manchas con aspecto de pelota; requiere el filtro de movimiento del pipeline para alcanzar el F1 reportado.
- Licencia AGPL-3.0 heredada de los pesos base de Ultralytics: impone obligaciones de copyleft para uso en red y puede condicionar el uso comercial en productos derivados.
- Los datos de entrenamiento ("tennis ball detection" de Viren Dhanwani) estan bajo CC BY 4.0 y requieren atribucion.
- No es un modelo de lenguaje ni un detector generalista: no soporta texto, audio, tool calling ni razonamiento; su uso esta limitado a deteccion de pelota de tenis en video.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de detecciones espurias (falsos positivos) en escenas con marcas o ruido visual.
- El footage de test propio no se ha liberado, lo que limita la reproducibilidad exacta de las metricas sobre retransmision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marcoaloisi/tennisvision-ball
- Repositorio del pipeline tennisvision: https://github.com/MarcoAloisi/tennisvision
- Dataset de entrenamiento (Roboflow Universe, Viren Dhanwani): https://universe.roboflow.com/viren-dhanwani/tennis-ball-detection/dataset/6
- Licencia CC BY 4.0 del dataset: https://creativecommons.org/licenses/by/4.0/
- Ultralytics (framework y pesos base YOLO26): no se proporciona enlace explicito en la informacion disponible.
