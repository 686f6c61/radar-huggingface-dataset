# fireviewer/yolo26s-flame-smoke-V3-928px-v3-e30

## Resumen

El modelo `fireviewer/yolo26s-flame-smoke-V3-928px-v3-e30` es un detector de objetos basado en la arquitectura YOLO26 en su variante "s" (small), desarrollado por el usuario fireviewer y afinado para la deteccion de llamas y humo en imagenes de incendios forestales. Se trata de un fine-tune del checkpoint `fireviewer/yolo26s-flame-smoke-V3-928px-v2` sobre el dataset `fireviewer/fireviewer_fire_smoke_flame_v3_native`, entrenado a una resolucion de entrada de 928 px y publicado con la libreria Ultralytics.

El modelo resuelve una tarea concreta de vision por computador: localizar visualmente regiones de llama (clase 0) y humo (clase 1) y devolver las cajas delimitadoras en las coordenadas de la imagen original. Es relevante ahora porque los sistemas de vigilancia de incendios basados en camaras requieren detectores ligeros, desplegables en GPU de consumo, que funcionen a resoluciones medias-altas (928 px) para captar penachos de humo lejanos sin un coste computacional prohibitivo.

El checkpoint evaluado reporta un 49,63 % de mAP50-95 y un 71,49 % de recall de cajas sobre un subconjunto filtrado de FASDD_CV, con un 5,61 % de imagenes negativas que disparan al menos una deteccion a confianza 0,25. La licencia declarada es AGPL-3.0 y el autor lo restringe explicitamente a investigacion offline, no a decisiones de emergencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (variante "s", small), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en FP32 como `best.pt`; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision; no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`, formato Ultralytics) |

Otros datos relevantes:

| Parametro | Valor |
|---|---|
| Resolucion de entrenamiento/inferencia | 928 px (`imgsz=928`) |
| Clases | 0 = flame, 1 = smoke |
| Tamano del repositorio | 1,4 GB |
| Libreria | Ultralytics (version de referencia 8.4.226) |
| Modelo base | fireviewer/yolo26s-flame-smoke-V3-928px-v2 |
| Dataset de entrenamiento | fireviewer/fireviewer_fire_smoke_flame_v3_native |
| Descargas / likes | 171 / 0 |
| Fecha de creacion / actualizacion | 2026-12-08 / 2026-12-18 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26 en su variante small, un detector de objetos de una etapa con backbone y cabeza de deteccion propios de la familia YOLO. La inferencia se realiza sobre imagenes RGB redimensionadas mediante letterbox de Ultralytics a `imgsz=928`, y las cajas se devuelven en las coordenadas de la imagen original. El checkpoint evaluado se distribuye como `best.pt` y se invoca a traves de la API `YOLO` de Ultralytics.

El entrenamiento parte del checkpoint `fireviewer/yolo26s-flame-smoke-V3-928px-v2` y se afina sobre el dataset `fireviewer/fireviewer_fire_smoke_flame_v3_native`. La informacion disponible no detalla el numero de tokens (no aplica), el numero de imagenes de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de aumento de datos, funciones de perdida especificas o estrategias de ajuste fino mas alla del propio fine-tune declarado. La evaluacion publicada se realizo con Ultralytics 8.4.226 sobre una NVIDIA L4 en FP32, con NMS class-aware (IoU 0,70), sin augmentacion y con piso de confianza de 0,001 y hasta 300 detecciones por imagen para el calculo de AP nativo.

## Capacidades

- Deteccion de objetos en imagenes RGB con dos clases: llama (`0`) y humo (`1`).
- Localizacion de regiones de fuego y humo a resolucion de 928 px, adecuada para penachos de humo lejanos en escenas de vigilancia.
- Devolucion de cajas delimitadoras en coordenadas de la imagen original, con puntuacion de confianza por deteccion.
- Inferencia por lotes mediante la API de Ultralytics (`detector.predict`), con control de umbral de confianza, IoU de NMS y numero maximo de detecciones.
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision.
- No dispone de modo de razonamiento (thinking), vision multimodal generativa, audio ni generacion de texto.

## Casos de uso

- Vigilancia de incendios forestales con camaras fijas: el modelo puede procesar fotogramas a 928 px para detectar penachos de humo y llamas en torres de observacion, aprovechando su bajo coste computacional para ejecutarse de forma continua en GPU de consumo.
- Analisis de imagenes aereas y de drone: al devolver cajas en coordenadas originales, las detecciones pueden superponerse directamente sobre ortofotos o fotogramas de video para priorizar zonas de intervencion.
- Triaje de imagenes satelitales o de servicios de emergencia: filtrado previo de grandes volumenes de imagenes para seleccionar las que contienen indicios de fuego antes de una revision humana.
- Investigacion sobre deteccion temprana de incendios: el checkpoint sirve como linea base reproducible sobre el subconjunto FASDD_CV para comparar arquitecturas y estrategias de entrenamiento.
- Monitorizacion de infraestructura critica (lineas electricas, plantas industriales, zonas de interfaz urbano-forestal): deteccion de conatos de incendio en imagenes de camaras de seguridad, con umbral de confianza ajustable segun la tolerancia a falsos positivos.
- Generacion de datasets etiquetados asistida: el modelo puede preanotar imagenes nuevas para acelerar la creacion de conjuntos de entrenamiento, con revision humana posterior.
- Integracion en pipelines de alerta temprana con revision humana: el modelo aporta detecciones candidatas y la decision final recae en un operador, dado que el autor lo restringe a investigacion offline y no a decisiones de emergencia.

## Benchmarks y rendimiento

Evaluacion publicada por el autor sobre el subconjunto de test de FASDD_CV V9 filtrado para solapamientos conocidos (13.789 imagenes tras excluir 2.095 IDs solapados), con Ultralytics 8.4.226, NVIDIA L4, FP32, NMS class-aware (IoU 0,70), sin augmentacion:

| Metrica | Valor |
|---|---|
| mAP50-95 | 49,63 % |
| Recall de cajas (conf. 0,25 / IoU 0,50) | 71,49 % |
| Imagenes negativas con al menos una deteccion (conf. 0,25) | 273 / 4.863 (5,61 %) |

Notas de la evaluacion: el AP nativo usa piso de confianza 0,001 y hasta 300 detecciones por imagen; el recall de cajas agrupa cajas emparejadas; la metrica de imagenes negativas cuenta imagenes con una o mas detecciones. El autor advierte que los disparos sobre imagenes negativas no equivalen a tasas de falsa alarma en un sistema de emergencia real. No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo se evalua en FP32 sobre una NVIDIA L4 y el repositorio ocupa 1,4 GB, lo que sugiere un checkpoint de decenas de MB para la variante "s" y consumo de VRAM moderado (del orden de pocos GB con lotes pequenos), aunque el dato exacto no esta documentado.
- GPU recomendadas: el autor reporta evaluacion en NVIDIA L4; por el tamano de la variante "s" y la resolucion de 928 px, es esperable que funcione en GPU de consumo (RTX 3060, RTX 4060, RTX 4090) y en GPU de datacenter (A100, H100), si bien no se aportan mediciones por GPU.
- Cabe en GPU de consumo: si, previsiblemente, dado el tamano de la variante small, aunque no hay cifras de VRAM publicadas.
- Opciones de despliegue: Ultralytics (`ultralytics==8.4.226`) con `YOLO(weights).predict(...)`; exportacion a otros formatos (ONNX, TensorRT, etc.) no documentada en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. La model card enlaza a una pagina de comparacion del catalogo FireViewer, pero no se incluyen en la informacion disponible los valores de otros modelos. Por tanto, la comparativa cuantitativa con alternativas de la misma categoria (otros detectores YOLO o modelos especializados en deteccion de fuego y humo) queda como no disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo26s-flame-smoke-V3-928px-v3-e30 | no disponible | no aplica | mAP50-95 49,63 % (FASDD_CV filtrado) | AGPL-3.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Restriccion de uso: el autor indica explicitamente que el modelo es para investigacion offline y no para decisiones de emergencia; no debe usarse como unico criterio en sistemas de alerta reales.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre obras derivadas y distribucion, lo que puede condicionar el uso comercial o en productos propietarios; las imagenes de entrenamiento y evaluacion conservan sus propios terminos de origen.
- Falsos positivos: un 5,61 % de imagenes negativas disparan al menos una deteccion a confianza 0,25; el autor advierte que esta cifra no equivale a una tasa de falsa alarma operativa, pero indica que el umbral debe calibrarse para cada despliegue.
- Solapamiento en la evaluacion: el conjunto de test filtrado excluye 2.095 IDs solapados conocidos, pero el autor senala que puede quedar solapamiento residual, lo que podria inflar ligeramente las metricas.
- Sesgos conocidos: no disponibles; el dataset de entrenamiento no se describe en detalle, por lo que no se puede evaluar la diversidad de condiciones (iluminacion, vegetacion, angulos, sensores).
- Alucinacion: no aplica en el sentido generativo, pero si existe riesgo de detecciones espurias en escenas con humo no relacionado con incendios (niebla, polvo, nubes bajas) o con llamas controladas.
- Limitaciones de contexto o idioma: no aplica al ser un modelo de vision; no procesa texto ni tiene soporte multilingue.
- Caveat de produccion: la resolucion fija de 928 px y el formato `best.pt` de Ultralytics condicionan el pipeline de despliegue; no se documentan versiones cuantizadas ni exportaciones a otros runtimes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fireviewer/yolo26s-flame-smoke-V3-928px-v3-e30
- Checkpoint evaluado (`best.pt`): https://huggingface.co/fireviewer/yolo26s-flame-smoke-V3-928px-v3-e30/blob/8a98debd4d4ed6c19fce045f7e545f9d7df2688a/best.pt
- Modelo base: https://huggingface.co/fireviewer/yolo26s-flame-smoke-V3-928px-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/fireviewer/fireviewer_fire_smoke_flame_v3_native
- Catalogo FireViewer (indice de recursos): https://huggingface.co/spaces/fireviewer/README/blob/main/docs/RESOURCE_INDEX.md
- Pagina de comparacion de modelos FireViewer: https://huggingface.co/spaces/fireviewer/README/blob/main/README.md#model-comparison
- Paper del dataset FASDD_CV: https://doi.org/10.57760/sciencedb.j00104.00103
- Imagen de ejemplo (Wedge Fire, NPS): https://npgallery.nps.gov/AssetDetail/5b0434ca-0d09-42d9-b9a7-0b2a1371bfc2
- Imagen de ejemplo (KNP Complex, NPS): https://npgallery.nps.gov/AssetDetail/704a5870-6772-4288-82f1-f39628facab4
