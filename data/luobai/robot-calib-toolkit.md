# luobai/robot-calib-toolkit

## Resumen

Robot-Calib Standalone Toolkit es un paquete de herramientas publicado en Hugging Face por el usuario luobai que implementa un sistema de calibración conjunta robot-cámara sin tablero de calibración (calibration-free). No se trata de un modelo de lenguaje ni de un modelo fundacional generativo, sino de un toolkit de visión por computador y robótica que empaqueta código fuente, pesos de dos modelos de visión (SAM 3.1 para segmentación y Fast-FoundationStereo para profundidad estéreo) y un entorno Conda offline portátil para Linux x86_64.

El paquete resuelve el problema de estimar la transformación 6-DoF entre la base del robot y la cámara externa (`T_cam_from_base`), así como la calibración mano-ojo de la muñeca (`T_cam_from_ee`) y la apertura de pinzas, sin necesidad de colocar un tablero de calibración (chessboard o ArUco) frente a la cámara. Para ello combina segmentación semántica con SAM 3.1, reconstrucción de profundidad métrica con Fast-FoundationStereo y optimización geométrica contra el modelo URDF del robot.

Es relevante para laboratorios y desarrolladores de robótica que necesitan recalibrar células de trabajo de forma rápida y repetible, o desplegar el sistema en máquinas aisladas sin conexión. El repositorio ocupa 7,9 GB, la mayor parte correspondiente al entorno Conda empaquetado (4,1 GB) y a los pesos de SAM 3.1 (3,3 GB). No se dispone de información sobre licencia, idiomas soportados ni pipeline en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Toolkit de calibración robot-cámara; integra SAM 3.1 (segmentación) y Fast-FoundationStereo (profundidad estéreo) |
| Parametros totales | no disponible (pesos SAM 3.1: `sam3.1_multiplex.pt`, ~3,3 GB; Fast-FoundationStereo: `model_best_bp2_serialize.pth`, ~69 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch `.pt`/`.pth`) |
| Idiomas soportados | no disponible (interfaz CLI y prompts de segmentación en inglés/chino) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt`, `.pth`); entorno Conda empaquetado con `conda-pack` (`.tar.gz`) |

## Arquitectura y entrenamiento

El toolkit no entrena un modelo propio: orquesta dos modelos de visión preentrenados y un pipeline de optimización geométrica. SAM 3.1 se emplea para segmentar la máscara del brazo robótico y la superficie de apoyo a partir de prompts de texto, caja o punto; Fast-FoundationStereo convierte pares estéreo (o ficheros `.conf` de calibración de cámaras ZED) en mapas de disparidad y profundidad métrica en metros. Sobre esas máscaras y nubes de puntos, el sistema ajusta la pose del URDF del robot (con cinemática directa a partir de los ángulos articulares) contra la geometría observada, resolviendo la transformación 6-DoF mediante optimización no lineal (bundle adjustment estéreo V6 en el caso de calibración externa).

El paquete incluye un servidor GPU persistente (`robocalib server run`) que mantiene ambos modelos cargados en memoria para reducir la latencia a 0,3–0,5 s por inferencia en calibraciones multiframe. También ofrece un modo `--cold` de arranque en frío por invocación. El entorno Conda empaquetado fija Python 3.10, PyTorch 2.7.1 con CUDA 12.8 y Open3D, y requiere drivers NVIDIA ≥ 570 para la ruta cu128 (existe una ruta alternativa cu124 para drivers más antiguos). No se dispone de información sobre los datos de entrenamiento de los modelos de visión subyacentes ni sobre procesos de RLHF/DPO, ya que son modelos preexistentes reempaquetados.

## Capacidades

- Calibración 6-DoF de cámara externa respecto a la base del robot sin tablero de calibración, con salida `T_cam_from_base` y máscara de solapamiento (`overlay.png`).
- Calibración mano-ojo de muñeca (`T_cam_from_ee`) y estimación de la transformación relativa entre cámara externa y cámara de muñeca (`T_ext_from_wrist`).
- Estimación ciega de la apertura de pinzas en múltiples frames, con soporte para pinzas de traslación paralela y de cuatro barras con articulaciones `<mimic>`.
- Segmentación semántica asistida por texto, caja o punto mediante SAM 3.1, con puntos negativos para refinar máscaras.
- Reconstrucción de profundidad métrica estéreo mediante Fast-FoundationStereo, con conversión de ficheros `.conf` de cámaras ZED a parámetros intrínsecos corregidos.
- Calibración de vídeo multiframe sin SAM (`calibrate-video`) cuando se dispone de una secuencia con movimiento del brazo.
- Refinamiento conjunto opcional de articulaciones (`--refine-joints-deg`), intrínsecos (`--refine-camera`, `--refine-intrinsics`) y enlaces ignorados (`--ignore-links`).
- Integración con agentes de codificación (Claude Code, Codex, Antigravity, Pi) mediante un fichero `SKILL.md` que describe el flujo completo.
- Soporte de URDF personalizados con mallas STL/OBJ y resolución de rutas `package://` mediante `--package-root`.
- No incluye capacidades de generación de texto, razonamiento lingüístico, código, matemáticas ni audio.

## Casos de uso

- Recalibración rápida de células robóticas de laboratorio: tras mover una cámara o un brazo, el operador ejecuta `robocalib robot register` con una sola imagen y el URDF para recuperar la transformación base-cámara sin colocar un tablero físico, lo que reduce el tiempo de puesta a punto frente a la calibración tradicional con chessboard.
- Calibración mano-ojo en montaje de pinzas: usando `calibrate-wrist` con un manifiesto multiframe, el sistema estima `T_cam_from_ee` y la apertura de la pinza en cada frame, útil al cambiar de efector final o al reinstalar una cámara de muñeca.
- Despliegue en entornos aislados sin conexión: el entorno Conda empaquetado con `conda-pack` permite instalar y ejecutar todo el pipeline en una máquina Linux x86_64 sin acceso a internet, adecuado para laboratorios con políticas de red restrictivas.
- Automatización de pipelines de visión con agentes de codificación: el fichero `SKILL.md` permite que un agente (Claude Code, Codex) ejecute la secuencia completa de calibración a partir de una descripción en lenguaje natural, reduciendo la curva de aprendizaje del CLI.
- Estimación de profundidad métrica a partir de pares estéreo ZED: el comando `robocalib depth` convierte imágenes izquierda/derecha y el fichero `.conf` de la cámara en `depth.npy` métrico y `camera.json`, reutilizable en otros pipelines de percepción.
- Segmentación de brazo y superficie de apoyo para otras tareas de robótica: las máscaras generadas por SAM 3.1 (`seg/robot.png`, `seg/table.png`) pueden reutilizarse en planificación de agarre, evitación de colisiones o reconstrucción 3D.
- Calibración de vídeo multiframe sin segmentación: cuando se dispone de una secuencia con el brazo en movimiento, `calibrate-video` evita depender de SAM y permite calibrar con un `stride` configurable, útil en cámaras fijas de vigilancia de célula.
- Validación de calibraciones existentes: las métricas de salida (`mask_iou`, `tilt`, error mediano de profundidad en held-out) permiten auditar calibraciones previas y detectar derivas antes de tareas de precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye únicamente métricas de referencia del demo ejecutado en una RTX 5880 Ada: `mask_iou ≈ 0,935`, `tilt ≈ 0,35°` y error mediano de profundidad en held-out `≈ 2,45 mm` para la calibración externa; y `mean_depth_median ≈ 10,9 mm` con recuperación ciega de aperturas `0,00 / 0,48 / 0,77` para la calibración de muñeca. No se proporcionan comparaciones con otros métodos de calibración.

## Requisitos de hardware

- VRAM estimada para inferencia: ≥ 10 GB según la model card (SAM 3.1 + Fast-FoundationStereo cargados simultáneamente en el servidor persistente).
- GPU recomendadas por el autor: RTX 3090, RTX 4090, RTX 5090, A6000, RTX 5880 Ada, H100.
- Cabe en GPU de consumo: sí, en RTX 3090/4090/5090 con al menos 10 GB de VRAM.
- Sistema operativo: Linux x86_64 exclusivamente; no se menciona soporte para Windows ni macOS.
- Drivers: NVIDIA ≥ 570 para la ruta CUDA 12.8; ruta alternativa con PyTorch cu124 para drivers más antiguos (p. ej. 550).
- Opciones de despliegue: CLI `robocalib` (alias `p-calib`), servidor GPU persistente en `127.0.0.1:18788` con servicios `sam,stereo`, y modo `--cold` sin servidor. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia: 0,3–0,5 s por inferencia en calibración multiframe con servidor persistente (dato del autor); no se proporciona throughput agregado.
- Dependencias del entorno: Python 3.10, PyTorch 2.7.1 (cu128), Open3D, incluidas en el paquete `conda-pack` de 4,1 GB.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otras herramientas de calibración robot-cámara (por ejemplo, easy_handeye, MoveIt Calibration o OpenCV hand-eye) ni con otros wrappers de SAM o FoundationStereo. Tampoco se ofrecen datos de parámetros, contexto o rendimiento de alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni responde a prompts conversacionales; cualquier uso en ese sentido es inadecuado.
- La licencia no está declarada en Hugging Face, por lo que el uso comercial queda sin garantías jurídicas hasta que el autor la especifique.
- Requiere obtener los intrínsecos de la cámara en un paso previo (paso 0); el toolkit no los calcula de forma fiable a partir de imágenes estéreo sin una calibración previa.
- Dependencia de Linux x86_64 y GPU NVIDIA; no hay soporte declarado para otros sistemas ni para aceleradores alternativos.
- El repositorio pesa 7,9 GB y exige descargar el entorno Conda completo, lo que puede ser problemático en redes lentas o con cuotas de almacenamiento.
- El autor advierte de que `--refine-intrinsics` no sustituye al paso 0 y solo debe usarse con un buen inicial y suficientes restricciones, con verificación independiente.
- Riesgo de errores en cadenas cinemáticas con articulaciones no medidas (pinzas) si no se usa `--ignore-links` o `--fix-closures`; la recuperación ciega de aperturas puede no ser fiable en todos los casos.
- En máquinas sin `gcc`, Fast-FoundationStereo puede fallar en la compilación Triton; se mitiga con `TORCH_COMPILE_DISABLE=1`.
- No se han publicado sesgos, tasas de alucinación ni evaluaciones independientes de precisión más allá de las métricas del demo del autor.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria pública.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/luobai/robot-calib-toolkit
- Skill para agentes de codificación (incluido en el repo): https://huggingface.co/luobai/robot-calib-toolkit/blob/main/skills/robot-calib/SKILL.md
- No se han encontrado en la búsqueda web papers, blogs, repositorios adicionales ni demos asociados a este paquete.
