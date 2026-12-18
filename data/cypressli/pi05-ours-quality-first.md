# CypressLI/pi05-ours-quality-first

## Resumen

`CypressLI/pi05-ours-quality-first` es un paquete de despliegue para robótica basado en el checkpoint `maple0617/pi05-robot32-30k` (revisión `5b4dab1e938b1f1b8b8e51564860c1b9929c3c3d`), sobre el que se aplica una técnica de poda adaptativa de tokens visuales en tiempo de inferencia denominada "quality-first". El modelo resuelve el problema de la sobrecarga computacional que supone procesar todas las imágenes de las cámaras de un robot (cabeza, muñeca izquierda y muñeca derecha) en cada paso de denoising de una política de tipo vision-language-action (VLA).

La propuesta concreta es una reducción adaptativa del número de tokens visuales con trayectorias aproximadas de 480 → 432 → 384 tokens, guiada por el historial de la episodio, con refresco de referencia basado en consistencia y recuperación acotada. No hay un objetivo fijo de poda global: el número de tokens se ajusta según la calidad observada. El paquete incluye checkpoint, estadísticas de normalización, tokenizador, código de inferencia, configuración, ejemplos y registros de verificación, con seis instrucciones de tarea con nombre que coinciden con el despliegue TurboVLA ROKAE.

Es relevante ahora porque propone una vía práctica para reducir el coste de inferencia de políticas VLA en robots reales sin reentrenar los pesos: la poda se aplica en inferencia y no modifica los tensores almacenados. El repositorio ocupa 24,9 GB y el archivo ZIP principal 12.454.282.628 bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política robótica pi05 (vision-language-action) con poda adaptativa de tokens visuales en inferencia |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucciones de tarea en inglés) |
| Licencia | no disponible |
| Formato de pesos | checkpoint dentro de un ZIP (`pi05_ours_quality_first-tasks-20261207.zip`); formato interno de pesos no disponible |

Otros datos técnicos declarados: batch de inferencia 1, chunk de acciones de 50 pasos, 10 pasos de denoising, entrada RGB de tres cámaras (cabeza, muñeca izquierda y muñeca derecha), y convenciones de entrada y coordenadas de acción heredadas del checkpoint puro de robot.

## Arquitectura y entrenamiento

El modelo parte del checkpoint `maple0617/pi05-robot32-30k` y no es un checkpoint entrenado por separado: la adaptación consiste en un mecanismo de poda de tokens visuales aplicado en el momento de la inferencia. La poda sigue una política "quality-first" con conteos adaptativos en torno a 480 → 432 → 384 tokens, guía por historial, refresco de referencia basado en consistencia y recuperación acotada, sin un objetivo fijo de poda global. Los pesos originales, la configuración de inferencia y los algoritmos de poda se conservan.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el checkpoint base utilizó RLHF o DPO. El repositorio es una adaptación de despliegue y no una publicación oficial del método de poda upstream; los avisos de licencia y atribución del checkpoint original se conservan dentro del ZIP.

## Capacidades

- Generación de acciones robóticas a partir de observaciones visuales RGB de tres cámaras (cabeza, muñeca izquierda y muñeca derecha).
- Inferencia de políticas VLA con chunk de acciones de 50 pasos y 10 pasos de denoising.
- Resolución de seis instrucciones de tarea con nombre mediante el parámetro `task=` (compatibilidad con la API explícita de prompt original).
- Poda adaptativa de tokens visuales en inferencia con trayectorias de 480 → 432 → 384 tokens, guía por historial, refresco de referencia por consistencia y recuperación acotada.
- Ejecución offline mediante scripts (`scripts/infer_npz.py`) con entradas en formato NPZ.
- Verificación de integridad del paquete (`scripts/verify_package.py`) y listado de tareas sin cargar pesos (`scripts/select_prompt.py --list`).
- Soporte de batch de inferencia 1 y gestión de historial por episodio (`policy.reset()` al inicio de cada episodio).
- No se declaran capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Manipulación robótica de doble brazo con instrucciones de tarea: el modelo resuelve instrucciones como `dual_arm_block_cup_placement` mediante `policy.infer(images, task=...)`, manteniendo la instrucción fija durante el episodio y reseteando el historial entre episodios.
- Despliegue en robot ROKAE con TurboVLA: las seis instrucciones con nombre coinciden con el despliegue TurboVLA ROKAE, por lo que el paquete puede conectarse directamente a ese stack de control.
- Evaluación offline de políticas antes de mover hardware: el script `infer_npz.py` permite ejecutar inferencia sobre ficheros NPZ de ejemplo sin enviar comandos a un robot físico, útil para validar entradas y salidas antes de conectar un controlador.
- Reducción de coste de inferencia en robots con GPUs limitadas: la poda adaptativa de tokens visuales (480 → 432 → 384) reduce el trabajo por paso de denoising sin reentrenar, lo que permite ejecutar la política en hardware con menos VRAM que el checkpoint completo.
- Integración en pipelines de verificación de paquetes: `verify_package.py` y `SHA256SUMS` permiten comprobar integridad y hashes de ficheros originales antes de desplegar en producción.
- Investigación en poda de tokens visuales para VLA: el paquete conserva los algoritmos de poda y la configuración de inferencia, lo que facilita reproducir y comparar la política "quality-first" frente a otras estrategias de poda.
- Prototipado de tareas con instrucciones con nombre: `select_prompt.py --list` permite enumerar las tareas disponibles sin cargar los pesos, útil para construir interfaces de selección de tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara que los registros de validación se refieren a replay offline de demostraciones de robot real y a comprobaciones de consistencia del paquete, y que no establecen éxito físico en bucle cerrado. La actualización del 2026-12-07 pasó 28 comprobaciones de parseo de prompt e interfaz por paquete con un backend numérico simulado (mock), además de comprobaciones de integridad del archivo y de hashes de ficheros originales; no se realizó ninguna nueva pasada de modelo en GPU ni prueba con robot físico para esa actualización.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 24,9 GB y el ZIP 12,45 GB, pero no se declara el tamaño en VRAM del checkpoint cargado ni el efecto de la poda sobre memoria.
- GPU recomendadas: no disponible. El ejemplo de ejecución usa `CUDA_VISIBLE_DEVICES=0`, lo que indica una única GPU, sin modelo concreto especificado.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: ejecución directa con Python 3.11 y `requirements.lock.txt` del paquete; scripts `infer_npz.py`, `verify_package.py` y `select_prompt.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. Se conoce que la inferencia usa batch 1, chunk de acciones de 50 pasos y 10 pasos de denoising, pero no se publican tiempos.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. La única referencia directa es el checkpoint base `maple0617/pi05-robot32-30k`, del que este paquete es una adaptación de despliegue con poda de tokens visuales en inferencia; no se dispone de métricas comparativas entre ambos ni frente a otras políticas VLA.

## Limitaciones y advertencias

- La validación se limita a replay offline de demostraciones de robot real y a comprobaciones de consistencia del paquete; no establece éxito físico en bucle cerrado.
- La actualización del 2026-12-07 (instrucciones de tarea con nombre) no incluyó nuevas pasadas de modelo en GPU ni pruebas con robot físico; solo 28 comprobaciones de parseo e interfaz con backend simulado.
- Es una adaptación de despliegue, no una publicación oficial del método de poda upstream.
- La poda se aplica en inferencia y no reduce los tensores de pesos almacenados; el tamaño en disco del repositorio (24,9 GB) no se reduce por este mecanismo.
- Las imágenes deben corresponder a la tarea seleccionada; la instrucción debe mantenerse sin cambios dentro de un episodio y el historial debe reiniciarse antes de uno nuevo.
- Licencia no disponible en la ficha de Hugging Face; los términos aplicables a cada componente están en los avisos y ficheros de atribución conservados dentro del ZIP, por lo que debe revisarse antes de uso comercial.
- Idiomas soportados no disponibles; las instrucciones de tarea con nombre están en inglés.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones de contexto del checkpoint base.
- El ejemplo incluido realiza inferencia offline y no envía comandos a un robot físico; antes de conectar un controlador debe leerse `README_先读我.txt` dentro del paquete.

## Enlaces

- Hugging Face: https://huggingface.co/CypressLI/pi05-ours-quality-first
- Modelo base: https://huggingface.co/maple0617/pi05-robot32-30k
- Paquete descargable: `pi05_ours_quality_first-tasks-20261207.zip` (en el repositorio de Hugging Face)
- Integridad: `SHA256SUMS` dentro del repositorio; SHA-256 del ZIP: `f1f58921287fb25d240c8d9082805e698e58da2fc2a88bb7b380fd39477446cb`
- Documentación interna del paquete: `README_先读我.txt`
