# gatheluck/vjepa21-vitg-coco2017-attentive-probe-rank0

## Resumen

V-JEPA 2.1 ViT-g/16 con sondas atencionales (attentive probes) para deteccion de objetos sobre COCO 2017 es un conjunto de pesos de cabecera de deteccion entrenados sobre un codificador V-JEPA 2.1 ViT-g/16 congelado. Lo publica el equipo Vision Model Baselines de gatheluck dentro de una coleccion de baselines de modelos de vision, y su proposito es servir como referencia reproducible para evaluar la calidad de las representaciones aprendidas por el codificador V-JEPA 2.1 en una tarea densa de deteccion, sin reentrenar el backbone.

El repositorio no contiene un modelo generativo ni un detector autonomo: incluye unicamente los parametros entrenados de la sonda (feature pyramid, region proposal network y cabezas de region of interest, mas un adaptador espacial), guardados por el rango 0 de un entrenamiento de ocho procesos durante 12 epocas. Para usarlo hay que cargar por separado el codificador V-JEPA 2.1 congelado desde los checkpoints oficiales de facebookresearch.

Es relevante porque aporta metricas Box AP originales por semilla (35,45, 35,98 y 35,53) sobre un protocolo estandar (IoU 0,50 a 0,95), lo que permite comparar de forma controlada la utilidad de las representaciones de V-JEPA 2.1 frente a otros backbones de vision. El repo pesa 0,2 GB, se distribuye con licencia MIT para los parametros de la cabecera y esta etiquetado como `vision-model-baselines` y `object-detection`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador V-JEPA 2.1 ViT-g/16 congelado + sonda atencional de deteccion (feature pyramid, region proposal network, cabezas ROI y adaptador espacial) |
| Parametros totales | no disponible (solo se distribuyen los parametros de la sonda; el codificador se carga aparte) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no disponible (modelo de vision; no procesa texto) |
| Licencia | MIT para los parametros de la cabecera y la documentacion; los materiales upstream conservan sus propios terminos |
| Formato de pesos | safetensors (un fichero por semilla) mas `task_config.json` con hashes, claves entrenables y checksums |

## Arquitectura y entrenamiento

La arquitectura combina un codificador de video/imagen V-JEPA 2.1 con variante ViT-g/16, que se mantiene congelado, y una sonda atencional entrenable que actua como detector. La sonda incluye una feature pyramid sobre las representaciones del codificador, una region proposal network y cabezas de region of interest, ademas de un adaptador espacial entrenado que ajusta las caracteristicas antes de la deteccion. El entrenamiento de la sonda se realizo durante 12 epocas en un run de ocho procesos, y el repositorio guarda los parametros del rango 0.

No se detalla en la informacion disponible el numero de tokens ni la composicion exacta del dataset de entrenamiento mas alla de COCO 2017 para deteccion; tampoco se indica si hubo etapas de RLHF o DPO, algo que no aplica a este tipo de modelo. La innovacion metodologica es el uso de sondas atencionales sobre un backbone congelado, lo que permite medir la calidad de las representaciones de V-JEPA 2.1 con un coste de entrenamiento reducido y un protocolo reproducible. La verificacion de exportacion se hizo con tres imagenes reales por semilla y no repitio el benchmark completo; aun asi, las cajas, puntuaciones y etiquetas exportadas coincidieron con las originales en el mismo orden.

## Capacidades

- Deteccion de objetos sobre imagenes, con cajas, puntuaciones y etiquetas de clase, sobre el protocolo COCO 2017.
- Extraccion de caracteristicas visuales mediante el codificador V-JEPA 2.1 ViT-g/16 congelado, reutilizable en otras tareas con sondas propias.
- Localizacion densa gracias a la feature pyramid y a la region proposal network integradas en la sonda.
- Clasificacion y refinamiento de regiones mediante las cabezas de region of interest.
- Adaptacion espacial de las caracteristicas del codificador mediante el adaptador entrenado.
- Reproducibilidad por semilla: se publican tres sondas independientes (semillas 0, 1 y 2) con sus metricas.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues; es exclusivamente un modelo de vision para deteccion.

## Casos de uso

- Evaluacion de backbones de vision: la sonda sirve para medir de forma controlada la calidad de las representaciones de V-JEPA 2.1 ViT-g/16 en deteccion, comparando Box AP con otras sondas sobre el mismo protocolo COCO.
- Baseline en investigacion de representaciones: al mantener el codificador congelado, permite aislar el efecto de la cabecera y del adaptador espacial en el rendimiento final.
- Prototipado de deteccion en pipelines de vision: se puede integrar como detector de referencia en entornos de investigacion donde ya se dispone del codificador V-JEPA 2.1 y se quiere validar una idea rapidamente.
- Reproduccion de experimentos: las tres semillas publicadas y el `task_config.json` con checksums permiten replicar resultados y verificar la integridad de los pesos.
- Analisis de robustez por semilla: la variacion de Box AP entre semillas (35,45 a 35,98) facilita estudiar la estabilidad del entrenamiento de sondas.
- Docencia y formacion: es un ejemplo compacto (0,2 GB) de como entrenar cabeceras de deteccion sobre un backbone congelado con un coste de computo moderado.
- Comparacion de adaptadores: el adaptador espacial entrenado permite evaluar su aportacion frente a sondas sin adaptador en el mismo esquema.

## Benchmarks y rendimiento

Resultados publicados por el autor (Box AP en escala 0-100, IoU 0,50 a 0,95, sobre COCO 2017):

| Semilla | Box AP |
|---|---:|
| 0 | 35,453709 |
| 1 | 35,975433 |
| 2 | 35,530132 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni metricas adicionales (por ejemplo, AP50, AP75 o AP por tamano de objeto).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el codificador ViT-g/16 congelado es el componente dominante y exige una GPU con memoria generosa, mientras que la sonda y el adaptador anaden una carga comparativamente pequena.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano del backbone ViT-g/16 se recomienda hardware de clase A100 o H100 para inferencia comoda.
- Ajuste en GPU de consumo: no confirmado; el codificador ViT-g/16 probablemente no cabe en GPUs de consumo de gama media sin tecnicas de particionado o precision reducida.
- Opciones de despliegue: carga directa con `safetensors.torch.load_file` y el codificador oficial de V-JEPA 2.1; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otras sondas de deteccion ni con otros backbones de vision, por lo que no es posible establecer una tabla comparativa fiable sin inventar datos.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargar por separado el codificador V-JEPA 2.1 congelado desde los checkpoints oficiales de facebookresearch.
- Solo se distribuyen los parametros de la sonda y la documentacion; el codificador, las imagenes y las anotaciones quedan excluidos del repositorio.
- La licencia MIT cubre unicamente los parametros de la cabecera y la documentacion; los materiales upstream se rigen por sus propios terminos (ver NOTICE).
- Entrenado exclusivamente para deteccion de objetos en COCO 2017; no se documenta su comportamiento en otros dominios o datasets.
- Riesgo de sesgos heredados de COCO 2017 y del codificador V-JEPA 2.1, no cuantificado en la informacion disponible.
- La verificacion de exportacion se limito a tres imagenes reales por semilla y no repitio el benchmark completo, por lo que la validacion es parcial.
- No hay datos publicados sobre cuantizacion, latencia, throughput ni requisitos minimos de hardware.
- No dispone de capacidades de texto, tool calling, agentes ni multilingues; su uso en produccion queda restringido a tareas de vision.
- Al ser una sonda sobre un backbone congelado, su rendimiento esta acotado por la calidad de las representaciones de V-JEPA 2.1 ViT-g/16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/vjepa21-vitg-coco2017-attentive-probe-rank0
- Codificador V-JEPA 2.1 (checkpoints preentrenados): https://github.com/facebookresearch/vjepa2/tree/204698b45b3712590f06245fbfba32d3be539812#v-jepa-21-pretrained-checkpoints
- Pagina del proyecto Vision Model Baselines: https://gatheluck.github.io/VisionModelBaselines/
- Configuracion de la tarea (`task_config.json`): https://huggingface.co/gatheluck/vjepa21-vitg-coco2017-attentive-probe-rank0/blob/main/task_config.json
- Licencia MIT: https://huggingface.co/gatheluck/vjepa21-vitg-coco2017-attentive-probe-rank0/blob/main/LICENSE
- Aviso legal del repositorio (NOTICE): https://huggingface.co/gatheluck/vjepa21-vitg-coco2017-attentive-probe-rank0/blob/main/NOTICE
