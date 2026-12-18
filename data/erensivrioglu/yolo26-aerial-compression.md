# ErenSivrioglu/yolo26-aerial-compression

## Resumen

YOLO26 aerial compression es un conjunto de pesos entrenados para deteccion de objetos en imagenes aereas, desarrollado por ErenSivrioglu como proyecto final de la asignatura ECE 568 (Optimization for Edge AI) en la Abdullah Gül University. El modelo parte de la familia YOLO26 de Ultralytics y aplica una cadena de cuatro tecnicas de compresion consecutivas sobre un estudiante YOLO26s: destilacion de conocimiento desde un profesor YOLO26m, poda estructurada de canales, factorizacion SVD de bajo rango y entrenamiento con cuantizacion consciente (QAT) mediante LSQ (learned step sizes).

El detector reconoce cuatro clases en fotogramas aereos, alineadas con la Mision 1 de la competicion TEKNOFEST 2026 de Inteligencia Artificial en Aviacion: vehiculo, persona, zona de aterrizaje de coche volador (UAP) y zona de aterrizaje de ambulancia voladora (UAI). El objetivo es obtener un detector desplegable en hardware de borde (drones, edge AI) con un coste computacional muy reducido manteniendo una precision competitiva frente a un YOLO26n entrenado directamente sobre los mismos datos.

La relevancia actual radica en que documenta de forma reproducible el compromiso entre precision, tamano de pesos, latencia y consumo energetico en cada etapa de la cadena de compresion, con mediciones sobre TensorRT (T4) y ONNX Runtime en CPU, lo que facilita evaluar el coste real de cada tecnica en un pipeline de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (Ultralytics), detector de objetos de una etapa con cabeza one-to-one y cabeza NMS |
| Parametros totales | No disponible de forma explicita; el repo ocupa 0,3 GB con todos los checkpoints. GFLOPs del modelo desplegado: 12,4 (YOLO26n), 22,6 (cadena comprimida final), 47,4 (YOLO26s), 153,9 (YOLO26m) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision); resolucion de entrenamiento 960 px |
| Tipos de cuantizacion | FP16 (checkpoints base), LSQ W8A8, W4A8 y W4A4; factorizacion SVD truncada a umbrales de energia 0,90, 0,85 y 0,80 |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | Checkpoints `.pt` de Ultralytics en media precision (FP16); exportables a TensorRT y ONNX Runtime |

## Arquitectura y entrenamiento

La familia YOLO26 es una arquitectura de deteccion de objetos de una etapa. El modelo parte de un YOLO26s como estudiante y de un YOLO26m como profesor. La cadena de compresion aplicada es: (1) destilacion de conocimiento del profesor YOLO26m al estudiante YOLO26s; (2) poda estructurada de canales con porcentajes del 10 % al 60 %; (3) factorizacion SVD de bajo rango sobre el modelo podado al 20 %, con umbrales de energia 0,90, 0,85 y 0,80; (4) entrenamiento con cuantizacion consciente (QAT) mediante LSQ con distintos anchos de bit (W8A8, W4A8, W4A4) y tasas de aprendizaje (`lr0` 0,01 y 0,001).

Todos los modelos se entrenaron a 960 px con Ultralytics 8.4.236. Cada checkpoint corresponde al `best.pt` de su ejecucion de entrenamiento, en media precision. Se incluye un control (`yolo26s_p20_noteacher.pt`) que afina la etapa de poda al 20 % sin el profesor, y un YOLO26n entrenado directamente sobre los mismos datos como referencia. La primera convolucion y las convoluciones finales de prediccion mantienen 8 bits en la cuantizacion.

## Capacidades

- Deteccion de objetos en imagenes aereas en cuatro clases: vehiculo, persona, UAP (zona de aterrizaje de coche volador) y UAI (zona de aterrizaje de ambulancia voladora).
- Inferencia en resolucion de 960 px, adecuada para fotogramas de dron con objetos pequenos.
- Exportacion a TensorRT (motor FP16 o INT8 segun el modelo) y a ONNX Runtime para CPU.
- Cabeza one-to-one (la que se exporta y cronometra) y cabeza NMS con metricas por clase.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision por computador.
- Variantes con distintos compromisos de precision y coste: desde el profesor YOLO26m (mAP@0.5 0,815) hasta la cadena comprimida final con LSQ W8A8 (mAP@0.5 0,762 en test).

## Casos de uso

- Vigilancia aerea con drones: el modelo detecta vehiculos y personas en fotogramas de 960 px con latencias de 3,5 a 6,5 ms en TensorRT sobre T4, lo que permite procesar video en tiempo real a bordo o en estacion base.
- Gestion de zonas de aterrizaje en movilidad aerea urbana: las clases UAP y UAI permiten verificar la ocupacion y disponibilidad de zonas de aterrizaje de coches y ambulancias voladoras, con AP@0.5 superior a 0,96 en la mayoria de variantes.
- Busqueda y rescate: la deteccion de personas con la variante YOLO26n o la cadena comprimida ofrece un equilibrio entre precision (AP@0.5 de persona 0,32-0,41) y coste energetico (0,23-0,39 J/imagen), adecuado para plataformas con bateria limitada.
- Despliegue en edge AI con restricciones termicas: la variante LSQ W8A8 de la cadena comprimida ocupa 4,63 MB y consume 0,392 J/imagen en TensorRT, lo que la hace apta para SoC embebidos en drones.
- Procesamiento en CPU sin GPU: las variantes podadas y factorizadas corren en ONNX Runtime con 2 hilos con latencias de 179 a 438 ms, utiles para estaciones de control sin acelerador.
- Control de aforo y trafico aereo de bajo nivel: la clase vehiculo alcanza AP@0.5 de 0,766 en la cadena comprimida final, suficiente para conteo y seguimiento aproximado en escenas aereas.
- Investigacion en compresion de modelos: el repositorio incluye todos los checkpoints intermedios y las mediciones por etapa, lo que permite reproducir y comparar el efecto de cada tecnica (KD, poda, SVD, LSQ) de forma aislada.

## Benchmarks y rendimiento

Resultados medidos a 960 px y batch 1 sobre Colab con Tesla T4 (TensorRT) e Intel Xeon a 2,00 GHz (ONNX Runtime, 2 hilos). Precision en el split de test mediante la cabeza one-to-one.

| Modelo | mAP@0.5 (1:1) | Pesos (MB) | GFLOPs | TensorRT (ms) | Imagenes/s | Memoria GPU (MiB) | Energia (J/imagen) | CPU (ms) |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|
| YOLO26m | 0,815 | 81,41 | 153,9 | 12,96 | 77 | 476 | 0,860 | 1679 |
| YOLO26s | 0,791 | 37,87 | 47,4 | 6,30 | 158 | 282 | 0,418 | 600 |
| YOLO26n | 0,747 | 9,56 | 12,4 | 3,52 | 280 | 198 | 0,234 | 180 |
| YOLO26s + KD | 0,799 | 37,87 | 47,4 | 6,51 | 153 | 282 | 0,428 | 573 |
| Poda 20 % | 0,776 | 27,18 | 31,9 | 5,92 | 168 | 276 | 0,393 | 438 |
| Poda 40 % | 0,752 | 18,48 | 20,1 | 4,97 | 201 | 238 | 0,325 | 282 |
| Poda 60 % | 0,722 | 11,86 | 11,7 | 3,73 | 266 | 206 | 0,247 | 179 |
| SVD 0,90 | 0,776 | 25,57 | 30,6 | 5,85 | 170 | 276 | 0,387 | 424 |
| SVD 0,85 | 0,773 | 21,79 | 25,8 | 5,80 | 171 | 276 | 0,388 | 376 |
| SVD 0,80 | 0,752 | 18,04 | 22,6 | 5,79 | 171 | 212 | 0,386 | 329 |
| LSQ W8A8, lr0 0,01 | 0,716 | 4,63 | 22,6 | 6,03 | 166 | 212 | 0,401 | 422 |
| LSQ W8A8 | 0,762 | 4,63 | 22,6 | 5,87 | 170 | 210 | 0,392 | 435 |
| LSQ W4A8, lr0 0,01 | 0,656 | 2,38 | 22,6 | - | - | - | - | - |
| LSQ W4A4, lr0 0,01 | 0,574 | 2,38 | 22,6 | - | - | - | - | - |
| YOLO26n + LSQ W8A8 | 0,739 | 2,45 | 12,4 | 3,79 | 262 | 160 | 0,254 | 298 |

Precision por clase (AP@0.5 con cabeza NMS) y mAP@0.5:0.95:

| Modelo | mAP@0.5 | mAP@0.5:0.95 | mAP@0.5 (1:1) | mAP@0.5:0.95 (1:1) | Vehicle | Human | UAP | UAI |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|
| YOLO26m | 0,816 | 0,662 | 0,815 | 0,656 | 0,831 | 0,457 | 0,988 | 0,989 |
| YOLO26s | 0,798 | 0,640 | 0,791 | 0,632 | 0,802 | 0,413 | 0,987 | 0,989 |
| + KD | 0,801 | 0,648 | 0,799 | 0,644 | 0,811 | 0,415 | 0,989 | 0,989 |
| + poda 20 % | 0,780 | 0,616 | 0,776 | 0,606 | 0,779 | 0,387 | 0,976 | 0,979 |
| + SVD 0,80 | 0,763 | 0,595 | 0,752 | 0,581 | 0,756 | 0,350 | 0,981 | 0,963 |
| + LSQ W8A8 | 0,768 | 0,596 | 0,762 | 0,581 | 0,766 | 0,354 | 0,980 | 0,971 |
| YOLO26n | 0,757 | 0,603 | 0,747 | 0,589 | 0,747 | 0,320 | 0,980 | 0,979 |
| YOLO26n + LSQ W8A8 | 0,752 | 0,571 | 0,739 | 0,559 | 0,739 | 0,317 | 0,981 | 0,972 |

## Requisitos de hardware

- VRAM estimada: el motor TensorRT FP16 de YOLO26m anade 476 MiB de memoria GPU; YOLO26s, 282 MiB; YOLO26n, 198 MiB; la cadena comprimida final con LSQ W8A8, 210 MiB. Son cifras de memoria anadida medidas en T4, no del pico total.
- GPU recomendadas: los resultados se midieron en Tesla T4. Cualquier GPU con soporte TensorRT y al menos 1 GB libre puede ejecutar las variantes pequenas; modelos mayores (YOLO26m) requieren mas memoria y se beneficiarian de A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, las variantes YOLO26n, podadas al 40-60 % y la cadena comprimida caben en cualquier GPU consumer moderna (RTX 3060 o superior) y en muchas integradas con TensorRT o ONNX Runtime.
- Opciones de despliegue: TensorRT (motores FP16 o INT8), ONNX Runtime (CPU, 2 hilos medidos) y exportacion desde Ultralytics. Los modelos de 4 bits (W4A8, W4A4) no se ejecutaron en ningun runtime medido: solo se reportan precision y almacenamiento.
- Latencia y throughput estimados: en TensorRT sobre T4, 3,52 ms (280 img/s) para YOLO26n, 5,87 ms (170 img/s) para la cadena comprimida final con LSQ W8A8 y 12,96 ms (77 img/s) para YOLO26m. En CPU con ONNX Runtime, 180 ms para YOLO26n y 435 ms para la cadena comprimida final.
- Consumo energetico: 0,234 J/imagen para YOLO26n, 0,392 J/imagen para la cadena comprimida final con LSQ W8A8 y 0,860 J/imagen para YOLO26m.

## Comparativa con modelos similares

| Modelo | mAP@0.5 (1:1) | Pesos (MB) | GFLOPs | TensorRT (ms) | Energia (J/imagen) | Licencia |
|:---|---:|---:|---:|---:|---:|---|
| YOLO26m (profesor) | 0,815 | 81,41 | 153,9 | 12,96 | 0,860 | AGPL-3.0 |
| YOLO26s | 0,791 | 37,87 | 47,4 | 6,30 | 0,418 | AGPL-3.0 |
| YOLO26n | 0,747 | 9,56 | 12,4 | 3,52 | 0,234 | AGPL-3.0 |
| Cadena comprimida final (SVD 0,80 + LSQ W8A8) | 0,762 | 4,63 | 22,6 | 5,87 | 0,392 | AGPL-3.0 |
| YOLO26n + LSQ W8A8 | 0,739 | 2,45 | 12,4 | 3,79 | 0,254 | AGPL-3.0 |

La cadena comprimida final supera en precision a YOLO26n (0,762 frente a 0,747) con menos de la mitad de peso en disco (4,63 MB frente a 9,56 MB), aunque con mayor coste computacional (22,6 frente a 12,4 GFLOPs) y mayor latencia en TensorRT (5,87 frente a 3,52 ms). Frente a YOLO26s, la cadena comprimida reduce el peso un 88 % (4,63 frente a 37,87 MB) a cambio de 0,029 puntos de mAP@0.5.

## Limitaciones y advertencias

- La precision en la clase persona es baja en todas las variantes (AP@0.5 entre 0,317 y 0,457), muy por debajo de las clases UAP y UAI (superiores a 0,96). No es adecuado para tareas que dependan criticamente de la deteccion de personas.
- Los modelos de 4 bits (W4A8 y W4A4) no se ejecutaron en ningun runtime medido; solo se reportan precision y almacenamiento. Su despliegue real no esta validado.
- El modelo esta entrenado exclusivamente con datos de la competicion TEKNOFEST 2026 (cuatro clases en imagenes aereas); no se ha evaluado su generalizacion a otros dominios, resoluciones o clases.
- Riesgo de alucinacion y falsos positivos no cuantificado en la informacion disponible; las metricas reportadas son de deteccion sobre el split de test de la competicion.
- La licencia AGPL-3.0 impone obligaciones de copyleft: el uso comercial en productos distribuidos o en servicios en red requiere publicar el codigo fuente derivado o negociar una licencia alternativa con el titular.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; es un proyecto academico sin soporte ni mantenimiento garantizado.
- La informacion de parametros totales no se proporciona de forma explicita; solo se ofrecen GFLOPs y tamanos de pesos.
- No se dispone de datos de latencia para GPUs distintas de la T4 ni para hardware embebido real (Jetson, SoC de dron), por lo que las estimaciones de despliegue en borde son extrapolaciones.

## Enlaces

- Hugging Face: https://huggingface.co/ErenSivrioglu/yolo26-aerial-compression
- Repositorio GitHub: https://github.com/aesivrioglu/EdgeAI_Final_Track-1
- Release de pesos: https://github.com/aesivrioglu/EdgeAI_Final_Track-1/releases/tag/weights-v1
- Ultralytics (libreria): https://github.com/ultralytics/ultralytics
