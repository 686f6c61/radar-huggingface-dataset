# dronefreak/cmx-mit-b2-nyuv2

## Resumen

CMX (Cross-Modal Fusion) es un modelo de segmentación semántica multimodal diseñado para entradas RGB-X, donde X puede ser profundidad (RGB-D), térmico (RGB-T), LiDAR o eventos. Este checkpoint concreto es la variante que combina la arquitectura SegFormer con el backbone MiT-B2 y ha sido entrenada sobre el dataset NYUv2 para segmentación RGB-D en interiores. Lo desarrollan Jiaming Zhang, Huayao Liu, Kailun Yang, Xinxin Hu, Ruiping Liu y Rainer Stiefelhagen (KIT), y se publicó originalmente en IEEE Transactions on Intelligent Transportation Systems en 2023. El repositorio que nos ocupa es un espejo no oficial creado por el usuario `dronefreak` que redistribuye los pesos oficiales sin modificarlos, añadiendo una copia en `model.safetensors` y un `config.json` con metadatos.

El modelo resuelve el problema de la segmentación densa de escenas cuando se dispone de una segunda modalidad además del RGB (en este caso, profundidad codificada como HHA). Frente a un SegFormer RGB puro, CMX añade módulos de rectificación y fusión cross-modal que alinean y combinan las características de ambas ramas antes de la decodificación. Con 66,6 millones de parámetros y un peso de repositorio de 1,1 GB, es un modelo compacto pensado para inferencia en tiempo real o casi real en robótica, conducción autónoma y análisis de escenas interiores. Su relevancia actual radica en que ofrece un punto de partida reproducible y con licencia MIT para pipelines de segmentación multimodal, aunque su alcance está acotado al dominio y dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CMX sobre SegFormer (encoder dual MiT-B2 + modulos de fusion cross-modal) |
| Parametros totales | 66.586.544 (66,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en FP32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`NYUDV2_CMX+Segformer-B2.pth`) |

## Arquitectura y entrenamiento

CMX sigue un esquema de dos ramas encoder basadas en SegFormer con backbone MiT-B2: una rama procesa la imagen RGB y otra la modalidad complementaria (en este checkpoint, profundidad HHA). Sobre ambas ramas se aplican módulos de rectificación de características (Feature Rectification Module) que recalibran las representaciones de cada modalidad, seguidas de módulos de fusión cross-modal (Cross-Modal Fusion Module) que combinan la información de las dos ramas a distintas escalas del encoder. La decodificación se realiza con el cabezal ligero típico de SegFormer, que agrega las características multiescala para producir el mapa de segmentación denso.

El entrenamiento se realizó sobre NYUv2, un dataset de escenas interiores con anotaciones semánticas densas y mapas de profundidad, en el marco del benchmark RGB-X del repositorio oficial. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de ajuste fino adicionales; esa información debe consultarse en el paper original (arXiv:2203.04838). La innovación técnica principal es el diseño de fusión cross-modal, que permite que el modelo se beneficie de la profundidad sin descartar la información RGB, y la arquitectura es lo bastante ligera (66,6 M de parámetros) como para desplegarse en hardware de gama media.

## Capacidades

- Segmentación semántica densa de escenas interiores a partir de pares RGB + profundidad (HHA).
- Fusión cross-modal de dos modalidades de entrada, con rectificación de características por rama.
- Predicción por píxel de clases semánticas de interior (suelo, pared, muebles, etc., según el etiquetado de NYUv2).
- Evaluación single-scale y multi-scale con flip test, según reporta el autor original.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente visual y discriminativo.
- No tiene capacidades multilingües ni generación de texto.
- No dispone de modo thinking, visión general (más allá de la segmentación) ni audio.

## Casos de uso

- Robótica de interior: el modelo puede segmentar escenas domésticas u oficinas a partir de pares RGB-D para que un robot móvil identifique suelo transitable, obstáculos y mobiliario; su tamaño compacto (66,6 M) permite ejecución en el propio robot con GPU integrada.
- Navegación asistida: integrado en un pipeline de percepción con cámara RGB-D, proporciona mapas semánticos densos que ayudan a un usuario con discapacidad visual o a un vehículo autónomo de interior a interpretar el entorno.
- Análisis de escenas para realidad aumentada: la segmentación RGB-D permite delimitar superficies y objetos para anclajes virtuales en aplicaciones de AR de interior.
- Preprocesado para tareas downstream: los mapas semánticos generados pueden alimentar módulos de detección, planificación de trayectorias o reconstrucción 3D que necesiten etiquetas por píxel.
- Investigación en fusión multimodal: sirve como baseline reproducible para comparar estrategias de fusión RGB-X (rectificación, atención cross-modal, etc.) en el benchmark NYUv2.
- Prototipado rápido con licencia permisiva: al ser MIT, puede integrarse en productos comerciales internos sin las restricciones de licencias no comerciales habituales en investigación.
- Evaluación de modelos de profundidad: combinado con estimadores monodepth, permite probar pipelines RGB-D sintéticos donde la profundidad se predice en lugar de medirse.

## Benchmarks y rendimiento

Datos reportados por los autores originales en la model card (NYUv2, segmentación RGB-D):

| Metrica | Valor |
|---|---|
| mIoU (single-scale, %) | 54,1 |
| mIoU (multi-scale + flip, %) | 54,4 |

No se han publicado en la información disponible resultados comparativos adicionales (por ejemplo, frente a otros backbones o variantes RGB-X) más allá de estos dos valores agregados. Para tablas completas y detalles de evaluación, consultar el repositorio oficial.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 66,6 M de parámetros en FP32, los pesos ocupan aproximadamente 266 MB; con activaciones y batch pequeño, la inferencia cabe holgadamente en GPUs con 4-6 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB, incluyendo RTX 3060, RTX 4060, RTX 4090, A100 o H100; en estas últimas el modelo queda sobredimensionado y se aprovecharía mejor con lotes grandes o múltiples flujos.
- Cabe en GPU de consumo: sí, en tarjetas de gama media y baja con 4 GB o más; también es viable en CPU para inferencia por lotes pequeños, aunque con mayor latencia.
- Opciones de despliegue: el repositorio oficial está en PyTorch; puede exportarse a ONNX o TensorRT para producción. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de visión.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerá de la GPU, la resolución de entrada y el tamaño de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | mIoU NYUv2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CMX (MiT-B2) | 66,6 M | RGB + HHA | 54,1 (single-scale) | MIT | Hugging Face (espejo) y repo oficial |
| SegFormer (MiT-B2) RGB | ~24,7 M (solo RGB) | RGB | no disponible en esta ficha | MIT | Hugging Face |
| Otras variantes RGB-X del repo CMX | no disponible | RGB + X (T, LiDAR, eventos) | no disponible | MIT | Repo oficial |

La comparación con SegFormer RGB y con otras variantes del propio repositorio CMX no puede completarse con datos verificados en la información disponible; se indica "no disponible" en los campos que no se han podido confirmar.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente sobre NYUv2 (escenas interiores); su rendimiento fuera de ese dominio (exteriores, conducción, otros sensores) no está garantizado y probablemente degrade de forma notable.
- Requiere una segunda modalidad de entrada (profundidad HHA en este checkpoint); no funciona como segmentador RGB puro sin adaptación.
- Riesgo de sesgo de dataset: las clases y su distribución reflejan NYUv2, por lo que escenas con objetos o configuraciones poco representadas pueden segmentarse mal.
- No es un modelo generativo: no alucina texto, pero puede producir mapas de segmentación erróneos en regiones ambiguas u ocluidas.
- Licencia MIT permite uso comercial, pero el espejo no es una release oficial; para producción conviene validar los pesos contra el repositorio original y citar el paper.
- El repositorio es un espejo de la comunidad con 0 likes y 63 descargas en el momento de la consulta; no hay garantía de mantenimiento ni de soporte.
- No se documentan cuantizaciones oficiales ni versiones optimizadas; el despliegue en producción requiere trabajo adicional de exportación y validación.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/cmx-mit-b2-nyuv2
- Paper: https://arxiv.org/abs/2203.04838
- Repositorio oficial: https://github.com/huaaaliu/RGBX_Semantic_Segmentation
- Dataset (espejo): https://huggingface.co/datasets/dronefreak/NYUv2
