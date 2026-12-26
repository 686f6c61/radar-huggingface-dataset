# berkimren/bonn-roof-drainage-yolo26s-640-v1

## Resumen

`bonn-roof-drainage-yolo26s-640-v1` es un detector de objetos basado en Ultralytics YOLO26 en su variante pequeña (S), desarrollado por el usuario berkimren y publicado en Hugging Face. El modelo está especializado en una única clase: desagües y respiraderos sobre cubiertas planas, detectados a partir de ortofotos aéreas de Bonn (Alemania) con resolución de 7,5 cm por píxel.

El problema que aborda es la localización automática de elementos muy pequeños (del orden de 7x7 píxeles en la imagen original) en imágenes de teledetección, una tarea donde los detectores genéricos rinden mal por la escala reducida de los objetos. Para mitigarlo, el modelo se entrenó a 640 px partiendo de pesos preentrenados en COCO y durante un máximo de 100 épocas sobre una única GPU.

Su relevancia es acotada pero concreta: sirve como línea base reproducible para tareas de inspección de cubiertas e inventario de instalaciones en cubierta mediante ortomosaicos, dentro de un ecosistema (Ultralytics) con despliegue sencillo. Los resultados declarados son modestos: mAP@50 de 52,4 % y mAP@50-95 de 16,4 %, lo que refleja la dificultad del dominio más que la potencia del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos de la familia Ultralytics YOLO26, variante S (small) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision por deteccion, no de lenguaje) |
| Tipos de cuantizacion | no disponible (el autor solo publica `best.pt` en el repo) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`.pt`, `best.pt`), libreria `ultralytics` |
| Resolucion de entrenamiento | 640 px |
| Numero de clases | 1 (`drainage outlet or ventilation`) |
| Pipeline | object-detection |
| Tamano del repo | 0.0 GB (segun Hugging Face) |

## Arquitectura y entrenamiento

El modelo es un detector de objetos de una sola etapa perteneciente a la familia Ultralytics YOLO26, en su variante S. No se dispone de detalles en la informacion consultada sobre el numero de parametros, la composicion de capas, la funcion de perdida o si YOLO26 introduce cambios concretos en el cabezal o en el cuello frente a generaciones anteriores de YOLO.

El entrenamiento parte de pesos preentrenados en COCO y se ejecuta a 640 px durante un maximo de 100 epocas en una sola GPU, en la plataforma EVREN. El conjunto de datos es `berkimren/bonn-roof-drainage-yolo` (CC BY 4.0, DOI 10.5281/zenodo.14040571), compuesto por 740 recortes de cubierta de tamanos variables extraidos de ortofotos de Bonn con 7,5 cm de resolucion, con un total de 7.150 cajas anotadas. El reparto original de la fuente se mantiene de forma aleatoria (592 / 74 / 74 para entrenamiento, validacion y test). La fuente original no distingue entre desagues y respiraderos, por lo que ambos se agrupan en una sola clase (`obj` en el dataset, `drainage outlet or ventilation` en el modelo). Los objetos son muy pequenos, del orden de 7x7 px en la imagen fuente, lo que motiva entrenar e inferir a resolucion relativamente alta. No se indica en la informacion disponible si hubo etapas de RLHF, DPO, ajuste fino adicional o tecnicas como decodificacion especulativa (no aplicables o no documentadas).

## Capacidades

- Deteccion de objetos en una unica clase: desagues y respiraderos sobre cubiertas planas.
- Localizacion de objetos muy pequenos en imagenes aereas de alta resolucion (ortofotos de 7,5 cm/px).
- Inferencia sobre imagenes individuales a 640 px mediante `model.predict(...)` de Ultralytics.
- Integracion con la libreria `ultralytics`, que expone la salida en formato de cajas, confianza y coordenadas.
- Compatible con el ecosistema de exportacion de Ultralytics (ONNX, TensorRT, entre otros segun la version instalada), aunque no se documenta en la model card que se hayan publicado pesos exportados.
- No ofrece generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes, capacidades multilingues ni modo de pensamiento. Es estrictamente un detector de una clase.

## Casos de uso

- Inventario de desagues y respiraderos en cubiertas planas: el modelo puede procesar recortes de ortofotos de 7,5 cm/px para contar y localizar elementos de drenaje en un municipio o parque de edificios, una tarea donde los detectores genericos rinden mal por la escala de 7x7 px de los objetos.
- Mantenimiento preventivo de azoteas: sobre ortomosaicos periodicos se puede comparar la deteccion entre fechas para senalar desagues desaparecidos u obstruidos, con revision humana posterior dada la precision del 57,7 %.
- Base para modelos de mayor escala: el peso parte de COCO y esta entrenado con 100 epocas sobre 592 recortes; sirve como punto de partida para reentrenar con mas datos o con la distincion entre desague y respiradero que la fuente original no proporciona.
- Control de calidad de anotaciones: los 7.150 boxes del dataset pueden revisarse con las detecciones del modelo para localizar etiquetas anomalas o cajas mal colocadas.
- Prototipado rapido en inspeccion aerea: al ser un modelo Ultralytics, se integra en scripts Python de pocas lineas con `hf_hub_download` y `YOLO(...)`, adecuado para pruebas de concepto con una GPU.
- Filtrado previo en pipelines de cartografia: puede usar se como primer filtro sobre miles de recortes para priorizar los que contienen candidatos y solo aplicar revision manual o un modelo mayor a esos recortes.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo en el `model-index` y en la model card (dataset `berkimren/bonn-roof-drainage-yolo`, una clase):

| Metrica | Valor |
|---|---|
| Box mAP@50 | 0.52351 (52,4 %) |
| Box mAP@50-95 | 0.16396 (16,4 %) |
| Precision | 57,7 % |
| Recall | 51,7 % |

Por clase (`drainage outlet or ventilation`):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| drainage outlet or ventilation | 48,7 % | 54,1 % | 48,6 % |

Los valores de `mAP@50` y `mAP@50-95` del `model-index` figuran como `verified: false`. No se han publicado en la informacion disponible resultados de benchmarks sobre otros conjuntos (por ejemplo COCO, MMLU, HumanEval o GSM8K), que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion consultada. Al tratarse de una variante S de YOLO a 640 px, es esperable que quepa en GPU de consumo, pero no hay cifras publicadas que lo confirmen.
- GPU recomendadas: no disponible. El autor indica que el entrenamiento se hizo en una sola GPU de la plataforma EVREN, sin especificar modelo.
- GPU de consumo: no confirmado en la informacion disponible. Sin datos de VRAM publicados no se puede afirmar compatibilidad con tarjetas concretas como RTX 4090 o RTX 3060.
- Opciones de despliegue: libreria `ultralytics` (`YOLO` + `predict`), tal como se muestra en la model card. No se documentan exportaciones a ONNX, TensorRT, OpenVINO ni integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables o no publicadas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de comparaciones con otros modelos de deteccion de desagues o respiraderos en cubiertas, ni de resultados del propio modelo frente a otros detectores (por ejemplo, otras variantes de YOLO o detectores de teledeteccion) sobre el mismo dataset.

| Modelo | Parametros | Contexto | mAP@50 (dataset Bonn) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bonn-roof-drainage-yolo26s-640-v1 | no disponible | no aplica | 52,4 % | AGPL-3.0 | Hugging Face (`berkimren`) |
| Alternativas comparables | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento modesto: mAP@50-95 del 16,4 % y recall del 51,7 % implican que aproximadamente la mitad de los objetos no se recuperan con la configuracion evaluada; no es adecuado para uso sin revision humana.
- Objetos extremadamente pequenos (del orden de 7x7 px en la imagen fuente): la deteccion se degrada si se infiere a resolucion menor que la de entrenamiento (640 px) o con ortofotos de menor resolucion que 7,5 cm/px.
- Una sola clase: no distingue entre desagues y respiraderos, porque la fuente original tampoco lo hace. No es posible separar ambos tipos con este modelo.
- Conjunto de datos pequeno y de una unica ciudad: 740 recortes de ortomosaicos de Bonn; no hay evidencia de generalizacion a otras ciudades, sensores, angulos o condiciones de iluminacion.
- Sin validacion externa: las metricas proceden de la validacion del propio reparto y figuran como no verificadas en el `model-index`.
- Licencia restrictiva para uso comercial: los pesos son AGPL-3.0 porque se produjeron con Ultralytics YOLO; el uso comercial requiere una licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0 y obligan a citar a los autores del dataset (Arzoumanidis et al., 2025) si se usa el modelo.
- No se documentan sesgos especificos, pero al entrenarse solo con datos de Bonn, cualquier sesgo geografico o de sensor del dataset se traslada al modelo.
- Riesgo de falsos positivos y negativos sobre elementos visualmente similares en cubiertas (por ejemplo, rejillas, claraboyas o sombras) no cuantificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/bonn-roof-drainage-yolo26s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/bonn-roof-drainage-yolo
- DOI del dataset: https://doi.org/10.5281/zenodo.14040571
- Pagina del modelo en la plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/duz-catilarda-su-gideri-ve-havalandirma-tespi-yolo26s
