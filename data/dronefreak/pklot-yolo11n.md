# dronefreak/pklot-yolo11n

## Resumen

pklot-yolo11n es un modelo de deteccion de objetos basado en YOLO11n (variante nano de Ultralytics) ajustado por el usuario dronefreak sobre el dataset PKLot para clasificar plazas de aparcamiento como vacias u ocupadas. El modelo resuelve un problema concreto de vision por computador aplicada a infraestructura: dado un fotograma de una camara fija de aparcamiento, localiza cada plaza marcada y determina si esta libre u ocupada.

Con solo 2,6 millones de parametros y una latencia de 0,84 ms en TensorRT bf16 sobre una RTX 4070 SUPER (1193 FPS sin NMS), esta pensado para despliegues de baja latencia en sistemas de vigilancia y smart parking. Su relevancia radica en que ofrece un rendimiento muy alto (mAP@50 de 99,42 % en el split de test) en un formato ultraligero, aunque esas cifras deben interpretarse con cautela por la naturaleza del dataset: todas las imagenes provienen de tres camaras fijas, lo que facilita la memorizacion por posicion de pixel.

El modelo se publica con pesos en formato safetensors y .pt de Ultralytics, se carga directamente con la libreria `ultralytics` y esta distribuido bajo licencia AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (detector de una etapa, familia Ultralytics YOLO11) |
| Parametros totales | 2.605.606 (2,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (metadatos indican safetensors y pytorch; el autor reporta inferencia en bf16 con TensorRT) |
| Idiomas soportados | no disponible (modelo de vision; no procesa lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors, PyTorch (.pt), TensorRT (bf16, para la medida de latencia) |

## Arquitectura y entrenamiento

El modelo parte de Ultralytics/YOLO11 en su variante nano y se ha ajustado (fine-tuning) sobre el dataset PKLot mediante el framework DetectionBench del autor. YOLO11 es un detector de una etapa que emplea una columna vertebral (backbone) CNN con modulos C3k2 y un cuello con agregacion de caracteristicas; el autor cita como referencia arquitectonica el analisis independiente en arXiv:2410.17725, dado que Ultralytics no ha publicado un paper oficial.

El entrenamiento se realizo durante 60 epocas (detenidas en la 57), con paciencia 15, batch automatico, resolucion de 960 px, optimizador AdamW con lr 0.001 y semilla 0. La tarea entrenada no es la deteccion generica de vehiculos, sino la deteccion y clasificacion por plaza: cada plaza marcada se trata como una caja a detectar y clasificar en `vacant` u `occupied`. Los splits se agrupan por (aparcamiento, dia de captura), de modo que la validacion y el test miden generalizacion a dias no vistos en camaras ya vistas, no a nuevos aparcamientos ni nuevas posiciones de camara.

## Capacidades

- Deteccion de objetos en imagenes de camaras de aparcamiento con salida de cajas delimitadoras y etiquetas `vacant` / `occupied`.
- Clasificacion binaria por plaza marcada (libre u ocupada) mediante deteccion de alta densidad (media de ~56 cajas por imagen).
- Inferencia de baja latencia Orientada a tiempo real (1193 FPS bf16 sobre RTX 4070 SUPER, solo red, sin NMS).
- Procesamiento de imagenes de alta resolucion (entrenamiento e inferencia a 960 px).
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingues ni generacion de texto: es un modelo puramente de vision.
- Modo thinking / vision / audio: no disponible.

## Casos de uso

- Monitorizacion de ocupacion de aparcamientos en tiempo real: el modelo clasifica cada plaza de una camara fija como libre u ocupada, permitiendo construir un panel de ocupacion actualizado con cada fotograma.
- Guiado de conductores en aparcamientos de gran superficie: al detectar plazas libres con ~56 cajas por imagen, puede alimentar senalizacion dinamica que indique zonas con disponibilidad.
- Analitica historica de ocupacion: al procesar secuencias de imagenes y registrar el estado por plaza, permite medir ocupacion media, picos horarios y rotacion de plazas.
- Sistemas de smart parking integrados con gestion municipal o privada: el bajo coste computacional (2,6 M de parametros, 0,84 ms por fotograma) facilita desplegarlo en hardware de borde junto a la camara.
- Evaluacion comparativa de detectores en PKLot: la model card incluye un zoo de modelos (YOLO11n, YOLO26n/m/s, YOLOv8n/s/m, RF-DETR Nano) con la misma receta, util como referencia para seleccionar arquitectura antes de entrenar.
- Control de acceso o asignacion de plazas reservadas: combinado con una regla de negocio que asocie cada caja detectada a una plaza concreta, puede verificar si una plaza reservada esta ocupada por un vehiculo.
- Investigacion en deteccion de alta densidad: sirve como caso de estudio para tecnicas de deteccion con hasta 100 cajas por imagen (el aparcamiento PUCPR tiene mas de 100 plazas marcadas).

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test (960 px, Ultralytics `val`, conf 0.001, IoU 0.7; precision y recall al mejor F1; latencia TensorRT bf16 batch 1 en RTX 4070 SUPER, solo red):

| Metrica | Valor |
|---|---|
| mAP@50 | 99,42 % |
| mAP@50-95 | 94,99 % |
| Precision | 99,78 % |
| Recall | 99,92 % |
| Parametros | 2,6 M |
| FLOPs | 14,8 B @ 960 px |
| Latencia | 0,84 ms (1193 FPS) |

Comparativa del zoo PKLot reportada por el autor (misma receta y split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO11n | 99,42 | 94,99 | 99,78 | 99,92 | 0,84 |
| YOLO26n | 99,42 | 94,6 | 99,66 | 99,37 | 0,91 |
| YOLOv8n | 99,42 | 94,85 | 99,49 | 98,68 | 0,77 |
| YOLO26m | 99,41 | 94,92 | 99,6 | 99,64 | 3,71 |
| YOLOv8s | 99,33 | 95,33 | 99,5 | 96,18 | 1,62 |
| YOLO26s | 99,31 | 94,32 | 99,52 | 92,31 | 1,73 |
| RF-DETR Nano | 98,93 | 91,63 | 99,66 | 99,81 | 1,58 |
| YOLOv8m | 98,41 | 95,4 | 99,55 | 97,67 | 3,86 |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| vacant | 99,49 | 97,02 |
| occupied | 99,36 | 92,95 |

Nota: los resultados estan marcados como `verified: false` en el model-index, es decir, son declarados por el autor y no verificados por el Hub. La latencia exlucye NMS para YOLOv8, YOLO11 y YOLO26; RF-DETR se midio a 512 px y el resto a 960 px.

## Requisitos de hardware

- Con 2,6 M de parametros, los pesos en fp32 ocupan aproximadamente 10-11 MB; la VRAM real la dominan las activaciones a 960 px, por lo que cabe con holgura en GPUs consumer.
- GPU recomendadas: RTX 4070 SUPER fue el hardware de medida oficial (0,84 ms con TensorRT bf16). Cualquier GPU NVIDIA con TensorRT o CUDA (RTX 3060/4060/4090, A100, H100, L4) puede ejecutarlo con latencias muy bajas.
- Cabe en GPU consumer: si, practicamente cualquier GPU NVIDIA de los ultimos anos; incluso puede ejecutarse en CPU con latencias mayores (no se reportan valores de CPU en la informacion disponible).
- Opciones de despliegue: Ultralytics (`YOLO`), exportacion a TensorRT (formato medido por el autor), ONNX y otros formatos de exportacion de Ultralytics; no se menciona soporte especifico de vLLM, llama.cpp, Ollama ni TGI (no aplica a modelos de vision de esta familia).
- Latencia y throughput: 0,84 ms y 1193 FPS con TensorRT bf16, batch 1, solo red y sin NMS, en RTX 4070 SUPER a 960 px.

## Comparativa con modelos similares

| Modelo | Paradigma | mAP@50 (PKLot) | mAP@50-95 (PKLot) | Latencia (ms) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| YOLO11n (este modelo) | Deteccion por plaza | 99,42 | 94,99 | 0,84 | AGPL-3.0 | Hugging Face (ultralytics) |
| YOLOv8n (mismo zoo) | Deteccion por plaza | 99,42 | 94,85 | 0,77 | AGPL-3.0 (segun Ultralytics) | en el zoo del autor |
| YOLO26n (mismo zoo) | Deteccion por plaza | 99,42 | 94,6 | 0,91 | no disponible | en el zoo del autor |
| RF-DETR Nano (mismo zoo) | Deteccion por plaza | 98,93 | 91,63 | 1,58 | no disponible | en el zoo del autor |

La comparativa relevante en el contexto de este modelo es el zoo PKLot que el propio autor publica con la misma receta; YOLO11n lidera en mAP@50-95 (94,99 frente a 94,85 de YOLOv8n) con latencia intermedia entre YOLOv8n y YOLO26n. Frente a RF-DETR Nano, YOLO11n ofrece mejor precision en mAP@50-95 y menor latencia, aunque RF-DETR se midio a menor resolucion (512 px frente a 960 px).

## Limitaciones y advertencias

- No es deteccion generica de vehiculos: el modelo detecta y clasifica plazas marcadas al estilo de PKLot, no coches en general. Las cifras no son comparables con la literatura de deteccion de vehiculos.
- Memorizacion de camara fija: todas las imagenes proceden de tres camaras estaticas (PUCPR, UFPR04, UFPR05) en mas de 12 000 fotogramas, por lo que cada plaza ocupa una posicion de pixel casi identica. Los splits miden generalizacion a dias nuevos en camaras vistas, no a nuevos aparcamientos ni encuadres.
- mAP@50 saturado: el autor advierte que mAP@50 es muy alto y satura rapido; recomienda usar mAP@50-95 para discriminar entre modelos.
- Cajas relajadas en un subconjunto: 7 671 plazas etiquetadas (1,1 %, todas en UFPR04) carecen de poligono de contorno y solo tienen rectangulo rotado, con IoU medio ~0,85 frente a las cajas derivadas de contorno.
- Clima infrarrepresentado: los dias soleados y nublados dominan el periodo de captura; los fotogramas de lluvia son escasos, por lo que el rendimiento en lluvia se mide con pocos ejemplos.
- Alta densidad: una media de ~56 cajas por imagen (mediana 40, hasta 100), lo que puede complicar la asociacion caja-plaza en postprocesado.
- Licencia AGPL-3.0: implicaciones copyleft para uso comercial o integracion en productos propietarios; conviene revisar las obligaciones de distribucion de codigo fuente.
- Riesgo de alucinacion: como detector, puede producir detecciones espurias o duplicadas en condiciones no vistas; no se dispone de datos sobre falsos positivos fuera de PKLot.
- Sin soporte de lenguaje ni capacidades conversacionales; no apto para tareas distintas de la deteccion visual.

## Enlaces

- Repositorio Hugging Face del modelo: https://huggingface.co/dronefreak/pklot-yolo11n
- Dataset PKLot en Hugging Face: https://huggingface.co/datasets/dronefreak/PKLot
- Repositorio DetectionBench (codigo y receta de entrenamiento): https://github.com/dronefreak/DetectionBench
- Paper de referencia arquitectonica (YOLOv11: An Overview of the Key Architectural Enhancements): https://arxiv.org/abs/2410.17725
- Paper del dataset PKLot (de Almeida et al., 2015, doi 10.1016/j.eswa.2015.02.009): disponible en bibliografia citada en la model card
- Modelo base Ultralytics/YOLO11: https://huggingface.co/Ultralytics/YOLO11
