# mobilint/YOLOv5n6

## Resumen

YOLOv5n6 es una variante de la familia YOLOv5 de Ultralytics, en su configuracion "nano" y con extension de escala P6 (seis niveles de deteccion en lugar de tres), distribuida por mobilint como modelo cuantizado y compilado para su hardware Aries-RB. El repositorio de Hugging Face no contiene los pesos originales en PyTorch, sino un artefacto MXQv7 (formato propietario de mobilint) generado por su toolchain de compilacion, con un unico archivo de 5.528.456 bytes.

El modelo resuelve el problema de deteccion de objetos en bounding boxes (pipeline `object-detection`) sobre imagenes, y su relevancia radica en que documenta de forma reproducible el proceso de cuantizacion y evaluacion: incluye el hash del toolchain, el identificador de ejecucion, los hashes SHA-256 del conjunto de anotaciones y de la lista de muestras, y la metrica obtenida sobre COCO val2017 completo (5000 imagenes). Es, por tanto, un artefacto de verificacion de release mas que un modelo listo para uso general en frameworks convencionales.

La informacion disponible es muy limitada: el repositorio tiene 2 descargas y 0 likes, no se declaran idiomas soportados (no aplica a un detector) y no se publican datos sobre arquitectura interna, numero de parametros ni requisitos de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv5n6 (familia YOLOv5 de Ultralytics, variante nano con cabeza P6 de seis niveles); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de vision para deteccion) |
| Tipos de cuantizacion | cuantizacion incluida en el artefacto MXQv7 compilado; esquema exacto no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | GPL-3.0 |
| Formato de pesos | MXQv7 (formato propietario de mobilint); el tag del repositorio indica ONNX como formato de origen |
| Tamano del artefacto | 5.528.456 bytes (5,53 MB) |
| Modos de nucleo soportados | `single`, `multi`, `global4`, `global8` |
| SHA-256 | `5a5cc2439a030b5080306f54e50d14ec54466c44dc253902e8849a395eaacd9c` |

## Arquitectura y entrenamiento

YOLOv5 es un detector de objetos de una sola etapa basado en una red convolucional (CNN) con arquitectura tipo CSPDarknet como backbone, un cuello de agregacion de caracteristicas tipo PANet y una cabeza de deteccion multiple. La variante "n6" corresponde a la configuracion P6, que anade un nivel de deteccion adicional para objetos de mayor tamano respecto a las variantes P5 estandar. La variante "n" (nano) es la de menor profundidad y anchura de canal de la familia.

No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento ni sobre si se aplicaron tecnicas de ajuste fino por refuerzo o preferencias: YOLOv5 se entrena de forma supervisada con perdidas de regresion de cajas, clasificacion y objectness, pero los detalles concretos de este artefacto no estan documentados en la model card. La innovacion destacable del repositorio no es arquitectonica sino de despliegue: el modelo se distribuye compilado con el toolchain de mobilint (hash `2ce0bc8a4676`, release 1.5.1) para ejecutarse en el hardware Aries-RB, con cuatro modos de ejecucion seleccionables (`single`, `multi`, `global4`, `global8`) y una retencion de precision declarada del 98,13 % en mAP50-95 respecto al modelo de referencia.

## Capacidades

- Deteccion de objetos con bounding boxes sobre imagenes (pipeline `object-detection`).
- Evaluado sobre el protocolo COCO bbox mAP@[0.5:0.95] con el conjunto `coco/val2017/all` (5000 muestras).
- Ejecucion en hardware Aries-RB de mobilint en cuatro modos de nucleo: `single`, `multi`, `global4` y `global8`.
- Capacidad de inferencia en esquema `all` (campo `inference_scheme` del manifiesto de compilacion).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision multimodal, tool calling ni agentes: es exclusivamente un detector de objetos.
- No se documenta soporte multilingue (no aplica).

## Casos de uso

- Verificacion de releases de compilacion: el artefacto sirve como referencia reproducible para comprobar que una nueva version del toolchain de mobilint mantiene la precision (retencion del 98,13 % en mAP50-95) sobre COCO val2017; se compararia el SHA-256 y la metrica del manifiesto con la ejecucion previa.
- Deteccion de objetos en dispositivos edge con acelerador Aries-RB: el modelo compilado en MXQv7 esta pensado para ejecutarse en ese hardware, con modos `single`/`multi`/`global4`/`global8` para ajustar el reparto de carga entre nucleos segun la latencia objetivo.
- Validacion de pipelines de cuantizacion: al incluir hashes del conjunto de anotaciones (`f861ac04...`) y de la lista de muestras (`9914f742...`), permite auditar que la evaluacion se ha hecho sobre exactamente los mismos datos entre versiones.
- Integracion en sistemas de vision embebida de bajo coste: al tratarse de la variante nano de YOLOv5 con cabeza P6, es adecuada para escenarios donde se requiere detectar objetos de distintos tamanos con un presupuesto de computo reducido, siempre que el destino sea el runtime de mobilint.
- Deteccion de objetos de gran tamano en imagenes de alta resolucion: la cabeza P6 anade un nivel de deteccion para objetos grandes, util en aplicaciones de vigilancia o analisis de imagenes aereas donde los objetos ocupan una fraccion significativa del frame.
- Referencia para comparativas de cuantizacion: el campo `retention_percent` permite comparar la perdida de precision de distintas variantes (baseline frente a otras) dentro del mismo esquema de evaluacion.
- Base para reentrenamiento o ajuste fino: al declararse como modelo base `Ultralytics/YOLOv5` con relacion `quantized`, puede servir como punto de partida documentado para quien necesite partir de un YOLOv5n6 ya validado en el toolchain de mobilint.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los del release check 1.5.1 (run `20261205T091459Z-de60ea0c`, toolchain `2ce0bc8a4676`) sobre COCO val2017 con 5000 muestras:

| Metrica | Valor |
|---|---|
| mAP50-95 (COCO bbox) | 0,35221 |
| Retencion de mAP50-95 | 98,13 % |
| Protocolo | `coco/coco-bbox-map@1` |
| Conjunto de evaluacion | `coco/val2017/all` (5000 muestras) |
| Esquema de inferencia | `all` |

No se han publicado en la informacion disponible resultados de mAP50, latencia, throughput ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto ocupa 5,53 MB en disco, pero no se declara el consumo de memoria del runtime.
- GPU recomendadas: no disponible. El modelo esta compilado para el acelerador Aries-RB de mobilint, no para GPU convencionales.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no disponible; el formato MXQv7 es propietario y no se indica que pueda ejecutarse en CUDA.
- Opciones de despliegue: runtime de mobilint para Aries-RB con los modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni ONNX Runtime, aunque el tag del repositorio incluye `onnx` como formato de origen.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/YOLOv5n6 (este) | no disponible | no aplica | mAP50-95 0,35221 en COCO val2017 | GPL-3.0 | Hugging Face, formato MXQv7 para Aries-RB |
| Ultralytics/YOLOv5 (modelo base) | no disponible en la informacion | no aplica | no disponible en la informacion | GPL-3.0 (segun el modelo base declarado) | Repositorio de Ultralytics en GitHub |
| Otras variantes YOLOv5 (s, m, l, x) | no disponible | no aplica | no disponible | GPL-3.0 | Repositorio de Ultralytics |

No se dispone de datos suficientes para comparar con alternativas de otra familia (por ejemplo, YOLOv8 o RT-DETR): no hay cifras de parametros, latencia ni precision en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia GPL-3.0 es copyleft: el uso comercial en productos distribuidos puede obligar a liberar el codigo derivado bajo la misma licencia; conviene revisar el cumplimiento antes de integrarlo en produccion.
- El artefacto esta en formato MXQv7, propietario de mobilint, y compilado para el hardware Aries-RB: no es directamente utilizable en GPU convencionales ni en frameworks estandar sin pasar por el toolchain del fabricante.
- No se publican datos de sesgos, dominios de aplicacion ni comportamiento fuera de COCO val2017; el rendimiento en otros dominios (imagenes medicas, aereas, nocturnas) es desconocido.
- El mAP50-95 de 0,35221 corresponde a la variante nano, la de menor capacidad de la familia; en escenarios con objetos pequenos o clases poco representadas en COCO la precision puede ser insuficiente.
- La variante P6 anade un nivel de deteccion para objetos grandes, pero no se documenta su comportamiento comparado con la variante P5 estandar.
- No se declara el esquema de cuantizacion (por ejemplo, INT8 simetrico o asimetrico) ni el impacto de la cuantizacion por capa, solo la retencion global del 98,13 % en mAP50-95.
- El repositorio tiene un tamano declarado de 0,0 GB y solo 2 descargas: no hay evidencia de uso en produccion ni de mantenimiento continuado.
- No se documentan limitaciones de contexto ni de idioma porque no aplican a un detector de objetos.
- El riesgo de alucinacion no aplica en el sentido de modelos generativos, pero si existe riesgo de falsos positivos y falsos negativos propios de cualquier detector, sin umbrales de confianza documentados en la ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/YOLOv5n6
- Repositorio de YOLOv5 (Ultralytics): https://github.com/ultralytics/yolov5
- Carpeta del artefacto en el archivo de modelos de mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/object_detection/YOLOv5n6
