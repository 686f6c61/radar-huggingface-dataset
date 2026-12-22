# JanisKre/dealer-vehicles-obb

## Resumen

Dealer Vehicles OBB es un modelo de deteccion de objetos orientados (oriented bounding boxes, OBB) especializado en localizar y contar vehiculos en ortofotos aereas de concesionarios de automoviles en Alemania. Lo desarrolla JanisKre como componente del proyecto de codigo abierto Dealership Risk Mapping, una aplicacion que evalua la exposicion a granizo de los lotes de concesionarios. El modelo parte de Ultralytics YOLO11s-OBB y se ha afinado para una unica clase, `vehicle`, dibujando una caja orientada por cada vehiculo detectado.

La relevancia practica del modelo reside en su tarea concreta: el recuento de vehiculos a escala de lote completo a partir de imagenes ortofoto estatales a 0,10 m por pixel. Se distribuye en formato ONNX y PyTorch, con un tamano de repositorio de 0,1 GB, lo que lo hace ligero y desplegable en entornos de inferencia modestos. La arquitectura base es una red YOLO11 en su variante small con cabeza OBB, entrenada sobre imagenes aereas, no sobre fotografia natural.

El modelo declara un error relativo total de recuento (WAPE) del 4,9 % sobre 20 sitios de prueba con etiquetado revisado, con un sesgo de -3,7 % que indica una ligera tendencia a contar de menos. Su alcance esta deliberadamente acotado a ortofotos estatales alemanas de determinados anos y estaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s-OBB (detector de objetos con cajas orientadas, familia Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; ventana de inferencia de 640 x 640 px) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX y PyTorch; el ONNX admite ejecucion con onnxruntime) |
| Idiomas soportados | en (etiquetas y documentacion) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (`dealer_vehicles.onnx`) y PyTorch (`best.pt`) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de Ultralytics YOLO11s-OBB, un detector de una sola etapa con cabeza de cajas orientadas que predice, por cada objeto, centro, ancho, alto, puntuacion y angulo en radianes. La salida del ONNX tiene forma 1x6x8400: cada una de las 8400 columnas contiene `cx, cy, w, h` en pixeles, la puntuacion y el angulo. La entrada es un tensor float32 de forma 1x3x640x640 en RGB con valores entre 0 y 1. El postprocesado recomendado filtra columnas con puntuacion minima de 0,55 y aplica NMS rotado (Ultralytics usa ProbIoU con umbral 0,7).

El entrenamiento se realizo sobre ortofotos aereas de concesionarios alemanes a 0,10 m por pixel, con una unica clase `vehicle`. No se dispone de informacion sobre el numero de tokens (no aplica), el volumen exacto de imagenes de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, que no son relevantes en un detector. La evaluacion se hizo sobre 60 sitios de prueba con 8006 vehiculos, y los resultados principales se reportan sobre 20 sitios con etiquetado corregido en una segunda pasada. El umbral de confianza 0,55 se selecciono sobre sitios de validacion.

## Capacidades

- Deteccion de vehiculos con cajas orientadas (OBB) en imagenes aereas u ortofotos, con una unica clase `vehicle`.
- Recuento agregado de vehiculos por lote o sitio mediante ventanas deslizantes de 640 px con solape y asignacion por centro de caja.
- Inferencia en dos formatos: ONNX (con onnxruntime) y PyTorch (via Ultralytics).
- Procesamiento por mosaico (tiling) para imagenes de gran tamano, con paso de 448 px y margen de 96 px.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un modelo de vision para deteccion.
- No dispone de modo de razonamiento ni capacidades multimodales mas alla de la imagen de entrada.
- Capacidad multilingue no aplica; las etiquetas y la documentacion estan en ingles.

## Casos de uso

- Recuento de vehiculos en lotes de concesionarios: el modelo procesa ortofotos a 0,10 m por pixel y devuelve el numero de vehiculos por sitio, con un WAPE del 4,9 % sobre sitios bien etiquetados, adecuado para inventarios aproximados de stock en superficie.
- Evaluacion de exposicion a granizo: integrado en la aplicacion Dealership Risk Mapping, el recuento de vehiculos por lote alimenta estimaciones de riesgo; el sesgo conocido de -3,7 % debe tenerse en cuenta al interpretar los resultados.
- Monitorizacion periodica de stock: al ser un modelo ligero (repositorio de 0,1 GB) y ejecutable en ONNX, puede programarse sobre nuevas ortofotos estatales para comparar recuentos entre campanas.
- Analisis geoespacial a escala regional: el pipeline de ventanas deslizantes con solape permite procesar mosaicos completos de ortofotos y agregar recuentos por municipio o estado.
- Automatizacion de inventarios en imagenes aereas propias: siempre que las imagenes se resampleen a 0,10 m por pixel y sean de 8 bits, el modelo puede aplicarse a vuelos propios de concesionarios, aunque la precision fuera de ortofotos estatales alemanas no esta garantizada.
- Investigacion en deteccion orientada en imagenes aereas: el modelo sirve como referencia o punto de partida para fine-tuning de YOLO11-OBB en tareas de recuento de vehiculos con cajas rotadas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Valor | Intervalo 95 % |
|---|---|---|
| Error relativo total de recuento (WAPE) | 0,049 (4,9 %) | 3,1 % a 7,4 % |
| Error medio absoluto por sitio (vehiculos) | 7,05 | no disponible |
| Sesgo de recuento | -0,0372 (-3,7 %) | -6,5 % a -1,4 % |

Datos adicionales de la model card:

| Conjunto | Vehiculos | WAPE | Sesgo |
|---|---|---|---|
| 20 sitios mejor etiquetados (titular) | 2880 | 4,9 % (3,1 a 7,4) | -3,7 % (-6,5 a -1,4) |
| Otros 40 sitios | 5126 | 3,3 % (2,4 a 4,5) | no disponible |
| Todos los 60 sitios | 8006 | 3,9 % (3,0 a 4,9) | no disponible |

Sitios con recuento dentro del 10 % del valor etiquetado: 16 de 20. En los 20 sitios mas pequenos el WAPE sube al 8,1 % y el sesgo al -4,9 %. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a un modelo de deteccion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (0,1 GB) y la arquitectura YOLO11s-OBB con entrada 640x640, es esperable un consumo bajo, inferior a 2 GB en FP32 y aun menor en ONNX.
- GPU recomendadas: no disponible en la documentacion; al tratarse de un modelo pequeno, cualquier GPU consumer moderna es suficiente. No se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU consumer: si, por el tamano reducido del modelo y la ventana de 640 px.
- Opciones de despliegue: Ultralytics (PyTorch, `best.pt`) y onnxruntime (ONNX, `dealer_vehicles.onnx`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia estructural, el modelo se basa en Ultralytics YOLO11s-OBB, del que hereda arquitectura y licencia AGPL-3.0; no se dispone de datos de rendimiento de ese modelo base en esta tarea concreta ni de alternativas como YOLOv8-OBB o RT-DETR para comparar.

| Modelo | Parametros | Contexto | Rendimiento en recuento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dealer Vehicles OBB | no disponible | no aplica (640x640 px) | WAPE 4,9 % en 20 sitios | AGPL-3.0 | Hugging Face |
| Ultralytics YOLO11s-OBB (base) | no disponible | no aplica | no disponible | AGPL-3.0 | Ultralytics |
| Alternativas OBB | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo cuenta de menos: sesgo de -3,7 % en 20 sitios de prueba (intervalo 95 % de -6,5 % a -1,4 %), y este sesgo no se compensa al promediar muchos lotes.
- Los lotes pequenos son los mas dificiles: WAPE del 8,1 % y sesgo de -4,9 % en los 20 sitios mas pequenos.
- Ambito geografico restringido: solo Alemania y solo ortofotos estatales de determinados anos y estaciones. No se han probado imagenes de satelite ni Esri World Imagery.
- Los sitios de prueba provienen de los mismos estados y de la misma lista de OpenStreetMap que los de entrenamiento; fuera de ese ambito cabe esperar errores mayores.
- Errores conocidos: furgonetas, camiones y autobuses, vehiculos cortados por el borde de la imagen, furgonetas amarillas, filas de paneles solares en cubiertas y texto de atribucion incrustado en algunas imagenes.
- No se cuentan vehiculos bajo cubiertas, marquesinas o arboles.
- La escala de la imagen debe ser exactamente 0,10 m por pixel y de 8 bits; a otra escala los recuentos parecen plausibles pero son incorrectos.
- Las etiquetas de prueba son imperfectas y en parte asistidas por modelo, lo que puede ocultar parte del subconteo.
- No esta demostrado que cuente mejor que su predecesor.
- Uso previsto limitado a estimaciones de cribado; no debe usarse como base para decisiones de ingenieria, legales o de seguros, ni para seguimiento de personas o vehiculos.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red, lo que condiciona su integracion en productos comerciales cerrados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JanisKre/dealer-vehicles-obb
- Aplicacion Dealership Risk Mapping: https://github.com/JanisKre/DealerShipRiskMappingApp
- Ultralytics YOLO11 (modelo base): https://huggingface.co/Ultralytics/YOLO11
