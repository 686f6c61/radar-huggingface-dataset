# berkimren/zebrafish-craniovertebral-skeleton-yolo11s-seg-640-v1

## Resumen

`zebrafish-craniovertebral-skeleton-yolo11s-seg-640-v1` es un modelo de segmentacion de instancias basado en Ultralytics YOLO11S-SEG, entrenado por el usuario berkimren para segmentar 25 clases de estructuras del esqueleto craneovertebral en larvas de pez cebra a partir de imagenes de microscopia de campo claro (brightfield). Parte de pesos preentrenados en COCO y se ha ajustado a 640 px durante hasta 100 epocas en una unica GPU.

El modelo resuelve una tarea concreta de fenotipado biologico de alto rendimiento: la deteccion y delineado automatico de huesos craneales y vertebrales individuales en imagenes de larvas, lo que permite sustituir anotacion manual en estudios de desarrollo, toxicologia o genetica. Se publica con pesos AGPL-3.0 (derivados del framework Ultralytics) y entrenado sobre un dataset derivado de Deep-Fish-Bone con licencia CC BY 4.0.

Su relevancia es limitada pero muy especifica: es un baseline reproducible (semilla 42, particion por pez) con resultados de validacion documentados clase por clase, lo que permite evaluar rapidamente si el enfoque YOLO11-SEG es suficiente para esta tarea antes de escalar a modelos mayores o datasets ampliados. El repo ocupa 0.0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO11S-SEG (detector y segmentador de instancias en una etapa, CNN con cabeza de mascaras) |
| Parametros totales | no disponible (variante "s" de YOLO11; el autor no publica el conteo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen de 640 px) |
| Tipos de cuantizacion | no disponible (pesos `best.pt`; el autor no documenta cuantizaciones) |
| Idiomas soportados | no aplica (modelo de vision; no procesa texto) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch `.pt` (Ultralytics) |

## Arquitectura y entrenamiento

YOLO11S-SEG es un modelo de segmentacion de instancias en una sola etapa: un backbone y neck convolucionales extraen caracteristicas multi-escala y una cabeza predice simultaneamente cajas delimitadoras y mascaras por instancia. Se entrenó a partir de pesos preentrenados en COCO, con entrada de 640 px, hasta 100 epocas y en 1 GPU sobre la plataforma EVREN (evren.ssyz.org.tr).

El dataset de entrenamiento es `berkimren/zebrafish-craniovertebral-skeleton-yoloseg` (derivado de Deep-Fish-Bone, DOI 10.5281/zenodo.23125004), con 122 imagenes brightfield y 2.833 poligonos repartidos en 25 clases. El preprocesado elimino 67 registros duplicados de anotaciones repetidas (se conservo la mejor valorada), 1 imagen byte-identica y convirtio cada mascara de estructura en un unico poligono (la parte mayor). La particion se hizo por pez sobre 34 peces: 83 imagenes de entrenamiento, 20 de validacion y 19 de test (semilla 42). No se documenta uso de RLHF, DPO ni tecnicas de aumento o decodificacion especulativa.

## Capacidades

- Segmentacion de instancias de 25 clases de estructuras craneovertebrales del esqueleto de larva de pez cebra en imagenes brightfield.
- Prediccion simultanea de cajas delimitadoras y mascaras por instancia.
- Inferencia a 640 px con el pipeline estandar de Ultralytics (`model.predict(..., imgsz=640)`).
- Deteccion y delineado de estructuras pequenas y repetidas de forma agregada (estructuras anatomicas individuales).
- Exportacion a formatos de despliegue soportados por Ultralytics (ONNX, TensorRT, etc.), aunque el autor no los documenta explicitamente.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No es un modelo de vision-lenguaje: no genera descripciones ni responde preguntas sobre la imagen.

## Casos de uso

- Fenotipado de alta densidad: procesar lotes de imagenes brightfield de larvas para cuantificar presencia, tamano y posicion de estructuras craneovertebrales sin anotacion manual, usando las mascaras por instancia que devuelve el modelo.
- Cribado genetico: comparar morfologia esqueletica entre lineas mutantes y control a partir de agregados de metricas por clase (p. ej. area y numero de instancias de cada estructura) obtenidas de las predicciones.
- Toxicologia del desarrollo: detectar alteraciones en estructuras como huesos hibromandibulares (Hm1, Hm2), cleitros (CL1, CL2) u occipitales (Oc1, Oc2) en estudios de exposicion a compuestos.
- Control de calidad de datasets de microscopia: usar el modelo como preanotador para proponer poligonos sobre imagenes nuevas y revisar manualmente solo las clases con bajo rendimiento.
- Analisis de series temporales de desarrollo: aplicar el modelo a imagenes de larvas en distintos estadios para seguir la formacion y crecimiento de cada estructura (utilizando las mismas coordenadas de imagen por individuo).
- Pipeline de investigacion reproducible: integrar `best.pt` en scripts de Python con Ultralytics para generar mascaras y cajas en lotes, guardando resultados por clase para analisis estadistico posterior.
- Prototipado rapido de un baseline bioimaging: evaluar si una arquitectura YOLO11-SEG de bajo coste satisface los requisitos de un estudio antes de invertir en modelos o datasets mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split de validacion del dataset Craniovertebral skeleton segmentation in zebrafish larvae (Deep-Fish-Bone, 25 clases):

| Metrica | Caja (box) | Mascara (mask) |
|---|---|---|
| mAP@50 | 60.1% (0.60057) | 48.7% |
| mAP@50-95 | 35.6% (0.35646) | 19.9% |
| Precision | 55.4% | 43.5% |
| Recall | 72.8% | 67.6% |

Rendimiento por clase (AP@50 / Precision / Recall):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| N | 99.5% | 88.8% | 100.0% |
| P | 99.5% | 95.8% | 100.0% |
| Hm2 | 84.4% | 47.4% | 100.0% |
| Op1 | 70.1% | 49.5% | 100.0% |
| Br1b | 69.5% | 47.5% | 100.0% |
| Oc2 | 67.8% | 50.4% | 79.0% |
| Hm1 | 67.5% | 48.8% | 100.0% |
| Br1a | 66.8% | 47.0% | 100.0% |
| CL1 | 66.5% | 33.9% | 95.0% |
| CB1 | 65.4% | 51.3% | 100.0% |
| D1 | 63.2% | 46.4% | 100.0% |
| EN1 | 60.6% | 34.9% | 100.0% |
| CB2 | 59.0% | 48.0% | 100.0% |
| CH1 | 55.7% | 48.3% | 94.7% |
| EN2 | 55.1% | 37.3% | 95.0% |
| CL2 | 52.7% | 34.5% | 95.0% |
| D2 | 49.8% | 47.3% | 100.0% |
| Op2 | 49.8% | 49.5% | 100.0% |
| CH2 | 42.5% | 42.3% | 73.4% |
| VC | 41.1% | 27.5% | 80.0% |
| Br2a | 36.4% | 43.3% | 28.6% |
| Oc1 | 33.5% | 42.2% | 65.5% |
| M1 | 32.3% | 42.6% | 39.2% |
| Br2b | 20.6% | 7.4% | 14.3% |
| M2 | 6.6% | 14.9% | 15.8% |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card; el entrenamiento se realizo en 1 GPU sin especificar modelo.
- GPU de entrenamiento utilizada: no disponible (solo se indica "1 GPU").
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con al menos 4-8 GB de VRAM, dado que la variante YOLO11S trabaja a 640 px y pesa muy poco; la cifra concreta no esta documentada.
- GPU recomendadas para entrenamiento: no disponible; por el tamano de la variante "s" y el dataset reducido (83 imagenes de entrenamiento), una unica GPU de consumo o profesional de gama media es suficiente en la practica.
- Opciones de despliegue: libreria `ultralytics` (PyTorch) es la via documentada; se puede exportar a formatos estandar de Ultralytics (ONNX, TensorRT, OpenVINO) aunque el autor no lo detalla.
- Latencia y throughput: no disponibles; no se han publicado mediciones de FPS ni tiempos por imagen.
- Uso en CPU: tecnicamente posible con Ultralytics, pero no documentado ni medido por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zebrafish-craniovertebral-skeleton-yolo11s-seg-640-v1 | no disponible (YOLO11S-SEG) | 640 px | box mAP@50 60.1%, mask mAP@50 48.7% | AGPL-3.0 | Hugging Face |
| YOLO11S-SEG COCO-pretrained (Ultralytics) | YOLO11S (sin conteo publicado aqui) | variable (640 px comun) | no comparable en esta tarea | AGPL-3.0 | Ultralytics |
| Otros baselines Deep-Fish-Bone (p. ej. arquitecturas especificas de segmentacion) | no disponible | no disponible | no disponible en la informacion proporcionada | CC BY 4.0 en datos; pesos no disponible | Zenodo (dataset) |

No se dispone de comparativas publicadas con modelos alternativos entrenados sobre el mismo dataset y las mismas clases; el autor no las incluye.

## Limitaciones y advertencias

- Rendimiento muy bajo en clases minoritarias: M2 (AP@50 6.6%) y Br2b (20.6%) son practicamente no utilizables sin revisar las predicciones.
- Precision baja en varias clases (CL1 33.9%, EN1 34.9%, CL2 34.5%, VC 27.5%, M2 14.9%, Br2b 7.4%), lo que implica un volumen considerable de falsos positivos.
- mAP de mascara (@50-95 19.9%) muy inferior al de caja, lo que sugiere contornos de mascara imprecisos aunque la localizacion sea aceptable.
- Entrenado con solo 83 imagenes (de 122 en total) y 34 peces: riesgo alto de sobreajuste y de escasa generalizacion a nuevos microscopios, iluminaciones o estadios de desarrollo.
- Fuerte desbalance de clases: las clases N y P con mAP@50 99.5% dominan frente a clases con 6-40%.
- Dataset y evaluacion no verificados de forma independiente (`verified: false` en el model-index).
- Licencia AGPL-3.0 en los pesos por derivar de Ultralytics YOLO; el uso comercial requiere licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0: la reutilizacion publica del modelo exige citar a Kumar, Raman, Muller, Maree y Geurts (2026) y el DOI 10.5281/zenodo.23125004.
- No es un modelo de vision-lenguaje: no genera descripciones ni responde a preguntas sobre la imagen.
- Repo sin descargas ni likes en el momento de la consulta; sin verificacion de terceros ni validacion externa del rendimiento publicado.
- Tamanos de entrada distintos de 640 px no estan validados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/zebrafish-craniovertebral-skeleton-yolo11s-seg-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/zebrafish-craniovertebral-skeleton-yoloseg
- DOI del dataset original: https://doi.org/10.5281/zenodo.23125004
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/zebra-baligi-larvasinda-kafa-omurga-iskeleti-yolo11s-seg
- Framework Ultralytics (libreria de ejecucion): https://github.com/ultralytics/ultralytics
