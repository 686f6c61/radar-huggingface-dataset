# jmguthrie/tx_tower_detection_weights

## Resumen

`jmguthrie/tx_tower_detection_weights` es un repositorio de pesos que reúne siete detectores de objetos especializados en la localización de torres de transmisión eléctrica (estructuras de celosía yH-frame) sobre ortoimágenes aéreas del programa NAIP (USDA National Agriculture Imagery Program) con una resolución de 0,6 m de distancia de muestreo en el terreno. Lo publica el usuario `jmguthrie` (equipo vinculado al repositorio de código `justing0909/naip-tower-detection`) y acompaña al conjunto de datos `jmguthrie/tx_tower`, con 1.742 instancias anotadas de torre en 5.044 parches extraídos de 85 corredores de transmisión en 11 estados de EE. UU.

El paquete cubre cuatro variantes Ultralytics (YOLOv8m, YOLOv9m, YOLOv10m y YOLOv11m), un DETR basado en ResNet-50 y dos detectores de torchvision (Faster R-CNN y RetinaNet), todos inicializados con pesos preentrenados en COCO y ajustados durante 75 épocas. El modelo recomendado por el autor es YOLOv8m, que alcanza un 85,5 % de AP con criterio de centroide a 15 m y un 64,6 % de AP con IoU 0,5 sobre el conjunto de test de 32 corredores.

Su relevancia es práctica: ofrece un punto de partida reproducible y con licencia permisiva (CC BY 4.0) para inventariar infraestructura eléctrica a partir de imagery pública en dominio público. La contribución metodológica destacable es la evaluación dual (centroide a 15 m frente a IoU 0,5), que separa la capacidad de detección de la precisión de localización, algo crítico cuando el objeto de interés mide pocos píxeles en la imagen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Siete detectores: YOLOv8m, YOLOv9m, YOLOv10m, YOLOv11m, DETR (ResNet-50), Faster R-CNN (torchvision) y RetinaNet (torchvision) |
| Parámetros totales | No disponible (no se publican recuentos por arquitectura) |
| Parámetros activos | No aplica (no son modelos MoE) |
| Longitud de contexto | No aplica (modelos de visión; sin ventana de contexto textual) |
| Tipos de cuantizacion | No disponible (se distribuyen pesos en precisión de entrenamiento; los `.pt` de Ultralytics admiten exportación a ONNX y TensorRT) |
| Idiomas soportados | No disponible (no procesan texto; las etiquetas de clase son numéricas/binarias: torre / fondo) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Safetensors en el repo; archivos `.pt` (Ultralytics y torchvision state dicts) y carpeta `naip_detr_best/` para DETR |

## Arquitectura y entrenamiento

Los cuatro modelos YOLO son detectores densos de una etapa con cuello de agregación multiescala (PAN-FPN) y una única cabeza de predicción acoplada o desacoplada según la versión; se emplean variantes de tamaño medio (sufijo `m`). DETR es un detector de dos etapas lógicas basado en transformer con encoder de imagen, decoder de consultas de objeto y emparejamiento bipartito húngaro para la asignación de etiquetas, inicializado sobre un backbone ResNet-50. Faster R-CNN y RetinaNet son las implementaciones de referencia de torchvision, con `num_classes=2` (torre y fondo) y state dict cargable mediante `load_state_dict`.

Todos parten de pesos preentrenados en COCO y se ajustan durante 75 épocas con parada temprana desactivada, bajo Python 3.11 y PyTorch 2.x con CUDA 12.1. El conjunto de entrenamiento contiene 1.742 instancias de torre en 5.044 parches procedentes de 85 corredores en 11 estados; el split train/validation/test es por corredor (no por operador ni por región), de modo que las métricas publicadas miden generalización a corredores no vistos. La imaginería NAIP de entrenamiento abarca cuatro vintages (2018, 2021, 2022 y 2023), mayoritariamente correlacionados con el estado. No se reporta uso de RLHF, DPO ni técnicas de alineación, al tratarse de un modelo discriminativo.

La innovación destacable del trabajo no es arquitectónica sino evaluativa: se publican dos reglas de emparejamiento simultáneas, distancia de centroide a 15 m e IoU 0,5, con intervalos de confianza bootstrap a nivel de corredor (1.000 iteraciones). La dispersión entre arquitecturas es de 14,3 puntos por centroide pero de 33,2 puntos por IoU, lo que indica que la diferencia principal entre detectores reside en la precisión de localización, no en la tasa de detección.

## Capacidades

- Detección de objetos de una sola clase (torre de transmisión) sobre imágenes aéreas en false color NAIP a 0,6 m de resolución.
- Localización con caja envolvente y puntuación de confianza; umbral configurable (`conf=0.25` en el ejemplo de la model card).
- Detección de estructuras de celosía grandes y de tipo H-frame; **no** entrenado para postes de distribución de madera, cuyo tamaño está en el límite o por debajo de la resolución de la imaginería.
- Inferencia sobre parches de imagen (`naip_patch.tif`) y exportación estándar de los modelos Ultralytics a formatos acelerados.
- Interoperabilidad mediante `transformers` (`DetrForObjectDetection`, `DetrImageProcessor`) para la variante DETR.
- Carga directa de state dicts de torchvision para Faster R-CNN y RetinaNet.
- No dispone de tool calling, razonamiento multi-paso, agentes ni capacidades multilingües.

## Casos de uso

- Inventario de activos de red eléctrica: procesar ortoimágenes NAIP por corredor y contabilizar torres para auditar el registro existente frente a la evidencia visual, usando YOLOv8m con umbral bajo (0,25) y revisión humana posterior.
- Planificación de inspección con drones: generar automáticamente una lista de coordenadas de torre derivada de detecciones de centroide (regla de 15 m) para programar vuelos y priorizar rutas por corredor.
- Monitorización de cambios multitemporales: aplicar el mismo detector sobre vintages NAIP de años distintos (2018 frente a 2023) y comparar detecciones para localizar torres nuevas o retiradas en un corredor.
- Evaluación de riesgo de vegetación y terreno: cruzar detecciones con capas de uso de suelo; el modelo pierde precisión en matorral (AP de centroide 0,647 para YOLOv8m frente a 0,933 en bosque), por lo que sirve para señalar corredores donde conviene conteo manual.
- Integración en pipelines de teledetección: los `.pt` de Ultralytics se exportan a ONNX o TensorRT y pueden desplegarse en lotes sobre mosaicos de gran tamaño con un pipeline de tiling propio.
- Análisis de fiabilidad de red por nivel de tensión: las torres de líneas de menos de 345 kV se detectan entre 10 y 25 puntos porcentuales menos que las de 345 kV o más; el modelo permite marcar ese sesgo al analizar inventarios de red de media tensión.
- Estudio académico reproducible: reutilizar el benchmark de siete arquitecturas y las reglas de emparejamiento dual como línea base para comparar nuevos detectores en el mismo split de 32 corredores.
- Generación de datos para preentrenamiento de otros modelos: usar las cajas predichas de alta confianza para preetiquetar nuevos mosaicos NAIP, con revisión manual, y reducir el coste de anotación.

## Benchmarks y rendimiento

Evaluación sobre el split de test de 32 corredores (29 con torres, 854 instancias), AP bootstrapped a nivel de corredor, 1.000 iteraciones de remuestreo:

| Modelo | Archivo | AP, centroide 15 m | AP, IoU 0,5 |
|---|---|---|---|
| YOLOv8m | `naip_yolov8m_best.pt` | 85,5 % | 64,6 % |
| YOLOv11m | `naip_yolo11m_best.pt` | 84,4 % | 62,7 % |
| YOLOv9m | `naip_yolov9m_best.pt` | 82,8 % | 59,9 % |
| YOLOv10m | `naip_yolov10m_best.pt` | 78,4 % | 58,5 % |
| Faster R-CNN | `naip_faster_rcnn_best.pt` | 78,3 % | 31,5 % |
| RetinaNet | `naip_retinanet_best.pt` | 72,9 % | 39,2 % |
| DETR | `naip_detr_best/` | 71,2 % | 43,2 % |

Por nivel de tensión, las torres de líneas por debajo de 345 kV se detectan entre 10 y 25 puntos porcentuales menos que las de 345 kV o superior, según arquitectura. Por cobertura de suelo, YOLOv8m obtiene 0,647 de AP de centroide en matorral frente a 0,933 en bosque. Los intervalos bootstrap de las cuatro variantes YOLO se solapan en todo el rango, por lo que el autor no establece diferencias estadísticamente significativas entre ellas y recomienda elegir por coste de inferencia; YOLOv8m es el valor por defecto sugerido.

No se han publicado resultados de benchmarks adicionales (COCO, ImageNet u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el repositorio pesa 2,4 GB en safetensors e incluye siete pesos, por lo que el modelo más pesado (Ultralytics `.pt` o DETR ResNet-50) ocupa del orden de cientos de MB.
- GPU recomendadas: no disponible en la documentación; por clase de arquitectura, las variantes YOLO de tamaño medio y DETR ResNet-50 operan holgadamente en GPUs de consumo tipo RTX 3080 o RTX 4090, y en GPUs de centro de datos A100 o H100 para lotes grandes.
- Cabe en GPU de consumo: sí, previsiblemente en cualquiera con 8 GB de VRAM o más; no se publica una cifra medida.
- Opciones de despliegue: Ultralytics Python (`YOLO(path)`), exportación a ONNX/TensorRT desde Ultralytics, `transformers` para DETR y torchvision para Faster R-CNN y RetinaNet. No se documenta soporte de llama.cpp, Ollama, vLLM ni TGI (no son modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | YOLOv8m (recomendado) | Faster R-CNN | DETR (ResNet-50) |
|---|---|---|---|
| Enfoque | Una etapa, denso | Dos etapas, region-proposal | Transformer end-to-end |
| AP centroide 15 m | 85,5 % | 78,3 % | 71,2 % |
| AP IoU 0,5 | 64,6 % | 31,5 % | 43,2 % |
| Licencia | CC BY 4.0 | CC BY 4.0 | CC BY 4.0 |
| Distribución | Repo `jmguthrie/tx_tower_detection_weights` | Mismo repo (state dict) | Mismo repo (`naip_detr_best/`) |

No se han identificado en la información disponible otros modelos públicos de detección de torres de transmisión sobre imagery NAIP para comparar; la comparativa se limita a las siete arquitecturas del propio repositorio.

## Limitaciones y advertencias

- Sesgo de cobertura de suelo: en matorral el rendimiento cae a 0,647 de AP de centroide (frente a 0,933 en bosque), y en corredores desérticos sin franja de servidumbre el modelo depende solo de la estructura y su sombra.
- Sesgo por nivel de tensión: peor detección en líneas por debajo de 345 kV (10 a 25 puntos porcentuales menos), probablemente por el menor tamaño de las estructuras.
- No detecta postes de distribución de madera; su huella está en o a por debajo del límite de 0,6 m de resolución de NAIP.
- Generalización acotada: el split es por corredor, pero todas las particiones incluyen los seis operadores de red y los once estados; las métricas son una cota superior de la transferencia a una región no vista.
- Vintages de imagery (2018, 2021, 2022, 2023) correlacionados con el estado, lo que puede introducir sesgos no cuantificados por región.
- No es un benchmark de descubrimiento: los corredores se muestrearon a partir de geometría de líneas HIFLD, por lo que no se ha evaluado la capacidad de encontrar torres ausentes de los registros existentes.
- Riesgo de alucinación en sentido de falsos positivos: no se publican curvas precisión-recall ni tasas de falsos positivos por km de corredor, por lo que en producción conviene aplicar umbral conservador y revisión humana.
- Licencia CC BY 4.0: permite uso comercial con atribución; la imaginería NAIP es de dominio público. Es obligatorio citar la obra de Groccia, Guthrie, Oughton y Tiwari y conservar el aviso de licencia.
- Repositorio recién publicado, con cero descargas y cero likes en el momento de la consulta (actualización el 18 de diciembre de 2026): no hay evidencia comunitaria de validación independiente.
- El preprint asociado no tiene todavía identificador arXiv publicado, según la propia model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jmguthrie/tx_tower_detection_weights
- Conjunto de datos: https://huggingface.co/datasets/jmguthrie/tx_tower
- Código y scripts de evaluación: https://github.com/justing0909/naip-tower-detection
- Preprint (referencia pendiente de arXiv): Groccia, D., Guthrie, J., Oughton, E., and Tiwari, A. Deep Learning Detection of Electrical Transmission Towers from Aerial Imagery: A Dataset Contribution and Multi-Architecture Benchmark
- Repositorio de referencia de DETR para el procesador: `facebook/detr-resnet-50` en Hugging Face
- Programa NAIP (USDA): no se incluye enlace específico en la información proporcionada
