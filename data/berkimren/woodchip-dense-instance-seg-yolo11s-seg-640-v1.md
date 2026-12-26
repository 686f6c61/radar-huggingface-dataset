# berkimren/woodchip-dense-instance-seg-yolo11s-seg-640-v1

## Resumen

woodchip-dense-instance-seg-yolo11s-seg-640-v1 es un modelo de segmentacion de instancias basado en YOLO11S-SEG de Ultralytics, entrenado especificamente para detectar y segmentar virutas de madera (wood chips) en imagenes industriales de biomasa. Lo desarrolla el usuario berkimren y se publica en Hugging Face bajo la libreria Ultralytics.

El modelo parte de pesos preentrenados en COCO y se ajusta durante hasta 100 epocas a 640 px sobre un dataset de 229 imagenes con 6.845 poligonos etiquetados, procedentes de una camara industrial fija situada sobre una bandeja de aluminio. Resuelve un problema de vision artificial muy concreto: la segmentacion densa de instancias individuales en montones de material granular, donde los objetos se solapan y son dificiles de separar.

Su relevancia es practica: cubre una tarea de nicho (inspeccion de biomasa) con una arquitectura ligera y desplegable en GPU de consumo, y publica resultados de validacion detallados. Es un baseline mas que un modelo fundacional: util para prototipar sistemas de control de calidad en plantas de biomasa y como punto de partida para reentrenamientos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S-SEG (detector de instancias con rama de mascaras) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 640 px) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch .pt) |
| Idiomas soportados | no aplica (vision por computador) |
| Licencia | AGPL-3.0 (pesos); CC BY 4.0 (datos de entrenamiento) |
| Formato de pesos | .pt (Ultralytics PyTorch) |

## Arquitectura y entrenamiento

Se trata de una red YOLO11S-SEG de Ultralytics, la variante "small" de la familia YOLO11 con cabecera de segmentacion de instancias. El modelo predice simultaneamente cajas delimitadoras y mascaras por instancia para una unica clase (`wood_chip`). El entrenamiento parte de pesos preentrenados en COCO, con entrada de 640 px y hasta 100 epocas en una unica GPU.

Los datos proceden del dataset berkimren/woodchip-dense-instance-seg-yoloseg (CC BY 4.0, DOI 10.5281/zenodo.24201023): 229 imagenes de 1920x1080 y 640x480 tomadas por una camara industrial fija sobre una bandeja de aluminio, con 6.845 poligonos originalmente en formato LabelMe convertidos a YOLO. La particion se realiza por grupo de captura para evitar fuga de datos: 136 imagenes de entrenamiento (fuente 1 + lote 1 de fuente 2), 43 de validacion (lote 2 de fuente 2) y 50 de test (fuente 3). El entrenamiento se ejecuto en la plataforma EVREN (evren.ssyz.org.tr). La model card no indica si hubo tecnicas adicionales como aumentos de datos, RLHF (no aplica) o perdidas especificas mas alla del pipeline estandar de Ultralytics.

## Capacidades

- Segmentacion de instancias densa de virutas de madera en imagenes industriales, con una unica clase (`wood_chip`).
- Prediccion simultanea de cajas delimitadoras y mascaras por instancia.
- Inferencia a 640 px con imagenes de entrada de distintas resoluciones (el dataset incluye 1920x1080 y 640x480).
- Integracion nativa con la libreria `ultralytics` mediante `YOLO(...).predict()`.
- Capacidad de reentrenamiento fino sobre datos propios partiendo de estos pesos.
- No soporta tool calling, agentes, razonamiento multimodal ni generacion de texto: es exclusivamente un modelo de vision.

## Casos de uso

- Control de calidad en planta de biomasa: el modelo segmenta instancias individuales de viruta sobre la cinta o bandeja, permitiendo estimar tamano medio, distribucion granulometrica y presencia de fragmentos atipicos a partir de las mascaras.
- Analisis automatico de granulometria: derivando areas y perimetros de cada mascara se puede calcular la distribucion de tamanos de particula en tiempo casi real, util para ajustar trituracion y secado.
- Monitorizacion continua con camara fija: al estar entrenado sobre imagenes de una camara industrial fija, se puede desplegar en un bucle de inferencia sobre video para detectar atascos, acumulaciones o cambios en el flujo de material.
- Deteccion de anomalias y contaminantes: cualquier instancia con geometria o color fuera de la distribucion de `wood_chip` sirve como senal de alarma para rechazo de lote o parada de linea.
- Estimacion de volumen y densidad aparente: combinando el area segmentada con la calibracion de la camara sobre la bandeja se obtiene una medida aproximada del volumen de material en la bandeja.
- Baseline para fine-tuning en otros materiales granulares: la arquitectura y el pipeline de entrenamiento son reutilizables para segmentar pellets, astillas metalicas o granos, cambiando el dataset.
- Prototipado rapido en investigacion: al ser un YOLO11S-SEG ligero, cabe en GPU de consumo y permite iterar experimentos de vision con coste bajo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (dataset propio WoodChip-Detection, 1 clase):

| Metrica | Caja | Mascara |
|---|---|---|
| mAP@50 | 0,720 | 0,710 |
| mAP@50-95 | 0,510 | 0,405 |
| Precision | 0,656 | 0,639 |
| Recall | 0,663 | 0,678 |

Por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| wood_chip | 0,720 | 0,666 | 0,653 |

No hay comparacion publicada con otros modelos en la informacion disponible.

## Requisitos de hardware

- El modelo YOLO11S-SEG es ligero: se espera que la inferencia a 640 px en FP16 quepa en cualquier GPU de consumo moderna (RTX 3060, RTX 4060 o superiores) con holgura; no se ha publicado VRAM exacta.
- GPU recomendadas para entrenamiento: una unica GPU de gama media o superior (RTX 4090, A10, A100) es suficiente; el autor indica que se entreno en 1 GPU.
- Despliegue: compatible con `ultralytics` (PyTorch), exportable a otros formatos como ONNX o TensorRT a traves de la propia libreria. No se documenta soporte directo en vLLM, llama.cpp, Ollama o TGI (no aplican a modelos de vision de este tipo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|
| woodchip-dense-instance-seg-yolo11s-seg-640-v1 | Segmentacion de instancias de viruta (1 clase) | no disponible (familia YOLO11S) | AGPL-3.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

No se identifican modelos comparables publicados en la informacion disponible para la misma tarea concreta.

## Limitaciones y advertencias

- Entrenado sobre un dataset pequeno (229 imagenes) y una unica clase (`wood_chip`); la generalizacion a otros materiales, camaras o condiciones de iluminacion es incierta.
- La particion es por grupo de captura, pero las imagenes provienen de una misma configuracion fisica (camara fija sobre bandeja de aluminio): puede degradarse fuera de ese entorno.
- Precision y recall en torno al 65-68%: el modelo es un baseline, con margen claro de mejora, especialmente en mAP@50-95 de mascara (0,405).
- El aviso de licencia es relevante: los pesos son AGPL-3.0 al haberse producido con Ultralytics YOLO; el uso comercial exige licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0 y, si se redistribuye el modelo o derivados, debe atribuirse el dataset segun la cita indicada en la model card.
- Riesgo de alucinacion en el sentido de mascaras espurias sobre fondos confusos o solapamientos densos; conviene validar con umbrales de confianza sobre datos reales de produccion.
- No hay informacion sobre cuantizacion ni rendimiento en formatos comprimidos.

## Enlaces

- Hugging Face: https://huggingface.co/berkimren/woodchip-dense-instance-seg-yolo11s-seg-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/woodchip-dense-instance-seg-yoloseg
- DOI del dataset: https://doi.org/10.5281/zenodo.24201023
- Pagina de entrenamiento en EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/endustriyel-biyokutlede-yogun-talas-parcasi-b-yolo11s-seg
