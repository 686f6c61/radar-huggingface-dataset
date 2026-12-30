# berkimren/sar-oil-spill-refined-yolo26s-seg-640-v1

## Resumen

`sar-oil-spill-refined-yolo26s-seg-640-v1` es un modelo de segmentacion de instancias basado en Ultralytics YOLO26S-SEG, entrenado para detectar y segmentar manchas de petroleo en imagenes de radar de apertura sintetica (SAR) procedentes de satelites Sentinel-1 y PALSAR. Lo publica el usuario `berkimren` en Hugging Face como un baseline de 640 px de resolucion de entrada, partiendo de pesos preentrenados en COCO y entrenado hasta 100 epocas en una sola GPU.

El modelo resuelve una tarea concreta de teledeteccion maritima: localizar derrames de hidrocarburos en imagenes SAR, donde la ausencia de luz solar y la penetracion de nubes del radar hacen posible la vigilancia continua de la superficie oceanica. El dataset de entrenamiento corrige mascaras defectuosas del conjunto SOS original (Zhu et al., 2021) y contiene 8.070 teselas de 256x256 px con 34.423 poligonos etiquetados en una unica clase, `oil_spill`.

Es relevante ahora porque YOLO26 es la generacion mas reciente de la familia Ultralytics y este modelo sirve como referencia reproducible para pipelines de monitorizacion de vertidos, con pesos publicados, dataset derivado y metricas declaradas por el autor. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su licencia AGPL-3.0 condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S-SEG (Ultralytics), segmentacion de instancias |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; entrada de imagen de 640 px |
| Tipos de cuantizacion | no disponible (pesos en `best.pt`; cuantizacion via Ultralytics/ONNX posible pero no documentada) |
| Idiomas soportados | no aplica (modelo de vision; no disponibles) |
| Licencia | AGPL-3.0 (pesos); datos CC BY 4.0 |
| Formato de pesos | PyTorch `.pt` (Ultralytics) |
| Clase unica | `oil_spill` |
| Resolucion de entrada | 640 px |
| Epocas de entrenamiento | hasta 100 |
| Preentrenamiento | COCO |
| Hardware de entrenamiento | 1 GPU (plataforma EVREN) |

## Arquitectura y entrenamiento

El modelo es un detector-segmentador de la familia YOLO26 en variante "s" (small) con cabecera de segmentacion, que predice cajas delimitadoras y mascaras por instancia. Se inicializo desde pesos preentrenados en COCO y se ajusto sobre el conjunto refinado SOS en una sola GPU durante un maximo de 100 epocas con entrada de 640 px. No se documenta en la informacion disponible ningun ajuste posteriores de RLHF, DPO ni tecnicas de decodificacion especulativa, que no aplican a este tipo de modelo.

El conjunto de entrenamiento tiene 8.070 teselas de 256x256 px de los satelites Sentinel-1 y PALSAR, con 34.423 poligonos. Procede de la revision del dataset SOS original: se corrigieron mascaras erroneas, se convirtieron a poligonos con una IoU mediana de 0,989, se eliminaron partes inferiores a 20 px y las imagenes en escala de grises se almacenaron como PNG de canal unico sin perdida. La division empleada es 5.495 de entrenamiento, 960 de validacion y 1.615 de test; el conjunto de test corresponde al split de validacion original. El autor advierte que teselas de una misma escena de radar pueden aparecer en splits distintos, lo que introduce posible fuga de datos entre entrenamiento y evaluacion.

## Capacidades

- Segmentacion de instancias de derrames de petroleo en imagenes SAR, con una unica clase `oil_spill`.
- Prediccion conjunta de cajas delimitadoras y mascaras, con salida utilizable mediante `results[0].show()` y la API de Ultralytics.
- Funcionamiento en imagenes de satelite de un solo canal (escala de grises), no dependiente de luz solar ni de visibilidad atmosferica.
- No dispone de tool calling, function calling, capacidades de agente ni razonamiento multi-paso.
- No es un modelo de lenguaje: no tiene soporte multilingue ni capacidades de texto.
- No dispone de modo de pensamiento, audio ni vision general fuera del dominio SAR.
- Integracion directa con el ecosistema Ultralytics: carga con `YOLO`, `predict(..., imgsz=640)` y exportacion a formatos habituales (ONNX, TensorRT, etc.) segun la libreria, aunque no esta documentada en la model card.

## Casos de uso

- Vigilancia de derrames oceanicos: procesar teselas Sentinel-1 de zonas de trafico maritimo intenso para segmentar manchas de petroleo y priorizar alertas operativas; el modelo trabaja sobre imagenes SAR, por lo que es apto con independencia de nubes o luz.
- Monitorizacion de plataformas offshore: aplicar el detector a imagenes PALSAR y Sentinel-1 alrededor de instalaciones petroliferas para detectar vertidos recurrentes y construir series temporales de incidencia.
- Control de la contaminacion por buques: analizar imagenes de radar de corredores de navegacion para localizar manchas compatibles con vertidos ilegales y cruzarlas con datos AIS de posicionamiento de buques.
- Validacion de pipelines de IA oceanica: como baseline publico con pesos y metricas declaradas (mAP@50 de cajas 0,5587) para comparar nuevos modelos o datasets refinados antes de pasar a produccion.
- Prototipado academico en teledeteccion: punto de partida preentrenado para investigadores que quieran aplicar fine-tuning con un dataset propio sin entrenar una segmentacion desde cero.
- Generacion automatica de informes de superficie afectada: las mascaras por instancia permiten calcular el area de la mancha en pixeles y convertirla a kilometros cuadrados con la georreferenciacion de la tesela.
- Curacion de datasets: usar las mascaras predichas para revisar y limpiar etiquetas existentes en conjuntos SAR de nuevo etiquetado.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card, no verificados:

| Metrica | Cajas (box) | Mascaras (mask) |
|---|---|---|
| mAP@50 | 55,87 % (0,5587) | 49,3 % |
| mAP@50-95 | 32,38 % (0,32379) | 19,7 % |
| Precision | 60,9 % | 57,4 % |
| Recall | 51,6 % | 47,8 % |

Clase unica `oil_spill`: AP@50 de 55,9 %, precision 60,6 % y recall 51,8 %.

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Un YOLO26S-SEG a 640 px es un modelo pequeno de la familia small; en la practica suele caber en GPUs de consumo, pero la model card no aporta cifras concretas.
- GPU recomendadas: no documentadas por el autor. El entrenamiento se realizo en una sola GPU de la plataforma EVREN; para inferencia son previsiblemente suficientes GPUs de consumo (RTX 30xx o 40xx), aunque no hay mediciones publicadas.
- Compatibilidad con GPU de consumo: probable por la escala "s" del modelo y la resolucion 640 px, sin dato oficial confirmado.
- Opciones de despliegue: `ultralytics` (formato `best.pt`, descargable con `hf_hub_download`). La exportacion a ONNX o TensorRT depende de la libreria Ultralytics, pero no esta documentada en la model card; vLLM, llama.cpp y Ollama no aplican a un modelo de vision.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables documentados del mismo dominio (segmentacion de derrames en SAR con YOLO26-SEG) ni de sus metricas, por lo que la comparativa cuantitativa queda como no disponible.

| Modelo | Arquitectura | Contexto/entrada | mAP@50 (box) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sar-oil-spill-refined-yolo26s-seg-640-v1 | YOLO26S-SEG | 640 px | 55,87 % | AGPL-3.0 | Hugging Face, 0 descargas |
| Otros segmentadores SAR de la familia YOLO | no disponible | no disponible | no disponible | no disponible | no disponible |
| Segmentadores genericos tipo Mask R-CNN | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos no documentados; el modelo se ha entrenado solo con teselas Sentinel-1 y PALSAR de 256 px y una unica clase, por lo que su dominio es muy acotado.
- Riesgo de alucinacion: como detector-supervisado puede producir falsos positivos en features oceano de aspecto similar al petroleo (por ejemplo, peliculas biologicas o fenomenos atmosfericos); precision y recall declarados son 60,9 % y 51,6 % para cajas, moderados.
- Limitacion de contexto/entrada: es un modelo de vision, no de lenguaje, y requiere imagenes SAR del tipo de las usadas en entrenamiento; no tiene ventana de contexto textual.
- Fuga de datos potencial: el autor advierte que teselas de una misma escena de radar pueden estar en splits distintos, lo que podria inflar ligeramente las metricas de validacion.
- Licencia restrictiva: los pesos estan bajo AGPL-3.0 por provenir de Ultralytics YOLO; el uso comercial requiere una licencia enterprise de Ultralytics. La atribucion sobre el dataset CC BY 4.0 tambien es obligatoria.
- Metricas declaradas no verificadas (`verified: false` en el model-index); mAP por instancia aparecen solo para cajas en el model-index, mientras las mascaras se publican en la model card.
- Repositorio sin traccion: 0 descargas y 0 likes, sin evidencia de pruebas externas de calidad.
- Modelo sin soporte de texto ni de tool calling; no debe usarse para tareas fuera de la segmentacion de derrames en SAR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/sar-oil-spill-refined-yolo26s-seg-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/sar-oil-spill-refined-yoloseg
- DOI del dataset refinado SOS: https://doi.org/10.5281/zenodo.15298010
- Modelo en la plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/sar-uydu-goruntulerinde-petrol-sizintisi-bolu-yolo26s-seg
- Paper original SOS (Zhu et al., 2021): https://doi.org/10.1109/TGRS.2021.3115492
- Repositorio Ultralytics YOLO (dependencia): https://github.com/ultralytics/ultralytics
