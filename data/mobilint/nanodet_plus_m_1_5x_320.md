# mobilint/NanoDet_Plus_m_1_5x_320

## Resumen

NanoDet_Plus_m_1_5x_320 es un modelo de deteccion de objetos de tipo "anchor-free" y una sola etapa, derivado del proyecto NanoDet-Plus de RangiLyu y empaquetado por mobilint en formato MXQ para su despliegue en aceleradores de la familia Aries (NPU). El modelo corresponde a la variante "m" con factor de escalado 1,5x y resolucion de entrada de 320x320 pixeles, pensada para inferencia de baja latencia en dispositivos con recursos limitados.

El repositorio no distribuye pesos entrenados en formato estandar (safetensors, ONNX o GGUF), sino un artefacto compilado MXQv7 de 6.281.142 bytes (aproximadamente 6 MB) que incluye los metadatos de la comprobacion de release. Segun la model card, el modelo alcanza un mAP@[0.5:0.95] de 0,29596 sobre COCO val2017 (5000 muestras), con una retencion del 98,95 % respecto al modelo de referencia.

Su relevancia actual es acotada: se trata de un artefacto de despliegue especifico para el runtime de mobilint, util para quien integre deteccion de objetos en hardware Aries, pero no es un modelo de proposito general ni un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos anchor-free de una etapa (familia NanoDet-Plus, variante m, escalado 1,5x) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye compilado en MXQv7 con modos soportados `single`, `multi`, `global4` y `global8` |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto compilado para runtime mobilint); el proyecto upstream NanoDet-Plus usa pesos PyTorch/ONNX |

## Arquitectura y entrenamiento

NanoDet-Plus es un detector de objetos de una sola etapa y sin anchors (anchor-free), disenado para ser ligero y rapido. Su arquitectura combina un backbone ligero con una cabeza de deteccion desacoplada y una asignacion de etiquetas basada en distribucion (label assignment) que sustituye a las estrategias clasicas de IoU, lo que reduce la necesidad de heuristica manual y mejora la convergencia en modelos pequenos. La variante "m" con factor 1,5x escala el ancho de los canales respecto a la configuracion base, y la resolucion de entrada es de 320x320.

El repositorio de mobilint no documenta el proceso de entrenamiento: no se indica numero de tokens, composicion del dataset (mas alla de la evaluacion sobre COCO val2017), ni si hubo tecnicas de refinamiento posteriores. La model card solo registra la evaluacion de la comprobacion de release 1.5.1 (run `20261205T091500Z-6b3a76f1`, toolchain `2ce0bc8a4676`) sobre 5000 muestras de COCO, con un mAP@[0.5:0.95] de 0,29596 y una retencion del 98,9469 % respecto al modelo de referencia. El artefacto incluye un esquema de inferencia `all` y soporte para cuatro modos de ejecucion en el core (`single`, `multi`, `global4`, `global8`).

## Capacidades

- Deteccion de objetos en imagenes (bounding boxes) sobre las clases de COCO.
- Inferencia en modo anchor-free de una etapa, adecuada para escenarios de baja latencia.
- Ejecucion compilada en hardware Aries mediante el runtime de mobilint (formatos MXQv7).
- Soporte de varios modos de ejecucion del core: `single`, `multi`, `global4` y `global8`.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling ni agentes.
- No se documentan capacidades multilingues (no aplica a un detector).

## Casos de uso

- Deteccion de objetos en tiempo real en dispositivos edge con NPU Aries: el modelo, con 6 MB de artefacto compilado y entrada de 320x320, esta pensado para ejecutarse en aceleradores de baja potencia donde no cabe un detector de mayor resolucion.
- Vigilancia y analitica de video en camaras IP: al ser un detector de una etapa y anchor-free, permite procesar fotogramas a baja latencia en el propio dispositivo, enviando solo eventos al servidor.
- Robotica movil y drones: la combinacion de modelo ligero y resolucion reducida facilita la deteccion de obstaculos y objetos en plataformas con presupuesto de computo y energia limitado.
- Automatizacion de inventario y conteo en retail: deteccion de productos en estanterias o lineas de produccion usando el runtime de mobilint sobre hardware Aries.
- Preprocesado en pipelines de vision: uso como primera etapa para localizar regiones de interes que luego se envian a un modelo mas pesado de clasificacion o reconocimiento.
- Control de calidad industrial: deteccion de defectos o piezas en cintas transportadoras con inferencia local, sin depender de la nube.
- Prototipado de aplicaciones de vision con el runtime mobilint: el formato MXQv7 y los modos de core documentados permiten validar el despliegue antes de integrar el modelo en produccion.

## Benchmarks y rendimiento

| Benchmark | Dataset | Metrica | Resultado |
|---|---|---|---|
| Deteccion de objetos | COCO val2017 (5000 muestras) | mAP@[0.5:0.95] | 0,29596 |
| Retencion respecto al modelo de referencia | COCO val2017 | Retencion mAP@[0.5:0.95] | 98,9469 % |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (por ejemplo, mAP@0.5, latencia o throughput) ni comparaciones con otros modelos.

## Requisitos de hardware

- El artefacto ocupa 6.281.142 bytes (aproximadamente 6 MB) en formato MXQv7, por lo que el peso en memoria es muy reducido.
- Esta disenado para ejecutarse en aceleradores de la familia Aries de mobilint (NPU), no se documenta soporte para GPU convencionales.
- No se dispone de datos de VRAM estimada para inferencia en GPU, ni de GPU recomendadas (A100, H100, RTX 4090, etc.).
- No se documenta si cabe en GPU de consumo; el despliegue previsto es sobre el runtime de mobilint en hardware Aries.
- Opciones de despliegue: runtime de mobilint con artefactos MXQv7; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un detector).
- No se dispone de datos de latencia ni throughput estimados.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada. Como referencia cualitativa, la familia NanoDet-Plus incluye variantes con distintos factores de escala y resoluciones de entrada (por ejemplo, configuraciones base, 1,5x y 320/416), pero no se han publicado en esta ficha resultados de esas variantes ni de otros detectores comparables (YOLO, SSD, etc.) que permitan una comparacion numerica rigurosa.

## Limitaciones y advertencias

- El repositorio no distribuye pesos en formatos estandar (safetensors, ONNX, GGUF); solo contiene un artefacto MXQv7 compilado para el runtime de mobilint, lo que limita su uso fuera de ese ecosistema.
- No se documenta el proceso de entrenamiento ni la composicion del dataset, por lo que no es posible evaluar sesgos de los datos de entrenamiento.
- El modelo esta entrenado y evaluado sobre las clases de COCO; su rendimiento fuera de ese dominio no esta caracterizado.
- Riesgo de alucinacion no aplica en el sentido de modelos generativos, pero si existe riesgo de falsos positivos y falsos negativos propios de un detector de una etapa con resolucion de entrada reducida (320x320), especialmente en objetos pequenos.
- La licencia Apache-2.0 permite uso comercial, pero el uso practico esta condicionado por la disponibilidad del runtime y del hardware Aries de mobilint.
- La model card no documenta requisitos de version del runtime, latencias ni condiciones de produccion; conviene validar el artefacto en el entorno de destino antes de desplegarlo.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/NanoDet_Plus_m_1_5x_320
- Repositorio upstream NanoDet: https://github.com/RangiLyu/nanodet
- Carpeta de archivo del modelo en mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/object_detection/NanoDet_Plus_m_1_5x_320
