# fireviewer/yolo26s-flame-smoke-V3-928px-v2

## Resumen

fireviewer/yolo26s-flame-smoke-V3-928px-v2 es un modelo de deteccion de objetos basado en la familia YOLO26 (variante "s", small) de Ultralytics, ajustado por el usuario fireviewer para localizar llama y humo en imagenes RGB. El modelo devuelve cajas delimitadoras en coordenadas de la imagen original, etiquetas de clase (0 = flame, 1 = smoke) y puntuaciones de confianza. Se distribuye como checkpoint `best.pt` para la libreria Ultralytics y esta pensado para investigacion offline en el ambito de la deteccion temprana de incendios forestales.

La ficha corresponde a la version v2 de un ajuste fino sobre `fireviewer/yolo26s-flame-smoke-V3-928px`, entrenado con el dataset `fireviewer/fireviewer_fire_smoke_flame_v3_native` a una resolucion de entrada de 928 px. El modelo declara metricas publicas sobre un subconjunto del benchmark FASDD_CV V9 (13.789 imagenes tras excluir 2.095 IDs solapados conocidos): 50,07 % mAP50-95, 71,60 % de recall de cajas a confianza 0,25 / IoU 0,50 y un 5,41 % de imagenes negativas con al menos una deteccion.

Es relevante porque ofrece un detector especializado de llama y humo con pesos abiertos bajo licencia AGPL-3.0, evaluado de forma reproducible con una version fijada de Ultralytics y un checkpoint con revision concreta, lo que facilita la comparacion entre variantes dentro del catalogo FireViewer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (Ultralytics), variante small ("s") |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (el checkpoint evaluado es FP32) |
| Idiomas soportados | no disponible (modelo de vision; etiquetas en ingles: flame, smoke) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`, formato Ultralytics) |

Otros datos tecnicos relevantes: resolucion de entrada evaluada `imgsz=928`, preprocesado Ultralytics letterbox, NMS class-aware con IoU 0,70, hasta 300 detecciones por imagen, tamano del repositorio 1,5 GB, pipeline `object-detection`.

## Arquitectura y entrenamiento

El modelo es un detector de objetos de una etapa de la familia YOLO26 de Ultralytics, en su variante "s" (small). No se dispone de informacion detallada en la model card sobre el numero de capas, el numero exacto de parametros ni sobre innovaciones especificas de la arquitectura YOLO26 (como mecanismos de asignacion de etiquetas o cabezas de deteccion). El checkpoint se evalua con Ultralytics `8.4.226` en FP32 sobre una NVIDIA L4, con NMS class-aware a IoU 0,70 y sin aumento de datos; el calculo de AP nativo usa un suelo de confianza de 0,001 y hasta 300 detecciones por imagen.

El ajuste fino se realizo sobre el modelo base `fireviewer/yolo26s-flame-smoke-V3-928px` utilizando el dataset `fireviewer/fireviewer_fire_smoke_flame_v3_native`. La model card no detalla el numero de tokens, imagenes de entrenamiento, composicion del dataset, hiperparametros de entrenamiento ni si hubo tecnicas de regularizacion o aumentos especificos. Tampoco se indica si el ajuste incluyo fases de refinamiento adicionales. La evaluacion publica se realizo sobre un subconjunto de FASDD_CV V9 con 13.789 imagenes tras excluir 2.095 IDs con solapamientos conocidos, y el autor advierte de que pueden permanecer otros solapamientos no detectados.

## Capacidades

- Deteccion de objetos en imagenes RGB con dos clases: `0 = flame` y `1 = smoke`.
- Salida de cajas delimitadoras en coordenadas de pixel de la imagen original, etiquetas de clase y puntuaciones de confianza.
- Inferencia a resolucion de 928 px con preprocesado letterbox de Ultralytics.
- Control de NMS configurable (`iou`), limite de detecciones (`max_det`) y umbral de confianza (`conf`).
- Compatible con el ecosistema Ultralytics (`YOLO(...).predict(...)`) y con `huggingface_hub` para descarga de pesos con revision fijada.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision por computador.
- No se documentan capacidades de vision mas alla de la deteccion de llama y humo (no hay segmentacion, clasificacion de imagenes ni estimacion de profundidad en la informacion disponible).

## Casos de uso

- Vigilancia forestal con camaras fijas: el modelo puede procesar fotogramas RGB de torres de vigilancia o camaras de trafico para generar alertas tempranas de llama o humo, aprovechando su resolucion de 928 px y su capacidad de devolver cajas con confianza para filtrar falsos positivos.
- Analisis retrospectivo de incendios: investigacion offline sobre archivos de imagenes (por ejemplo, fotografias de agencias publicas como NPS) para localizar visualmente zonas de llama y humo y cuantificar su extension en cada fotograma.
- Monitorizacion de infraestructuras criticas: integracion en pipelines de vision por computador que revisan imagenes de subestaciones, lineas electricas o plantas industriales para detectar conatos de incendio.
- Validacion de datasets de incendios: uso del detector para pre-etiquetar imagenes de llama y humo en nuevos conjuntos de datos y acelerar la anotacion manual posterior.
- Investigacion comparativa de detectores: el modelo sirve como referencia reproducible (checkpoint con revision fijada y metricas publicas sobre FASDD_CV V9) para comparar variantes YOLO26 u otros detectores en tareas de deteccion de fuego.
- Prototipado en drones o plataformas embebidas: al ser una variante "s" de YOLO26, es candidato a despliegue en GPU de consumo o dispositivos con aceleracion, siempre que se valide el rendimiento en el hardware objetivo.
- Sistemas de alerta temprana en entornos controlados: combinado con reglas de negocio (persistencia temporal de detecciones, umbrales de confianza), puede alimentar paneles de supervision; el autor advierte explicitamente de que no debe usarse para decisiones de emergencia.

## Benchmarks y rendimiento

Evaluacion publica sobre FASDD_CV V9 test filtrado por solapamientos conocidos (13.789 imagenes; 9 de diciembre de 2026):

| Metrica | Valor |
|---|---:|
| mAP50-95 | 50,07 % |
| Recall de cajas (conf. 0,25 / IoU 0,50) | 71,60 % |
| Imagenes negativas con al menos una deteccion (conf. 0,25) | 263 / 4.863 (5,41 %) |

Ajustes de evaluacion: Ultralytics 8.4.226, NVIDIA L4, FP32, NMS class-aware con IoU 0,70, sin aumento de datos, suelo de confianza 0,001 y hasta 300 detecciones por imagen en el calculo de AP nativo. El recall de cajas agrega cajas emparejadas y la metrica de imagenes negativas cuenta imagenes con una o mas detecciones. El autor advierte de que los disparos sobre imagenes negativas no equivalen a tasas de falsas alertas en un sistema de emergencias.

No se han publicado en la informacion disponible resultados comparativos con otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El checkpoint evaluado es FP32 y la evaluacion se realizo en una NVIDIA L4; el tamano del repositorio es de 1,5 GB, lo que da una cota superior aproximada del peso en disco.
- GPU recomendadas: NVIDIA L4 (usada en la evaluacion oficial). No se especifican otras GPU en la informacion disponible.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; al tratarse de una variante "s" de YOLO26 es plausible en GPU de consumo, pero debe validarse.
- Opciones de despliegue: Ultralytics (`ultralytics==8.4.226`) con `YOLO(weights).predict(...)`; descarga de pesos via `huggingface_hub`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI (no aplican a un detector de vision).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fireviewer/yolo26s-flame-smoke-V3-928px-v2 | no disponible (variante "s" de YOLO26) | imagen RGB, `imgsz=928` | 50,07 % mAP50-95 en FASDD_CV V9 filtrado | AGPL-3.0 | Hugging Face (repo publico) |
| fireviewer/yolo26s-flame-smoke-V3-928px (modelo base) | no disponible | imagen RGB, 928 px | no disponible en esta ficha | no disponible | Hugging Face |
| Otros detectores de llama/humo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento de los modelos comparables; el autor enlaza una pagina de comparacion en su Space de Hugging Face, pero los valores no estan incluidos en esta ficha.

## Limitaciones y advertencias

- Uso previsto: investigacion offline; el autor indica explicitamente que no debe usarse para decisiones de emergencia.
- Sesgos conocidos: no documentados en la informacion disponible; el dataset de entrenamiento y evaluacion puede no representar todas las condiciones de iluminacion, vegetacion, humo o tipos de llama.
- Riesgo de falsos positivos: un 5,41 % de imagenes negativas del conjunto de evaluacion producen al menos una deteccion a confianza 0,25; el autor advierte de que esta cifra no equivale a una tasa de falsas alertas en produccion.
- Solapamientos en el conjunto de evaluacion: se excluyeron 2.095 IDs con solapamientos conocidos, pero pueden permanecer otros no detectados, lo que podria inflar ligeramente las metricas.
- Limitaciones de contexto o idioma: no aplica como modelo de lenguaje; las etiquetas de salida estan en ingles (`flame`, `smoke`).
- Restricciones de licencia: AGPL-3.0, con obligaciones de copyleft para uso en red; las imagenes de entrenamiento y evaluacion conservan sus propios terminos de origen.
- Caveats para produccion: el umbral de confianza 0,25 del ejemplo es ilustrativo y no una recomendacion de despliegue; la evaluacion se hizo en FP32 sobre NVIDIA L4 y con una version concreta de Ultralytics (8.4.226), por lo que cambios de version o de precision pueden alterar los resultados.
- No se documentan tecnicas de calibracion de confianza ni evaluacion en dominios distintos al de FASDD_CV.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fireviewer/yolo26s-flame-smoke-V3-928px-v2
- Checkpoint evaluado (`best.pt`, revision fijada): https://huggingface.co/fireviewer/yolo26s-flame-smoke-V3-928px-v2/blob/e96098b279ddbde3a48e6f8404c3c0fa65fb6b39/best.pt
- Modelo base: https://huggingface.co/fireviewer/yolo26s-flame-smoke-V3-928px
- Dataset de entrenamiento: https://huggingface.co/datasets/fireviewer/fireviewer_fire_smoke_flame_v3_native
- Catalogo FireViewer (RESOURCE_INDEX): https://huggingface.co/spaces/fireviewer/README/blob/main/docs/RESOURCE_INDEX.md
- Comparacion de modelos: https://huggingface.co/spaces/fireviewer/README/blob/main/README.md#model-comparison
- Benchmark FASDD_CV (DOI): https://doi.org/10.57760/sciencedb.j00104.00103
- Imagen de ejemplo Wedge Fire (NPS): https://npgallery.nps.gov/AssetDetail/5b0434ca-0d09-42d9-b9a7-0b2a1371bfc2
- Imagen de ejemplo KNP Complex (NPS): https://npgallery.nps.gov/AssetDetail/704a5870-6772-4288-82f1-f39628facab4
