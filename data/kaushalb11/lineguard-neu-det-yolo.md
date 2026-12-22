# Kaushalb11/lineguard-neu-det-yolo

## Resumen

LineGuard es un conjunto de detectores de objetos basados en YOLO, desarrollados por Kaushalb11 como parte del proyecto LineGuard, orientados a la deteccion de defectos superficiales en acero sobre el conjunto de datos NEU-DET. El paquete incluye cuatro variantes entrenadas (YOLO11s a 320 px, YOLOv8s a 640 px, YOLO11s a 640 px y YOLO11s sin mosaico) que cubren seis clases de defectos: crazing, inclusion, patches, pitted_surface, rolled_in_scale y scratches.

El modelo recomendado, `a2_imgsz320`, es una YOLO11s con entrada de 320 px que alcanza un mAP@0.5 de 0.738 en test y mantiene el 80 % de su precision bajo corrupciones de imagen (brillo, desenfoque de movimiento, ruido gaussiano y compresion JPEG), con una latencia de 34 ms por imagen en CPU de 2 vCPU usando ONNX. Su relevancia practica radica en el equilibrio entre precision, robustez y coste computacional para inspeccion industrial en linea.

El repositorio ocupa 0,1 GB e incluye pesos en formato PyTorch (`best.pt`) y ONNX con batch dinamico. La licencia es AGPL-3.0, heredada del uso de Ultralytics, lo que condiciona su empleo en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO (Ultralytics): YOLO11s y YOLOv8s, red de deteccion de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos PyTorch y ONNX en precision original) |
| Idiomas soportados | no aplica |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`) y ONNX (`best.onnx`, batch dinamico) |
| Entrada | 320 px (`a2_imgsz320`) o 640 px (resto de variantes) |
| Clases | 6: crazing, inclusion, patches, pitted_surface, rolled_in_scale, scratches |
| Libreria | ultralytics |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

Se trata de detectores YOLO de una etapa. La variante principal es YOLO11s, una red convolucional con cuello de agregacion de caracteristicas y cabeza de deteccion, mientras que la linea base emplea YOLOv8s. No se proporcionan detalles sobre el numero de parametros ni sobre la composicion exacta de la arquitectura interna.

El entrenamiento se realizo sobre NEU-DET con una particion estratificada fija de 1260 imagenes de entrenamiento, 271 de validacion y 269 de test (semilla 42). Se entrenaron 100 epocas con batch 16. Las imagenes originales son de 200 x 200 en escala de grises, capturadas bajo iluminacion de laboratorio fija. Se compararon cuatro configuraciones: YOLOv8s a 640 px (linea base), YOLO11s a 640 px, YOLO11s a 320 px y YOLO11s a 640 px con aumento mosaic desactivado. La variante `a2_imgsz320` se evaluo con tres semillas (media ± desviacion), mientras que las demas solo con una semilla. No se documenta el uso de tecnicas como RLHF, DPO ni decodificacion especulativa, por no tratarse de un modelo generativo de lenguaje.

## Capacidades

- Deteccion de objetos en imagenes de superficies de acero, con seis clases de defectos.
- Localizacion con cajas delimitadoras y puntuaciones de confianza por clase.
- Inferencia en CPU y GPU mediante la libreria Ultralytics y exportacion a ONNX.
- Soporte de batch dinamico en el modelo ONNX de `a2_imgsz320`.
- Robustez medida frente a corrupciones de imagen (brillo, desenfoque de movimiento, ruido gaussiano y JPEG), con retencion del 80 % de mAP@0.5 en la variante recomendada.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni capacidades multilingues, al ser un detector de objetos especializado.

## Casos de uso

- Inspeccion en linea de produccion de acero: el modelo `a2_imgsz320` procesa imagenes a 320 px con 34 ms de latencia en 2 vCPU, lo que permite clasificar y localizar defectos en tiempo real sobre cintas de laminado o lineas de acabado sin requerir GPU.
- Control de calidad en camaras industriales fijas: al estar entrenado con iluminacion de laboratorio y camaras de 200 x 200, encaja en estaciones de inspeccion con condiciones controladas y resolucion similar.
- Despliegue en dispositivos de borde: la variante ONNX con batch dinamico y la baja latencia en CPU facilitan su ejecucion en mini-PC industriales o controladores de planta.
- Triaje automatizado de lotes: el modelo puede marcar imagenes con defectos para revision humana posterior, reduciendo el volumen de inspeccion manual en funcion de las clases detectadas.
- Monitorizacion de deriva bajo condiciones variables: la metrica de retencion del 80 % bajo corrupciones permite estimar el impacto de cambios de iluminacion o compresion en la cadena de captura.
- Comparativa interna de configuraciones: el repositorio incluye cuatro variantes con particion fija, lo que sirve como linea base para experimentar con nuevas arquitecturas o aumentos de datos en el mismo dominio.
- Integracion en pipelines de analisis con Python: la API de Ultralytics permite cargar los pesos desde Hugging Face y ejecutar `predict` directamente, facilitando su inclusion en scripts de procesamiento por lotes.

## Benchmarks y rendimiento

| Modelo | Val mAP@0.5 | Test mAP@0.5 | Test mAP@0.5:0.95 | Precision retenida bajo corrupcion | Latencia CPU (ONNX, 2 vCPU) |
|---|---|---|---|---|---|
| a2_imgsz320 (semilla 1) | 0.724 | 0.738 | 0.422 | 80 % | 34 ms |
| a2_imgsz320 (media ± std, 3 semillas) | 0.720 ± 0.007 | 0.728 ± 0.008 | 0.417 ± 0.004 | 80 % ± 2 % | no disponible |
| a0_yolov8s | 0.738 | 0.769 | 0.428 | 72 % | 153 ms |
| a1_yolo11s | 0.722 | 0.754 | 0.433 | 74 % | 134 ms |
| a3_no_mosaic | 0.721 | 0.741 | 0.418 | 82 % | 129 ms |

La metrica de precision retenida bajo corrupcion corresponde a la media de mAP@0.5 en test sobre 15 corrupciones (brillo, desenfoque de movimiento, ruido gaussiano y JPEG, con tres severidades cada una) dividida por el mAP@0.5 en condiciones limpias. La latencia se mide con batch 1 y percentil 50. La variante `a2_imgsz320` reduce la latencia en CPU aproximadamente 4,5 veces respecto a `a0_yolov8s` a costa de unos 3 puntos de mAP@0.5 en test.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamano del modelo (YOLO11s, repo de 0,1 GB), es previsible que quepa en GPUs de gama baja, pero no se aporta cifra concreta.
- GPU recomendadas: no disponible; el autor no especifica GPU de entrenamiento ni de inferencia.
- Cabe en CPU: si, con 34 ms por imagen en 2 vCPU para `a2_imgsz320` en ONNX (batch 1, p50).
- Opciones de despliegue: Ultralytics (PyTorch) y ONNX Runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput: 34 ms por imagen para `a2_imgsz320` en CPU con 2 vCPU; 129 a 153 ms para las variantes a 640 px. No se proporciona throughput en GPU.

## Comparativa con modelos similares

| Modelo | Entrada | Test mAP@0.5 | Test mAP@0.5:0.95 | Latencia CPU (ONNX, 2 vCPU) | Licencia |
|---|---|---|---|---|---|
| a2_imgsz320 (YOLO11s) | 320 px | 0.738 | 0.422 | 34 ms | AGPL-3.0 |
| a0_yolov8s (YOLOv8s) | 640 px | 0.769 | 0.428 | 153 ms | AGPL-3.0 |
| a1_yolo11s (YOLO11s) | 640 px | 0.754 | 0.433 | 134 ms | AGPL-3.0 |
| a3_no_mosaic (YOLO11s) | 640 px | 0.741 | 0.418 | 129 ms | AGPL-3.0 |

Las cuatro variantes comparten dominio, particion de datos y licencia. La comparativa con modelos externos de deteccion de defectos en NEU-DET no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con imagenes de acero en escala de grises de 200 x 200 bajo iluminacion de laboratorio fija; no se ha probado con otros materiales, resoluciones ni camaras.
- Deteccion deficiente en las clases crazing (AP@0.5 en test aproximadamente 0.38) y rolled_in_scale (aproximadamente 0.60), segun el propio autor.
- Las variantes a0, a1 y a3 se entrenaron con una unica semilla, por lo que su comparativa tiene menor robustez estadistica; solo `a2_imgsz320` se evaluo con tres semillas.
- Licencia AGPL-3.0 heredada de Ultralytics: el uso en productos propietarios o servicios en red puede requerir liberar el codigo fuente; conviene revisar las obligaciones antes de un despliegue comercial.
- NEU-DET lo distribuye la Northeastern University (China) para uso en investigacion, lo que anade una restriccion adicional al uso comercial de los datos y, por extension, al modelo entrenado con ellos.
- Riesgo de falsos positivos y negativos en condiciones de iluminacion o camaras distintas a las de entrenamiento; la retencion del 80 % bajo corrupciones sinteticas no garantiza el comportamiento en planta real.
- El paquete no incluye cuantizacion ni versiones optimizadas para GPU, por lo que el despliegue en produccion exige exportar y validar los formatos adecuados.

## Enlaces

- Hugging Face: https://huggingface.co/Kaushalb11/lineguard-neu-det-yolo
- Repositorio del proyecto LineGuard: https://github.com/Kaushal-11/LineGuard
- Ultralytics (libreria y framework): https://github.com/ultralytics/ultralytics
