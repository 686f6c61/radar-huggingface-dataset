# mobilint/YOLOv7_seg

## Resumen

YOLOv7_seg es una implementación del modelo YOLOv7 para segmentación de instancias, publicada por Mobilint en Hugging Face como un artefacto compilado en formato MXQv7 para su acelerador Aries-RB. El modelo parte del repositorio oficial WongKinYiu/yolov7 y se distribuye como un paquete de despliegue listo para ejecutar en el hardware de Mobilint, no como pesos entrenables en formato estándar. La tarea principal es la segmentación de instancias sobre imágenes, evaluada sobre el conjunto COCO.

El artefacto ocupa 44 132 228 bytes (aproximadamente 42 MiB) e incluye un manifiesto JSON con metadatos de compilación, evaluación y verificación criptográfica (SHA-256). Soporta cuatro modos de ejecución en el acelerador: `single`, `multi`, `global4` y `global8`. La evaluación reportada sobre COCO val2017 (5000 muestras) arroja un mAP50-95 de 0,39005, con una retención del 98,88 % respecto al modelo de referencia.

La relevancia de esta ficha es acotada: no se trata de un modelo de lenguaje ni de un checkpoint genérico, sino de un binario compilado para un NPU específico. Resulta útil para desarrolladores que integren el acelerador Aries-RB de Mobilint en pipelines de visión por computador, pero no es directamente portable a GPU o CPU convencionales sin el toolchain propietario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv7 (detector de una etapa con rama de segmentación de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible (formato compilado MXQv7; no se detallan esquemas de cuantización) |
| Idiomas soportados | no aplica |
| Licencia | GPL-3.0 |
| Formato de pesos | MXQv7 (compilado para Aries-RB); el repositorio cita ONNX como tag pero el artefacto entregado es MXQ |
| Tamano del artefacto | 44 132 228 bytes (~42 MiB) |
| SHA-256 | bd7c2f26091fd3f19c00cc7cc90d721eaac475ab577d08b4fdb9128b8f102579 |
| Modos soportados | single, multi, global4, global8 |
| Variante | vision-preset-reeval-a2 |

## Arquitectura y entrenamiento

YOLOv7_seg deriva del repositorio oficial WongKinYiu/yolov7, un detector de una etapa basado en una columna vertebral convolucional con módulos de agregación de características tipo ELAN y una cabeza que produce simultáneamente cajas delimitadoras, clases y máscaras de instancia. La model card no documenta detalles del entrenamiento original (número de épocas, composición del dataset, aumentos de datos ni funciones de pérdida); únicamente indica la fuente del código y el protocolo de evaluación.

El artefacto publicado no son los pesos originales, sino el resultado de compilar el modelo mediante el toolchain de Mobilint (hash `2ce0bc8a4676`) para el acelerador Aries-RB. El manifiesto JSON incluido en la model card registra la versión de release (1.5.1), el identificador de ejecución (`20261205T091501Z-7cd4e3a0`), el esquema de inferencia `all` y los cuatro modos de ejecución soportados. La evaluación se realizó con el protocolo `coco/coco-mask-map@1` sobre `coco/val2017/all`, con hashes de anotaciones y de lista de muestras para trazabilidad.

## Capacidades

- Segmentación de instancias sobre imágenes: produce máscaras por objeto además de las detecciones.
- Detección de objetos con cajas delimitadoras y clases (hereda la cabeza de YOLOv7).
- Ejecución en el acelerador Aries-RB de Mobilint en cuatro modos (`single`, `multi`, `global4`, `global8`), orientados a distintos niveles de paralelismo o reparto de carga.
- Inferencia compilada con el toolchain de Mobilint; no requiere conversión adicional en el dispositivo destino.
- Verificación de integridad mediante SHA-256 incluida en el manifiesto.
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento: es un modelo puramente visual.

## Casos de uso

- Segmentación de instancias en producción sobre Aries-RB: el modelo se despliega directamente como MXQv7 en el acelerador de Mobilint y se invoca en los modos `single` o `multi` según el presupuesto de latencia y el número de flujos concurrentes.
- Análisis de imágenes en dispositivos de borde: el tamaño del artefacto (~42 MiB) permite cargarlo en memoria de un NPU de borde para tareas de conteo, seguimiento o control de calidad en línea.
- Control de calidad industrial: segmentación de piezas o defectos en imágenes de cámara, aprovechando la máscara por instancia para medir áreas y formas.
- Conteo y localización de objetos en vídeo: al soportar modos `multi` y `global4`/`global8`, puede procesar varios fotogramas o regiones repartidas entre unidades de cómputo del acelerador.
- Verificación de pipelines de despliegue: el manifiesto con hashes y métricas de retención (98,88 % de mAP50-95 respecto al modelo de referencia) sirve como referencia reproducible en pruebas de regresión de releases.
- Integración en sistemas de visión sobre COCO: útil como punto de partida para fine-tuning o para validar el toolchain de Mobilint frente a un baseline conocido (mAP50-95 de 0,39005 en COCO val2017).

## Benchmarks y rendimiento

| Metrica | Dataset | Muestras | Valor |
|---|---|---|---|
| mAP50-95 (máscara) | COCO val2017 | 5000 | 0,39005 |
| Retención de mAP50-95 | COCO val2017 | 5000 | 98,88 % |

Protocolo: `coco/coco-mask-map@1`, conjunto `coco/val2017/all`. Release check 1.5.1, run `20261205T091501Z-7cd4e3a0`, toolchain `2ce0bc8a4676`. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El artefacto está compilado en formato MXQv7 para el acelerador Aries-RB de Mobilint; no está pensado para GPU o CPU convencionales.
- VRAM estimada: no disponible. El tamaño del binario es de ~42 MiB, pero el consumo real depende de la memoria del NPU y de los buffers de activación, que no se detallan.
- GPU recomendadas: no aplica. El despliegue objetivo es el acelerador Aries-RB.
- Cabe en GPU de consumo: no aplica en el formato publicado; requeriría reconvertir a ONNX o a los pesos originales de YOLOv7 para ejecutarse en GPU.
- Opciones de despliegue: librería `mobilint` (según `library_name`), con los modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | mAP50-95 (COCO mask) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YOLOv7_seg (Mobilint) | Segmentación de instancias, MXQv7 | no disponible | imagen | 0,39005 | GPL-3.0 | Hugging Face (mobilint/YOLOv7_seg) |
| YOLOv7-seg oficial (WongKinYiu) | Segmentación de instancias, PyTorch | no disponible en esta ficha | imagen | no disponible en esta ficha | GPL-3.0 | GitHub WongKinYiu/yolov7 |
| YOLOv8-seg (Ultralytics) | Segmentación de instancias, PyTorch/ONNX | no disponible en esta ficha | imagen | no disponible en esta ficha | AGPL-3.0 / comercial | Ultralytics |
| Mask R-CNN (detectron2) | Segmentación de instancias, dos etapas | no disponible en esta ficha | imagen | no disponible en esta ficha | Apache-2.0 (detectron2) | GitHub |

La comparación se limita a la categoría funcional, ya que la model card no aporta métricas de los modelos alternativos y esta ficha no debe inventarlas. La diferencia clave de YOLOv7_seg frente a los otros es el formato de despliegue: MXQv7 compilado para Aries-RB, lo que restringe su portabilidad.

## Limitaciones y advertencias

- El artefacto está acoplado al acelerador Aries-RB y al toolchain de Mobilint; no es ejecutable en GPU o CPU sin reconversión.
- La licencia GPL-3.0 impone obligaciones copyleft para uso comercial y redistribución; conviene revisar la compatibilidad con el producto antes de integrarlo.
- La model card no documenta sesgos, composición del dataset de entrenamiento ni riesgos de alucinación (no aplica al ser un modelo visual, pero sí el riesgo de falsos positivos y máscaras imprecisas en objetos pequeños u ocluidos).
- No se detallan esquemas de cuantización ni precisión numérica del binario MXQv7, lo que dificulta estimar la degradación respecto al modelo original.
- El mAP50-95 reportado (0,39005) corresponde a un único protocolo y conjunto (COCO val2017); no hay métricas por clase ni evaluación en dominios distintos de COCO.
- No hay información sobre latencia, throughput ni consumo energético en el acelerador.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta; el soporte de la comunidad es inexistente y la documentación depende del autor.
- El campo de idiomas no está disponible y no aplica; no debe interpretarse como soporte multilingüe.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLOv7_seg
- Repositorio de modelos archivados de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/instance_segmentation/YOLOv7_seg
- Código fuente original de YOLOv7: https://github.com/WongKinYiu/yolov7
