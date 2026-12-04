# EFFGRP/yolo11s-warehouse-pallets-v3-960

## Resumen

yolo11s-warehouse-pallets-v3-960 es un modelo de deteccion de objetos derivado de YOLO11s (variante small) de Ultralytics, afinado por el autor EFFGRP para detectar palets apilados en el suelo de almacenes. A diferencia de sus versiones anteriores, que dibujaban una caja por cada nivel de palet en primer plano, esta version dibuja una sola caja por posicion de suelo, desde el suelo hasta la parte superior de la pila, de modo que una pila de dos o tres palets se representa con un unico bounding box. El modelo tiene 9,4 millones de parametros y se distribuye en formato PyTorch (.pt) y ONNX.

El modelo resuelve un problema muy concreto de vision industrial: localizar todas las pilas de palets visibles en una fila, tanto cercanas como lejanas, en imagenes de una camara fija de almacen. Se entrena a partir de pesos COCO de YOLO11s y se evalua sobre un conjunto de test privado de 65 imagenes y 457 posiciones etiquetadas, procedentes de cinco dias no usados en entrenamiento. Los resultados declarados por el autor son una precision de 0,794, un recall de 0,803 y un F1 de 0,798 con IoU 0,5 tras aplicar un postprocesado especifico.

La relevancia actual del modelo es limitada pero clara en su nicho: es un detector especializado, de bajo coste computacional, pensado para integrarse en pipelines de logistica y automatizacion de almacenes. No es un modelo generativo ni un LLM, sino un detector de una sola clase (`pallet`) con una definicion de caja muy especifica que lo hace adecuado solo para tareas de inventario o monitorizacion de posiciones de suelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (detector de objetos de una etapa, familia Ultralytics YOLO11) |
| Parametros totales | 9,4 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no texto) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos PyTorch y ONNX en precision original) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt) y ONNX (.onnx) |

## Arquitectura y entrenamiento

El modelo es un YOLO11s, la variante small de la familia YOLO11 de Ultralytics, una arquitectura de deteccion de objetos de una etapa con backbone CNN y cabecera de prediccion densa. Se parte de pesos preentrenados en COCO y se afina para una unica clase (`pallet`) con una definicion de caja que agrupa toda la pila vertical en una sola deteccion. El modelo opera con `imgsz=960` y un umbral de confianza de 0,25, seguido de un postprocesado en Python (`pallet_postproc.py`) que filtra y consolida las cajas.

No se detalla en la informacion disponible el numero de imagenes de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de aumento de datos o ajuste fino con RLHF/DPO (no aplicable en vision). Si se indica que los datos proceden de una unica camara en un unico almacen y que el conjunto de test contiene 65 imagenes de cinco dias no usados en entrenamiento ni en seleccion de checkpoint, con 457 posiciones etiquetadas y 63 filas de tres o mas palets. El checkpoint se selecciona sobre un split de validacion de 180 imagenes de otros seis dias, con mAP@0,5 de 0,862 y mAP@0,5:0,95 de 0,663. La innovacion principal es la redefinicion de la caja objetivo (pila completa en lugar de nivel a nivel) y el postprocesado que reduce falsos positivos.

## Capacidades

- Deteccion de objetos de una sola clase (`pallet`) en imagenes de almacen.
- Dibuja una caja por posicion de suelo, desde el suelo hasta la parte superior de la pila, agrupando pilas de dos o tres palets en una sola deteccion.
- Deteccion de palets en filas visibles, tanto cercanos como lejanos, con `imgsz=960`.
- Salida con coordenadas de caja y confianza, seguida de postprocesado para consolidar y filtrar detecciones.
- Ejecucion en PyTorch y en ONNX con entrada fija 1x3x544x960 y salida sin NMS.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).
- No soporta vision generativa ni descripcion de imagenes; solo localizacion de palets.
- No soporta frames invertidos (la camara debe estar en orientacion vertical correcta).

## Casos de uso

- Inventario de posiciones de suelo en almacen: el modelo detecta cada pila de palets como una sola caja, lo que permite contar posiciones ocupadas por fila y comparar con el plano del almacen; es adecuado porque su definicion de caja coincide con la posicion fisica de suelo.
- Monitorizacion de muelles de carga: con una camara fija en el muelle, el modelo localiza las pilas presentes y permite alertar cuando una fila queda vacia o se acumulan palets fuera de zona; el postprocesado reduce falsos positivos en escenas estaticas.
- Automatizacion de carretillas o AGV: la deteccion de pilas completas (no niveles) sirve como entrada para planificacion de rutas y evita colisiones con pilas de varias alturas; el modelo es ligero (9,4 M de parametros) y cabe en hardware de borde.
- Control de ocupacion de filas: el modelo reporta que filas de tres o mas palets estan completamente detectadas (40 de 63 en test), lo que permite generar alertas de inventario incompleto o de huecos en fila.
- Auditoria de imagenes historicas: al ejecutarse en ONNX con entrada fija, se puede procesar lotes de fotos archivadas para reconstruir la ocupacion de posiciones a lo largo del tiempo.
- Integracion en pipelines de vision industrial: al distribuirse en PyTorch y ONNX, se puede desplegar en servicios de inferencia existentes (por ejemplo, con ONNX Runtime) y encadenar con el postprocesado proporcionado para obtener cajas finales.
- Deteccion en escenas con camara en orientacion vertical: el modelo asume frames derechos y `imgsz=960`, por lo que encaja en instalaciones fijas de techo o pared con encuadre estable.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test privado "Warehouse floor-stacked pallets v3" (65 imagenes, 457 posiciones etiquetadas, IoU 0,5, conf 0,25 y postprocesado):

| Metrica | Release anterior (YOLOv11s-640) | Este modelo, crudo | Este modelo + postprocesado |
|---|---|---|---|
| Precision | 0,394 [0,29–0,53] | 0,702 | 0,794 [0,74–0,84] |
| Recall | 0,151 [0,11–0,20] | 0,821 | 0,803 [0,72–0,87] |
| F1 | 0,218 | 0,757 | 0,798 [0,74–0,85] |
| Filas completamente detectadas (≥ 90 % de la fila) | 1 de 63 | 41 de 63 | 40 de 63 (0,635 [0,52–0,76]) |
| Recall en palets en primer plano (165 cajas) | 0,255 | 0,958 | 0,952 |
| Filas con un palet perdido entre dos detectados | no disponible | 0,095 | 0,079 |
| Cajas falsas por imagen | 1,06 | 2,05 | 1,08 |

Sobre 300 fotos adicionales sin etiquetar:

| Metrica | Release anterior | Este modelo + postprocesado |
|---|---|---|
| Cajas por imagen | 1,5 | 6,4 |
| Cajas que aparecen solo en una de dos fotos de una escena estatica | 3 % | 10 % |

Split de validacion (180 imagenes de otros seis dias, usado para elegir checkpoint): mAP@0,5 de 0,862 y mAP@0,5:0,95 de 0,663. Los intervalos entre corchetes son intervalos de confianza al 95 % obtenidos por bootstrap a nivel de imagen con 2.000 remuestreos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 9,4 M de parametros y entrada 1x3x544x960, la inferencia en FP32 requiere del orden de cientos de MB, y en FP16 menos de 1 GB en la practica.
- GPU recomendadas: cualquier GPU moderna es suficiente; para produccion con varias camaras se recomienda una GPU de clase media (por ejemplo, RTX 3060/4060, T4, L4) o incluso inferencia en CPU con ONNX Runtime.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual, e incluso en dispositivos de borde con acelerador (Jetson, NPU).
- Opciones de despliegue: Ultralytics (PyTorch), ONNX Runtime (entrada fija 1x3x544x960 y salida sin NMS), TensorRT si se exporta desde ONNX; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo11s-warehouse-pallets-v3-960 (este) | 9,4 M | imagen 960 (entrada fija ONNX 544x960) | P 0,794 / R 0,803 / F1 0,798 en test privado | AGPL-3.0 | Hugging Face |
| EFFGRP/yolov11*-warehouse-pallets-* (release anterior del mismo autor) | no disponible | imagen 640 | P 0,394 / R 0,151 / F1 0,218 en la misma tarea | AGPL-3.0 | Hugging Face |
| YOLO11s base (Ultralytics) | 9,4 M | imagen configurable | no comparable directamente (clases COCO, no palets) | AGPL-3.0 | Ultralytics / Hugging Face |
| Otros detectores especializados de palets | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con otros detectores especializados de palets no esta disponible en la informacion proporcionada; el unico comparable directo documentado es el release anterior del mismo autor.

## Limitaciones y advertencias

- Entrenado con datos de una unica camara en un unico almacen; la generalizacion a otras instalaciones, iluminaciones o disposiciones no esta validada.
- El conjunto de test es pequeno (65 imagenes, 457 posiciones) y los intervalos de confianza son amplios; los resultados deben interpretarse con cautela.
- No soporta frames invertidos; asume camara en orientacion vertical correcta.
- Definicion de caja especifica (pila completa por posicion de suelo): no es intercambiable con modelos que detectan palets nivel a nivel.
- Inestabilidad en escenas estaticas: el 10 % de las cajas aparecen solo en una de dos fotos de la misma escena, frente al 3 % del release anterior.
- Tasa de filas completamente detectadas moderada (40 de 63, 0,635) y presencia de filas con palets perdidos entre detectados (0,079), lo que puede producir recuentos incompletos.
- Cajas falsas por imagen de 1,08 tras postprocesado; en produccion puede requerir filtros adicionales.
- Licencia AGPL-3.0: el uso comercial en servicios en red implica obligaciones de liberacion del codigo derivado; revisar antes de integrar en productos propietarios.
- No se documentan sesgos demograficos ni de otro tipo porque el modelo no procesa personas ni texto; el sesgo relevante es el de dominio (un almacen, una camara).
- Riesgo de alucinacion no aplica (no es generativo); el riesgo equivalente es la deteccion de cajas falsas o la omision de palets.
- No se dispone de informacion sobre cuantizacion, latencia ni throughput, lo que limita la planificacion de capacidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EFFGRP/yolo11s-warehouse-pallets-v3-960
- Repositorio Ultralytics YOLO11 (modelo base): https://github.com/ultralytics/ultralytics
- Documentacion de Ultralytics: https://docs.ultralytics.com/
- Postprocesado incluido en el repo: `pallet_postproc.py` (dentro del repositorio de Hugging Face)
- Resultados de evaluacion incluidos en el repo: `eval_results.json` (dentro del repositorio de Hugging Face)
