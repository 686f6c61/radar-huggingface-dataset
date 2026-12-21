# Duck2151/DIG-Model

## Resumen

DIG (Dynamic In-Context Grounding) es una política de manipulación robótica de tipo vision-language-action (VLA) desarrollada por Duck2151, construida sobre un transformer Emu3 inicializado a partir del modelo UniVLA de Yuqi1997. El modelo resuelve el problema de guiar a un robot en una tarea de manipulación utilizando una única demostración humana en vídeo, sin necesidad de ingeniería de recompensas ni de entrenamiento específico por tarea. En cada llamada a la política, DIG predice qué momento de la demostración corresponde a la siguiente observación del robot y actualiza una ventana de referencia de cuatro fotogramas a medida que avanza la tarea.

La relevancia del modelo radica en su enfoque de aprendizaje en contexto (in-context learning) aplicado a robótica: un mismo checkpoint puede ejecutar tareas vistas y no vistas a partir de una demostración humana, lo que reduce drásticamente el coste de adaptación a nuevas tareas. El modelo se distribuye bajo licencia Apache 2.0, con pesos en formato safetensors y un tamaño de repositorio de 34,7 GB. El checkpoint de política liberado corresponde al paso 600.000 de un entrenamiento configurado para 1.000.000 de pasos con una schedule de learning rate cosenoidal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Emu3 (vision-language-action) con experto de acción continuo |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de referencia de 4 fotogramas) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones cuantizadas publicadas) |
| Idiomas soportados | ingles (descripciones de tarea) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (17,68 GB para el checkpoint de política `DIG/`) |
| Modelo base | Yuqi1997/UniVLA (revision `df6c94ff...`, subcarpeta `WORLD_MODEL_POSTTRAIN`) |
| Tokenizador de vision | BAAI/Emu3-VisionTokenizer (revision `c81f916a...`) |
| Tokenizador de texto | BAAI/Emu3-Stage1 (revision `083e245a...`) |
| Entrada | Video de referencia humano, descripcion en ingles, 2 vistas RGB, 7 posiciones articulares Panda, estado del gripper |
| Salida | Secuencia de acciones de 8 dimensiones (7 incrementos de posicion articular + 1 comando de gripper) |
| Dataset de entrenamiento | Duck2151/HIT-Data |

## Arquitectura y entrenamiento

DIG utiliza un transformer Emu3 como backbone, inicializado desde el checkpoint UniVLA (`WORLD_MODEL_POSTTRAIN`). Un tokenizador de vision Emu3 congelado codifica las imagenes de entrada. El backbone predice tokens de observacion futura y un indice de fotograma de referencia local. Sobre el backbone se acopla un experto de accion continuo que combina caracteristicas extraidas de tres capas del backbone para predecir secuencias de acciones de 8 dimensiones (7 incrementos de posicion articular del brazo Panda y 1 comando de gripper).

El entrenamiento se realizo sobre el dataset HIT-Data durante 600.000 pasos de un total de 1.000.000 configurados con una schedule de learning rate cosenoidal. La inicializacion parte de los pesos de UniVLA y el entrenamiento utiliza el tokenizador de vision Emu3. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica principal es el mecanismo de grounding dinamico en contexto: en cada paso de inferencia, el modelo alinea la observacion actual del robot con el fotograma correspondiente de la demostracion humana, actualizando una ventana de referencia de cuatro fotogramas que se usa para condicionar la prediccion de acciones.

## Capacidades

- Manipulación robótica guiada por demostración humana en vídeo: ejecuta tareas de manipulación a partir de una única demostración, sin entrenamiento específico por tarea.
- Aprendizaje en contexto (in-context learning): un mismo checkpoint puede abordar tareas vistas y no vistas.
- Grounding dinámico: alinea temporalmente la observación del robot con la demostración humana, gestionando diferencias de velocidad entre el humano y el robot.
- Predicción de observaciones futuras: el backbone genera tokens de observación futura además del índice de referencia local.
- Control continuo de bajo nivel: el experto de acción produce incrementos de posición articular (7 DOF) y comando de gripper.
- Comprensión de descripciones de tarea en inglés: el modelo recibe una descripción textual de la tarea junto con las vistas de cámara.
- Integración con el simulador y evaluador de HIT-Bench.
- No se ha documentado soporte de tool calling, function calling, agentes multi-paso ni capacidades de visión general fuera del contexto robótico.

## Casos de uso

- Evaluación de políticas de manipulación en HIT-Bench: el checkpoint `DIG/` está entrenado para evaluarse en las 6 tareas vistas y 8 tareas no vistas del benchmark, con 20 episodios por tarea y semilla (120 episodios vistos y 160 no vistos por semilla). Es adecuado porque el evaluador de HIT-Bench proporciona exactamente las entradas que el modelo espera (vídeo de referencia, descripción, dos vistas RGB, estado articular y gripper).
- Aprendizaje en contexto para nuevas tareas de manipulación: un robot puede recibir una demostración humana de una tarea nueva y ejecutarla sin reentrenamiento, gracias al mecanismo de grounding dinámico sobre la ventana de referencia de cuatro fotogramas.
- Investigación en imitación robótica: el modelo sirve como punto de partida para experimentos de imitación con demostraciones humanas, ya que se liberan tanto los pesos de política como la inicialización de UniVLA para reentrenar desde cero.
- Adaptación a diferencias de velocidad humano-robot: en escenarios donde el operador humano demuestra la tarea a una velocidad distinta a la del robot, el modelo predice el fotograma correspondiente en cada paso, lo que permite ejecutar la misma trayectoria a otra cadencia.
- Control de brazo Panda en entornos simulados: el experto de acción produce comandos de 8 dimensiones compatibles con el brazo Panda del simulador de HIT-Bench, lo que permite integrarlo en pipelines de evaluación reproducibles con semillas fijas (7, 42, 123, 234, 345).
- Reproducción de experimentos y comparación de tasas de éxito: los scripts `eval_seen.sh` y `eval_unseen.sh` generan informes `evaluation_report.txt` por semilla, lo que facilita la comparación rigurosa de tasas de éxito entre checkpoints o configuraciones.
- Formación y prototipado en robótica: el repositorio incluye instrucciones para descargar la inicialización de UniVLA y lanzar `scripts/train.sh`, lo que permite reproducir el entrenamiento o reanudar desde checkpoints locales con estados de optimizador y scheduler.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el protocolo de evaluación en HIT-Bench (6 tareas vistas, 8 tareas no vistas, 20 episodios por tarea y semilla, semillas 7, 42, 123, 234 y 345), pero no incluye cifras de tasa de éxito ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El checkpoint de política `DIG/` ocupa 17,68 GB en safetensors, por lo que se requiere una GPU con al menos ~20 GB de VRAM para cargar los pesos en precisión completa; no se han publicado versiones cuantizadas.
- GPU recomendadas: no disponible. La model card indica que la evaluación requiere Linux, una GPU NVIDIA y EGL, sin especificar modelos concretos.
- Cabe en GPU consumer: no disponible. Con 17,68 GB de pesos, encajaría en GPUs consumer de 24 GB (por ejemplo, RTX 4090) solo si la carga y los buffers de inferencia caben en ese margen, extremo que no se confirma en la documentación.
- Opciones de despliegue: el modelo se ejecuta mediante la implementación y el simulador del repositorio del proyecto (`https://github.com/DuckSQ-BIT/DIG`), con scripts `eval_seen.sh` y `eval_unseen.sh`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DIG-Model | VLA (Emu3 + experto de acción) | no disponible | no disponible (ventana de 4 fotogramas) | Apache 2.0 | Hugging Face (Duck2151/DIG-Model) |
| UniVLA (Yuqi1997/UniVLA) | VLA base (inicialización de DIG) | no disponible | no disponible | no disponible | Hugging Face (Yuqi1997/UniVLA) |
| Emu3 (BAAI/Emu3-Stage1, Emu3-VisionTokenizer) | Modelo multimodal / tokenizador de visión | no disponible | no disponible | no disponible | Hugging Face (BAAI) |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a tipo, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. No se documentan sesgos específicos del modelo.
- Riesgo de alucinación: no disponible de forma explícita; al ser una política de acción, el riesgo se manifiesta como predicciones de acción incorrectas o desalineadas con la demostración, no como texto inventado.
- Limitaciones de contexto o idioma: las descripciones de tarea solo se soportan en inglés; el modelo está diseñado para el entorno de HIT-Bench (brazo Panda, dos vistas RGB, estado articular y gripper) y no se documenta su funcionamiento fuera de ese dominio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base UniVLA y los tokenizadores Emu3 tienen licencias propias que deben verificarse por separado antes de un uso comercial.
- Caveats para producción: el modelo requiere la implementación específica de DIG (clases de modelo, normalización de acciones y lógica de ventana de referencia) y no es un checkpoint genérico cargable con frameworks estándar. La evaluación necesita Linux, GPU NVIDIA y EGL. El checkpoint liberado corresponde al paso 600.000 de una schedule de 1.000.000, por lo que no es el modelo al final del entrenamiento. El repositorio tiene 0 descargas y 0 likes, lo que indica que no hay validación comunitaria publicada.
- El tamaño del repositorio (34,7 GB) incluye tanto el checkpoint de política como los archivos de inicialización; la descarga selectiva con `--include "DIG/*"` reduce el volumen a 17,68 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Duck2151/DIG-Model
- Checkpoint de política: https://huggingface.co/Duck2151/DIG-Model/tree/main/DIG
- Dataset HIT-Data: https://huggingface.co/datasets/Duck2151/HIT-Data
- Repositorio del proyecto DIG: https://github.com/DuckSQ-BIT/DIG
- Inicialización UniVLA: https://huggingface.co/Yuqi1997/UniVLA/tree/df6c94ff872f4fc056693e507c033ca390694118/WORLD_MODEL_POSTTRAIN
- Tokenizador de visión Emu3: https://huggingface.co/BAAI/Emu3-VisionTokenizer
- Emu3-Stage1 (tokenizador de texto): https://huggingface.co/BAAI/Emu3-Stage1
