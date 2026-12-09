# dronefreak/co-deformable-detr-swin-l-900q-3x-coco

## Resumen

Co-Deformable-DETR (Swin-L, 900 queries, 3x sobre COCO) es un checkpoint de deteccion de objetos basado en el esquema de entrenamiento Co-DETR ("DETRs with Collaborative Hybrid Assignments Training"), publicado en ICCV 2023 por Zhuofan Zong, Guanglu Song y Yu Liu (SenseTime X-Lab). No introduce una arquitectura nueva: combina un backbone Swin Transformer Large con un decoder Deformable-DETR y anade cabezas auxiliares de asignacion uno-a-muchos (ATSS y RoI estilo Faster R-CNN) que alimentan propuestas positivas adicionales al decoder como queries extra. El resultado es un detector de una sola etapa que alcanza 58,5 box AP en COCO val2017 con un schedule de 36 epocas (3x).

Este repositorio concreto es un espejo no oficial subido por el usuario dronefreak, que aloja los mismos pesos publicados por los autores originales en Google Drive junto con el fichero de configuracion. El motivo declarado es la reproducibilidad: acceso versionado por fichero, checksum explicito y descarga automatizable mediante la CLI de Hugging Face, algo imposible con una carpeta compartida de Drive. Los pesos no se han reentrenado ni modificado.

El modelo tiene 236 millones de parametros totales en safetensors (219,3 M en inferencia segun la model card) y esta pensado exclusivamente para deteccion de objetos en imagenes, no para generacion de texto. Requiere el stack OpenMMLab 1.x (MMDetection 2.25.3, MMCV-full 1.5.0, PyTorch 1.11) y el codigo del proyecto Co-DETR; no funciona con `transformers`. Su relevancia practica es servir como referencia de alto rendimiento en deteccion sobre COCO y como base para fine-tuning en dominios especificos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Co-DETR: backbone Swin Transformer Large + decoder Deformable-DETR con cabezas auxiliares ATSS y RoI |
| Parametros totales | 236.064.917 (safetensors); 219,3 M en inferencia segun la model card |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada tipica de COCO, 1333 px lado corto en evaluacion) |
| Tipos de cuantizacion | no disponible (no se documentan variantes cuantizadas) |
| Idiomas soportados | en (etiquetas de clase COCO en ingles) |
| Licencia | unknown (los autores no han determinado la licencia de los pesos) |
| Formato de pesos | `.pth` (PyTorch) + fichero de configuracion `.py` de MMDetection; safetensors listado en los tags del repo |

## Arquitectura y entrenamiento

El modelo sigue el esquema Co-DETR: un backbone Swin-L extrae caracteristicas multiescala, un encoder Deformable-DETR las procesa y un decoder con 900 queries realiza matching hungaro uno-a-uno. Durante el entrenamiento se anaden cabezas auxiliares con asignacion uno-a-muchos (ATSS y una cabeza RoI tipo Faster R-CNN) cuyas propuestas positivas se inyectan como queries adicionales en el decoder, lo que hace mas discriminativas las caracteristicas del encoder y acelera la convergencia. En inferencia solo se usa el decoder principal con las 900 queries, de ahi la diferencia entre parametros totales y parametros efectivos de inferencia.

El entrenamiento se realizo sobre COCO con un schedule de 36 epocas (3x) y aumentacion estandar del ecosistema MMDetection. No se documentan en la informacion disponible el numero exacto de tokens equivalentes, la composicion detallada del dataset mas alla de COCO, ni si hubo etapas de RLHF/DPO (no aplicables a deteccion). La innovacion tecnica destacable es precisamente el esquema de asignacion colaborativa, no cambios en el mecanismo de atencion ni decodificacion especulativa.

## Capacidades

- Deteccion de objetos en imagenes con 80 clases del dataset COCO (persona, vehiculo, animal, mobiliario, etc.).
- Prediccion de cajas delimitadoras con coordenadas y puntuacion de confianza por instancia.
- Procesamiento de imagenes individuales, carpetas de imagenes, video y webcam mediante `tools/inference.py` del fork mantenido.
- Exportacion de resultados en JSON (`--save-json`) compatible con el formato de evaluacion COCO.
- Deteccion en escenas con multiples objetos y oclusiones parciales gracias a las 900 queries del decoder.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- Capacidades multilingues limitadas a las etiquetas de clase en ingles; no procesa texto libre.
- No dispone de modo thinking, vision-lenguaje, audio ni otras modalidades.

## Casos de uso

- **Analisis de trafico y dashcams**: el checkpoint se ha validado con clips de dashcam (ver banner de demo del repo); detecta vehiculos, peatones y senalizacion en video a resolucion COCO, adecuado para prototipos de sistemas ADAS o analitica de flotas.
- **Vigilancia y conteo de personas**: con 58,5 AP en COCO, es viable para contar ocupantes en espacios controlados y generar alertas de aforo, siempre con revision humana por las limitaciones de licencia.
- **Moderacion de contenido visual**: deteccion de objetos y personas en imagenes subidas por usuarios para pipelines de revision automatica, usando la salida JSON para integrarse con sistemas de colas.
- **Anotacion asistida (pre-labeling)**: generar preanotaciones COCO con `--save-json` y corregirlas manualmente, reduciendo el coste de construir datasets propios antes de un fine-tuning.
- **Inspeccion industrial y retail**: deteccion de productos, estanterias o defectos visibles en imagenes de camara fija, aprovechando la capacidad del backbone Swin-L para texturas finas.
- **Investigacion en deteccion**: servir como baseline fuerte de Co-DETR con Swin-L para comparar variantes, reproducir resultados del paper o estudiar el efecto de las cabezas auxiliares.
- **Fine-tuning de dominio**: inicializar un detector para clases custom (medicina, agricultura, satelite) partiendo de pesos COCO, con la ventaja de que el codigo y la configuracion estan incluidos en el repo.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo en el model-index (no verificados, `verified: false`):

| Benchmark | Metrica | Valor |
|---|---|---|
| COCO 2017 val (val2017) | box AP | 58,5 |

No se han publicado en la informacion disponible resultados de otros benchmarks (por ejemplo, AP50, AP75, AP small/medium/large) ni comparaciones oficiales con otros detectores dentro de este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 219,3 M de parametros en fp32 el peso ocupa aproximadamente 0,9 GB, y el consumo real depende de la resolucion de entrada y del batch (se recomienda reservar 4-8 GB en GPU para imagenes a 1333 px).
- GPU recomendadas: A100, H100 o RTX 4090 para throughput alto; RTX 3090/4080 y superiores son suficientes para inferencia interactiva.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM en fp32 para imagenes individuales; con AMP (fp16) el margen es mayor.
- Opciones de despliegue: el stack nativo es MMDetection 2.25.3 + MMCV-full 1.5.0 + PyTorch 1.11 (entorno `codetr` del fork). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | COCO box AP | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Co-Deformable-DETR Swin-L 900q 3x (este) | 236 M totales / 219,3 M inferencia | Imagen, 1333 px lado corto | 58,5 (declarado) | unknown | Hugging Face (espejo) |
| Co-DETR ViT-L (autores originales) | no disponible en la informacion | Imagen | no disponible en la informacion | no disponible | Hugging Face oficial |
| Deformable-DETR Swin-L | no disponible en la informacion | Imagen | no disponible en la informacion | no disponible | Repos oficiales |
| DINO-DETR Swin-L | no disponible en la informacion | Imagen | no disponible en la informacion | no disponible | Repos oficiales |

No se dispone de datos suficientes en la informacion proporcionada para completar una comparativa numerica rigurosa con alternativas; los valores de los modelos comparados figuran como no disponibles.

## Limitaciones y advertencias

- **Licencia indeterminada**: la licencia de los pesos es `unknown`; no hay autorizacion explicita para uso comercial. Cualquier despliegue en produccion requiere aclarar la licencia con los autores originales.
- **Espejo no oficial**: el repositorio lo mantiene un tercero (dronefreak), no SenseTime; puede desaparecer o quedar desactualizado. La fuente canonica son los autores y el repositorio `Sense-X/Co-DETR`.
- **Dependencia de codigo externo**: no es un modelo de `transformers`; requiere MMDetection 2.25.3, MMCV-full 1.5.0 y PyTorch 1.11, lo que complica la integracion en stacks modernos y el mantenimiento a largo plazo.
- **Solo 80 clases COCO**: no detecta categorias fuera del dataset; para dominios especificos hace falta fine-tuning.
- **Sesgos del dataset**: COCO presenta desequilibrios de representacion por genero, etnia, geografia y contexto; el modelo puede rendir peor en escenas no occidentales o con objetos poco frecuentes.
- **Riesgo de falsos positivos y negativos**: como todo detector, puede confundir clases similares y fallar en objetos muy pequenos, ocluidos o con poca luz; no debe usarse como unica fuente en decisiones criticas.
- **Idioma**: solo etiquetas en ingles; no procesa texto ni instrucciones en castellano.
- **Sin garantias de verificacion**: el resultado de 58,5 AP esta declarado por el autor con `verified: false` y no se ha reproducido de forma independiente en este repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/co-deformable-detr-swin-l-900q-3x-coco
- Paper Co-DETR (ICCV 2023): https://arxiv.org/abs/2211.12860
- Paper COCO (arXiv:1405.0312): https://arxiv.org/abs/1405.0312
- Repositorio oficial de los autores: https://github.com/Sense-X/Co-DETR
- Fork mantenido con entorno y script de inferencia: https://github.com/dronefreak/Co-DETR
- MMDetection 2.x: https://github.com/open-mmlab/mmdetection/tree/2.x
- Dataset COCO en Hugging Face: https://huggingface.co/datasets/detection-datasets/coco
