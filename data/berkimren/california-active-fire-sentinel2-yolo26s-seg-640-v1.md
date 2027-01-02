# berkimren/california-active-fire-sentinel2-yolo26s-seg-640-v1

## Resumen

El modelo `california-active-fire-sentinel2-yolo26s-seg-640-v1`, publicado por el usuario berkimren en Hugging Face, es un detector-segmentador de instancias basado en Ultralytics YOLO26S-SEG entrenado para segmentar fuego activo en imágenes de satélite Sentinel-2 sobre incendios forestales de California. Resuelve una tarea de teledetección concreta: localizar y delimitar la llama activa a nivel de píxel en recortes de 640 px de bandas infrarrojas (B12, B11, B8A) tratadas como falso color.

El modelo parte de pesos preentrenados en COCO y se ajusta durante hasta 100 épocas sobre 829 recortes Sentinel-2 de 25 grandes incendios californianos (2020-2026), con 8.712 polígonos de llama activa y 165 recortes sin llama. La segmentación es de una única clase (`active_fire`) y el baseline alcanza un mAP@50 de caja del 47,9 % y de máscara del 32,2 %, unos resultados modestos pero directamente aplicables a prototipos de respuesta a desastres.

Es relevante porque expone un flujo completo reproducible (dataset abierto CC BY 4.0, pesos AGPL-3.0, inferencia en una línea con Ultralytics) para una tarea de emergencia climática donde la detección temprana de focos activos en imágenes multiespectrales permite priorizar recursos. No obstante, sus métricas y la naturaleza de las máscaras (generadas por regla de umbral, no anotadas a mano) limitan su uso a escenarios de investigación o prototipado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S-SEG (Ultralytics, segmentación de instancias, variante small) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; resolución de entrenamiento 640 px) |
| Tipos de cuantizacion | no disponible (pesos en `best.pt`; no se documentan variantes GGUF/ONNX/int8) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente lingüístico) |
| Licencia | AGPL-3.0 en los pesos; datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`), cargable vía Ultralytics |

## Arquitectura y entrenamiento

Se trata de un modelo YOLO26S-SEG de Ultralytics, arquitectura de detección y segmentación de instancias en una sola etapa con cabeza de máscaras, en su variante small. Se inicializó desde pesos preentrenados en COCO y se reentrenó para una única clase, `active_fire`, sobre recortes Sentinel-2 de 640 px presentados como falso color con las bandas B12, B11 y B8A (infrarrojo de onda corta y NIR).

El dataset de origen (`berkimren/california-active-fire-sentinel2-yoloseg`, CC BY 4.0, DOI 10.5281/zenodo.22713948) contiene 829 recortes de 25 incendios californianos entre 2020 y 2026, con 8.712 polígonos de llama activa y 165 recortes sin fuego, divididos en 531/151/147 (train/val/test). Los recortes se ampliaron dos veces hasta 1.024×1.024 px porque las llamas ocupan pocos píxeles; se descartaron fragmentos muy pequeños y solo se conservó parte de los recortes sin llama. Punto crítico: las máscaras no fueron dibujadas a mano, sino generadas por los autores del dataset con una regla de umbral sobre las mismas bandas (IoU mediana de 0,90 entre polígonos y máscaras), por lo que las métricas miden concordancia con esa regla. El entrenamiento se realizó en la plataforma EVREN con una GPU durante hasta 100 épocas. No se documenta uso de RLHF/DPO, ni composición detallada del dataset más allá de lo citado.

## Capacidades

- Segmentación de instancias de fuego activo en imágenes Sentinel-2 (una clase: `active_fire`).
- Localización bounding box y máscara por píxel de focos de llama.
- Inferencia sobre recortes de 640 px con pipeline de Ultralytics (`model.predict(..., imgsz=640)`).
- Soporte de tool calling / function calling: no disponible (modelo de visión puro).
- Capacidades de agente y razonamiento multi-paso: no disponibles.
- Capacidades multilingües: no aplica.
- Capacidad especial: procesamiento de imágenes multiespectrales reescaladas a falso color (B12, B11, B8A); no hay modo `thinking` ni entrada de texto.

## Casos de uso

- **Monitorización de incendios forestales con Sentinel-2:** dado que el modelo trabaja sobre recortes de las bandas SWIR/NIR, puede aplicarse a tiles de productos Sentinel-2 L2A reescalados a falso color para generar máscaras de llama activa sobre áreas candidatas y priorizar alertas en regiones con cobertura satelital reciente.
- **Prototipado de sistemas de respuesta a desastres:** la API de Ultralytics permite integrar el modelo en un script o servicio que, a partir de un chip Sentinel-2, devuelva bounding boxes y máscaras para visualización en un panel operativo.
- **Investigación en teledetección:** sirve como baseline reproducible (pesos y dataset abiertos) para comparar métodos de segmentación de fuego activo en imágenes multiespectrales de California.
- **Validación de reglas de umbral:** como las máscaras del dataset se generan mediante regla de umbral sobre las mismas bandas, el modelo puede emplearse para analizar la cobertura y coherencia de esas reglas en nuevos tiles.
- **Enriquecimiento de catálogos de datos:** el modelo puede ejecutarse sobre archivos Sentinel-2 archivados para preetiquetar candidatos a llama activa y acelerar la anotación manual posterior.
- **Evaluación comparativa de arquitecturas YOLO:** al ser un baseline YOLO26S-SEG entrenado en condiciones documentadas, permite contrastar variantes (tamaño del modelo, resolución, épocas) sobre el mismo conjunto de validación (151 recortes).

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` y en la model card (no verificados):

| Metrica | Caja | Mascara |
|---|---|---|
| mAP@50 | 47,9 % | 32,2 % |
| mAP@50-95 | 22,7 % | 12,2 % |
| Precision | 66,3 % | 48,1 % |
| Recall | 42,6 % | 33,0 % |

Por clase (`active_fire`): AP@50 de caja 47,9 %, precisión 66,4 %, recall 42,6 %. El `model-index` declara mAP50 de caja 0,4788 y mAP50-95 de caja 0,22655, con `verified: false`. No hay comparaciones con otros modelos en la model card.

## Requisitos de hardware

- **VRAM estimada para inferencia:** no disponible de forma explícita. Por tratarse de un YOLO26S-SEG (variante small) a 640 px, la inferencia en FP32 debería caber en GPUs consumer con al menos ~4-6 GB de VRAM, aunque el autor no publica mediciones.
- **GPU recomendadas:** no disponibles en la documentación; el entrenamiento se realizó con 1 GPU en la plataforma EVREN sin especificar modelo.
- **Cabe en consumer GPU:** sí, previsiblemente en RTX 3060/4060 o superiores para inferencia a 640 px; sin cifras oficiales.
- **Opciones de despliegue:** Ultralytics (`YOLO(...)` + `predict`), exportación a ONNX/TensorRT/OpenVINO mediante Ultralytics (no documentada para este modelo concreto). No se publican binarios GGUF ni integraciones con vLLM/Ollama/TGI (no aplicables a un modelo de visión de este tipo).
- **Latencia y throughput estimados:** no disponible.

## Comparativa con modelos similares

| Modelo | Tamano | Tarea | Contexto/resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| california-active-fire-sentinel2-yolo26s-seg-640-v1 | YOLO26S-SEG (small) | Segmentacion de fuego activo Sentinel-2 | 640 px de entrada | AGPL-3.0 | Hugging Face |
| Ultralytics YOLO26S-SEG COCO (baseline) | mismo backbone, sin ajuste | Segmentacion generica COCO | 640 px | AGPL-3.0 | Ultralytics |
| Otras variantes de YOLO26 para teledeteccion | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de métricas de modelos comparables específicos de segmentación de fuego activo en Sentinel-2 en la información proporcionada. Frente al baseline COCO, este modelo añade una clase especializada pero no se dispone de su comparativa numérica en el mismo dataset.

## Limitaciones y advertencias

- Las máscaras de entrenamiento y validación fueron generadas por regla de umbral, no anotadas a mano; las métricas miden concordancia con la regla, no exactitud física de la llama.
- Métricas modestas: recall de máscara del 33,0 % y mAP@50-95 de máscara del 12,2 % implican muchos focos no detectados y localizaciones imprecisas.
- Posible sesgo geográfico y temporal: solo incendios de California entre 2020 y 2026; la transferencia a otras regiones o sensores no está evaluada.
- Sensibilidad al preprocesado: el modelo espera recortes en falso color con las bandas B12, B11 y B8A reescalados a 640 px; desviaciones en las bandas o en la normalización degradarán el rendimiento.
- Falsos positivos y negativos probables en escenarios con humo, nubes o superficies muy reflectantes; no se documenta evaluación específica.
- Licencia AGPL-3.0 en los pesos (heredada de Ultralytics): el uso comercial requiere licencia Enterprise de Ultralytics. El dataset es CC BY 4.0 y exige cita de los autores (Mitra, Narimani y Farajpoor, 2026).
- El repo tiene 0 descargas y 0 likes y fue creado el mismo día de la ficha; las métricas no están verificadas (`verified: false`).
- No hay datos de cuantización ni de despliegue en producción; cualquier uso operativo debe acompañarse de validación en el propio dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/california-active-fire-sentinel2-yolo26s-seg-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/california-active-fire-sentinel2-yoloseg
- DOI del dataset: https://doi.org/10.5281/zenodo.22713948
- Plataforma de entrenamiento (EVREN): https://evren.ssyz.org.tr/models/u9f8927a84422/uydu-goruntusunde-aktif-yangin-bolutleme-kali-yolo26s-seg
- Ultralytics (librería): https://github.com/ultralytics/ultralytics
