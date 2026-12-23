# mobilint/YOLO26l-seg

## Resumen

YOLO26l-seg es una versión cuantizada y compilada del modelo Ultralytics/YOLO26 en su variante "l" (large) para segmentación de instancias, publicada por Mobilint en formato MXQv7 para su acelerador Aries-RB. No es un modelo de lenguaje: es un modelo de visión por computador que produce máscaras de segmentación por instancia sobre imágenes, y esta ficha lo documenta como tal.

El paquete se distribuye como artefacto de despliegue (unos 33,7 MB, repositorio de 0,2 GB) con modos de ejecución `single`, `multi`, `global4` y `global8`, lo que permite elegir el esquema de compilación según el número de núcleos o particiones del acelerador. La evaluación de release check 1.5.1 sobre COCO val2017 (5000 muestras) reporta una máscara mAP@[.50:.95] de 0,44353, con una retención del 99,34 % respecto al modelo de referencia.

Su relevancia práctica es acotada pero concreta: sirve como referencia reproducible de cuantización para hardware Aries-RB, con hashes y protocolo de evaluación documentados, y es útil para quien integre segmentación de instancias en pipelines de visión embebida sobre esa plataforma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de detección y segmentación (familia YOLO, base Ultralytics/YOLO26); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | variante `asym-min16` (cuantización asimétrica, según la metadata de release); no se detallan otros esquemas |
| Idiomas soportados | no aplica (entrada de imagen; etiquetas COCO en inglés) |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQv7 (artefacto compilado de Mobilint); el modelo base se distribuye en el ecosistema Ultralytics |

## Arquitectura y entrenamiento

El modelo deriva de Ultralytics/YOLO26 en configuración "l" para segmentación de instancias: una red de una sola etapa que predice cajas, clases y máscaras por objeto. Mobilint no publica el detalle de capas, número de parámetros ni el esquema exacto de cuantización más allá de la etiqueta `asym-min16`, y el repositorio contiene el artefacto compilado MXQv7 en lugar de pesos entrenables.

Los datos de entrenamiento no se documentan en esta ficha: no hay información sobre número de tokens o imágenes, composición del dataset, ni si hubo etapas de ajuste adicionales. Lo que sí está documentado es el proceso de compilación y verificación: release check 1.5.1, run `20261205T091500Z-8d23307d`, toolchain `2ce0bc8a4676`, con inferencia compilada en esquema `all` y soporte para los modos `single`, `multi`, `global4` y `global8`. La retención de precisión declarada es del 99,34 % en máscara mAP@[.50:.95] respecto al modelo de referencia, lo que indica una pérdida mínima por la cuantización.

## Capacidades

- Segmentación de instancias: genera máscaras por objeto junto con cajas delimitadoras y etiquetas de clase sobre las 80 categorías de COCO.
- Detección de objetos: implícita en el pipeline de segmentación (cajas y clases por instancia).
- Procesamiento de imagen individual y por lotes, según el modo de compilación seleccionado (`single`, `multi`, `global4`, `global8`).
- Ejecución en acelerador Aries-RB mediante el runtime de Mobilint (`library_name: mobilint`).
- No soporta generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües: es un modelo puramente visual.
- No se documentan modos de pensamiento, entrada de audio ni otras modalidades.

## Casos de uso

- Segmentación de instancias en producción sobre Aries-RB: el artefacto MXQv7 está compilado y verificado para ese acelerador, por lo que se puede desplegar directamente con el runtime de Mobilint sin reconvertir el modelo.
- Conteo y medición de objetos en líneas de inspección: las máscaras por instancia permiten calcular áreas y solapamientos, útiles en control de calidad industrial con cámaras fijas.
- Segmentación en sistemas embebidos con presupuesto de memoria reducido: el artefacto ocupa unos 33,7 MB, lo que facilita su inclusión en dispositivos con almacenamiento y RAM limitados.
- Análisis de escenas urbanas y tráfico: las 80 clases de COCO cubren personas, vehículos y mobiliario urbano, adecuado para conteo y seguimiento aproximado en cámaras de vigilancia.
- Automatización de anotación de datasets: usar las máscaras predichas como preanotaciones y revisarlas manualmente, reduciendo el coste de etiquetado en proyectos de visión.
- Comparación de esquemas de cuantización: los modos `single`, `multi`, `global4` y `global8` permiten medir el compromiso entre latencia y precisión en el mismo modelo y hardware.
- Validación de pipelines de release: el repositorio incluye hashes, run_id y protocolo de evaluación, lo que sirve como caso de prueba reproducible en integración continua de modelos compilados.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Protocolo |
|---|---|---|---|
| mask mAP@[.50:.95] | 0,44353 | COCO val2017, 5000 muestras | coco/coco-mask-map@1 |
| Retención de mask mAP@[.50:.95] | 99,34 % | COCO val2017 | respecto al modelo de referencia |
| Tamaño del artefacto | 33 669 535 bytes | — | MXQv7 |

No se han publicado en la información disponible resultados de latencia, throughput ni comparativas con otros modelos.

## Requisitos de hardware

- Hardware objetivo: acelerador Aries-RB de Mobilint, con runtime `mobilint`. No se documenta soporte para GPU convencionales ni CPU.
- VRAM estimada: no disponible; el despliegue previsto es sobre el acelerador Aries-RB, no sobre GPU.
- GPU recomendadas: no aplica según la documentación del repositorio.
- Compatibilidad con GPU de consumo: no documentada.
- Opciones de despliegue: runtime de Mobilint con artefacto MXQv7; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de visión).
- Latencia y throughput: no disponibles.
- Modos de ejecución soportados: `single`, `multi`, `global4`, `global8`.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/YOLO26l-seg | Segmentación de instancias cuantizada (MXQv7) | Imagen; 80 clases COCO | mask mAP@[.50:.95] 0,44353 en COCO val2017 | AGPL-3.0 | Hugging Face, runtime Mobilint |
| Ultralytics/YOLO26 (base) | Segmentación de instancias | Imagen; 80 clases COCO | no disponible en esta ficha | AGPL-3.0 | Ecosistema Ultralytics |
| Otras variantes YOLO de segmentación | Segmentación de instancias | Imagen | no disponible | variable (AGPL-3.0 en Ultralytics) | Múltiples |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; el único dato de referencia es la retención del 99,34 % frente al modelo base Ultralytics/YOLO26.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso en servicios en red puede obligar a liberar el código fuente bajo la misma licencia; revisar antes de un despliegue comercial cerrado.
- Dependencia de hardware: el artefacto MXQv7 está compilado para Aries-RB; no es portable a GPU o CPU sin reconversión.
- Sin datos de entrenamiento ni de sesgos: no se documenta la composición del dataset ni sesgos conocidos; al heredar COCO, es esperable un sesgo hacia las 80 categorías y hacia escenas comunes en ese conjunto.
- Riesgo de alucinación visual: como todo detector, puede producir máscaras espurias o falsos positivos en escenas con oclusión, objetos pequeños o clases poco representadas; no se reportan métricas por clase.
- Precisión limitada por cuantización: la variante `asym-min16` introduce una pérdida declarada del 0,66 % en máscara mAP frente al modelo de referencia; en dominios distintos de COCO la degradación puede ser mayor.
- Sin información sobre resolución de entrada, NMS, umbrales ni postprocesado; deben consultarse en el repositorio de Mobilint.
- Modelo de visión: no admite prompts de texto ni instrucciones; su salida son máscaras, cajas y clases.
- Repositorio con muy poca tracción (21 descargas, 0 likes) y actualización posterior a la creación; conviene fijar el hash SHA-256 para reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLO26l-seg
- Repositorio de artefactos de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/instance_segmentation/YOLO26l_seg
- Código fuente del modelo base: https://github.com/ultralytics/ultralytics
- SHA-256 del artefacto: `6115bc8c8bb66a188c2170b89ae4ac47be15a3848333286d01dc3374e804d25b`
