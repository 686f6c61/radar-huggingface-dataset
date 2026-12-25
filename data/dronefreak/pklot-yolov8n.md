# dronefreak/pklot-yolov8n

## Resumen

`dronefreak/pklot-yolov8n` es un modelo de deteccion de objetos basado en YOLOv8n (Ultralytics) y ajustado fino sobre el dataset PKLot para estimar la ocupacion de plazas de aparcamiento. Cada plaza marcada se trata como una caja a detectar y clasificar en una de dos clases: `vacant` u `occupied`. El autor es el usuario de Hugging Face `dronefreak`, que publica el modelo junto a la receta de entrenamiento y evaluacion en el repositorio DetectionBench.

El modelo tiene 3.021.638 parametros (3,2 M) y una carga computacional de 19,6 GFLOPs a 960 px. Sobre el split de test de PKLot declara un mAP@50 del 99,42 % y un mAP@50-95 del 94,85 %, con una latencia de red de 0,77 ms (1302 FPS) medida con TensorRT en bf16 sobre una RTX 4070 SUPER, sin incluir NMS. Su relevancia practica radica en que es un detector muy ligero, desplegable en GPU de consumo o en el borde, orientado a sistemas de aparcamiento inteligente y vigilancia con camaras fijas.

Conviene leer las metricas con cautela: el propio autor advierte de que las camaras son estaticas (3 camaras, 12.417 fotogramas) y de que el modelo puede memorizar la disposicion de las plazas por camara; los splits agrupan por (parking, dia de captura), de modo que la evaluacion mide generalizacion a dias no vistos en camaras ya vistas, no a parkings o emplazamientos nuevos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (detector de objetos de una etapa, familia Ultralytics) |
| Parametros totales | 3.021.638 (~3,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de 960 px en evaluacion) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; la latencia publicada se midio con TensorRT en bf16 |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`); el repo etiqueta tambien `safetensors` en el Hub |

## Arquitectura y entrenamiento

La arquitectura es la red YOLOv8n de Ultralytics, un detector de una etapa con backbone y neck convolucionales y cabeza de deteccion densa. El ajuste fino se realizo con la receta de DetectionBench: 60 epocas, paciencia de 15, batch automatico, resolucion de 960 px, optimizador AdamW con learning rate 0,001 y semilla 0. El dataset de entrenamiento y evaluacion es `dronefreak/PKLot`, derivado del dataset academico PKLot (de Almeida et al., 2015).

El autor documenta varias decisiones tecnicas relevantes. Las plazas se modelan como cajas detectables y clasificables (`vacant`/`occupied`) en lugar de aplicar la clasificacion por plaza del dataset original basada en coordenadas fijas por camara. Los splits se agrupan por (parking, dia de captura) para evitar fugas temporales. Ademas, 7.671 plazas etiquetadas (1,1 %, todas en UFPR04) solo disponen de rectangulo rotado sin poligono de contorno, por lo que su caja alineada a ejes es mas laxa (IoU medio aproximado de 0,85 frente a las cajas derivadas de contorno). La evaluacion se hizo con `val` de Ultralytics a 960 px (confianza 0,001, IoU 0,7); la precision y el recall corresponden a la confianza de mejor F1.

## Capacidades

- Deteccion de plazas de aparcamiento como cajas delimitadoras con dos clases: `vacant` y `occupied`.
- Deteccion densa: alrededor de 56 cajas por imagen de media (mediana 40, maximo 100).
- Inferencia de alta velocidad en GPU de consumo: 0,77 ms por imagen de red a 960 px con TensorRT bf16 en RTX 4070 SUPER.
- Integracion directa con la libreria `ultralytics` mediante `YOLO(...)` y `predict()`.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.
- No dispone de modo thinking, vision generativa ni audio: es exclusivamente un detector de objetos.

## Casos de uso

- Gestion de ocupacion en aparcamientos con camaras fijas: el modelo detecta y clasifica cada plaza marcada en la imagen, permitiendo calcular la tasa de ocupacion en tiempo real a partir de fotogramas de camaras situadas en posiciones estables, el escenario para el que se entreno.
- Panel de disponibilidad en aparcamientos publicos: al ejecutarse a 0,77 ms por inferencia de red en una GPU de consumo, puede procesar muchas camaras por segundo y alimentar un panel actualizado de plazas libres.
- Vigilancia de zonas de carga y descarga o plazas reservadas: la clasificacion `vacant`/`occupied` permite generar alertas cuando una plaza reservada permanece ocupada mas de un umbral de tiempo.
- Analitica historica de ocupacion: procesando grabaciones archivadas, se pueden extraer series temporales de ocupacion por franja horaria y dia para planificacion de capacidad.
- Despliegue en el borde: con 3,2 M de parametros y 19,6 GFLOPs a 960 px, el modelo cabe en dispositivos con GPU integrada o aceleradores de bajo consumo en el propio parking, reduciendo el ancho de banda necesario frente a enviar video a la nube.
- Prototipado de sistemas smart parking: la disponibilidad en el Hub con licencia AGPL-3.0 y la integracion en una linea con `ultralytics` permiten montar una demo funcional en pocas lineas de codigo.
- Monitorizacion de accesos con camaras PTZ si se reencuadra: no es el caso de uso nativo, ya que el modelo asume posiciones de plaza estables, pero puede servir para conteos aproximados si la perspectiva es similar a la del entrenamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de PKLot a 960 px (Ultralytics `val`, confianza 0,001, IoU 0,7; metrica no verificada de forma independiente):

| Metrica | Valor |
|---|---|
| mAP@50 | 99,42 % |
| mAP@50-95 | 94,85 % |
| Precision (mejor F1) | 99,49 % |
| Recall (mejor F1) | 98,68 % |
| Parametros | 3,2 M |
| FLOPs | 19,6 GFLOPs a 960 px |
| Latencia de red | 0,77 ms (1302 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, sin NMS |

Resultados por clase en el mismo split:

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| vacant | 99,48 % | 96,94 % |
| occupied | 99,35 % | 92,76 % |

Comparativa publicada por el autor dentro de su zoo de modelos PKLot (misma receta DetectionBench, mismo split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---|---|---|---|---|
| YOLO11n | 99,42 | 94,99 | 99,78 | 99,92 | 0,84 |
| YOLO26n | 99,42 | 94,60 | 99,66 | 99,37 | 0,91 |
| YOLOv8n (este modelo) | 99,42 | 94,85 | 99,49 | 98,68 | 0,77 |
| YOLO26m | 99,41 | 94,92 | 99,60 | 99,64 | 3,71 |
| YOLOv8s | 99,33 | 95,33 | 99,50 | 96,18 | 1,62 |
| YOLO26s | 99,31 | 94,32 | 99,52 | 92,31 | 1,73 |
| RF-DETR Nano | 98,93 | 91,63 | 99,66 | 99,81 | 1,58 |
| YOLOv8m | 98,41 | 95,40 | 99,55 | 97,67 | 3,86 |

Nota del autor: las latencias se midieron con TensorRT bf16, batch 1, en una RTX 4070 SUPER, midiendo solo la red; los YOLO a 960 px y RF-DETR a 512 px, sin incluir NMS para YOLOv8 y YOLO11.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 3,2 M de parametros y resolucion de 960 px, la huella de pesos en FP32 es de unos 12 MB y en bf16/FP16 de unos 6 MB; la memoria dominante sera la de las activaciones a 960 px, no los pesos.
- GPU recomendadas: cualquier GPU NVIDIA con soporte de TensorRT adecuado para bf16; el autor publica latencia en RTX 4070 SUPER. Para servidores, A100, H100 o L4 son compatibles por arquitectura, aunque no hay cifras medidas para ellas.
- GPU de consumo: si cabe en GPU de consumo; la referencia medida es una RTX 4070 SUPER a 0,77 ms de red a 960 px. No hay datos publicados de modelos inferiores como RTX 3060 o similares.
- Opciones de despliegue: `ultralytics` (PyTorch) mediante `YOLO(...)`; exportacion a TensorRT (formato usado en la medicion de latencia) u otros formatos que soporte Ultralytics. No se mencionan en la informacion disponible integraciones especificas con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput: 0,77 ms por imagen de red (1302 FPS) con TensorRT bf16, batch 1, RTX 4070 SUPER, sin contar NMS. No hay cifras de throughput con postprocesado.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia |
|---|---|---|---|---|---|
| YOLOv8n (este modelo) | 3,2 M | 99,42 | 94,85 | 0,77 | AGPL-3.0 |
| YOLO11n | no disponible | 99,42 | 94,99 | 0,84 | AGPL-3.0 en Ultralytics (no detallada en la informacion) |
| YOLO26n | no disponible | 99,42 | 94,60 | 0,91 | no disponible |
| RF-DETR Nano | no disponible | 98,93 | 91,63 | 1,58 | no disponible |
| YOLOv8s | no disponible | 99,33 | 95,33 | 1,62 | AGPL-3.0 en Ultralytics (no detallada en la informacion) |

Dentro del zoo PKLot del autor, YOLOv8n es el modelo mas rapido (0,77 ms) y empata en mAP@50 con YOLO11n y YOLO26n; YOLO11n lo supera ligeramente en mAP@50-95 (94,99 frente a 94,85) y en precision/recall, con 0,84 ms. Los modelos mayores como YOLOv8m alcanzan 95,40 de mAP@50-95, pero a costa de 3,86 ms. RF-DETR Nano queda por debajo en ambas metricas de mAP con 1,58 ms.

## Limitaciones y advertencias

- Memorizacion de camaras fijas: los 12.417 fotogramas provienen de 3 camaras estaticas (PUCPR, UFPR04, UFPR05), de modo que cada plaza aparece en una posicion de pixel casi identica; el detector puede memorizar la disposicion por camara. Los splits se agrupan por (parking, dia), por lo que la evaluacion mide dias no vistos en camaras vistas, no generalizacion a parkings o encuadres nuevos.
- mAP@50 saturado: como consecuencia de lo anterior, el mAP@50 es muy alto y satura rapidamente; el autor recomienda usar mAP@50-95 como metrica discriminante.
- No es deteccion generica de coches: el objetivo de PKLot es la clasificacion por plaza en ubicaciones fijas; este adaptador trata cada plaza marcada como caja a detectar, por lo que los resultados no son comparables con la literatura de deteccion o clasificacion general de vehiculos.
- Cajas mas laxas en un subconjunto: 7.671 plazas (1,1 %, todas en UFPR04) carecen de poligono de contorno y usan un rectangulo rotado, con IoU medio aproximado de 0,85 frente a las cajas derivadas de contorno.
- Escenarios climaticos desbalanceados: dominan dias soleados y nublados; las imagenes de lluvia son escasas, por lo que el rendimiento con lluvia se evalua sobre menos ejemplos.
- Densidad elevada: alrededor de 56 cajas por imagen (mediana 40, hasta 100); el parking PUCPR tiene mas de 100 plazas marcadas, y cerca de un tercio de las imagenes alcanza ese techo.
- Licencia AGPL-3.0: impone obligaciones de copyleft en servicios en red; para uso comercial propietario sera necesario evaluar el cumplimiento o una licencia alternativa de Ultralytics.
- Las metricas son declaradas por el autor y aparecen como no verificadas en el model-index; conviene reproducirlas antes de usarlas como referencia en produccion.
- Riesgo de alucinacion en sentido de falsos positivos o falsos negativos en condiciones de iluminacion o perspectivas no vistas; el modelo no es generativo, pero puede asignar erroneamente `vacant`/`occupied` en escenas fuera de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/pklot-yolov8n
- Dataset PKLot en Hugging Face: https://huggingface.co/datasets/dronefreak/PKLot
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Repositorio Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
- Paper original de PKLot (de Almeida et al., 2015): https://doi.org/10.1016/j.eswa.2015.02.009
