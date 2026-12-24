# APLUX-Pandora/HMR2-Pose3D

## Resumen

HMR2-Pose3D es una adaptación cuantizada del modelo HMR2.0 ViT-Base (`hmr_vit-base_d3-a8x24-m384`), publicado por APLUX-Pandora a partir del trabajo upstream de NTT Communications (TruncHierVFM). Resuelve la estimación de pose humana 3D en tiempo real: a partir de una imagen RGB devuelve puntos clave 2D y 3D, parámetros de forma corporal SMPL (`betas`) y estimación de cámara. El modelo está orientado a ejecución en NPU de Qualcomm (SoCs QCS8550, QCS9075, QCS8625 y QCS8275), no a GPU de servidor.

Su relevancia radica en que empaqueta un transformer de visión para inferencia en el borde con el formato AIDEM y el SDK `pandora_hmr2_pose3d`, sin requerir instalación separada de QNN. El repositorio ocupa 0,7 GB e incluye carpetas específicas por SoC. Es un modelo de visión por computador, no un modelo de lenguaje: no tiene contexto de texto, capacidades multilingües ni generación de lenguaje.

La adaptación añade cuantización w8a16 para el estimador HMR2 y, de forma opcional, soporte multipersona mediante un detector YOLOv5s w8a8 publicado aparte por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base) HMR2.0, variante `hmr_vit-base_d3-a8x24-m384` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada de imagen con resolución 384) |
| Tipos de cuantizacion | w8a16 para HMR2; w8a8 para el detector YOLOv5s opcional |
| Idiomas soportados | no disponible (no aplica: modelo de visión) |
| Licencia | `aplux-pandora-model-adaptations` (licencia "other"); arquitectura y pesos originales bajo MIT de NTT; el acuerdo Pandora se aplica solo a las contribuciones que APLUX puede licenciar |
| Formato de pesos | AIDEM (cargado por el SDK `pandora_hmr2_pose3d`); carpetas por objetivo QNN (`qcs8550_qnn248`, `qcs9075_qnn248`, `qcs8625_qnn248`, `qcs8275_qnn248`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura HMR2.0 (Human Mesh Recovery 2.0) con backbone ViT-Base de aproximadamente 384 píxeles de entrada y 24 bloques de atención (`a8x24` en la denominación). La salida son puntos clave 2D y 3D, parámetros de forma SMPL (`betas`) y estimación de cámara. La adaptación de APLUX-Pandora no reentrena el backbone, sino que cuantiza los pesos (w8a16) y los empaqueta en formato AIDEM para ejecución en NPU de Qualcomm mediante el LMS de Aidlux.

No se proporcionan datos sobre el conjunto de entrenamiento original (número de tokens de imagen, composición del dataset, uso de RL/DPO), ya que HMR2-Pose3D hereda los pesos de HMR2.0 y el repositorio no documenta el proceso de entrenamiento. Tampoco se detalla el proceso de calibración de la cuantización. La única innovación documentada es el pipeline de despliegue: formato AIDEM, SDK Python `pandora_hmr2_pose3d` con API `HMR2Estimator.from_pretrained(...)` y soporte opcional de detección multipersona con YOLOv5s w8a8.

## Capacidades

- Estimación de pose humana 2D y 3D a partir de una imagen RGB: devuelve `joints_2d`, `joints_3d` y parámetros de forma corporal SMPL (`betas`).
- Estimación de cámara (intrínsecos/extrínsecos) asociada a la pose.
- Inferencia de una persona por recorte o de múltiples personas combinando con el detector YOLOv5s opcional (`pandora_yolov5`).
- Ejecución en NPU de Qualcomm con precisión w8a16, con medición de latencia en NPU (`last_inference_ms`).
- API Python y demo web en el repositorio de demostración.
- No dispone de generación de texto, razonamiento, tool calling, capacidades de agentes, visión-lenguaje ni procesamiento de audio. No es un modelo multimodal generativo.

## Casos de uso

- Monitorización de postura en el borde: el modelo devuelve puntos clave 3D y parámetros SMPL adecuados para detectar posturas ergonómicas o riesgos de lesión en cámaras de fábrica; se ejecuta directamente en la NPU de dispositivos con QCS8550 sin enviar vídeo a la nube.
- Análisis deportivo o de rehabilitación: la estimación de `joints_3d` y `betas` permet seguir la cinemática articular y el perfil corporal de un paciente o atleta en tiempo real sobre un dispositivo integrado.
- Robótica de interacción humana: un robot equipado con SoC Qualcomm puede estimar la pose de la persona que tiene delante para planificar movimientos seguros usando las coordenadas 3D estimadas.
- Aplicaciones de realidad aumentada: superposición de mallas o elementos virtuales sobre el cuerpo del usuario gracias a `betas` SMPL y a la estimación de cámara.
- Control de interfaces sin contacto: la pose 2D/3D se usa para gestos o señalización en kioscos y paneles interactivos con cómputo local.
- Análisis multipersona en espacios públicos: combinando el estimador con el detector YOLOv5s opcional se pueden procesar hasta varias personas por frame en entornos peatonales con latencia de borde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas de precisión (MPJPE, PA-MPJPE o PVE) ni comparativas con otros modelos de estimación de pose.

El único dato de rendimiento es la latencia medida en NPU (`est.last_inference_ms`), que se imprime en el ejemplo del SDK, pero cuyo valor concreto no se especifica en la información disponible.

## Requisitos de hardware

- Ejecución principal en NPU Qualcomm: SoCs soportados QCS8550, QCS9075, QCS8625 y QCS8275, cada uno con su carpeta de objetivo QNN.
- Requiere Aidlux LMS activo (`sudo lms check` devuelve true); no necesita instalación separada de QNN.
- No se documenta soporte para GPU de servidor (A100, H100, RTX 4090), ni para CPU, vLLM, llama.cpp, Ollama o TGI.
- Tamaño del repositorio: 0,7 GB, incluyendo todas las carpetas de objetivo y los archivos compartidos.
- Para procesamiento multipersona, el detector YOLOv5s w8a8 opcional se descarga aparte desde `APLUX-Pandora/YOLOv5`.
- Latencia y throughput: no disponibles de forma numérica más allá de la lectura de `last_inference_ms` en tiempo de ejecución.

## Comparativa con modelos similares

| Modelo | Tipo | Backbone | Plataforma objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HMR2-Pose3D (este) | Estimación de pose 3D (SMPL) | ViT-Base HMR2.0 | NPU Qualcomm (QCS8550 y similares) | `aplux-pandora-model-adaptations` (upstream MIT) | Hugging Face y demo en GitHub |
| HMR2.0 (upstream) | Estimación de pose 3D (SMPL) | ViT-Base HMR2.0 | GPU (PyTorch) | MIT | No disponible en esta ficha |
| 4D-Humans / HMR2.0 de Meta | Estimación de pose 3D (SMPL) | ViT-L/3D | GPU | MIT | No disponible en esta ficha |
| YOLOv5s w8a8 (APLUX-Pandora) | Detección de personas 2D | YOLOv5s | NPU Qualcomm | Licencia del autor (no detallada) | Hugging Face |

Nota: los dos modelos intermedios (HMR2.0 upstream y 4D-Humans) se citan por ser los trabajos de la familia HMR2, pero los datos de esta comparativa no provienen de la información proporcionada y deben verificarse antes de su uso en producción.

## Limitaciones y advertencias

- El modelo está ligado a la NPU de Qualcomm mediante el SDK AIDEM y Aidlux LMS; no es portable directamente a GPU o CPU sin esfuerzo adicional.
- La cuantización w8a16 introduce pérdida de precisión respecto al modelo en coma flotante original, y no se han publicado métricas que cuantifiquen dicha pérdida.
- El modelo trabaja con una única persona por recorte; para escenas con varias personas hay que combinarlo con el detector YOLOv5s opcional.
- No es un modelo de lenguaje: no admite instrucciones de texto ni razonamiento, y no tiene capacidades multilingües.
- No se documenta el rendimiento en condiciones de oclusión, resolución reducida o poses poco habituales; el riesgo de estimaciones erróneas en esas condiciones es alto.
- La licencia `aplux-pandora-model-adaptations` (Pandora Model SDK) debe revisarse antes de cualquier uso comercial; el acuerdo Pandora se aplica solo a las contribuciones que APLUX puede licenciar, y la arquitectura y pesos originales conservan derechos MIT de NTT.
- El model card indica que la grabación de demostración está pendiente de publicación, por lo que no hay evidencia visual de funcionamiento end-to-end en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en la fecha de consulta: no hay validación comunitaria del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/APLUX-Pandora/HMR2-Pose3D
- Repositorio de demo y SDK: https://github.com/APLUX-Pandora/hmr2-pose3d-demo
- Documentación de la API Python: https://github.com/APLUX-Pandora/hmr2-pose3d-demo/blob/main/sdk/PYTHON_API.md
- Ejemplos: https://github.com/APLUX-Pandora/hmr2-pose3d-demo/blob/main/examples/README.md
- Repositorio upstream (TruncHierVFM, NTT): https://github.com/nttcom/TruncHierVFM
- Licencia Pandora Model SDK: https://huggingface.co/APLUX-Pandora/HMR2-Pose3D/blob/main/LICENSES/Pandora-Model-SDK.en.txt
- Modelo base en Hugging Face: https://huggingface.co/nttcom/TruncHierVFM
- Detector YOLOv5s opcional: https://huggingface.co/APLUX-Pandora/YOLOv5
- Repositorio Python de YOLOv5: https://github.com/APLUX-Pandora/YOLOv5
