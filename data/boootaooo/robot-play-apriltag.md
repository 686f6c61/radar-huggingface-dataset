# boootaooo/robot-play-apriltag

## Resumen

Robot Play · AprilTag cube pose estimator es un paquete de inferencia publicado por el usuario boootaooo en Hugging Face (ID `boootaooo/robot-play-apriltag`) que estima la pose de 6 grados de libertad (posición y orientación) de un cubo marcado con etiquetas AprilTag a partir de una imagen, un vídeo, una webcam o una cámara ZED. No es un modelo de lenguaje ni una red neuronal única: es un pipeline de visión por computador que combina un detector neuronal de marcadores (DeepTag, implementado en PyTorch) con geometría clásica de visión (homografía de OpenCV, resolución de pose por PnP y refinamiento por minimización del error de reproyección).

El repositorio incluye código de inferencia (`run_cube_pose.py`, `cube_pose_estimator.py`, `cube_model.py`), un fichero de layout del cubo (`cube_layout.json`), una hoja imprimible con las etiquetas (`cube_tag_sheet.pdf`) y utilidades de calibración y generación de la hoja. La dependencia crítica es el repositorio externo `deeptag-pytorch` (fijado a un commit concreto), que aporta las redes neuronales, los pesos preentrenados y el codebook de AprilTag.

Su relevancia radica en que ofrece un pipeline reproducible y verificado (con una prueba sintética sin cámara que devuelve tres etiquetas y un error RMS de reproyección de 0,17 píxeles) para seguimiento de objetos en robótica, con soporte de CUDA y CPU, aunque con una restricción de licencia importante: el componente DeepTag es solo para investigación y prohíbe el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido: detector neuronal DeepTag (PyTorch) para propuesta y decodificación de marcadores + geometría clásica (homografía OpenCV, PnP, refinamiento por reproyección) |
| Parámetros totales | No disponible (los pesos pertenecen al repositorio externo DeepTag; no se indica el recuento) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión; procesa fotogramas individuales con seguimiento de ROI entre fotogramas) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica (visión por computador; la model card no declara idiomas) |
| Licencia | No disponible en la metadata de Hugging Face; la dependencia DeepTag es solo para investigación y prohíbe el uso comercial |
| Formato de pesos | Pesos PyTorch del repositorio externo `deeptag-pytorch` (no se especifica formato de fichero); código Python del pipeline en el repositorio |

## Arquitectura y entrenamiento

El sistema no entrena un modelo propio: reutiliza las redes de DeepTag, que proponen regiones candidatas de marcador y decodifican una rejilla de 8 × 8 centros de celda. A partir de esos puntos, OpenCV ajusta una homografía para recuperar las cuatro esquinas de cada etiqueta. El estimador combina las caras visibles del cubo según el layout definido en `cube_layout.json`, resuelve la pose mediante PnP y refina el resultado minimizando el error de reproyección. Entre fotogramas se realiza seguimiento de una región de interés alrededor del cubo (por ejemplo, `--roi-fixed-px 320`).

El pipeline está pensado para el cubo original de Robot Play: 50 mm de lado, cuadrados negros de etiqueta de 40 mm y familia `tag36h11`, con seis caras definidas en el layout (dimensiones, IDs de cara y rotaciones, todas las distancias en metros). El módulo `deeptag_numba.py` acelera el emparejamiento de rejilla y la decodificación con Numba (la primera ejecución compila). El detector se selecciona con `--detector deeptag`; el valor por defecto `auto` usa detectores clásicos. DeepTag elige CUDA si está disponible y, si no, CPU. No se dispone de información sobre datos de entrenamiento, número de tokens ni técnicas de ajuste como RLHF o DPO, porque el modelo no es de lenguaje y la model card no documenta el entrenamiento de DeepTag.

## Capacidades

- Estimación de pose 6-DoF (posición en metros y cuaternión `xyzw`) de un cubo con etiquetas AprilTag a partir de imagen, vídeo, webcam o cámara ZED.
- Detección y decodificación de etiquetas AprilTag de la familia `tag36h11` mediante DeepTag, con homografía y PnP.
- Combinación de múltiples caras visibles del cubo para resolver la pose y marcado de ambigüedad (`ambiguous`) cuando solo se ve una cara.
- Refinamiento de pose por minimización del error de reproyección, con métrica `reproj_rms_px` por fotograma.
- Seguimiento de región de interés entre fotogramas para vídeo y cámara en directo.
- Salida estructurada en JSONL por fotograma (`frame`, `pose`, `position_m`, `quaternion_xyzw`, `T_cam_cube`, `tag_ids`, `faces`, `reproj_rms_px`, `ambiguous`).
- Soporte de calibración de intrínsecos (`fx,fy,cx,cy`) y de calibración del layout (`calibrate_layout.py`) para cubos distintos del original.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es un sistema exclusivamente de visión y robótica.

## Casos de uso

- Seguimiento de objetos en robótica de manipulación: el pipeline estima la pose del cubo en coordenadas de cámara (`position_m`, `T_cam_cube`), lo que permite a un brazo robótico planificar agarres a partir de la posición y orientación del objeto en cada fotograma.
- Verificación de instalación sin hardware: con `--source image --path example.png --headless --emit-frames`, el sistema procesa una imagen sintética con las etiquetas 0, 2 y 5 y comprueba que la posición está cerca de `[0.010, -0.005, 0.350]` metros y que el RMS de reproyección es bajo (0,17 píxeles en la ejecución de referencia).
- Análisis offline de grabaciones: con `--source video --path take.mp4`, el pipeline emite un JSONL por fotograma y un vídeo con overlay (`--save-video overlay.mp4`), útil para depurar calibración, visibilidad y movimiento en secuencias reales.
- Cámaras de profundidad y visión estéreo: con `--source zed` y el SDK de ZED, se integra en montajes con cámara ZED para seguimiento en directo con intrínsecos calibrados.
- Prototipado con webcam: con `--source webcam --device 0` y los intrínsecos del sensor, permite validar el layout y la detección en tiempo real antes de pasar a un montaje fijo.
- Calibración de cubos personalizados: `calibrate_layout.py` estima la colocación de caras a partir de vistas con varias etiquetas visibles, de modo que se puede adaptar el pipeline a cubos con dimensiones, IDs y rotaciones distintos de los del layout original.
- Investigación en visión por computador y robótica: al ser un pipeline reproducible con commit fijado de DeepTag y métricas por fotograma, sirve como base para experimentos de detección de marcadores y estimación de pose, siempre dentro del uso de investigación que impone la licencia de DeepTag.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica documentada es la de la prueba sintética de referencia: tres etiquetas detectadas (0, 2 y 5) y un RMS de reproyección de 0,17 píxeles sobre `example.png`. La model card advierte que la precisión en vídeo real depende de la calibración, la visibilidad y el movimiento.

## Requisitos de hardware

- Entorno probado: Linux, Python 3.12, PyTorch 2.9.1 y CUDA 12.8; DeepTag usa CUDA cuando está disponible y CPU en caso contrario.
- VRAM estimada: no disponible (no se documenta el tamaño de los pesos de DeepTag).
- GPU recomendadas: no disponible; el único requisito explícito es compatibilidad con CUDA 12.8 para aceleración.
- Ejecución en CPU: soportada como alternativa cuando no hay CUDA; el rendimiento en CPU no está cuantificado.
- Despliegue: no es un modelo servido con vLLM, llama.cpp, Ollama ni TGI; se ejecuta como script Python (`run_cube_pose.py`) con dependencias de `requirements.txt`, el repositorio `deeptag-pytorch` fijado a un commit y la variable `DEEPTAG_DIR`.
- Latencia y throughput: no disponibles. La model card solo indica que la primera ejecución puede tardar más por la compilación de Numba en `deeptag_numba.py`.
- Dependencias opcionales: ReportLab y las herramientas de línea de comandos de Poppler para regenerar la hoja de etiquetas; SDK de ZED y sus bindings de Python para la fuente `zed`.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni comparativas con otros sistemas de estimación de pose de marcadores (por ejemplo, detectores clásicos de AprilTag o ArUco con PnP), por lo que no es posible una comparación cuantitativa. Cualitativamente, el propio pipeline permite seleccionar `--detector deeptag` frente al valor por defecto `auto`, que usa detectores clásicos, lo que sugiere que la comparación natural es entre DeepTag y los detectores clásicos de AprilTag incluidos en el flujo. No hay información sobre parámetros, contexto, rendimiento ni licencia de esas alternativas en la documentación disponible.

## Limitaciones y advertencias

- Licencia: la metadata de Hugging Face no declara licencia para el repositorio, y la dependencia DeepTag (`deeptag-pytorch`) es solo para investigación y prohíbe el uso comercial. Cualquier uso en producción comercial está bloqueado por esa restricción.
- Repositorio privado: la model card indica que se necesita una cuenta de Hugging Face con acceso a este repositorio privado para descargarlo.
- Dependencia externa fijada a un commit: `deeptag-pytorch` debe mantenerse intacto y en el commit `91c639087580a7913a65a0dce09822aac55aef63`; cambios aguas arriba pueden romper la reproducibilidad.
- Ambigüedad de pose: cuando solo se ve una cara del cubo, la orientación puede ser incierta y el campo `ambiguous` lo marca; hay que comprobarlo antes de usar la pose.
- Pose nula: si no hay estimación, `"pose": null`; el consumidor debe comprobarlo antes de leer cualquier campo de pose.
- Dependencia de calibración: la precisión en vídeo real depende de los intrínsecos calibrados (`fx,fy,cx,cy`) para la resolución de entrada y de usar metraje rectificado; unos intrínsecos incorrectos degradan la pose.
- Dependencia de visibilidad y movimiento: la model card advierte explícitamente de que la precisión en grabaciones reales depende de la calibración, la visibilidad y el movimiento.
- Sin información sobre sesgos, alucinación o cobertura multilingüe: no aplica o no está documentado, al tratarse de un sistema de visión sin componente generativo de texto.
- Sin datos de rendimiento: no hay VRAM, latencia ni throughput documentados, lo que dificulta dimensionar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/boootaooo/robot-play-apriltag
- Repositorio DeepTag (PyTorch), commit fijado: https://github.com/herohuyongtao/deeptag-pytorch/tree/91c639087580a7913a65a0dce09822aac55aef63
- Términos de uso de DeepTag: https://github.com/herohuyongtao/deeptag-pytorch/tree/91c639087580a7913a65a0dce09822aac55aef63#terms-of-use
- Paper de referencia: Zhuming Zhang, Yongtao Hu, Guoxing Yu y Jingwen Dai, *DeepTag: A General Framework for Fiducial Marker Design and Detection*, IEEE TPAMI, 2023
- Ficheros incluidos en el repositorio: `cube_layout.json`, `cube_tag_sheet.pdf`, `run_cube_pose.py`, `cube_pose_estimator.py`, `cube_model.py`, `calibrate_layout.py`, `deeptag_numba.py`, `zed_camera.py`, `make_tag_sheet.py`
