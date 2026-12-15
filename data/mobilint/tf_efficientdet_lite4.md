# mobilint/tf_efficientdet_lite4

## Resumen

`mobilint/tf_efficientdet_lite4` es una exportación del detector de objetos EfficientDet-Lite4 de Google (familia EfficientDet-Lite, orientada a dispositivos con recursos limitados) publicada por Mobilint en su formato propietario MXQv7, pensado para ejecutarse sobre su acelerador neuronal Aries-RB. El modelo original se distribuye a través del repositorio `rwightman/efficientdet-pytorch` y esta ficha corresponde a una compilación verificada mediante el "release check" 1.5.1 de la herramienta de Mobilint, no a un modelo entrenado desde cero por el autor de la ficha.

La relevancia de esta publicación es de tipo operativo: proporciona un artefacto binario de 30,86 MB con hash SHA-256 verificable, modos de compilación soportados (`single`, `multi`, `global4`, `global8`) y una métrica de precisión reproducible sobre COCO val2017 (mAP@[0.50:0.95] de 0,44063 con 5000 muestras). No es un modelo de lenguaje: es un detector de bounding boxes sin capacidades generativas ni de razonamiento, por lo que las secciones de esta ficha se adaptan a esa naturaleza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientDet-Lite4 (detector de objetos de una etapa con feature pyramid network y compound scaling; backbone EfficientNet-Lite) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (el artefacto se distribuye en formato MXQv7; se desconoce la precision interna de los pesos) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint para Aries-RB); el modelo original de referencia se distribuye en PyTorch/ONNX |
| Tamano del artefacto | 30.857.708 bytes (30,86 MB) |
| SHA-256 | `6adf65002825b8e684249ec14a5c00b5c1e88883a735e7e41bc9e3ea77510ab2` |
| Modos de compilacion soportados | `single`, `multi`, `global4`, `global8` |
| Esquema de inferencia | `all` |

## Arquitectura y entrenamiento

EfficientDet-Lite4 es un detector de objetos de una sola etapa que combina un backbone EfficientNet-Lite con una red piramidal de características (BiFPN) y cabezas de clasificación y regresión de cajas. La variante "Lite" sustituye operaciones costosas (como las convoluciones separables con activaciones swish) por alternativas más eficientes (ReLU6) para reducir latencia en dispositivos de borde. El sufijo "4" indica el nivel de escalado compuesto de la familia EfficientDet-Lite, que aumenta resolución de entrada, profundidad y anchura respecto a las variantes Lite0 a Lite3.

No se dispone de información sobre el proceso de entrenamiento en esta publicación: no se indican número de tokens ni de imágenes, composición del dataset, técnicas de aumento de datos ni si hubo ajuste fino posterior. El modelo original procede del repositorio `rwightman/efficientdet-pytorch`, que a su vez implementa la arquitectura EfficientDet de Google Research; el artefacto aquí publicado es una compilación de ese modelo para el hardware Aries-RB de Mobilint, verificada con la herramienta de release check 1.5.1 (run `20261205T102253Z-db238481`, toolchain `2ce0bc8a4676`).

## Capacidades

- Detección de objetos en imágenes: devuelve cajas delimitadoras con clase y puntuación de confianza para las 80 clases del conjunto COCO.
- Procesamiento de imagen individual o por lotes, según el modo de compilación seleccionado (`single`, `multi`, `global4`, `global8`).
- Ejecución sobre el acelerador Aries-RB de Mobilint mediante el formato MXQv7.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión generativa.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües: no procesa lenguaje natural.
- No dispone de modo "thinking", audio ni otras modalidades.

## Casos de uso

- Detección de objetos en dispositivos de borde: el modelo está compilado para el acelerador Aries-RB y ocupa 30,86 MB, lo que permite desplegarlo en equipos con memoria y cómputo restringidos para tareas de visión en tiempo real (por ejemplo, conteo de personas o vehículos en cámaras locales).
- Automatización de inventario y control de stock: detección de productos en estanterías o cintas transportadoras usando las 80 clases COCO como base o tras un ajuste fino sobre dominios específicos.
- Sistemas de videovigilancia con procesamiento local: análisis de flujos de vídeo en el propio dispositivo sin enviar imágenes a la nube, aprovechando la inferencia en el acelerador Aries-RB.
- Asistencia a la conducción o robótica móvil: detección de peatones, vehículos y señales de tráfico (clases presentes en COCO) como componente de percepción en robots o vehículos autónomos de baja velocidad.
- Análisis de imágenes industriales: localización de defectos o piezas en líneas de producción cuando se reentrena el detector sobre un dataset propio.
- Verificación de pipelines de visión: el artefacto incluye hash SHA-256 y métricas reproducibles (mAP 0,44063 sobre COCO val2017 con 5000 muestras), lo que permite usarlo como referencia de regresión al actualizar toolchains o compiladores.
- Aplicaciones de realidad aumentada: superposición de etiquetas o elementos gráficos sobre objetos detectados en la escena captada por la cámara.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras | Protocolo |
|---|---|---|---|---|
| mAP@[0.50:0.95] | 0,44063 | COCO val2017 | 5000 | `coco/coco-bbox-map@1` |
| Retencion de mAP@[0.50:0.95] | 99,6946 % | COCO val2017 | 5000 | respecto al modelo de referencia |

Los datos provienen del release check 1.5.1 (run `20261205T102253Z-db238481`, toolchain `2ce0bc8a4676`). No se han publicado en la información disponible resultados de otros benchmarks (mAP@0.50, latencia, throughput) ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto MXQv7 está pensado para el acelerador Aries-RB de Mobilint, no para GPU convencional; el tamaño del fichero (30,86 MB) da una cota inferior de memoria, pero se desconoce el consumo real en ejecución.
- GPU recomendadas: no aplica en el formato MXQv7; requiere hardware Aries-RB. Para ejecutar el modelo original de `rwightman/efficientdet-pytorch` en GPU convencional sería necesario usar la versión PyTorch/ONNX de referencia, no este artefacto.
- Compatibilidad con GPU de consumo: no disponible para el formato MXQv7. El modelo original EfficientDet-Lite4 es lo suficientemente pequeño para ejecutarse en GPU de consumo (por ejemplo, RTX 3060 o superiores) en su versión PyTorch/ONNX, pero no se proporcionan cifras concretas en la información disponible.
- Opciones de despliegue: el artefacto está destinado al runtime de Mobilint para Aries-RB. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no aplicables aquí). Para el modelo original se podría usar ONNX Runtime o PyTorch, pero no se documenta en esta ficha.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP@[0.50:0.95] COCO | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| tf_efficientdet_lite4 (esta ficha) | no disponible | no aplica | 0,44063 (val2017, 5000 muestras) | Apache 2.0 | MXQv7 para Aries-RB |
| EfficientDet-Lite4 original (rwightman/efficientdet-pytorch) | no disponible | no aplica | no disponible en esta ficha | Apache 2.0 | PyTorch |
| Otras variantes EfficientDet-Lite (Lite0 a Lite3) | no disponible | no aplica | no disponible en esta ficha | Apache 2.0 | PyTorch / ONNX |
| YOLO (familia Ultralytics) | no disponible | no aplica | no disponible en esta ficha | AGPL-3.0 / comercial | PyTorch / ONNX |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa rigurosa con alternativas; la tabla recoge únicamente los datos confirmados.

## Limitaciones y advertencias

- El artefacto está compilado exclusivamente para el acelerador Aries-RB de Mobilint en formato MXQv7; no es portable a GPU, CPU u otros aceleradores sin recompilación.
- La licencia Apache 2.0 permite uso comercial, pero el formato MXQv7 y el runtime asociado pueden estar sujetos a condiciones adicionales de Mobilint no detalladas en la model card.
- El modelo está entrenado sobre COCO (80 clases); su precisión fuera de ese dominio (clases no presentes, imágenes médicas, satelitales, etc.) no está garantizada y requeriría ajuste fino.
- Riesgo de falsos positivos y negativos en escenas con oclusiones, objetos pequeños o condiciones de iluminación adversas, inherente a los detectores de una etapa.
- No se documentan sesgos específicos del modelo; al estar entrenado sobre COCO, hereda los sesgos de representación de ese conjunto (predominio de escenas cotidianas occidentales, clases desbalanceadas).
- No se proporcionan métricas de latencia ni de consumo energético, por lo que no se puede evaluar su idoneidad en tiempo real sin medir en el hardware objetivo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un uso muy limitado o reciente; conviene verificar la estabilidad del runtime y del toolchain antes de adoptarlo en producción.
- La fecha de creación indicada (2026-12-15) es posterior a la fecha habitual de publicación de este tipo de artefactos; se recomienda confirmar la vigencia del release check y del toolchain `2ce0bc8a4676`.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/tf_efficientdet_lite4
- Repositorio del modelo original: https://github.com/rwightman/efficientdet-pytorch.git
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/object_detection/tf_efficientdet_lite4
