# LibreYOLO/LibreYOLO26m-obj365

## Resumen
LibreYOLO26m-obj365 es un detector de objetos en tiempo real de la familia LibreYOLO26, desarrollado por LibreYOLO y distribuido bajo licencia Apache 2.0. Se trata del modelo de tamano medio (12,53 millones de parametros y 39,6 GFLOPs) preentrenado sobre Objects365 v2, un conjunto de 365 clases, con entrada de 640 x 640 pixeles.

Su proposito principal es servir como punto de partida para ajuste fino (fine-tuning) en dominios propios, ya que la cobertura de 365 clases proporciona una base semantica mucho mas amplia que los 80 clases de COCO. El modelo declara un Box mAP 50:95 de 32,91 sobre la validacion de Objects365 v2, y de el deriva LibreYOLO26m (fine-tuned para las 80 clases de COCO, con 52,4 box mAP).

Es relevante porque combina una licencia permisiva (Apache 2.0) con una arquitectura YOLO moderna y un backbone HGNetv2 inicializado desde D-FINE, lo que facilita su integracion en pipelines de vision por computador comerciales sin las restricciones de licencia de otras familias YOLO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLO (familia LibreYOLO26) con backbone HGNetv2 |
| Parametros totales | 12,53 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de 640 x 640 pixeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt, 50,7 MB); SHA-256 261975f7846d5c7c48a7dedd55015351a023f4c461c89a2999869e14ad2586ce |
| FLOPs | 39,6 G |
| Resolucion de entrada | 640 x 640 pixeles |
| Clases | 365 (Objects365 v2) |
| Libreria | libreyolo (>= 1.10.0) |

## Arquitectura y entrenamiento
LibreYOLO26m-obj365 es un detector de objetos de una etapa basado en la arquitectura LibreYOLO26. Su backbone es HGNetv2, inicializado desde el checkpoint de D-FINE entrenado sobre Objects365 (`dfine_m_obj365.pth`), que a su vez partio de pesos de PaddleClas entrenados en ImageNet. Sobre esa base, LibreYOLO entreno el detector completo sobre Objects365 v2 para obtener este modelo.

El modelo opera con imagenes de 640 x 640 pixeles y produce cajas delimitadoras sobre 365 categorias. No se dispone de informacion sobre el numero exacto de tokens o imagenes de entrenamiento, la composicion detallada del dataset ni sobre el uso de tecnicas como RLHF o DPO (no aplicables a un detector). Tampoco se documentan innovaciones tecnicas especificas de decodificacion o atencion en la informacion disponible. La model card indica que los resultados se han medido sobre las imagenes de validacion de Objects365 v2 y que no son comparables con puntuaciones de COCO.

## Capacidades
- Deteccion de objetos en tiempo real sobre 365 clases de Objects365 v2, con cajas delimitadoras (box detection).
- Entrada de imagen fija de 640 x 640 pixeles.
- Punto de partida para fine-tuning supervisado en datasets propios mediante `model.train(data="dataset.yaml", epochs=100)`.
- Integracion con la libreria `libreyolo` (version 1.10.0 o superior), con descarga automatica de pesos en el primer uso.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es un modelo exclusivamente de vision.
- No se documentan capacidades de segmentacion, pose, orientacion (OBB) ni clasificacion en esta variante concreta (existen otras variantes de la familia).

## Casos de uso
- Fine-tuning para deteccion de objetos en un dominio especifico (retail, industria, agricultura): el modelo parte de 365 clases ya aprendidas, lo que reduce los datos y epocas necesarios frente a entrenar desde cero o desde COCO.
- Deteccion en tiempo real en dispositivos de borde: con 12,53 M de parametros y 39,6 GFLOPs a 640 x 640, es viable en GPUs de gama media y en plataformas embebidas con aceleracion.
- Analisis de imagenes de vigilancia o trafico: las 365 clases de Objects365 cubren vehiculos, personas, mobiliario urbano y senalizacion, utiles como base antes de ajustar a clases locales.
- Preentrenamiento intermedio para modelos derivados: la propia familia LibreYOLO26m (COCO, 52,4 box mAP) se fine-tuneo desde este checkpoint, por lo que sirve como etapa previa reproducible.
- Prototipado rapido con la API de `libreyolo`: instalacion via `pip install -U libreyolo` y carga de `LibreYOLO26m-obj365.pt` para evaluar detecciones antes de invertir en anotacion propia.
- Investigacion en destilacion o transferencia entre dominios: el checkpoint Objects365 permite comparar estrategias de adaptacion frente a los modelos COCO de la misma familia (n, s, m, l, xl).

## Benchmarks y rendimiento

Resultados declarados por el autor sobre Objects365 v2 val (box mAP 50:95 y box mAP 50):

| Modelo | Box mAP 50:95 | Box mAP 50 | Parametros (M) | FLOPs (G) |
|---|---:|---:|---:|---:|
| LibreYOLO26n-obj365 | 21,7 | 30,6 | 3,46 | 9,1 |
| LibreYOLO26s-obj365 | 30,8 | 41,0 | 9,30 | 28,1 |
| LibreYOLO26m-obj365 | 32,91 | 43,1 | 12,53 | 39,6 |
| LibreYOLO26l-obj365 | 37,5 | 48,4 | 31,67 | 96,4 |
| LibreYOLO26xl-obj365 | 40,6 | 51,6 | 55,50 | 175,3 |

La model card advierte que estas puntuaciones corresponden a Objects365 v2 y no son comparables con las de COCO. No se han publicado otros benchmarks (latencia, throughput, MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con 12,53 M de parametros, el peso en FP32 ronda los 50 MB y el consumo de memoria dominante sera el de las activaciones a 640 x 640.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano (39,6 GFLOPs), cabe con holgura en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090, asi como en A100, H100 o L4 para despliegue por lotes.
- Encaje en GPU de consumo: si, por el bajo numero de parametros y de FLOPs.
- Opciones de despliegue: libreria `libreyolo` (`pip install -U libreyolo`, carga de `LibreYOLO26m-obj365.pt`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector). Existe un notebook de inicio rapido en Colab.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros (M) | Clases | Metrica declarada | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|---|
| LibreYOLO26m-obj365 | Detector YOLO (HGNetv2) | 12,53 | 365 (Objects365 v2) | 32,91 box mAP 50:95 (Objects365 v2 val) | Apache 2.0 | Hugging Face + `libreyolo` |
| LibreYOLO26m | Detector YOLO (HGNetv2) | no disponible | 80 (COCO) | 52,4 box mAP (COCO) | Apache 2.0 (segun ficha de la familia) | Hugging Face + `libreyolo` |
| D-FINE-M (Objects365) | Detector DETR-like | no disponible | 365 | no disponible | no disponible | Hugging Face (`Peterande/D-FINE`) |
| Otros detectores YOLO con licencia Apache 2.0 | Detector | no disponible | variable | no disponible | Apache 2.0 | no disponible |

La comparacion directa con otros detectores no puede cerrarse con datos de la informacion disponible. Dentro de la propia familia, LibreYOLO26m-obj365 esta pensado para 365 clases y fine-tuning, mientras que LibreYOLO26m esta orientado a las 80 clases de COCO.

## Limitaciones y advertencias
- Las puntuaciones de Objects365 v2 no son comparables con las de COCO; no deben usarse como sustituto de una evaluacion en COCO.
- El modelo esta disenado para 365 clases de Objects365 v2; si el dominio objetivo usa otras categorias, requerira fine-tuning.
- No se documenta el rendimiento fuera de Objects365 v2 (robustez a dominios, condiciones de iluminacion, imagenes nocturnas, etc.).
- El repo ocupa 0,1 GB, con el archivo de pesos principal de 50,7 MB; conviene verificar el SHA-256 al descargar.
- Licencia Apache 2.0: permite uso comercial, aunque las atribuciones de trabajos previos estan en el archivo NOTICE del repositorio.
- No se documentan sesgos, tasas de alucinacion (no aplica en deteccion, pero si falsos positivos) ni umbrales de confianza recomendados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26m-obj365
- Repositorio principal: https://github.com/LibreYOLO/libreyolo
- Repositorio del paper/modelo: https://github.com/LibreYOLO/libreyolo26
- Documentacion: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rapido en Colab: https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Coleccion de todos los modelos: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Variante COCO: https://huggingface.co/LibreYOLO/LibreYOLO26m
- Checkpoint base D-FINE: https://huggingface.co/Peterande/D-FINE/blob/main/dfine_m_obj365.pth
- DOI de cita (Zenodo): https://doi.org/10.5281/zenodo.25725781
