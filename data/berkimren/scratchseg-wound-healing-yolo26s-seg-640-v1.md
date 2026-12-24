# berkimren/scratchseg-wound-healing-yolo26s-seg-640-v1

## Resumen

ScratchSeg wound-healing YOLO26S-SEG 640 v1 es un modelo de segmentacion de instancias basado en la arquitectura YOLO26S-SEG de Ultralytics, especializado en la deteccion y segmentacion automatica de la herida (zona sin confluencia celular) en ensayos de cicatrizacion in vitro tipo scratch assay. Lo publica el usuario berkimren, sin afiliacion institucional indicada, sobre el dataset ScratchSeg de 445 imagenes de microscopia de campo claro (2048x2048 px) correspondientes a cuatro lineas celulares, disponibles bajo licencia CC BY 4.0.

El modelo resuelve una tarea concreta de analisis de imagen biomedica: sustituir la segmentacion manual del area de la herida por una inferencia automatica con precision y recall superiores al 90 %. Se entrena como baseline desde pesos preentrenados en COCO, con resolucion de entrada de 640 px y hasta 100 epocas, en una plataforma denominada EVREN.

Es relevante como referencia reproducible y ligera (variante S, tamano reducido dentro de la familia YOLO26) para tareas de segmentacion binaria en microscopia, aunque la licencia AGPL-3.0 de Ultralytics impone restricciones importantes para uso comercial sin licencia Enterprise.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S-SEG (familia YOLO26 de Ultralytics, segmentacion de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, resolucion de entrada 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (best.pt), libreria Ultralytics |

## Arquitectura y entrenamiento

El modelo utiliza YOLO26S-SEG, variante de segmentacion de instancias de la familia YOLO26 de Ultralytics. Se inicializa desde pesos preentrenados en COCO y se ajusta con resolucion de 640 px durante hasta 100 epocas en una unica GPU sobre la plataforma EVREN. El resultado es un modelo de una sola clase ("wound") que produce cajas y mascaras poligonales de la region de la herida en imagenes de campo claro.

El conjunto de entrenamiento, ScratchSeg (DOI 10.5281/zenodo.24416065), contiene 445 imagenes de 2048x2048 px con 528 poligonos anotados, mas 24 imagenes con herida cerrada sin etiquetar. Las mascaras binarias se dividieron en regiones conectadas y se convirtieron a poligonos. El reparto mantiene el del articulo original: 401 imagenes de train y 44 de validacion (que corresponden al test set original). El reparto es a nivel de fotograma (frame-level), de modo que fotogramas del mismo experimento pueden aparecer simultaneamente en train y val, lo que conviene tener en cuenta al interpretar las metricas.

## Capacidades

- Segmentacion de instancias de la herida en imagenes de microscopia de campo claro de ensayos scratch assay.
- Deteccion del contorno mediante cajas delimitadoras y mascaras poligonales (una unica clase: herida).
- Inferencia de una pasada (single-stage) apta para procesamiento de series temporales de experimentos de migracion celular.
- Analisis automatico de cierre de herida y calculo de area herida (via expansion de mascaras, no integrado en el modelo).
- Modelo especializado: no es un modelo de lenguaje, no soporta tool calling, agentes, razonamiento multilingue ni modalidad de texto.
- No dispone de modo de pensamiento, vision general ni audio; su dominio es la segmentacion de imagenes de microscopia entrenadas en este dataset concreto.

## Casos de uso

- Cuantificacion de cierre de herida en laboratorio: el modelo infiere las mascaras de herida fotograma a fotograma; combinando esas mascaras con el area de la imagen se obtiene la curva de cierre (porcentaje de herida remanente) a lo largo del tiempo, reduciendo la anotacion manual.
- Screening de ensayos de migracion celular: en lotes de imagenes de cuatro lineas celulares distintas, el modelo puede procesar cientos de imagenes y filtrar experimentos anómalos antes de analisis estadistico posterior.
- Control de calidad en pipelines de high-content imaging: integrado como paso previo, valida que cada imagen contenga una herida correctamente detectada (recall >91 %) y descarta imagenes cerradas o fuera de foco.
- Automatizacion de pipelines de investigacion: al ser un modelo Ultralytics en formato .pt, se integra con scripts de Python, notebooks y pipelines de procesamiento batch sin requerir GPU dedicada para inference lote.
- Generacion de mascaras para reentrenamiento o anotacion asistida: las predicciones pueden servir como propuestas iniciales que un experto corrige, acelerando la creacion de nuevos conjuntos de datos en ensayos propios.
- Comparativa de tratamientos in vitro: en estudios con multiples condicionamientos (farmacos, genotipos), el modelo estandariza la medicion del area de la herida y elimina el sesgo intersujeto en la segmentacion manual.
- Prototipado en investigacion academica: al ser open source bajo AGPL-3.0 y estar disponible en Hugging Face, permite reproducir y comparar la linea base con otras aproximaciones de segmentacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (dataset ScratchSeg, clase unica "wound", conjunto de validacion):

| Metrica | Caja | Mascara |
|---|---|---|
| mAP@50 | 98.1 % | 98.1 % |
| mAP@50-95 | 88.5 % | 85.7 % |
| Precision | 96.9 % | 96.9 % |
| Recall | 91.5 % | 91.5 % |

Por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| wound | 98.1 % | 96.9 % | 91.5 % |

Los resultados del model-index declaran `box mAP@50 = 0.98093` y `box mAP@50-95 = 0.88487`, coincidentes con la tabla anterior. No hay otros benchmarks publicados en la informacion disponible y estas cifras no han sido verificadas de forma independiente (`verified: false`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Por tratarse de la variante S (la mas pequena habitual en Ultralytics junto a N) y de entrada 640 px, la inferencia deberia caber en GPUs consumer de gama media, pero no se aportan cifras concretas.
- GPU recomendadas: no disponible. El modelo se entreno en una unica GPU sobre la plataforma EVREN; no se especifica el modelo.
- Acoplamiento a GPU consumer: no confirmado en la informacion disponible; por tamano de la variante S es esperable que quepa en tarjetas tipo RTX 3060 o superiores, aunque no hay dato verificado.
- Opciones de despliegue: libreria Ultralytics (`YOLO(...)`), con exportacion opcional a formatos soportados por Ultralytics (ONNX, TensorRT, etc.) segun la libreria; no se documentan conversiones en la model card. La inferencia base es con PyTorch `best.pt`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se ha encontrado en la informacion disponible una comparativa con otros modelos de segmentacion de heridas en scratch assays. Datos objetivos del modelo frente a alternativas genericas:

| Modelo | Tamano | Contexto/resolucion | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ScratchSeg wound-healing YOLO26S-SEG 640 v1 | variante S de YOLO26S-SEG (parametros no disponibles) | imagen 640 px | box mAP@50 98.1 %, box mAP@50-95 88.5 % | AGPL-3.0 | Hugging Face |
| Alternativas similares | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Reparto de datos a nivel de fotograma: el split train/val (401/44) puede incluir fotogramas del mismo experimento en ambos conjuntos, por lo que las metricas de validacion podrian estar optimistas respecto a generalizacion a videos o experimentos no vistos.
- Conjunto de validacion muy pequeno (44 imagenes): las cifras de precision y recall (96.9 % y 91.5 %) tienen una varianza alta y no deben extrapolarse sin cautela.
- Una unica clase ("wound") y cuatro lineas celulares: el modelo no segmenta celulas individuales ni otras estructuras; su uso fuera de ese contexto (otros microscopios, tinciones o magnitudes) requerira validacion.
- 24 imagenes con herida cerrada quedaron sin etiquetar: el modelo no ha sido entrenado para reconocer explicitamente la clase "sin herida" y podria generar falsos positivos en imagenes cerradas.
- Riesgo de sobreajuste al dominio de campo claro y a la resolucion de entrenamiento (640 px); las imagenes fuente son 2048x2048, por lo que se produce un reescalado de la entrada durante la inferencia.
- Riesgo de alucinacion en segmentacion: en imagenes atipicas puede producir mascaras fragmentadas o erroneas, especialmente en heridas cerradas o con baja relacion senal-ruido.
- Restriccion de licencia critica: los pesos se distribuyen bajo AGPL-3.0 por haberse producido con Ultralytics YOLO; el uso comercial requiere licencia Enterprise de Ultralytics.
- Atribucion obligatoria de los datos CC BY 4.0 (citacion de Veskrna et al., 2026, en Zenodo).
- No soporta texto, tool calling ni razonamiento; no puede usarse como modelo multimodal fuera de la tarea de segmentacion.
- Repo con 0 descargas y 0 likes en el momento de la ficha: no hay evidencia comunitaria de uso ni validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/scratchseg-wound-healing-yolo26s-seg-640-v1
- Dataset ScratchSeg: https://huggingface.co/datasets/berkimren/scratchseg-wound-healing-yoloseg
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.24416065
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/cizik-testinde-yara-bolutleme-scratchseg-4-hu-yolo26s-seg
- Repositorio Ultralytics (libreria YOLO): no disponible en la informacion proporcionada
