# berkimren/soybean-canopy-uav-plots-yolo26s-seg-640-v1

## Resumen

`soybean-canopy-uav-plots-yolo26s-seg-640-v1` es un modelo de segmentacion de instancias basado en Ultralytics YOLO26S-SEG, desarrollado por el usuario `berkimren` y publicado en Hugging Face. Su tarea concreta es segmentar la cubierta vegetal (canopy) de soja en imagenes de parcelas capturadas con drones (UAV), con una unica clase de salida (`soybean_canopy`) y un tamano de entrada de 640 px.

El modelo se entrena a partir de pesos preentrenados en COCO sobre el conjunto `berkimren/soybean-canopy-uav-plots-yoloseg` (1.198 imagenes de parcelas, 7.771 poligonos, reparto aleatorio 838/180/180), procedente del benchmark Soybean Canopy Segmentation (SCS, Arkansas, 1 clase). Es relevante para la comunidad de agricultura de precision porque ofrece una linea base lista para usar en tareas de fenotipado aereo con UAV, con una licencia AGPL-3.0 que obliga a revisar el modelo comercial de Ultralytics.

La informacion disponible no detalla el numero de parametros, la longitud de contexto ni los idiomas soportados; al tratarse de un modelo de vision, estos conceptos no aplican de la misma forma que en LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S-SEG (CNN de segmentacion de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (vision; tamano de entrada 640 px) |
| Tipos de cuantizacion | no disponible (pesos `best.pt` en PyTorch; cuantizacion no documentada) |
| Idiomas soportados | no aplica (modelo de vision; no disponible etiquetado linguistico) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`), libreria `ultralytics` |

## Arquitectura y entrenamiento

Se trata de un modelo YOLO26S-SEG de Ultralytics, es decir, una red convolucional de segmentacion de instancias de la familia YOLO, entrenada en modo segmentacion (`-seg`) con `imgsz=640` durante hasta 100 epocas sobre 1 GPU. Los pesos iniciales son los `COCO-pretrained` de la misma familia YOLO26S-SEG. La clasificacion es binaria en la practica: una sola clase, `soybean_canopy`, que representa regiones de cubierta de soja, no plantas individuales.

El dataset de entrenamiento procede de `berkimren/soybean-canopy-uav-plots-yoloseg` (CC BY 4.0, DOI 10.5281/zenodo.22233849): 1.198 imagenes de parcelas y 7.771 poligonos generados a partir de mascaras binarias semanticas convertidas a poligonos; se descartaron 230 fragmentos por debajo de 30 px2. Se mantuvo el split aleatorio original 838/180/180 y se eliminaron dos copias identicas byte a byte del conjunto de entrenamiento. El entrenamiento se realizo en la plataforma EVREN. No se documentan datos de RLHF/DPO ni innovaciones tecnicas adicionales.

## Capacidades

- Segmentacion de instancias de cubierta de soja en imagenes aereas de parcelas (UAV/dron) a 640 px.
- Prediccion de mascaras binarias por region (`soybean_canopy`) ademas de cajas delimitadoras.
- Inferencia directa con la API de Ultralytics (`YOLO(...).predict(...)`).
- Salida apta para calculo de cobertura, area de canopy y analisis por parcela.
- No se documentan capacidades de tool calling, agentes, texto, audio ni vision generalista fuera de la tarea entrenada.
- No se documentan capacidades multilingues ni modos especiales (thinking, audio, etc.).

## Casos de uso

- Fenotipado aereo de soja: estimar el porcentaje de cubierta de canopy por parcela a partir de ortomosaicos o fotos de dron, usando las mascaras predichas para calcular area vegetal y comparar entre genotipos o tratamientos.
- Monitorizacion de ensayos agronomicos: procesar lotes de imagenes 640 px de parcelas experimentales para obtener metricas de cobertura por unidad experimental y alimentar analisis estadisticos de rendimiento.
- Segmentacion en pipelines de teledeteccion agricola: integrar `best.pt` en flujos Python con Ultralytics para procesar imagenes UAV de forma automatica y exportar mascaras/cajas a formatos geoespaciales.
- Linea base para comparacion de modelos: usar sus metricas reportadas (box mAP@50 93,4 %, mask mAP@50 93,2 %) como referencia al evaluar nuevas arquitecturas o tecnicas de aumento de datos en el mismo dataset.
- Prototipado de aplicaciones de agricultura de precision: construir demos o cuadernos de investigacion que visualicen cubierta de soja con `results[0].show()` en entornos con GPU consumer.
- Ajuste fino (fine-tuning) para otras especies o condiciones: reutilizar los pesos COCO-preentrenados y el flujo Ultralytics para adaptar el modelo a otros cultivos o resoluciones, partiendo de una linea base ya validada en soja.
- Deteccion de cambios temporales en parcelas: ejecutar el modelo sobre series temporales de imagenes de la misma parcela para seguir la evolucion de la cubierta durante la campana.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados por un tercero):

| Metrica | Box | Mask |
|---|---|---|
| mAP@50 | 93,4 % (0,93406) | 93,2 % |
| mAP@50-95 | 73,6 % (0,73587) | 71,9 % |
| Precision | 91,7 % | 92,2 % |
| Recall | 84,2 % | 84,2 % |

Por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| soybean_canopy | 93,4 % | 91,8 % | 84,3 % |

Dataset de evaluacion: Soybean canopy segmentation in UAV plot images (SCS, Arkansas, 1 clase), `berkimren/soybean-canopy-uav-plots-yoloseg`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un YOLO26S-SEG a 640 px con pesos PyTorch en precision FP32/FP16 se espera un consumo bajo (tipicamente 1-3 GB), pero el dato no esta documentado.
- GPU recomendadas: no disponible en la informacion; el autor indica que el entrenamiento se hizo en 1 GPU sin especificar modelo.
- GPU consumer: no hay confirmacion, pero el tamano `S` de la familia YOLO y la entrada de 640 px sugieren compatibilidad con GPUs consumer tipo RTX; no disponible como dato verificado.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a formatos soportados por Ultralytics (ONNX, TensorRT, OpenVINO, CoreML, TFLite) no documentada en la ficha; llama.cpp, vLLM, Ollama y TGI no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros modelos. Como referencia interna, la propia familia YOLO26S-SEG preentrenada en COCO existe, pero no hay datos de rendimiento en este dataset para comparar.

| Modelo | Tarea | Parametros | Contexto | Metrica reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| soybean-canopy-uav-plots-yolo26s-seg-640-v1 | Segmentacion de instancias (soja, UAV) | no disponible | no aplica (640 px) | box mAP@50 93,4 %; mask mAP@50 93,2 % | AGPL-3.0 | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. El modelo se entrena con datos de una unica localizacion y campana (SCS, Arkansas) y una sola clase, por lo que su generalizacion a otras regiones, variedades, estados fenologicos o sensores de camara no esta evaluada.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero si existe riesgo de falsos positivos/negativos en la segmentacion, especialmente en condiciones de iluminacion, resolucion o solapamiento distintas a las de entrenamiento; el recall reportado (84,2 %) implica omisiones no triviales.
- Limitaciones de contexto o idioma: el modelo no procesa texto; no hay informacion multilingue. Las imagenes se escalan a 640 px, lo que puede perder detalle en parcelas con plantas pequenas.
- Restricciones de licencia: los pesos se distribuyen bajo AGPL-3.0 porque se produjeron con Ultralytics YOLO; el uso comercial requiere una licencia Ultralytics Enterprise. Los datos de entrenamiento son CC BY 4.0 y obligan a citar a los autores del dataset (Pawar et al., 2026).
- Caveats de produccion: las metricas son declaradas por el autor y no estan verificadas; el dataset de origen es de segmentacion semantica y los poligonos representan regiones de canopy, no plantas individuales; no se documenta cuantizacion, latencia ni requisitos de hardware exactos.

## Enlaces

- Hugging Face: https://huggingface.co/berkimren/soybean-canopy-uav-plots-yolo26s-seg-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/soybean-canopy-uav-plots-yoloseg
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.22233849
- Entrenamiento en plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/iha-parsel-goruntulerinde-soya-kanopisi-bolut-yolo26s-seg
