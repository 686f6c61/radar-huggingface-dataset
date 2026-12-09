# dronefreak/co-deformable-detr-swin-t-3x-coco

## Resumen

Co-Deformable-DETR (Swin-T, 3x, COCO) es un checkpoint de deteccion de objetos derivado del metodo Co-DETR ("DETRs with Collaborative Hybrid Assignments Training"), presentado en ICCV 2023 por Zhuofan Zong, Guanglu Song y Yu Liu (SenseTime X-Lab). Este repositorio concreto es un espejo no oficial publicado por el usuario dronefreak, que aloja los mismos pesos que los autores distribuyeron originalmente via Google Drive, junto con el fichero de configuracion y una model card propia. El modelo combina un backbone Swin Transformer Tiny con un decodificador Deformable DETR y el esquema de entrenamiento colaborativo de Co-DETR.

El problema que resuelve es la convergencia lenta y la baja calidad de las consultas (queries) en los DETR clasicos. Co-DETR no propone una arquitectura nueva, sino una estrategia de entrenamiento: anade cabezas auxiliares con asignacion uno-a-muchos (una cabeza ATSS y una cabeza RoI estilo Faster R-CNN) en paralelo al matching hungaro uno-a-uno del decodificador DETR, y realimenta las propuestas positivas de esas cabezas como consultas extra. Las cabezas auxiliares solo se usan durante el entrenamiento; en inferencia el modelo es un Deformable DETR estandar.

El checkpoint esta entrenado sobre COCO 2017 con un schedule de 36 epocas (3x) y declara 54,1 box AP en COCO val2017. Es relevante para quien necesite un detector DETR de tamano contenido (unos 65,6 M de parametros en el fichero safetensors, 49,3 M segun la model card para inferencia) con backbone ligero y buen rendimiento en COCO, aunque su uso requiere el stack OpenMMLab 1.x y no es compatible con `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Deformable DETR con backbone Swin Transformer Tiny y entrenamiento Co-DETR (cabezas auxiliares ATSS y RoI solo en entrenamiento) |
| Parametros totales | 65.649.125 (segun safetensors); 49,3 M reportados por la model card para inferencia |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (no se documentan variantes cuantizadas) |
| Idiomas soportados | en (etiquetas de clases COCO en ingles) |
| Licencia | unknown (licencia de los pesos sin determinar segun la model card) |
| Formato de pesos | safetensors en el repo; checkpoint `.pth` para MMDetection; config `.py` |
| Framework | MMDetection 2.25.3, MMCV-full 1.5.0, PyTorch 1.11 |
| Dataset de entrenamiento | COCO 2017 (detection-datasets/coco) |
| Epocas de entrenamiento | 36 (schedule 3x) |
| Entrada | imagen RGB (deteccion 2D) |

## Arquitectura y entrenamiento

La arquitectura es un Deformable DETR: un backbone Swin Transformer Tiny extrae un piramide de caracteristicas multiescala, un encoder deformable con atencion dispersa sobre puntos de referencia las procesa y un decodificador DETR con consultas aprendidas produce las cajas y clases mediante matching hungaro uno-a-uno. La innovacion de Co-DETR no reside en el modelo desplegado sino en el procedimiento de entrenamiento: se acoplan cabezas auxiliares con asignacion uno-a-muchos (ATSS y una cabeza RoI tipo Faster R-CNN) que generan propuestas positivas densas; esas propuestas se incorporan como consultas adicionales al decodificador, lo que hace mas discriminativas las caracteristicas del encoder y acelera la convergencia. Las cabezas auxiliares se descartan en inferencia, de modo que el coste en produccion es el de un Deformable DETR con Swin-T.

El entrenamiento se realizo sobre COCO 2017 con un schedule de 36 epocas (3x). La model card no detalla el numero de tokens ni la composicion exacta del dataset mas alla de COCO, ni indica si hubo etapas de refinamiento posteriores. Tampoco se documentan innovaciones adicionales como decodificacion especulativa, atencion linear o tecnicas de destilacion. El checkpoint es un espejo del publicado por los autores; el espejo no aporta entrenamiento propio.

## Capacidades

- Deteccion de objetos 2D en imagenes: devuelve cajas delimitadoras con clase y puntuacion para las 80 categorias de COCO.
- Deteccion sobre video y webcam: el script `tools/inference.py` del fork acepta imagen, carpeta, video o camara y puede guardar JSON de resultados.
- Backbone Swin Transformer Tiny: representaciones jerarquicas multiescala adecuadas para objetos de distinto tamano.
- Entrenamiento Co-DETR: las cabezas auxiliares mejoran la calidad de las consultas, lo que se traduce en mejores detecciones finales con el mismo coste de inferencia.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente de vision.
- No tiene capacidades multilingues ni de generacion de texto; las etiquetas de clase estan en ingles.
- No dispone de modo thinking, vision-lenguaje, audio ni otras modalidades.

## Casos de uso

- Deteccion en flotas de vehiculos y dashcams: el modelo detecta peatones, vehiculos y senales de trafico en fotogramas de video; la model card incluye una demo con clips de dashcam, lo que confirma su idoneidad para este escenario.
- Anotacion asistida de datasets: generar preanotaciones COCO sobre imagenes nuevas para revision humana, reduciendo el coste de etiquetado en proyectos de vision.
- Vigilancia y analitica de video: deteccion de personas y objetos en secuencias grabadas o en directo mediante el script de inferencia con entrada de webcam.
- Control de calidad industrial: localizacion de defectos o piezas en imagenes de linea de produccion, siempre que las categorias se ajusten a las 80 clases de COCO o se reentrene el modelo.
- Analisis de imagenes de satelite o dron: deteccion de vehiculos, edificios o infraestructuras, aprovechando el backbone multiescala para objetos pequenos.
- Prototipado rapido de pipelines de deteccion: al ser un checkpoint COCO estandar en MMDetection, sirve como linea base para comparar con otros detectores o para inicializar un fine-tuning sobre un dataset propio.
- Investigacion en DETRs: punto de partida para estudiar el efecto de Co-DETR frente a Deformable DETR clasico con el mismo backbone y schedule.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo en la model-index de la model card (no verificados de forma independiente):

| Modelo | Dataset | Metrica | Valor |
|---|---|---|---|
| co_deformable_detr_swin_tiny_3x_coco | COCO 2017 val2017 | box AP | 54,1 |

No se han publicado en la informacion disponible resultados adicionales de benchmarks (por ejemplo, AP50, AP75, AP small/medium/large, ni comparaciones con otros detectores).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 49,3 M de parametros de inferencia y backbone Swin-T, el modelo es ligero y cabe holgadamente en GPUs de consumo, aunque el consumo exacto depende de la resolucion de entrada y del tamano de lote.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 8 GB de VRAM para inferencia a resoluciones estandar; una RTX 3060 o superior es suficiente para uso interactivo.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y equivalentes; no se documentan cifras medidas.
- Opciones de despliegue: MMDetection 2.25.3 con MMCV-full 1.5.0 y PyTorch 1.11, mediante el fork `dronefreak/Co-DETR` y su script `tools/inference.py`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Backbone | Contexto/entrada | COCO box AP | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Co-Deformable-DETR Swin-T 3x (este) | 65,6 M (safetensors) / 49,3 M inferencia | Swin Transformer Tiny | imagen 2D | 54,1 (declarado) | unknown | Hugging Face (espejo) |
| Deformable DETR con Swin-T | no disponible | Swin Transformer Tiny | imagen 2D | no disponible en la informacion | no disponible | MMDetection |
| DETR con ResNet-50 | no disponible | ResNet-50 | imagen 2D | no disponible en la informacion | no disponible | MMDetection / transformers |
| Co-DETR con ViT-L | no disponible | ViT-L | imagen 2D | no disponible en la informacion | no disponible | Hugging Face (publicado por los autores) |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas; los valores de los modelos comparados no estan publicados en esta ficha.

## Limitaciones y advertencias

- Licencia de los pesos sin determinar ("unknown"): no hay garantia de uso comercial y conviene contactar con los autores originales antes de desplegarlo en produccion.
- Es un espejo no oficial: el mantenimiento, la integridad de los pesos y las actualizaciones dependen de un tercero, no de SenseTime X-Lab.
- Solo detecta las 80 clases de COCO; no reconoce categorias fuera de ese vocabulario sin reentrenamiento.
- Etiquetas en ingles: no hay soporte multilingue en las clases ni en la salida.
- Requiere el stack OpenMMLab 1.x (MMDetection 2.25.3, MMCV-full 1.5.0, PyTorch 1.11), lo que dificulta la integracion en entornos modernos y no funciona con `transformers`.
- Riesgo de falsos positivos y negativos en escenas con oclusiones, objetos muy pequenos o condiciones de iluminacion adversas, comun en detectores COCO.
- No es un modelo generativo: no hay riesgo de alucinacion textual, pero si de detecciones espurias con alta puntuacion.
- El rendimiento declarado (54,1 box AP) no esta verificado de forma independiente.
- No se documentan sesgos especificos, aunque al entrenarse sobre COCO puede heredar los sesgos de representacion de ese dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/co-deformable-detr-swin-t-3x-coco
- Paper Co-DETR (ICCV 2023): https://arxiv.org/abs/2211.12860
- Paper DETR (referencia): https://arxiv.org/abs/1405.0312
- Repositorio oficial de Co-DETR: https://github.com/Sense-X/Co-DETR
- Fork mantenido por el autor del espejo: https://github.com/dronefreak/Co-DETR
- MMDetection 2.x: https://github.com/open-mmlab/mmdetection/tree/2.x
- Dataset COCO: https://huggingface.co/datasets/detection-datasets/coco
