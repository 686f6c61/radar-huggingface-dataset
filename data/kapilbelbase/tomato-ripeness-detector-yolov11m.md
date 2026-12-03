# kapilbelbase/tomato-ripeness-detector-yolov11m

## Resumen

Tomato ripeness detector YOLOv11m es un modelo de deteccion de objetos basado en YOLO11m de Ultralytics, ajustado por Kapil Dev Belbase y colaboradores (Everest Engineering College, Universidad de Pokhara, Nepal) para identificar tomates y clasificarlos en tres estados de madurez: verde (unripe), semimaduro (semiripe) y maduro (ripe). El modelo parte de los pesos preentrenados en COCO de YOLO11m y se reentrena sobre un dataset propio de imagenes de campo recogidas en Dadhikot (Bhaktapur, Nepal).

El modelo resuelve una tarea concreta de vision por computador en agricultura de precision: sustituir la inspeccion visual manual de la madurez del tomate por una deteccion automatica que pueda integrarse en sistemas de recoleccion asistida o monitorizacion de cultivos. Con 20,03 millones de parametros y 67,66 GFLOPs por inferencia a 640x640, es un detector de tamano medio que prioriza precision sobre eficiencia, en contraste con su variante ligera YOLOv11s.

Es relevante por su caracter abierto (pesos y dataset publicados) y por documentar de forma transparente sus metricas y limitaciones, algo poco habitual en modelos de nicho agricola. No obstante, sus propios autores advierten que la mejora frente a YOLOv11s es marginal (mAP@0.5 de 0,8012 frente a 0,7960) a cambio de aproximadamente el triple de computo, por lo que su interes es mas academico y de referencia que de produccion a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11m (Ultralytics), detector de objetos de una etapa |
| Parametros totales | 20.032.345 (20,03 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch `.pt`; compatible con exportacion de Ultralytics a ONNX, TensorRT y otros, no documentada en la model card) |
| Idiomas soportados | no aplica (modelo de vision; las etiquetas de clase estan en ingles) |
| Licencia | AGPL-3.0 (heredada de Ultralytics YOLO); el dataset se publica aparte bajo CC BY 4.0 |
| Formato de pesos | `.pt` (PyTorch, Ultralytics); `best.pt` en el repositorio |

## Arquitectura y entrenamiento

El modelo es un detector YOLO11m de Ultralytics, una arquitectura de deteccion de objetos de una sola etapa que combina un backbone convolucional con un cuello de agregacion de caracteristicas y una cabeza de prediccion densa (cajas delimitadoras y clases). Se inicializa desde `yolo11m.pt` preentrenado en COCO y se ajusta con tres clases de madurez. La entrada se procesa a 640x640 pixeles.

El ajuste fino se realizo sobre el dataset `kapilbelbase/tomato-ripeness-yolo`, con 6.242 imagenes de entrenamiento (567 originales mas aumentos), 160 de validacion y 87 de test sin aumentar. El entrenamiento uso AdamW con lr0 = 0,001, lrf = 0,01, esquema coseno, weight decay 0,001 y 3 epocas de warmup, batch 16, un maximo de 100 epocas con parada temprana (paciencia 20) que se detuvo alrededor de la epoca 35. Se ejecuto en Google Colab sobre una Tesla T4. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa, al no tratarse de un modelo generativo de lenguaje.

## Capacidades

- Deteccion de tomates en imagenes de campo con cajas delimitadoras y clasificacion en tres estados: unripe (verde), semiripe (mezcla de verde, amarillo, naranja o rosa) y ripe (rojo).
- Deteccion de multiples instancias en una misma imagen (deteccion de objetos, no clasificacion de imagen completa).
- Umbral de confianza ajustable; el autor recomienda 0,56 para maximizar F1 y valores mas bajos (por ejemplo 0,25) para aumentar la deteccion de tomates semimaduros.
- Inferencia a 640x640 con un rendimiento medido de 30,9 FPS (32,35 ms/imagen) en Tesla T4.
- Integracion con la libreria Ultralytics (`YOLO(weights)`), lo que permite entrenamiento, validacion y exportacion a otros formatos.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un modelo de vision para deteccion.

## Casos de uso

- Monitorizacion de madurez en invernadero: captura periodica de imagenes con camaras fijas y ejecucion del modelo para estimar la proporcion de frutos verdes, semimaduros y maduros por parcela, apoyando la planificacion de la recoleccion.
- Recoleccion asistida por robot: integracion del detector en el pipeline de percepcion de un brazo robotico para localizar tomates maduros y priorizar su recogida, usando las cajas delimitadoras como entrada al modulo de manipulacion.
- Control de calidad en linea de envasado: clasificacion de lotes por estado de madurez en cintas transportadoras con camaras cenitales, descartando o separando frutos no aptos.
- Investigacion agronomica: uso como linea base reproducible para estudios de fenologia del tomate, comparando su rendimiento con otras arquitecturas o variantes de YOLO sobre el mismo dataset publico.
- Docencia y proyectos academicos: ejemplo completo de ajuste fino de un detector YOLO11 con dataset, metricas y limitaciones documentadas, util para cursos de vision por computador aplicada.
- Despliegue en edge para pruebas de campo: exportacion a formatos ligeros (ONNX, TensorRT) para dispositivos con GPU integrada, aunque los autores no han validado el modelo en hardware edge ni en video en directo.
- Prototipos de agricultura de precision: base para sistemas de alerta temprana de recoleccion por parcela, siempre que se reentrene o valide con imagenes de la variedad y region objetivo.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test no visto (87 imagenes):

| Metrica | Precision | Recall | F1 | mAP@0.5 | mAP@0.5:0.95 |
|---|---|---|---|---|---|
| Global | 0,8233 | 0,6836 | 0,7469 | 0,8012 | 0,6577 |

Resultados por clase (test no visto):

| Clase | Precision | Recall | mAP@0.5 | mAP@0.5:0.95 |
|---|---|---|---|---|
| unripe | 0,818 | 0,740 | 0,818 | 0,625 |
| semiripe | 0,882 | 0,504 | 0,726 | 0,613 |
| ripe | 0,770 | 0,807 | 0,860 | 0,735 |

Mejor F1 en la curva F1-confianza: 0,739 con confianza 0,56 (unripe 0,786 a 0,56; semiripe 0,682 a 0,27; ripe 0,796 a 0,59).

Datos vistos (entrenamiento/validacion):

| Metrica | Precision | Recall | F1 | mAP@0.5 | mAP@0.5:0.95 |
|---|---|---|---|---|---|
| Global | 0,8847 | 0,8449 | 0,8643 | 0,9050 | 0,7677 |

Eficiencia (Tesla T4, 640x640):

| Inferencia | FPS | GFLOPs | Parametros |
|---|---|---|---|
| 32,35 ms/imagen | 30,9 | 67,66 | 20.032.345 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 20,03 M de parametros en FP32 los pesos ocupan aproximadamente 80 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer moderna (orientativo, no medido por el autor).
- GPU recomendadas: el autor solo reporta mediciones en Tesla T4 (30,9 FPS). No se han publicado pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, por tamano de modelo; no validado por el autor en hardware edge ni en GPUs de escritorio.
- Opciones de despliegue: libreria Ultralytics (Python), con exportacion potencial a ONNX y TensorRT mediante las utilidades de Ultralytics (no documentada en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia y throughput: 32,35 ms/imagen y 30,9 FPS en Tesla T4 a 640x640, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | GFLOPs | mAP@0.5 | mAP@0.5:0.95 | Precision | Recall | Licencia |
|---|---|---|---|---|---|---|---|
| YOLOv11m (este modelo) | 20,03 M | 67,66 | 0,8012 | 0,6577 | 0,8233 | 0,6836 | AGPL-3.0 |
| YOLOv11s (companero, mismo dataset) | 9,41 M | 21,31 | 0,7960 | 0,6598 | 0,7868 | 0,7071 | AGPL-3.0 |

El propio autor concluye que YOLOv11m ofrece la mayor precision pero solo una mejora marginal en exactitud frente a YOLOv11s a cambio de aproximadamente el triple de computo, y que YOLOv11s es la mejor opcion para despliegue en edge. No se dispone de comparaciones con otros detectores (por ejemplo, variantes de YOLOv8 o RT-DETR) en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado con aproximadamente 800 imagenes originales de una unica localizacion (Dadhikot, Bhaktapur, Nepal); puede no generalizar a otras variedades, regiones o estaciones.
- La clase semiripe es la mas debil (recall de test 0,504) porque sus colores se solapan con unripe y ripe; alrededor del 30% de los tomates semimaduros se predicen como maduros.
- Las hojas verdes se detectan ocasionalmente como tomates unripe, generando falsos positivos.
- No probado en hardware edge ni en video en directo en campo.
- No cubre frutos enfermos, danados o deformados.
- Riesgo de alucinacion en sentido estricto no aplica, pero si existe riesgo de falsos positivos y confusiones entre clases, especialmente en condiciones de iluminacion o variedades distintas a las del entrenamiento.
- Licencia AGPL-3.0: el uso comercial del modelo o de derivados implica obligaciones de copyleft propias de esta licencia; conviene revisarlas antes de integrarlo en productos propietarios. El dataset se distribuye aparte bajo CC BY 4.0.
- Para produccion se recomienda reentrenar o validar con imagenes de la variedad y region objetivo, y calibrar el umbral de confianza segun el compromiso precision-recall deseado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kapilbelbase/tomato-ripeness-detector-yolov11m
- Variante ligera YOLOv11s: https://huggingface.co/kapilbelbase/tomato-ripeness-yolov11s
- Dataset: https://huggingface.co/datasets/kapilbelbase/tomato-ripeness-yolo
- Modelo base: https://huggingface.co/Ultralytics/YOLO11
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
