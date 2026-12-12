# gatheluck/dinov3-vitb16-coco2017-linear-probe

## Resumen

DINOv3 ViT-B/16 frozen-feature probes for COCO 2017 es un conjunto de tres cabezales de detección de objetos entrenados sobre características congeladas del codificador DINOv3 ViT-B/16 de Meta. Lo publica el usuario gatheluck como parte del proyecto *Revisiting Vision Model Baselines in the Deep Learning Era*, cuyo objetivo es ofrecer líneas base reproducibles y homogéneas para comparar modelos de visión en la era del deep learning. No se trata de un modelo generativo ni de un detector autónomo: son los pesos entrenables de un detector que consume los tokens de parche del encoder congelado.

El detector combina la rejilla final de tokens de parche con una feature pyramid aprendida, una region proposal network y cabezales ROI, y alcanza un bbox AP de 33,84 ± 0,09 sobre COCO 2017 promediando tres semillas (33,73, 33,85 y 33,92). Su relevancia es metodológica: permite evaluar el encoder DINOv3 ViT-B/16 en detección sin reentrenar el backbone, aislando la calidad de las representaciones congeladas.

El repositorio pesa unos 0,2 GB e incluye únicamente los parámetros de la tarea, la configuración y la documentación; el encoder debe descargarse por separado desde el checkpoint oficial de Facebook. La licencia es la DINOv3, distinta de las licencias permisivas habituales, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector sobre encoder ViT-B/16 congelado (DINOv3) con feature pyramid aprendida, region proposal network y cabezales ROI |
| Parametros totales | no disponible (solo se publican los pesos de la tarea; el backbone se obtiene aparte) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen, no texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | DINOv3 (license_name: dinov3) |
| Formato de pesos | safetensors (tres ficheros: seed-0, seed-1, seed-2) |

## Arquitectura y entrenamiento

El sistema es un detector de dos etapas construido sobre las características congeladas de DINOv3 ViT-B/16. La entrada se procesa con el encoder oficial preentrenado (facebook/dinov3-vitb16-pretrain-lvd1689m, preentrenado con LVD-1689M), y sobre la rejilla final de tokens de parche se aprende una feature pyramid, seguida de una region proposal network y cabezales ROI para clasificación y regresión de cajas. Solo los parámetros de estas etapas de detección son entrenables; el backbone permanece congelado, de modo que el experimento mide la transferibilidad de las representaciones de DINOv3.

El entrenamiento se realiza sobre COCO 2017, con los identificadores de categoría y anotaciones oficiales del dataset. Se entrenaron tres semillas independientes para estimar la varianza del resultado, y el AP reportado (33,84 ± 0,09) corresponde a las ejecuciones originales. Los tres ficheros exportados se validaron contra los checkpoints de origen en tres imágenes reales de evaluación, comprobando claves y formas contra task_config.json. No se documentan en la información disponible detalles sobre número de iteraciones, aumentos de datos, función de pérdida exacta ni estrategia de optimización.

## Capacidades

- Detección de objetos en imágenes sobre las 80 categorías de COCO 2017, mediante cajas delimitadoras.
- Extracción de características visuales a través del backbone DINOv3 ViT-B/16 congelado, reutilizable para otras tareas de visión.
- Evaluación de líneas base: permite medir el rendimiento de representaciones congeladas en detección con un protocolo reproducible.
- Reproducibilidad estadística: tres semillas publicadas con pesos independientes para estimar la variabilidad del entrenamiento.
- No soporta tool calling, function calling, agentes ni razonamiento multi-turno.
- No tiene capacidades multilingües ni de generación de texto.
- No incorpora modo thinking, visión generativa, audio ni otras modalidades.

## Casos de uso

- Evaluación comparativa de encoders: usar el detector como sonda congelada para comparar DINOv3 ViT-B/16 con otros backbones bajo un protocolo idéntico, cargando cada semilla y midiendo bbox AP sobre el split de validación de COCO.
- Investigación en transferencia visual: analizar cuánta calidad de detección se conserva sin ajustar el backbone, útil para decidir si merece la pena el fine-tuning completo en un proyecto.
- Línea base en publicaciones: citar el resultado de 33,84 ± 0,09 como referencia reproducible en artículos que propongan nuevos detectores o nuevas estrategias de preentrenamiento.
- Prototipado rápido de detección: montar un pipeline de detección sobre imágenes propias reutilizando el encoder oficial y los pesos de una semilla, sin entrenar desde cero.
- Estudio de estabilidad del entrenamiento: comparar las salidas de las tres semillas sobre el mismo conjunto de imágenes para cuantificar la variabilidad entre ejecuciones.
- Docencia y formación: ilustrar el paradigma de frozen-feature probing en detección de objetos con un ejemplo completo, pesos incluidos y configuración de la tarea disponible.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| bbox AP (media de 3 semillas) | 33,84 ± 0,09 |
| bbox AP semilla 0 | 33,73 |
| bbox AP semilla 1 | 33,85 |
| bbox AP semilla 2 | 33,92 |

Los resultados corresponden a COCO 2017 y a las ejecuciones originales del proyecto. No se han publicado en la información disponible resultados de otras métricas (AP50, AP75, AP por tamaño de objeto) ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio de pesos ocupa 0,2 GB, pero hay que sumar el encoder DINOv3 ViT-B/16 descargado aparte, cuyo consumo depende de la resolución de entrada y del tamaño de lote.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del backbone (ViT-B/16), es razonable esperar que quepa en GPUs de consumo, aunque no se confirma con datos del autor.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; requiere verificar el consumo del encoder completo.
- Opciones de despliegue: no se documentan en la model card; al ser un detector de dos etapas con pesos safetensors, requiere reconstruir la arquitectura de evaluación descrita en task_config.json y cargar los pesos en los parámetros correspondientes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/dinov3-vitb16-coco2017-linear-probe | no disponible (backbone ViT-B/16 aparte) | no aplica | bbox AP 33,84 ± 0,09 en COCO 2017 | DINOv3 | Hugging Face |
| facebook/dinov3-vitb16-pretrain-lvd1689m | no disponible en la información | no aplica | no disponible | DINOv3 | Hugging Face |
| Otras sondas del proyecto Vision Model Baselines | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos numéricos de modelos alternativos comparables bajo el mismo protocolo.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere descargar el encoder DINOv3 ViT-B/16 por separado y reconstruir la arquitectura de evaluación según task_config.json.
- Solo detecta las 80 categorías de COCO 2017; no generaliza a categorías fuera de ese conjunto sin reentrenamiento.
- El backbone está congelado, lo que limita el techo de rendimiento frente a detectores con fine-tuning completo.
- No procesa texto ni mantiene conversaciones; no es adecuado para tareas de lenguaje, agentes o tool calling.
- Riesgo de sesgos heredados del dataset COCO 2017 y del preentrenamiento LVD-1689M, no cuantificado en la información disponible.
- Riesgo de falsos positivos y falsos negativos inherente a un AP moderado (33,84), insuficiente para aplicaciones de alta exigencia sin validación adicional.
- La licencia DINOv3 no es permisiva por defecto; es imprescindible revisar LICENSE y NOTICE antes de cualquier uso comercial.
- El repositorio solo incluye parámetros de la tarea y documentación; no contiene el encoder ni el dataset.
- No se documentan límites de resolución de entrada, comportamiento con imágenes fuera de distribución ni robustez ante dominios distintos de COCO.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/dinov3-vitb16-coco2017-linear-probe
- Encoder base: https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m
- Checkpoint concreto del encoder: https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m/tree/5931719e67bbdb9737e363e781fb0c67687896bc
- Recursos del proyecto y paper: https://gatheluck.github.io/VisionModelBaselines/
- Dataset COCO 2017: https://cocodataset.org/
- Licencia DINOv3: LICENSE (incluida en el repositorio)
- Atribución: NOTICE (incluida en el repositorio)
- Configuración de la tarea: task_config.json (incluida en el repositorio)
