# ds-hub-sochi/barbell-endpoints-rfdetr-v6

## Resumen

Barbell Endpoints RF-DETR v6 es un modelo de deteccion de puntos clave (keypoint detection) desarrollado por el usuario ds-hub-sochi, especializado en localizar los dos extremos exteriores de las mangas de una barra olimpica en imagenes capturadas por una camara frontal. El modelo devuelve dos puntos ordenados (`left_end`, `right_end`) en pixeles de la imagen original, lo que permite alimentar sistemas de seguimiento de levantamiento de pesas, analisis de trayectoria de la barra y correccion tecnica en tiempo real.

Tecnicamente se trata de un RF-DETR Keypoint Preview con resolucion de entrada de 576x576, afinado sobre un dataset propio de 20.000 fotogramas extraidos de 2.308 videos, del que quedaron 6.193 imagenes de entrenamiento, 1.032 de validacion y 1.158 de test tras el filtrado. Se distribuye en formato ONNX (con soporte TensorRT 10 y cache de motor) y tambien como checkpoint PyTorch (`endpoints-v6.pth`) junto a su configuracion JSON.

Su relevancia practica radica en el pipeline completo que acompania al modelo: un refinador GPU (`hard-refiner-gpu.ts`) que reajusta las coordenadas sobre dos recortes, y una estrategia de consenso entre el fotograma directo y su reflejo horizontal. Segun la model card, esta combinacion reduce el P95 de error de extremo a 7,18 px frente a 31,36 px de una alternativa YOLO con corrector, manteniendo una latencia P95 de 9,74 ms en H100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-Time Detection Transformer) Keypoint Preview 576 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es modelo linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`endpoints.onnx`), PyTorch checkpoint (`endpoints-v6.pth`), TensorRT engine en cache, configuracion JSON |
| Resolucion de entrada | 576x576 |
| Pipeline | keypoint-detection |
| Libreria | rfdetr (version 1.12.1) |
| Tamano del repositorio | 0,3 GB |
| Salida | dos puntos ordenados (`left_end`, `right_end`) en pixeles originales; puede ser vacia si ambos no superan el umbral de confianza |

## Arquitectura y entrenamiento

El modelo parte de RF-DETR Keypoint Preview, un detector basado en transformer (familia DETR adaptada a deteccion en tiempo real) especializado en keypoints, con entrada fija de 576x576 y salida de dos puntos ordenados. Sobre esa base se realizo un ajuste fino supervisado con anotaciones generadas mediante un pipeline de etiquetado asistido (la model card menciona "GPT-6.2 Sol" con refinamiento sobre recortes ampliados para el conjunto de entrenamiento).

El dataset v6 contiene 20.000 fotogramas procedentes de 2.308 videos. Tras los controles de calidad y la verificacion de splits, se conservaron 6.193 imagenes de entrenamiento, 1.032 de validacion y 1.158 de test. No se especifican en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un modelo de vision de este tipo).

La innovacion tecnica principal no esta solo en el detector, sino en el pipeline de inferencia que lo acompana: se ejecuta el modelo sobre el fotograma original y sobre su version reflejada horizontalmente, se combinan las predicciones coherentes y despues se aplica un refinador sobre dos recortes (`hard-refiner-gpu.ts`) para ajustar las coordenadas finales. El ejemplo de la model card usa `flip_pair=True` y umbral 0,25.

## Capacidades

- Deteccion de dos puntos clave ordenados (`left_end`, `right_end`) sobre los extremos exteriores de las mangas de una barra olimpica.
- Salida en pixeles de la imagen original, lista para alimentar trackers o calculos geometricos.
- Gestion de ausencia de deteccion: devuelve resultado vacio si ambos puntos no superan el umbral de confianza.
- Pipeline de consenso con imagen reflejada horizontalmente para reducir falsos positivos.
- Refinamiento de coordenadas sobre dos recortes mediante modulo GPU dedicado.
- Inferencia acelerada con ONNX Runtime GPU + TensorRT 10 (con cache de motor en el primer arranque).
- Compatibilidad con PyTorch + CUDA y OpenCV para la carga y preprocesado de imagenes.
- Soporte de reentrenamiento: el repositorio incluye `TRAINING.md` con guia para preparar anotaciones, validar splits, realizar fine-tuning y comparar con YOLO sobre grabaciones reservadas.
- No dispone de capacidades de generacion de texto, vision general, tool calling ni razonamiento multi-paso: es un modelo puramente perceptivo de vision por computador.

## Casos de uso

- Seguimiento de trayectoria de la barra en levantamiento de pesas: el modelo entrega las coordenadas de ambos extremos por fotograma, lo que permite reconstruir la trayectoria de la barra y calcular desplazamiento vertical, horizontal y velocidad en analisis de arrancada, dos tiempos y press de banca.
- Correccion tecnica automatica en tiempo real: con 9,74 ms de latencia P95 en H100, el modelo puede alimentar un bucle de feedback visual que marque desviaciones de la barra respecto a la vertical durante la ejecucion del movimiento.
- Analisis de video post-entrenamiento: procesar grabaciones completas de sesiones para generar metricas de consistencia tecnica (P95 de error de angulo de 0,35 grados en el test v6) y comparar intentos entre sesiones.
- Arbitraje asistido en competiciones: dado que el modelo devuelve los extremos con precision sub-10 px en 1.079 de 1.158 intentos del test v6, puede usarse como senal auxiliar para revisar intentos dudosos o verificar la posicion final de la barra.
- Integracion en aplicaciones de gimnasio con camara fija: el pipeline esta pensado para camaras frontales fijas, por lo que encaja en instalaciones de box de halterofilia donde la posicion de la camara es estable.
- Reentrenamiento para dominios propios: el repositorio incluye guia de fine-tuning y comparacion con YOLO, lo que permite adaptar el modelo a otras camaras, fondos o tipos de barra (por ejemplo, barras no olimpicas o entornos con iluminacion distinta).
- Control de calidad en pipelines de datos deportivos: usar el modelo como filtro para descartar fotogramas donde la barra no es visible o esta ocluida, antes de pasarlos a etapas de analisis mas costosas.
- Desarrollo de sistemas de vision para aplicaciones de fuerza: el formato ONNX + TensorRT facilita desplegar el modelo en servidores con GPU o en dispositivos edge compatibles con TensorRT.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test v6 (1.158 imagenes, 199 intentos de una misma sesion de grabacion):

| Metrica en test v6 | YOLO + corrector | RF-DETR v6 + corrector |
|---|---:|---:|
| Ambos extremos dentro de 10 px | 1007/1158 | 1079/1158 |
| P95 de error de extremo (px) | 31,36 | 7,18 |
| P95 de error de angulo (grados) | 0,63 | 0,35 |
| P95 de latencia en H100 (ms) | 16,68 | 9,74 |

Resultados adicionales reportados:

| Conjunto | YOLO + corrector | RF-DETR v6 + corrector |
|---|---:|---:|
| Muestra adicional de 215 fotogramas de otras grabaciones | 164/215 | 199/215 |
| Conjunto de Sajalin (76 imagenes) | 66/76 | 61/76 (con empeoramiento del P95 de error de angulo) |

La model card advierte que el rendimiento depende del fondo, la camara y la distinguibilidad de los extremos de la barra, y que en el conjunto de Sajalin el modelo rinde peor que la alternativa YOLO en numero de aciertos y en P95 de error de angulo. No se publican resultados de benchmarks estandar de vision (COCO, etc.) ni comparativas con otros detectores de keypoints genericos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. El repositorio ocupa 0,3 GB y el modelo se sirve como ONNX + checkpoint PyTorch; el RF-DETR Keypoint Preview 576 con entrada 576x576 es un modelo compacto que, por su tamano de repositorio, es compatible con GPUs de consumo, aunque no se confirma un minimo exacto.
- GPU recomendadas: la model card reporta latencias medidas en H100 (P95 de 9,74 ms). No se especifican mediciones en otras GPU.
- Compatibilidad con GPU de consumo: no confirmada de forma explicita; por el tamano del modelo (0,3 GB de repositorio) es razonable esperar que quepa en GPUs consumer con CUDA, pero no hay dato oficial.
- Opciones de despliegue: ONNX Runtime GPU con TensorRT 10 (con cache de motor en el primer arranque), PyTorch con CUDA, y la libreria `rfdetr==1.12.1`. El refinador `hard-refiner-gpu.ts` se ejecuta en GPU.
- Dependencias de inferencia: `rfdetr==1.12.1`, OpenCV, PyTorch con CUDA, ONNX Runtime GPU con TensorRT 10.
- Latencia y throughput estimados: P95 de 9,74 ms por inferencia en H100 segun la model card; no se reporta throughput en imagenes por segundo ni latencias en otras GPU.
- Para reentrenamiento: `pip install "rfdetr[train]==1.12.1"`; no se especifican requisitos de VRAM para fine-tuning.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Barbell Endpoints RF-DETR v6 | Detector de keypoints RF-DETR | no disponible | 576x576 | 1079/1158 aciertos <10 px; P95 7,18 px en test v6 | Apache 2.0 | Hugging Face (repo publico, 0 descargas) |
| YOLO + corrector (linea base de la model card) | Detector + refinador | no disponible | no disponible | 1007/1158 aciertos <10 px; P95 31,36 px en test v6 | no disponible en la informacion | no disponible como artefacto publico en este repo |
| RF-DETR Keypoint Preview 576 (modelo base) | Detector de keypoints generico | no disponible | 576x576 | no disponible | no disponible en la informacion | disponible como base de `rfdetr` |

No se dispone de datos publicados en la informacion proporcionada para comparar con otros detectores de keypoints especificos de halterofilia (por ejemplo, variantes de MediaPipe Pose, OpenPose o modelos de keypoints humanos aplicados a la barra). La unica comparativa solida es la que la propia model card ofrece frente a la linea base YOLO + corrector.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena sobre grabaciones de una camara frontal en un contexto de halterofilia; la model card reconoce dependencia del fondo, la camara y la distinguibilidad de los extremos de la barra.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero si existe riesgo de falsos positivos o de predicciones con confianza baja; el modelo devuelve resultado vacio si ambos puntos no superan el umbral (0,25 en el ejemplo).
- Limitaciones de dominio: en el conjunto de Sajalin (76 imagenes) el modelo obtiene 61/76 frente a 66/76 de YOLO + corrector, con empeoramiento del P95 de error de angulo. Esto indica que la generalizacion a otras camaras o condiciones puede degradarse.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de licencia; no se han identificado restricciones adicionales en la informacion disponible.
- Caveat de produccion: el pipeline de consenso con imagen reflejada y el refinador GPU forman parte del rendimiento reportado; usar solo `endpoints.onnx` sin `hard-refiner-gpu.ts` ni `flip_pair=True` probablemente da resultados distintos a los publicados.
- Dependencia de version: la model card fija `rfdetr==1.12.1` y TensorRT 10; versiones distintas pueden romper la compatibilidad del checkpoint o del motor.
- El primer arranque con TensorRT genera una cache de motor, lo que anade latencia inicial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa de la comunidad.
- No se publican checksums en la informacion disponible, aunque la model card menciona que las sumas de control estan en `manifest.json`.
- No se especifican requisitos minimos de VRAM ni rendimiento en GPU de consumo, lo que complica dimensionar despliegues fuera de H100.

## Enlaces

- Hugging Face: https://huggingface.co/ds-hub-sochi/barbell-endpoints-rfdetr-v6
- Guia de entrenamiento referenciada en la model card: `TRAINING.md` (ruta relativa dentro del repositorio)
- Checkpoint PyTorch: `checkpoints/endpoints-v6.pth` (ruta relativa dentro del repositorio)
- Configuracion JSON: `configs/endpoints-v6.json` (ruta relativa dentro del repositorio)
- Manifiesto de checksums: `manifest.json` (ruta relativa dentro del repositorio)
- Refinador GPU: `hard-refiner-gpu.ts` (ruta relativa dentro del repositorio)
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios externos ni demos adicionales.
