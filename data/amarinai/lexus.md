# amarinai/LExUS

## Resumen

LExUS (LiDAR Outlier Exposure for 3D Unknown Segmentation) es un modelo de segmentación 3D de objetos en nubes de puntos LiDAR orientado a conducción autónoma. Lo desarrollan Alessandro Marinai, Shyam Nandan Rai, Carlo Masone y Tatiana Tommasi, y se publicó en IEEE Robotics and Automation Letters (RA-L) en noviembre de 2026. El modelo aborda el problema de la segmentación de objetos desconocidos (open-set): detectar y segmentar objetos que no pertenecen a las clases vistas durante el entrenamiento, algo crítico para la seguridad en vehículos autónomos.

Técnicamente, LExUS parte de Mask4Former3D, un transformer de segmentación de instancias 3D, y lo afina mediante *outlier exposure*: durante el entrenamiento se pegan objetos de ShapeNet y CODa dentro de los escaneos LiDAR, de modo que el modelo aprende a identificar geometrías desconocidas. El repositorio incluye tres checkpoints: uno entrenado solo con inliers (`mask4former_inliers.ckpt`), y dos variantes de LExUS evaluadas en STU y en la secuencia 08 de SemanticKITTI.

Es relevante porque la segmentación open-set en LiDAR es un cuello de botella para la percepción en producción: los sistemas cerrados fallan ante objetos no vistos. LExUS ofrece checkpoints listos para usar con su implementación oficial, bajo licencia Apache 2.0, con un tamaño de repositorio de 0,8 GB.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mask4Former3D (transformer de segmentación de instancias 3D sobre nubes de puntos LiDAR) afinado con outlier exposure |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (opera sobre escaneos LiDAR completos, sin ventana de tokens definida) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de visión 3D, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoints `.ckpt` (PyTorch Lightning) |
| Tarea | Segmentación 3D de objetos y open-set (desconocidos) en LiDAR |
| Checkpoints incluidos | `mask4former_inliers.ckpt`, `lexus_stu.ckpt`, `lexus_kitti_other_vehicle.ckpt` |
| Datasets de entrenamiento | ShapeNet y CODa (objetos pegados en escaneos LiDAR); evaluación en STU y SemanticKITTI secuencia 08 |
| Tamano del repositorio | 0,8 GB |

## Arquitectura y entrenamiento

LExUS se construye sobre Mask4Former3D, un transformer que realiza segmentación de instancias 3D directamente sobre nubes de puntos LiDAR. El entrenamiento parte del checkpoint `mask4former_inliers.ckpt`, entrenado únicamente con clases inlier (conocidas). Sobre esa base se aplica *outlier exposure*: objetos sintéticos o externos provenientes de ShapeNet y CODa se insertan en los escaneos LiDAR durante el entrenamiento, de forma que el modelo aprende a representar y separar geometrías que no pertenecen al conjunto cerrado de clases.

El resultado son dos variantes de LExUS: `lexus_stu.ckpt`, evaluada en el benchmark STU, y `lexus_kitti_other_vehicle.ckpt`, entrenada sin la clase other-vehicle y evaluada en la secuencia 08 de SemanticKITTI. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF/DPO (no aplicables a este tipo de modelo).

## Capacidades

- Segmentación 3D de instancias en nubes de puntos LiDAR.
- Segmentación open-set: identificación de objetos desconocidos (outliers) no vistos en entrenamiento.
- Detección de objetos anómalos en escenas de conducción autónoma (vehículos no convencionales, obstáculos, mobiliario urbano).
- Evaluación sobre benchmarks de conducción autónoma: STU y SemanticKITTI (secuencia 08).
- Integración en pipelines de percepción 3D mediante la implementación oficial en PyTorch.
- No soporta tool calling, function calling, agentes ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo de razonamiento (thinking mode), visión 2D, audio ni otras modalidades.

## Casos de uso

- Percepción open-set en vehículos autónomos: el modelo segmenta objetos LiDAR que no pertenecen a las clases conocidas, permitiendo al sistema de planificación reaccionar ante obstáculos imprevistos (animales, escombros, vehículos atípicos) en lugar de ignorarlos.
- Validación de datasets de anotación: se puede usar para detectar instancias no etiquetadas o mal clasificadas en conjuntos de datos LiDAR, señalando candidatos a revisión humana.
- Detección de anomalías en flotas: desplegado sobre escaneos de vehículos en operación, identifica geometrías fuera de distribución que podrían indicar fallos de percepción o escenarios no cubiertos.
- Investigación en segmentación open-set: sirve como baseline reproducible (checkpoints publicados) para comparar nuevas técnicas de outlier exposure en 3D.
- Evaluación de robustez de sistemas de percepción: permite medir cómo se comporta un pipeline de segmentación ante objetos sintéticos insertados (ShapeNet, CODa) y cuantificar la tasa de detección de desconocidos.
- Análisis offline de grabaciones LiDAR: procesado por lotes de secuencias de SemanticKITTI u otros datasets para estudiar la distribución de objetos desconocidos en escenas urbanas.
- Integración en pipelines de robótica móvil: segmentación de obstáculos no catalogados en entornos no estructurados, usando los checkpoints con la implementación oficial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica los escenarios de evaluación (STU y SemanticKITTI secuencia 08) sin cifras numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 0,8 GB, lo que sugiere que los checkpoints son manejables en GPUs de consumo, pero no se especifica el consumo exacto.
- GPU recomendadas: no disponible en la información proporcionada. Por el tipo de arquitectura (transformer 3D sobre LiDAR), se recomienda una GPU con al menos 8-16 GB de VRAM, aunque este dato no está confirmado por el autor.
- Compatibilidad con GPU de consumo: probable, dado el tamaño del repositorio, pero no confirmado.
- Opciones de despliegue: la implementación oficial en https://github.com/vandal-lab/LExUS (PyTorch). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de segmentación 3D open-set ni datos de rendimiento que permitan una comparativa rigurosa.

## Limitaciones y advertencias

- Modelo especializado en segmentación LiDAR 3D; no es un modelo de lenguaje ni admite tareas de texto, código o razonamiento general.
- El rendimiento en objetos desconocidos depende de la distribución de los objetos sintéticos usados en outlier exposure (ShapeNet, CODa); puede degradarse ante geometrías muy distintas a las vistas en entrenamiento.
- Riesgo de falsos positivos: objetos inlier con geometrías atípicas podrían clasificarse como desconocidos.
- No se especifican sesgos conocidos ni limitaciones de idioma (no aplica).
- La licencia Apache 2.0 cubre el repositorio, pero la model card remite a las licencias de los checkpoints y datasets subyacentes (ShapeNet, CODa, SemanticKITTI, STU), que pueden imponer restricciones adicionales para uso comercial.
- Para uso en producción es necesario replicar el pipeline de preprocesado y evaluación del repositorio oficial; los checkpoints no funcionan de forma autónoma.
- No se han publicado métricas de latencia ni requisitos de hardware, lo que dificulta la planificación de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/amarinai/LExUS
- Paper (arXiv): https://arxiv.org/abs/2612.07716
- Repositorio oficial: https://github.com/vandal-lab/LExUS
