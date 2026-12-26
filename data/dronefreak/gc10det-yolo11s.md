# dronefreak/gc10det-yolo11s

## Resumen

`dronefreak/gc10det-yolo11s` es un modelo de deteccion de objetos YOLO11s afinado por el usuario dronefreak sobre el dataset GC10-DET, un conjunto de imagenes industriales en escala de grises de superficies de acero laminado con diez clases de defectos superficiales. El modelo parte de los pesos oficiales de Ultralytics (`Ultralytics/YOLO11`) y se entrena con el framework DetectionBench, que unifica la receta de entrenamiento y evaluacion para comparar familias de detectores sobre el mismo particionado.

Con 9,46 millones de parametros y 21,7 GFLOPs a 640 px, el checkpoint apunta a inspeccion visual en linea de produccion, donde la latencia importa mas que la precision absoluta. El autor declara 72,54 % de mAP@50 y 35,07 % de mAP@50-95 en el split de test, con una latencia de red de 0,79 ms (1268 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER.

Su relevancia practica es doble: por un lado, es un ejemplo de evaluacion reproducible de detectores pequenos en un dominio industrial poco representado; por otro, su licencia AGPL-3.0 impone obligaciones importantes a quien quiera integrarlo en un producto. No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multimodal, y sus metadatos de idioma no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (detector de un solo disparo basado en CNN, Ultralytics) |
| Parametros totales | 9.461.646 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no dispone de ventana de contexto) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el autor reporta inferencia en TensorRT bf16 |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (biblioteca Ultralytics, archivo `best.pt` descargable del Hub); reportado como repo de 0.0 GB |

Datos adicionales de la model card: 10 clases de defecto, 21,7 GFLOPs a 640 px de resolucion de entrada, entrada en imagenes de 640 px durante entrenamiento y evaluacion.

## Arquitectura y entrenamiento

YOLO11s es un detector de objetos de una sola etapa con backbone y cuello basados en modulos convolucionales y de atencion propios de la familia YOLO11 de Ultralytics. El modelo no fue entrenado desde cero: parte de los pesos preentrenados de `Ultralytics/YOLO11` y se afina sobre GC10-DET. El entrenamiento se realizo con DetectionBench, una receta comun de entrenamiento y evaluacion que el autor aplica a todas las variantes de su zoo, de modo que las comparativas entre familias son metodologicamente consistentes.

La configuracion reportada es de 180 epocas maximas con parada temprana en la epoca 93, paciencia de 25, batch automatico, resolucion de 640 px, optimizador AdamW con tasa de aprendizaje 0,001 y semilla 0. El split 80/10/10 es determinista y generado con semilla sobre la lista de imagenes ordenada y despues mezclada, ya que el articulo original de GC10-DET no define particion oficial. El conjunto tiene 2.300 imagenes totales y 1.840 de entrenamiento repartidas en diez clases, con un promedio de 1,55 instancias por imagen (mediana 1, maximo 11).

La evaluacion se hizo con la funcion `val` de Ultralytics a 640 px, confianza 0,001 e IoU 0,7; la precision y el recall corresponden al umbral de confianza de mejor F1. La latencia de 0,79 ms se midio con motor TensorRT bf16, batch 1, en una RTX 4070 SUPER, considerando solo la red y sin incluir NMS. La exactitud se midio en PyTorch, no sobre el motor bf16.

## Capacidades

- Deteccion de objetos en imagenes industriales de superficies metalicas, con diez clases: `crease`, `crescent_gap`, `inclusion`, `oil_spot`, `punching_hole`, `rolled_pit`, `silk_spot`, `waist_folding`, `water_spot` y `welding_line`.
- Localizacion con cajas delimitadoras y puntuacion de confianza por clase; salida compatible con la API de prediccion de Ultralytics.
- Inferencia de muy baja latencia (0,79 ms de red en TensorRT bf16, batch 1), apta para lineas de inspeccion en tiempo real.
- Entrada en imagenes de 640 px; el dominio de entrenamiento son imagenes de escaneo lineal en escala de grises, no fotografias de escenas naturales.
- No dispone de generacion de texto, razonamiento simbolico, matematicas ni capacidades multilingues.
- No soporta tool calling, function calling ni flujos de agentes.
- No dispone de modo de razonamiento ni de etiquetas think.
- No dispone de vision multimodal conversacional, audio ni video: solo vision para deteccion.

## Casos de uso

- Inspeccion en linea de produccion de acero laminado: el modelo clasifica y localiza defectos superficiales en imagenes de escaneo lineal a 640 px con una latencia de red de 0,79 ms, lo que permite analizar cada fotograma de una camara industrial sin cuello de botella.
- Control de calidad automatizado con umbrales por clase: las puntuaciones de confianza permiten aplicar umbrales distintos segun la clase (por ejemplo, mas estrictos en `rolled_pit` o `crescent_gap`, donde el mAP@50 supera el 89 %), descartando piezas fuera de tolerancia antes del siguiente proceso.
- Clasificacion de tipos de defecto para trazabilidad: las diez clases nominadas permiten etiquetar el historial de una bobina o chapa y alimentar sistemas MES o de analisis de causa raiz sin clasificadores adicionales.
- Deteccion de defectos criticos de baja frecuencia: clases como `punching_hole` (mAP@50 de 89,63) o `water_spot` (89,66) tienen buen comportamiento y son utiles para alertas tempranas, aun teniendo en cuenta que la clase `crease` es muy rara y su metrica debe interpretarse con cautela.
- Despliegue en el borde junto a la linea: con 9,5 M de parametros y 21,7 GFLOPs, el checkpoint cabe en GPUs de consumo o en Jetson, permitiendo inferencia local sin enviar imagenes a la nube y reduciendo la exposicion de datos industriales.
- Punto de partida para fine-tuning en otros defectos metalicos: la receta de DetectionBench y el checkpoint preentrenado en superficies de acero proporcionan una inicializacion razonable para defectos similares, aunque requerira reentrenamiento y reevaluacion en el nuevo dominio.
- Evaluacion comparativa de detectores: al compartir receta con el resto del zoo GC10-DET de DetectionBench (RF-DETR, YOLO26, YOLOv8), este checkpoint sirve como referencia controlada para analistas que comparan familias de modelos en un dominio industrial fijo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de GC10-DET (fuente: DetectionBench). Las metricas estan marcadas como no verificadas en el model-index del Hub.

| Metrica | Valor |
|---|---|
| mAP@50 | 72,54 |
| mAP@50-95 | 35,07 |
| Precision (best F1) | 72,39 |
| Recall (best F1) | 66,8 |
| Parametros | 9,5 M |
| FLOPs | 21,7 B a 640 px |
| Latencia | 0,79 ms (1268 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, solo red |

Comparativa del zoo GC10-DET declarada por el autor en la model card:

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
| --- | ---: | ---: | ---: | ---: | ---: |
| RF-DETR Small | 76,07 | 42,51 | 87,86 | 65,03 | 1,64 |
| RF-DETR Medium | 75,93 | 41,93 | 78,25 | 67,76 | 2,22 |
| YOLO26s | 75,77 | 38,15 | 77,16 | 74,07 | 0,85 |
| YOLO26n | 74,25 | 38,31 | 80,5 | 67,99 | 0,53 |
| YOLO26m | 73,97 | 36,94 | 75,7 | 68,19 | 1,73 |
| YOLOv8n | 73,25 | 38,74 | 67,99 | 70,87 | 0,44 |
| YOLO11s (este modelo) | 72,54 | 35,07 | 72,39 | 66,8 | 0,79 |
| YOLOv8s | 72,54 | 37,79 | 78,54 | 65,23 | 0,80 |
| YOLOv8m | 71,88 | 38,8 | 69,77 | 70,84 | 1,94 |
| YOLO11n | 70,44 | 40,09 | 78,93 | 62,64 | 0,48 |
| RF-DETR Nano | 70,17 | 38,06 | 77,08 | 71,04 | 1,20 |

Notas del autor sobre la comparativa: latencias con TensorRT bf16, batch 1, RTX 4070 SUPER, solo red; YOLO a 640 px y RF-DETR Nano/Small/Medium a 384/512/576 px; el NMS de YOLOv8 y YOLO11 no esta incluido.

Rendimiento por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
| --- | ---: | ---: |
| crease | 32,91 | 11,09 |
| crescent_gap | 96,35 | 58,8 |
| inclusion | 30,37 | 9,4 |
| oil_spot | 52,9 | 22,06 |
| punching_hole | 89,63 | 47,11 |
| rolled_pit | 99,5 | 49,75 |
| silk_spot | 54,59 | 21,13 |
| waist_folding | 88,5 | 46,43 |
| water_spot | 89,66 | 56,37 |
| welding_line | 91,01 | 28,56 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 9,46 M de parametros (del orden de decenas de MB en fp32 y menos en fp16/bf16 tras conversión) mas activaciones a 640 px, se espera un consumo de VRAM bajo, propio de un detector pequeno. El autor solo reporta latencia medida en TensorRT bf16.
- GPU recomendadas: la medicion oficial se hizo en una RTX 4070 SUPER (TensorRT bf16, batch 1). Al ser un modelo de 9,5 M y 21,7 GFLOPs, es adecuado para GPUs de consumo y aceleradores de borde; no hay datos de rendimiento en A100, H100 ni Jetson en la informacion disponible.
- Cabe con holgura en GPUs de consumo (RTX 4070 SUPER segun la medicion del autor); la compatibilidad con otras GPU de consumo no esta documentada numericamente.
- Opciones de despliegue: el modelo se distribuye con biblioteca Ultralytics (PyTorch) y el autor reporta exportacion a TensorRT bf16. La model card no detalla soporte de vLLM, llama.cpp, Ollama ni TGI, herramientas no aplicables de forma directa a un detector de objetos.
- Latencia y throughput: 0,79 ms de red a batch 1 en TensorRT bf16 (1268 FPS teoricos), sin incluir NMS, segun el autor. El throughput a mayor batch no esta disponible.

## Comparativa con modelos similares

Dentro del mismo zoo GC10-DET de DetectionBench, y con la misma receta de entrenamiento y evaluacion:

| Modelo | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
| --- | ---: | ---: | ---: | --- | --- |
| RF-DETR Small | 76,07 | 42,51 | 1,64 | no disponible | mismo zoo DetectionBench (autor) |
| YOLO26s | 75,77 | 38,15 | 0,85 | no disponible | mismo zoo DetectionBench (autor) |
| YOLOv8n | 73,25 | 38,74 | 0,44 | no disponible | mismo zoo DetectionBench (autor) |
| YOLO11s (este modelo) | 72,54 | 35,07 | 0,79 | AGPL-3.0 | Hub: dronefreak/gc10det-yolo11s |
| YOLO11n | 70,44 | 40,09 | 0,48 | no disponible | mismo zoo DetectionBench (autor) |

Lectura: RF-DETR Small obtiene el mejor mAP@50 y mAP@50-95 del zoo, pero a mas del doble de latencia (1,64 ms frente a 0,79 ms) y a resolucion de entrada distinta (512 px frente a 640 px), por lo que la comparativa de latencia no es estrictamente equivalente. YOLO26s supera a YOLO11s en ambas metricas de mAP con una latencia de 0,85 ms. YOLOv8n iguala casi la latencia mas baja y un mAP@50 ligeramente superior con menos de la mitad de la latencia (0,44 ms). YOLO11n, mas ligero, tiene un mAP@50-95 superior (40,09 frente a 35,07) pese a un mAP@50 menor.

## Limitaciones y advertencias

- Sesgos de dominio: el modelo esta entrenado exclusivamente en imagenes de escaneo lineal industrial de acero laminado en escala de grises; los resultados no dicen nada sobre su comportamiento en escenas naturales, deteccion de objetos pequenos o escenas densas, y viceversa.
- Sin split oficial: GC10-DET no define particion train/valid/test; el autor genera un 80/10/10 determinista con semilla. Los resultados no son comparables directamente con articulos que usen otra particion.
- Dataset pequeno: 2.300 imagenes totales y 1.840 de entrenamiento en diez clases; las puntuaciones absolutas son sensibles al split concreto y las metricas por clase en las clases raras son ruidosas.
- Desequilibrio severo de clases: `silk_spot` representa el 24,8 % de todas las cajas, mientras que `crease` solo tiene 74 instancias (2,1 %) en todo el dataset; su mAP@50 de 32,91 y mAP@50-95 de 11,09 deben interpretarse con mucha cautela. `inclusion` (30,37 / 9,4) tambien muestra un rendimiento bajo.
- Tarea de localizacion relativamente sencilla: 1,55 instancias por imagen de media (mediana 1), con cajas grandes (mediana del 3,48 % del area de imagen); no es un banco de pruebas para deteccion de objetos pequenos o escenas abarrotadas.
- Alucinacion y falsos positivos: como detector discriminativo, no genera texto, pero puede producir detecciones espurias y duplicados bajo umbrales de confianza bajos; la metrica de evaluacion usa conf 0,001 e IoU 0,7, configuracion que no es la de produccion.
- Precision y recall moderados: precision 72,39 y recall 66,8 al umbral de mejor F1 implican una tasa de error no despreciable si se usa como unica barrera de calidad.
- Restricciones de licencia: AGPL-3.0. El uso comercial en productos o servicios en red puede exigir liberar el codigo fuente derivado; conviene revisar las obligaciones de copyleft y, en su caso, negociar una licencia alternativa con Ultralytics, ya que el modelo base tambien esta sujeto a dicha licencia.
- Metricas no verificadas: el model-index declara los resultados con `verified: false`; la exactitud se midio en PyTorch y la latencia sobre un motor TensorRT bf16 distinto, no sobre el mismo artefacto.
- Idiomas: los metadatos de idioma del Hub no estan disponibles; no aplica a un detector de imagenes, pero el modelo no procesa texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/gc10det-yolo11s
- Dataset GC10-DET: https://huggingface.co/datasets/dronefreak/GC10-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Ultralytics/YOLO11
- Articulo de YOLOv11 (Khanam y Hussain): https://arxiv.org/abs/2410.17725
- Articulo original de GC10-DET (Lv et al., 2020, Sensors): https://doi.org/10.3390/s20061562
