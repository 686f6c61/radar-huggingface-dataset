# mobilint/YOLOv8m-seg

## Resumen

YOLOv8m-seg es la variante de segmentacion de instancias de tamano medio de la familia YOLOv8 de Ultralytics, redistribuida por mobilint como un artefacto cuantizado en formato propietario MXQv7 y empaquetado con la libreria `mobilint` para su despliegue en el acelerador ARIES-RB de la compania. No es un modelo nuevo: es una recompilacion y verificacion de release del checkpoint original `Ultralytics/YOLOv8`, orientada a inferencia de segmentacion de instancias sobre hardware especifico.

El modelo resuelve el problema de segmentacion de instancias en imagen (deteccion de objetos mas prediccion de mascara por instancia) con un coste computacional moderado, adecuado para edge y sistemas embebidos. La relevancia de esta publicacion concreta radica en que incluye una verificacion reproducible de release (release check 1.5.1) con metricas de COCO y un hash SHA-256 del artefacto compilado, lo que facilita la trazabilidad en pipelines de produccion.

El artefacto ocupa aproximadamente 0,5 GB en el repositorio, con un fichero MXQ de 34.143.712 bytes, y soporta cuatro modos de ejecucion en el core: `single`, `multi`, `global4` y `global8`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN tipo YOLOv8 con cabeza de segmentacion (segmentacion de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | MXQv7 (formato propietario de mobilint); cuantizacion del checkpoint base no detallada |
| Idiomas soportados | no aplica (vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQv7 (artefacto compilado); el modelo base Ultralytics/YOLOv8 se distribuye habitualmente en PyTorch/ONNX |
| Tamano del artefacto | 34.143.712 bytes (MXQ); repositorio ~0,5 GB |
| Modos soportados | single, multi, global4, global8 |
| Dataset de evaluacion | COCO val2017 (5000 muestras) |
| Metrica principal | mAP@50-95 de mascara: 0,3969 |
| Retencion tras compilacion | 99,68 % de mAP@50-95 |

## Arquitectura y entrenamiento

YOLOv8m-seg hereda la arquitectura de Ultralytics YOLOv8: un backbone CNN con bloques C2f y conexiones residuales, un cuello PAN-FPN para fusion multi-escala y una cabeza de deteccion acoplada a una rama de prediccion de mascaras por instancia. La variante "m" (medium) equilibra precision y coste frente a las variantes n/s (mas ligeras) y l/x (mas precisas). No se dispone de datos sobre el numero exacto de parametros ni sobre la composicion del dataset de entrenamiento original en la informacion proporcionada.

El proceso de mobilint consiste en tomar el checkpoint de Ultralytics, compilarlo al formato MXQv7 para el acelerador ARIES-RB y verificar la perdida de precision frente al modelo de referencia. La retencion reportada es del 99,68 % en mAP@50-95 de mascara sobre COCO val2017, lo que indica una degradacion minima por cuantizacion. La evaluacion se ejecuto con el toolchain `2ce0bc8a4676` y el run `20261205T091500Z-fb0a8d08` de la release 1.5.1, con protocolo `coco/coco-mask-map@1`.

## Capacidades

- Segmentacion de instancias en imagen: deteccion de objetos y generacion de mascara binaria por instancia.
- Segmentacion multi-clase sobre las 80 categorias de COCO (persona, vehiculo, animal, objetos cotidianos, etc.).
- Ejecucion en cuatro modos de core (`single`, `multi`, `global4`, `global8`), lo que permite ajustar el paralelismo o el reparto de recursos en el acelerador ARIES-RB.
- Inferencia optimizada para hardware mobilint; no se documentan capacidades de texto, tool calling, agentes ni multilingues porque el modelo es exclusivamente de vision.
- No se documenta modo "thinking", vision-lenguaje, audio ni otras modalidades.

## Casos de uso

- Segmentacion de objetos en video vigilancia: el modelo puede procesar fotogramas y devolver mascaras por instancia para contar personas o vehiculos y delimitar zonas de interes, con coste moderado gracias a la variante medium.
- Analisis de imagen medica o industrial (control de calidad): segmentar defectos o piezas en cadenas de produccion donde se requiere mascara precisa por instancia y no solo bounding box.
- Automocion y robotica: percepcion de escena para segmentar obstaculos, peatones y carriles en sistemas embebidos con acelerador ARIES-RB.
- Agricultura de precision: segmentacion de cultivos, malas hierbas o frutos en imagenes de dron o camara fija para estimacion de superficie afectada.
- Retail y analitica de tienda: segmentacion de productos en estanterias o conteo de clientes con mascaras para analisis de ocupacion.
- Pipeline de anotacion asistida: generar mascaras iniciales sobre imagenes para acelerar el etiquetado humano en proyectos de vision personalizados.
- Procesamiento en edge con requisitos de trazabilidad: al incluir hash SHA-256 y metricas de release check, encaja en despliegues regulados donde se exige reproducibilidad del artefacto.

## Benchmarks y rendimiento

| Metrica | Valor | Dataset | Notas |
|---|---|---|---|
| mAP@50-95 (mascara) | 0,3969 | COCO val2017 (5000 muestras) | Release check 1.5.1, run 20261205T091500Z-fb0a8d08 |
| Retencion mAP@50-95 | 99,68 % | COCO val2017 | Respecto al modelo de referencia antes de compilar a MXQv7 |

No se han publicado en la informacion disponible resultados de mAP@50, mAP@75, latencia ni throughput. Tampoco se comparan con otras variantes de YOLOv8 en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el artefacto MXQ ocupa 34,1 MB, pero el consumo en el acelerador ARIES-RB no se detalla.
- GPU recomendadas: el modelo esta compilado para el acelerador ARIES-RB de mobilint; no se documenta compatibilidad con GPU NVIDIA (A100, H100, RTX 4090) en el formato MXQv7.
- Cabe en consumer GPU: no disponible para el formato MXQv7; el checkpoint original YOLOv8m-seg de Ultralytics es ligero y suele caber en GPUs consumer, pero esa informacion no aparece en la model card de mobilint.
- Opciones de despliegue: libreria `mobilint` con runtime para ARIES-RB; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/YOLOv8m-seg (MXQv7) | no disponible | no aplica | mAP@50-95 mascara 0,3969 en COCO val2017 | AGPL-3.0 | Hugging Face, runtime mobilint |
| Ultralytics/YOLOv8m-seg (original) | no disponible en la informacion | no aplica | no disponible en la informacion | AGPL-3.0 | Ultralytics / Hugging Face |
| YOLOv8s-seg | no disponible | no aplica | no disponible en la informacion | AGPL-3.0 | Ultralytics |
| YOLOv8l-seg | no disponible | no aplica | no disponible en la informacion | AGPL-3.0 | Ultralytics |

La comparativa se limita a la familia YOLOv8 porque la informacion proporcionada no incluye datos de otros modelos de segmentacion de instancias (Mask R-CNN, RTMDet-seg, etc.). No se dispone de cifras de parametros ni de rendimiento de las alternativas en el material consultado.

## Limitaciones y advertencias

- Licencia AGPL-3.0: cualquier uso en servicio de red obliga a liberar el codigo fuente bajo la misma licencia; es una restriccion relevante para uso comercial cerrado.
- El artefacto esta compilado en formato propietario MXQv7 para el acelerador ARIES-RB; no es portable a GPU generica sin recompilacion.
- Riesgo de alucinacion en el sentido de falsos positivos o mascaras imprecisas en objetos pequenos u ocluidos, comun en modelos de segmentacion de instancias de tamano medio.
- Sesgos heredados del dataset COCO (80 clases, predominio de escenas cotidianas occidentales); el rendimiento puede degradarse en dominios fuera de distribucion (imagen medica, satelite, etc.).
- No se documentan idiomas ni capacidades de texto porque el modelo es exclusivamente de vision.
- La model card no detalla el proceso de cuantizacion ni los parametros exactos del checkpoint base, lo que dificulta reproducir la compilacion fuera del toolchain de mobilint.
- El numero de descargas (53) y likes (0) es bajo, lo que sugiere poca validacion comunitaria independiente del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLOv8m-seg
- Repositorio fuente Ultralytics: https://github.com/ultralytics/ultralytics
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/instance_segmentation/YOLOv8m_seg
- Modelo base: https://huggingface.co/Ultralytics/YOLOv8
