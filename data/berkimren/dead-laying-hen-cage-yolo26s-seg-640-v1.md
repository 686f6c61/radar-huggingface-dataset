# berkimren/dead-laying-hen-cage-yolo26s-seg-640-v1

## Resumen

`dead-laying-hen-cage-yolo26s-seg-640-v1` es un modelo de segmentacion de instancias basado en Ultralytics YOLO26S-SEG, entrenado por el usuario de Hugging Face `berkimren` para detectar y segmentar gallinas ponedoras muertas en jaulas comerciales de produccion avicola. El modelo trabaja con una unica clase (`dead_hen`) sobre imagenes de 640 px y se distribuye como checkpoint `best.pt` compatible con la libreria Ultralytics.

Se trata de una linea base (baseline) mas que de un detector finalizado: parte de pesos preentrenados en COCO y se ha ajustado durante hasta 100 epocas sobre un conjunto de datos muy pequeno (126 imagenes y 125 poligonos, 61 gallinas distintas en 5 sesiones). Las metricas declaradas son bajas (mAP@50 de caja del 20,6% y mAP@50-95 del 4,6%), por lo que el propio autor recomienda tratarlo como punto de partida.

Su relevancia es de nicho pero clara: el bienestar animal y la monitorizacion automatica de explotaciones avicolas son un caso de aplicacion emergente de vision por computador, y este modelo publica una linea base reproducible con dataset y pesos abiertos bajo AGPL-3.0, lo que permite a investigadores reproducir y mejorar el pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S-SEG (Ultralytics), segmentacion de instancias en una etapa |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada de 640 px) |
| Tipos de cuantizacion | no disponible (checkpoint `best.pt`; la cuantizacion depende del export de Ultralytics) |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `best.pt` (PyTorch/Ultralytics); otros formatos via export de Ultralytics |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S-SEG de Ultralytics, un detector-segmentador en una sola etapa que produce simultaneamente cajas delimitadoras y mascaras de instancia. La variante "S" (small) se entrena a una resolucion de imagen de 640 px. El pipeline de inferencia devuelve resultados con cajas y mascaras por instancia, tal como se muestra en el ejemplo de uso con `model.predict("image.jpg", imgsz=640)`.

El entrenamiento parte de pesos preentrenados en COCO y se ejecuta durante hasta 100 epocas en una unica GPU. El conjunto de datos es `berkimren/dead-laying-hen-cage-yoloseg` (CC BY 4.0, DOI 10.5281/zenodo.25166725), con 126 imagenes y 125 poligonos que cubren 61 gallinas muertas diferentes en 5 sesiones de captura; una misma gallina puede aparecer en varios fotogramas. Se respeta la division por sesion de captura del origen (73 / 25 / 28) y se excluyen los fotogramas negativos verificados y los no etiquetados del conjunto fuente. El entrenamiento se realizo en la plataforma EVREN. No se documenta en la informacion disponible el uso de tecnicas como RLHF o DPO, que no aplican a un modelo de vision.

## Capacidades

- Segmentacion de instancias de gallinas ponedoras muertas en jaulas comerciales (clase unica `dead_hen`), con salida de caja y mascara.
- Deteccion de objetos en imagenes de 640 px mediante la libreria Ultralytics.
- Integracion directa con el ecosistema Ultralytics (`YOLO`, `predict`, export a otros formatos).
- Capacidad de servir como linea base para reentrenamiento o fine-tuning sobre datasets propios.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente visual).
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Monitorizacion automatica de bienestar animal en granjas avicolas: camaras fijas en jaulas capturan imagenes periodicas y el modelo segmenta las gallinas muertas para alertar al operario, reduciendo la inspeccion manual.
- Investigacion academica sobre vision por computador en ganaderia: el modelo y su dataset permiten reproducir resultados y comparar nuevas arquitecturas de segmentacion frente a una linea base publica.
- Reentrenamiento y fine-tuning: equipos con datos propios de mayor volumen pueden partir de estos pesos COCO-pretrained y ajustarlos para mejorar la precision inicial.
- Prototipado rapido de pipelines de segmentacion con Ultralytics: sirve como ejemplo de integracion de `hf_hub_download` + `YOLO` + `predict` en un flujo de vision industrial.
- Analisis retrospectivo de grabaciones: aunque las metricas son bajas, el modelo puede usarse para etiquetado asistido (pre-anotacion) en herramientas de anotacion, acelerando la generacion de nuevos datasets.
- Demostracion y docencia: caso didactico de segmentacion de instancias de clase unica con dataset pequeno, util para ensenar el flujo completo desde dataset hasta evaluacion de metricas.
- Validacion como filtro inicial en una cascada detector-VLM (el dataset de origen esta disenado para una cascada detector–VLM), usando el modelo como primera etapa de filtrado.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre el dataset `Dead laying hen segmentation in commercial cages (1 class)`:

| Metrica | Caja (Box) | Mascara (Mask) |
|---|---|---|
| mAP@50 | 20,6% (0,20609) | 20,2% |
| mAP@50-95 | 4,6% (0,04643) | 6,0% |
| Precision | 38,6% | 38,6% |
| Recall | 32,0% | 32,0% |

Desglose por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| dead_hen | 20,6% | 38,7% | 32,0% |

El propio autor advierte que las puntuaciones son bajas y que el modelo debe tratarse como linea base, no como detector finalizado.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; por la naturaleza de un modelo YOLO small a 640 px, es esperable que quepa en GPUs de consumo, pero no hay dato confirmado.
- GPU recomendadas: no disponibles; el autor indica que el entrenamiento se hizo en 1 GPU sin especificar modelo.
- Cabe en GPU de consumo: probablemente si, dado el tamano "S" de la arquitectura, aunque no hay dato oficial en la ficha.
- Opciones de despliegue: libreria Ultralytics (carga directa de `best.pt` via `hf_hub_download`), export a formatos soportados por Ultralytics; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de otros modelos con los que comparar; por tanto:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dead-laying-hen-cage-yolo26s-seg-640-v1 | no disponible | no aplica (vision 640 px) | mAP@50 caja 20,6% | AGPL-3.0 | Hugging Face |
| Alternativas de segmentacion genericas (p. ej. YOLO COCO) | no disponible | no aplica | no disponible | depende del modelo | no disponible |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No disponibles comparativas directas de modelos especializados en gallinas ponedoras muertas en jaulas.

## Limitaciones y advertencias

- Rendimiento bajo: mAP@50 del 20,6% y mAP@50-95 del 4,6% implican alta tasa de falsos negativos y detecciones imprecisas; no apto para uso en produccion sin mejora.
- Dataset muy pequeno (126 imagenes, 125 poligonos, 61 gallinas en 5 sesiones): riesgo alto de sobreajuste y de baja generalizacion a otras granjas, razas, iluminaciones o condiciones de camara.
- Clase unica: solo detecta `dead_hen`; no distingue estados intermedios ni otras clases.
- Sesgos y dominios: el dataset proviene de un entorno concreto (jaulas comerciales de gallinas Dekalb, segun la cita del dataset); el rendimiento fuera de ese dominio no esta garantizado.
- Riesgo de alucinacion: aplica como falsos positivos/negativos en vision; no hay componente textual que genere texto, pero el modelo puede segmentar regiones erroneas.
- Licencia AGPL-3.0 en los pesos: el uso comercial exige una licencia Enterprise de Ultralytics; el uso no comercial y de investigacion requiere cumplir AGPL-3.0.
- Datos de entrenamiento CC BY 4.0: si se usa el modelo o sus resultados en publicaciones, debe citarse a los autores del dataset (Costa, Siriani & Mollo Neto, 2026, Zenodo DOI 10.5281/zenodo.25166725).
- El repositorio informa de tamano 0.0 GB y 0 descargas/0 likes; la disponibilidad de los pesos y su integridad deberian verificarse al descargar.
- Idiomas: no aplica; el modelo no procesa texto.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/berkimren/dead-laying-hen-cage-yolo26s-seg-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/dead-laying-hen-cage-yoloseg
- DOI del dataset en Zenodo: https://doi.org/10.5281/zenodo.25166725
- Plataforma EVREN (entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/ticari-kafeslerde-olu-yumurta-tavugu-bolutlem-yolo26s-seg
- Cita del dataset: Costa, D. A., Siriani, A. L. R., & Mollo Neto, M. (2026). Dead laying hens in commercial cages (Dekalb): annotated images, verified negative frames and a detector–VLM cascade. Zenodo.
