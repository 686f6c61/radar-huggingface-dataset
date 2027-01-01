# berkimren/rice-field-insects-21-yolo11s-1280-v1

## Resumen

`rice-field-insects-21-yolo11s-1280-v1` es un detector de objetos basado en YOLO11S, desarrollado por el usuario de Hugging Face berkimren, especializado en la deteccion de 21 categorias de insectos de arrozal. El modelo parte de pesos preentrenados en COCO y se ha ajustado durante hasta 200 epocas a resolucion de 1280 px sobre el dataset `berkimren/rice-field-insects-21-yolo`.

Resuelve un problema de vision artificial aplicada a la agricultura: la monitorizacion automatica de plagas y fauna auxiliar en cultivos de arroz. Con un tamaño de modelo pequeno (variante S de YOLO11), ofrece un equilibrio entre precision y coste computacional, lo que permite desplegarlo en equipos modestos o en campo.

Es relevante porque publica metricas por clase y un model-index verificable (aunque no verificado externamente), lo que facilita evaluar su viabilidad para sistemas de trampas inteligentes, drones de inspeccion o estaciones de monitoreo agricola.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (Ultralytics), variante S, red neuronal convolucional de deteccion en una etapa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision, no aplica) |
| Tipos de cuantizacion | no disponible (pesos en `.pt`; compatible con exportacion de Ultralytics a otros formatos) |
| Idiomas soportados | no disponible (no aplica; tarea de vision) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `.pt` (PyTorch, libreria Ultralytics) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11 en su variante S, una red de deteccion de objetos en una etapa con backbone y neck convolucionales y cabeza de prediccion de cajas y clases. Se entrena a partir de pesos preentrenados en COCO y se ajusta a resolucion de 1280 px durante hasta 200 epocas en una sola GPU sobre la plataforma EVREN.

Los datos de entrenamiento provienen del dataset `berkimren/rice-field-insects-21-yolo` (CC BY 4.0), con DOI 10.5281/zenodo.24153524, que contiene anotaciones de cajas delimitadoras para 21 categorias de insectos de arrozal. La model card no detalla el numero de imagenes, la composicion del split ni si se aplicaron tecnicas de aumento o regularizacion especificas. No se menciona RLHF ni tecnicas de ajuste por preferencias, algo esperable en un modelo de vision.

## Capacidades

- Deteccion de objetos en imagenes con cajas delimitadoras y etiquetas de clase para 21 categorias de insectos de arrozal.
- Clasificacion de 21 clases: Lady Beetle, Green Leafhopper, Zigzag Leafhopper, Long-horned Grasshopper, White Stem Borer, Trichomma, Fruit Fly, Sepedon, Wolf Spider, Long-jawed Spider, Short-horned Grasshopper, Ground Beetle, Small Wasp, Dwarf Spider, Rice Bug, Tachinid Fly, House Fly, Lynx Spider, Field Roach, Cricket y Whorl Maggot.
- Inferencia a resolucion de 1280 px, adecuada para insectos pequenos en imagenes de campo.
- No dispone de tool calling, generacion de texto, razonamiento multimodal ni capacidades de agentes: es un detector puro.
- No se documentan capacidades multilingues (no aplica).

## Casos de uso

- Monitorizacion de plagas en arrozales: el modelo detecta y localiza insectos en fotografias capturadas por trampas o camaras fijas, permitiendo contar poblaciones por especie sin revision manual.
- Trampas inteligentes de campo: integrado en dispositivos con camara, clasifica las capturas a 1280 px y envia alertas cuando se superan umbrales de plagas como Whorl Maggot o Rice Bug.
- Inspeccion con drones: al ser una variante S (ligera), puede ejecutarse en plataformas embebidas o a bordo para procesar imagenes aereas de cultivos.
- Agricultura de precision: combina las detecciones con mapas de parcelas para localizar focos de infestacion y dirigir tratamientos fitosanitarios.
- Investigacion ecologica: cuantifica la presencia de fauna auxiliar (aranas, avispas, Trichomma) frente a plagas para estudiar el equilibrio del ecosistema del arrozal.
- Sistemas de alerta temprana: la inferencia por lotes sobre imagenes historicas permite construir series temporales de poblaciones de insectos y anticipar brotes.
- Etiquetado asistido: las detecciones del modelo pueden acelerar la anotacion de nuevas imagenes para ampliar el dataset.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados externamente):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,74959 (~75,0 %) |
| box mAP@50-95 | 0,48602 (~48,6 %) |
| Precision | 72,0 % |
| Recall | 69,3 % |

Rendimiento por clase (AP@50, precision, recall):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| Lady Beetle | 97,5 % | 93,6 % | 94,4 % |
| Green Leafhopper | 95,0 % | 91,9 % | 87,4 % |
| Zigzag Leafhopper | 91,1 % | 83,4 % | 86,0 % |
| Long-horned Grasshopper | 87,0 % | 81,0 % | 81,6 % |
| White Stem Borer | 85,5 % | 86,6 % | 76,7 % |
| Trichomma | 84,8 % | 85,4 % | 76,8 % |
| Fruit Fly | 83,4 % | 68,1 % | 79,7 % |
| Sepedon | 82,0 % | 71,2 % | 80,1 % |
| Wolf Spider | 81,5 % | 72,1 % | 79,2 % |
| Long-jawed Spider | 81,2 % | 68,4 % | 82,4 % |
| Short-horned Grasshopper | 78,0 % | 72,8 % | 76,5 % |
| Ground Beetle | 77,3 % | 70,7 % | 74,4 % |
| Small Wasp | 76,4 % | 67,2 % | 76,1 % |
| Dwarf Spider | 73,0 % | 67,7 % | 72,2 % |
| Rice Bug | 71,4 % | 57,4 % | 73,6 % |
| Tachinid Fly | 63,9 % | 50,3 % | 77,9 % |
| House Fly | 60,3 % | 62,5 % | 46,6 % |
| Lynx Spider | 56,7 % | 49,0 % | 43,3 % |
| Field Roach | 53,2 % | 51,4 % | 42,1 % |
| Cricket | 48,5 % | 60,8 % | 39,9 % |
| Whorl Maggot | 33,0 % | 56,6 % | 7,0 % |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la model card; al ser una variante YOLO11S y procesar imagenes a 1280 px, el consumo es bajo (tipicamente varios GB de VRAM dependiendo del tamano de lote).
- GPU recomendadas: no disponibles en la informacion proporcionada; cualquier GPU con soporte CUDA puede ejecutar el modelo. Se entreno en una sola GPU.
- Cabe en GPU de consumo: previsiblemente si, al tratarse de una variante S de YOLO11 (la model card no aporta cifras concretas).
- Opciones de despliegue: libreria Ultralytics (PyTorch), con posibilidad de exportacion a formatos compatibles de Ultralytics (ONNX, TensorRT, etc.), aunque no se documentan en la model card. Descarga mediante `huggingface_hub.hf_hub_download` y `ultralytics.YOLO`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible: no se proporcionan modelos comparables en la informacion recibida.

## Limitaciones y advertencias

- Sesgos y dominio: el modelo esta entrenado exclusivamente para insectos de arrozal; no debe usarse fuera de ese dominio sin revalidacion.
- Clases con bajo rendimiento: Whorl Maggot (AP@50 del 33,0 % y recall del 7,0 %), Cricket (48,5 %) y Field Roach (53,2 %) presentan prestaciones debiles y pueden generar falsos negativos frecuentes.
- Riesgo de falsos positivos y negativos: no se documentan curvas de confianza ni umbrales recomendados; la precision de algunas clases (Fruit Fly 68,1 %, Tachinid Fly 50,3 %, Lynx Spider 49,0 %) es baja.
- Licencia: los pesos estan bajo AGPL-3.0 por haberse producido con Ultralytics YOLO; el uso comercial exige una licencia empresarial de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y requieren citar a sus autores.
- Reproducibilidad: no se detallan el numero de imagenes, el split ni hiperparametros de entrenamiento, lo que dificulta reproducir los resultados.
- Indicador `verified: false` en el model-index: las metricas estan declaradas por el autor y no han sido verificadas externamente.
- No hay informacion sobre rendimiento en condiciones de campo con oclusion, iluminacion variable o insectos pequenos fuera de la resolucion de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/rice-field-insects-21-yolo11s-1280-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/rice-field-insects-21-yolo
- DOI del dataset: https://doi.org/10.5281/zenodo.24153524
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/celtik-tarlasi-bocek-tespiti-21-zararli-ve-fa-yolo11s
