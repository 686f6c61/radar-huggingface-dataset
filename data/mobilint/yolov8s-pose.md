# mobilint/YOLOv8s-pose

## Resumen

YOLOv8s-pose es un modelo de estimacion de pose (deteccion de puntos clave sobre personas) derivado de Ultralytics YOLOv8 en su variante tamano "s". Lo publica mobilint como version cuantizada y compilada para su plataforma de aceleracion Aries-RB, manteniendo la relacion de modelo base cuantizado respecto a Ultralytics/YOLOv8.

El modelo se distribuye en formato MXQv7 (15,2 MB aprox. segun bytes declarados: 14.209.165 bytes), con soporte para los modos de nucleo `single`, `multi`, `global4` y `global8` de la herramienta de mobilint. Segun la comprobacion de publicacion (release check 1.5.1), alcanza un mAP50-95 de 0,58233 sobre COCO (val2017, 5000 muestras), con una retencion del 98,04 % respecto al modelo de referencia.

Es relevante porque ejemplifica el flujo de cuantizacion y despliegue en hardware de movil/edge de mobilint, con verificacion reproducible mediante hashes SHA-256 de la herramienta y de los datos de evaluacion. La licencia AGPL-3.0 implica obligaciones copyleft importantes para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s (detector de un solo estadio con cabeza de puntos clave); version compilada en MXQv7 para Aries-RB |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (la model card indica que es un modelo base cuantizado, sin especificar esquema) |
| Idiomas soportados | no disponibles |
| Licencia | agpl-3.0 |
| Formato de pesos | MXQv7 (formato propietario de mobilint); el repo tambien etiqueta onnx |

Otros datos declarados: SHA-256 `fc7346a3ed9655461a1ef48bba546aca9e9566295dca13f17a416151ca716811`, tamano 14.209.165 bytes, modos soportados `single`, `multi`, `global4`, `global8`, variante `c0923-nobc`, esquema de inferencia `all`.

## Arquitectura y entrenamiento

Se trata de una red convolucional de deteccion de un solo estadio de la familia YOLOv8s adaptada a estimacion de pose humana, con cabezas que predicen puntos clave sobre personas detectadas. El modelo original proviene de Ultralytics (https://github.com/ultralytics/ultralytics) y fue entrenado sobre el conjunto COCO para la tarea de keypoint detection.

La contribucion de mobilint no es el entrenamiento base, sino la cuantizacion y compilacion del modelo al formato MXQv7 para su plataforma Aries-RB. La model card documenta un proceso de comprobacion reproducible (release 1.5.1, run `20261205T101716Z-149bc6bc`, toolchain `2ce0bc8a4676`) con evaluacion sobre COCO val2017 utilizando el protocolo `coco/coco-keypoint-map@1`, y reporta una retencion del 98,038 % en mAP50-95 respecto al modelo sin cuantizar. No se detallan en la informacion disponible los datos de entrenamiento (numero de imagenes, aumentos, esquema de perdida) ni tecnicas como RLHF, DPO o decodificacion especulativa, que no aplican en un modelo de vision.

## Capacidades

- Deteccion de personas y estimacion de puntos clave corporales (pose estimation) en imagenes.
- Inferencia en modo imagen unica (`single`) y en modo por lotes (`multi`).
- Modos de procesamiento `global4` y `global8` de la plataforma de mobilint.
- Ejecucion en el runtime `mobilint` orientado a acelerador Aries-RB.
- No se dispone de informacion sobre capacidades de texto, codigo, razonamiento o tool calling, que no aplican a este tipo de modelo.
- No se dispone de informacion sobre soporte multilingue ni modos thinking.

## Casos de uso

- Analisis de ergonomia y postura en entornos industriales: el modelo detecta puntos clave de personas sobre imagenes o video, permitiendo calcular angulos articulares y detectar posturas de riesgo en cadenas de montaje.
- Seguridad laboral y prevencion de riesgos: integrado en camaras fijas, estima la pose de los trabajadores para alertar sobre caidas, posturas prolongadas o acceso a zonas peligrosas.
- Rehabilitacion y seguimiento fisioterapeutico: captura la postura del paciente en sesiones grabadas y compara la evolucion de los angulos articulares a lo largo del tiempo.
- Deporte y analisis biomecanico: extraccion de puntos clave en video para medir amplitud de zancada, angulos de rodilla o cadencia en entrenamientos.
- Interaccion persona-maquina y realidad aumentada: el modelo aporta esqueletos 2D que alimentan avatares o interfaces gestuales en aplicaciones de movil.
- Monitorizacion en dispositivos edge: al ejecutarse en el runtime de mobilint sobre Aries-RB y ocupar alrededor de 14 MB, es apto para dispositivos con recursos limitados que procesan video localmente sin enviar imagenes a la nube.
- Control de calidad en retail o aforo: estimacion de poses para contar personas sentadas, de pie o realizando gestos concretos en puntos de venta.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| mAP50-95 (keypoint) | 0,58233 | COCO, val2017, 5000 muestras | Protocolo `coco/coco-keypoint-map@1`, release check 1.5.1 |
| Retencion mAP50-95 | 98,038 % | COCO, val2017 | Respecto al modelo base de referencia |

No se han publicado resultados de benchmarks adicionales (por ejemplo, mAP50, precision por punto clave o latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto MXQv7 ocupa 14.209.165 bytes, por lo que la huella en memoria es pequena y cabe con holgura en cualquier acelerador o GPU de gama media.
- GPU recomendadas: no se especifican; el modelo esta orientado al acelerador Aries-RB de mobilint. Para ejecucion alternativa mediante exportacion ONNX, cabria en GTX 1650, RTX 3060, RTX 4090 o superiores.
- Cabe en GPU de consumo: si, dado el tamano reducido del modelo "s".
- Opciones de despliegue: runtime `mobilint` con Aries-RB (soporte oficial documentado); exportacion a ONNX para ONNX Runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no estan orientados a modelos de vision de este tipo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (mAP50-95 keypoint) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/YOLOv8s-pose (este) | no disponible (variante s) | no aplica | 0,58233 en COCO | AGPL-3.0 | Hugging Face, formato MXQv7 |
| Ultralytics/YOLOv8s-pose (original) | no disponible en la informacion | no aplica | no disponible en la informacion (referencia base) | AGPL-3.0 | GitHub de Ultralytics |
| YOLOv8m-pose / YOLOv8l-pose | no disponible en la informacion | no aplica | no disponible en la informacion | AGPL-3.0 | GitHub de Ultralytics |
| YOLO11-pose | no disponible en la informacion | no aplica | no disponible en la informacion | AGPL-3.0 | GitHub de Ultralytics |

Los datos de los modelos alternativos no se detallan en la informacion proporcionada; solo se confirma que Ultralytics/YOLOv8 es el modelo base del cual deriva esta version.

## Limitaciones y advertencias

- Licencia AGPL-3.0: obliga a liberar el codigo derivado bajo la misma licencia en caso de distribucion o de oferta como servicio en red; para uso comercial cerrado requiere negociacion con el titular de derechos (Ultralytics).
- Modelo cuantizado y compilado a un formato propietario (MXQv7) pensado para el acelerador Aries-RB; la portabilidad a otros runtimes no esta garantizada y el modelo ONNX referenciado en las etiquetas no se detalla en la informacion disponible.
- La evaluacion reportada se limita al protocolo de puntos clave de COCO val2017; no hay datos sobre robustez ante oclusiones, poses extremas, imagenes nocturnas o adultos mayores con ropa holgada.
- Sesgos conocidos: no se documentan en la informacion disponible; los modelos de pose entrenados en COCO heredan tipicamente sesgos de genero, edad y etnicidad derivados de la distribucion del conjunto.
- Riesgo de alucinacion de puntos clave en personas parcialmente visibles o ausentes; conviene aplicar umbrales de confianza y validacion aguas abajo.
- No se declara idioma ni soporte multilingue, algo irrelevante por tratarse de un modelo de vision.
- Limitacion de contexto: no aplica; la limitacion relevante es la resolucion de entrada, no especificada en la informacion proporcionada.
- Para produccion conviene fijar version del runtime y verificar el SHA-256 del artefacto, ya que el modelo se distribuye con cadena de verificacion asociada.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLOv8s-pose
- Repositorio de modelos de mobilint (arxiv): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/pose_estimation/YOLOv8s_pose
- Codigo fuente de Ultralytics: https://github.com/ultralytics/ultralytics
- Modelo base: Ultralytics/YOLOv8 (https://huggingface.co/Ultralytics/YOLOv8)
