# berkimren/oil-storage-tanks-satellite-yolo26s-640-v1

## Resumen

Se trata de un detector de objetos especializado en identificar tanques de almacenamiento de petróleo en imágenes de satélite, publicado por el usuario berkimren en Hugging Face. Es un ajuste fino (baseline) del modelo Ultralytics YOLO26S, entrenado desde pesos preentrenados en COCO a una resolución de 640 px durante hasta 100 épocas sobre una sola GPU.

El modelo resuelve una tarea de visión por computador de una única clase: localizar tanques de petróleo en escenas de refinerías, puertos y depósitos con alta densidad de objetos. El problema es relevante porque la detección automática de este tipo de infraestructura crítica permite monitorizar instalaciones a escala regional a partir de imágenes de teledetección.

El ajuste se realizó sobre el conjunto de datos propio del autor (2.090 imágenes de 1105x720 px, 108.519 cajas anotadas, con aproximadamente 52 cajas por imagen). El resultado es un modelo de referencia que alcanza un mAP@50 del 66,1 % y un mAP@50-95 del 36,8 % en validación. La licencia del peso es AGPL-3.0, lo que condiciona su uso en producción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics), detector de objetos en una sola etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, resolución de entrada 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 (pesos); CC BY 4.0 (datos de entrenamiento) |
| Formato de pesos | best.pt (formato Ultralytics) |

## Arquitectura y entrenamiento

La arquitectura corresponde a YOLO26S (variante small de la familia YOLO26 de Ultralytics), un detector de objetos de una sola etapa pensado para inferencia en tiempo real. El modelo parte de pesos preentrenados en COCO y se ha afinado con la librería `ultralytics` a una resolución de entrada de 640 px durante un máximo de 100 épocas, en un único dispositivo GPU. El entrenamiento se realizó en la plataforma EVREN (evren.ssyz.org.tr).

Los datos de entrenamiento proceden del dataset público `berkimren/oil-storage-tanks-satellite-yolo` (CC BY 4.0, DOI 10.5281/zenodo.18794029). Contiene 2.090 imágenes de 1105x720 px procedentes de Google Earth, con 108.519 cajas anotadas y una única clase (`oil_storage_tank`). La partición se hizo agrupando imágenes del mismo emplazamiento para evitar fugas: 1.474 imágenes en entrenamiento, 311 en validación y 305 en test. La model card especifica que no se incluyó la anotación manual del autor ni los tres datasets externos fusionados en la fuente original, dado que sus licencias podrían diferir. No se menciona el uso de RLHF, DPO ni técnicas de ajuste por preferencias (no aplicables a esta modalidad).

## Capacidades

- Detección de objetos en imágenes de satélite con una única clase: `oil_storage_tank`.
- Localización robusta en escenas de alta densidad, con un promedio de aproximadamente 52 cajas por imagen.
- Inferencia a resolución 640 px compatible con el pipeline estándar de Ultralytics (`model.predict`).
- Integración directa con `huggingface_hub` y la librería `ultralytics` mediante descarga de `best.pt`.
- Salida con coordenadas de caja delimitadora; no se especifican capacidades de segmentación, pose ni clasificación multi-clase.
- No se reportan capacidades de tool calling, agentes, razonamiento multietapa, multilingüismo ni modos de pensamiento: es un modelo puramente visual de detección.

## Casos de uso

- Monitorización de infraestructura crítica: procesar lotes de imágenes de satélite para inventariar tanques de almacenamiento en refinerías y terminales portuarias, detectando cambios a lo largo del tiempo.
- Detección de nuevas instalaciones: aplicar el detector sobre imágenes adquiridas periódicamente para identificar la aparición de nuevos depósitos en zonas de interés.
- Análisis geoespacial a escala regional: combinar las cajas detectadas con coordenadas geográficas para construir mapas de capacidad de almacenamiento estimada.
- Verificación de cambios tras eventos: comparar detecciones antes y después de incidentes o remodelaciones usando la salida de cajas y contando objetos.
- Priorización de revisión humana: emplear la salida del modelo como filtro previo (pre-cribado) para que analistas revisen únicamente las regiones donde se han detectado tanques.
- Evaluación de riesgo y cumplimiento: inventariar depósitos en zonas sujetas a regulación o seguimiento medioambiental, integrando el detector en un pipeline de procesamiento por lotes.
- Fine-tuning para nuevas regiones: usar este modelo como punto de partida (pesos COCO afina­dos) para adaptar la detección a imágenes de otros sensores o resoluciones.

## Benchmarks y rendimiento

Resultados declarados por el autor en el dataset `berkimren/oil-storage-tanks-satellite-yolo` (una clase: `oil_storage_tank`), marcados como no verificados (`verified: false`):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,66097 (66,1 %) |
| box mAP@50-95 | 0,36825 (36,8 %) |
| Precision (box) | 85,2 % |
| Recall (box) | 57,4 % |

Desglose por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| oil_storage_tank | 65,9 % | 85,0 % | 57,5 % |

No se han publicado en la información disponible resultados de benchmarks frente a modelos similares (por ejemplo, otros detectores sobre el mismo dataset).

## Requisitos de hardware

- VRAM estimada: no disponible en la documentación del modelo; al tratarse de un YOLO small con entrada de 640 px, es esperable que quepa en GPUs de consumo, pero no se proporcionan cifras oficiales.
- GPU recomendadas: no especificadas; el autor indica que el entrenamiento se realizó en una sola GPU.
- Cabe en GPU de consumo: no confirmado explícitamente, pero la variante small y la resolución de 640 px son compatibles con GPUs de gama media; no se dan requisitos exactos.
- Opciones de despliegue: librería `ultralytics` (formato `best.pt`); exportaciones estándar de Ultralytics (por ejemplo a ONNX/TensorRT) no están documentadas en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. No obstante, se puede indicar que este modelo es un baseline YOLO26S entrenado sobre el dataset citado; para comparar sería necesario consultar los resultados de otros detectores evaluados sobre el mismo conjunto `berkimren/oil-storage-tanks-satellite-yolo`, cuyos datos no están presentes en la información proporcionada.

## Limitaciones y advertencias

- Clase única: el modelo solo detecta `oil_storage_tank`; no se ha entrenado ni evaluado para otras categorías de infraestructura.
- Recall relativamente bajo (57,4 % con Precision del 85,2 %), lo que implica que aproximadamente 4 de cada 10 objetos podrían no detectarse en validación; el ajuste de umbrales de confianza es crítico en producción.
- Rendimiento dependiente del dominio: las imágenes de entrenamiento proceden de Google Earth y corresponden a refinerías, puertos y depósitos; el modelo puede degradarse en otras fuentes de satélite, resoluciones o condiciones atmosféricas.
- Sesgo geográfico no documentado: no se especifica la distribución regional de las 2.090 imágenes; un sesgo hacia las zonas cubiertas por Google Earth es probable.
- Riesgo de falsos positivos y alucinaciones de cajas: la densidad alta de objetos (≈52 cajas por imagen) hace que objetos redondos similares (depósitos de agua, cubiertas, etc.) puedan confundirse.
- Limitaciones de licencia: los pesos se publican bajo AGPL-3.0, lo que exige disponer de licencia Enterprise de Ultralytics para uso comercial en producción. Los datos de entrenamiento son CC BY 4.0 y requieren citar a Chehade y Rizk (2024), DOI 10.5281/zenodo.18794029.
- Tamaño del repositorio de 0,0 GB en el momento de la consulta: el peso `best.pt` puede no estar publicado o ser de tamaño muy reducido en la instantánea revisada; conviene verificar antes de la descarga.
- No se documentan cuantizaciones ni exportaciones específicas; el despliegue más directo es mediante `ultralytics` con PyTorch.
- Reputación del modelo baja en el momento de la consulta (0 descargas, 0 likes), sin revisión independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/oil-storage-tanks-satellite-yolo26s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/oil-storage-tanks-satellite-yolo
- DOI del dataset: https://doi.org/10.5281/zenodo.18794029
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/uydu-goruntulerinde-petrol-depolama-tanki-tes-yolo26s
- Librería Ultralytics: https://github.com/ultralytics/ultralytics
