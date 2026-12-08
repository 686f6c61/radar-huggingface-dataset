# helen9975/pi05_telearms_v5_full

## Resumen

pi05_telearms_v5_full es un ajuste fino completo del modelo fundacional de robotica pi0.5 (`lerobot/pi05_base`) publicado por el usuario helen9975 en Hugging Face. El modelo esta especializado en control bimanual de un robot YAM (Yet Another Manipulator) para tareas de manipulacion de cubos en simulacion, y se distribuye como checkpoint de LeRobot listo para evaluacion en entornos simulados. Se trata de un modelo de politica visomotora (vision-language-action, VLA) que traduce observaciones multimodales (tres camaras a 30 Hz) en secuencias de acciones de 50 pasos.

El checkpoint final corresponde al paso 195.313 de entrenamiento, equivalente a 200 millones de muestras procesadas sobre un dataset de 864.347 demostraciones simuladas bimanuales repartidas en 104 grupos de tareas. El entrenamiento se realizo con precision bf16 y checkpointing de gradientes en 16 GPU H100 distribuidas en dos nodos, con un batch global de 1.024 y un pico de learning rate de 1,414e-4.

La relevancia de este modelo es acotada pero concreta: sirve como referencia reproducible de un pipeline de ajuste fino completo sobre pi0.5 para robotica bimanual, con hiperparametros y decisiones de ingenieria documentadas (filtro de movimiento, indice compacto de frames, tolerancia float32 de timestamps). No obstante, el autor declara explicitamente que el modelo aun no ha sido evaluado en simulacion, por lo que su rendimiento real es desconocido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en pi0.5; transformer con experto de accion |
| Parametros totales | 4.143.404.816 (~4,14 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bf16/fp32) |
| Idiomas soportados | no disponible (modelo de robotica, no orientado a lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | safetensors (estructura `pretrained_model/` de LeRobot) |

## Arquitectura y entrenamiento

El modelo parte de pi0.5 (`lerobot/pi05_base`), una politica visomotora que combina un backbone de lenguaje y vision con un experto de accion dedicado. El ajuste fino es completo: se actualizan el LLM, el codificador de vision y el experto de accion, en bf16 y con checkpointing de gradientes. La salida son chunks de 50 acciones con acciones relativas y pinzas en coordenadas absolutas, una eleccion habitual en pi0.5 para mejorar la estabilidad del control.

El entrenamiento se realizo sobre el dataset `mliu48/telearms-yam-cube-v5-realistic` (revision 052e5550), que contiene 864.347 demostraciones bimanuales simuladas en 104 grupos de tareas, equivalentes a 1.050 millones de frames a 30 Hz. Las observaciones provienen de tres camaras renderizadas imitando camaras RealSense reales en formato 16:9 y letterboxed a 224x224. Se aplico un filtro de movimiento upstream y variantes de prompt por tarea. El optimizador fue AdamW (betas 0,9 y 0,95, weight decay 0,01) con 1.000 pasos de warmup y decaimiento coseno. El codigo de entrenamiento corresponde a `helen9975/RoboEval-telearms` (`PI05_training` en el commit 9dc9e9f) sobre LeRobot 0.6.1 (commit e40b58a8) con parches locales para manejar un dataset de mil millones de frames. No se reservaron episodios de validacion (no episodes held out).

## Capacidades

- Control bimanual visomotor: genera secuencias de 50 acciones a partir de tres vistas de camara a 30 Hz.
- Manipulacion de cubos en simulacion: especializado en tareas del dataset telearms-yam-cube-v5-realistic (104 grupos de tareas).
- Percepcion multimodal: procesa tres flujos de imagen simultaneos (16:9, letterboxed a 224x224) mas estado del robot.
- Condicionamiento por prompt de tarea: soporta variantes de prompt por tarea para desambiguar objetivos.
- Acciones relativas con pinzas absolutas: formato de accion adecuado para control de efector final.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingue; es un modelo de robotica, no un asistente conversacional.

## Casos de uso

- Investigacion en imitacion bimanual: usar el checkpoint como linea base para comparar politicas VLA en tareas de manipulacion de cubos con dos brazos, aprovechando que el pipeline de entrenamiento esta documentado y es reproducible.
- Ajuste fino posterior (fine-tuning): partir de este checkpoint para adaptarlo a un nuevo conjunto de tareas o a un robot fisico YAM, dado que ya esta especializado en el dominio telearms.
- Evaluacion de robustez a cambios de camara: como las observaciones se renderizaron imitando camaras RealSense, sirve para estudiar la transferencia simulacion-real en percepcion.
- Generacion de datos sinteticos de politica: emplear las trayectorias generadas por el modelo como datos aumentados para entrenar politicas mas ligeras.
- Benchmarking de infraestructura: el modelo, con ~4,14 mil millones de parametros y 18,7 GB de repo, es un caso practico para medir throughput de inferencia de politicas VLA en distintos backends.
- Estudio de escalado de datos: al haberse entrenado con 200 millones de muestras sobre 864.347 demostraciones, permite analizar el efecto del sobremuestreo y del filtrado de movimiento en el rendimiento final.
- Docencia y divulgacion: ejemplo completo de un ajuste fino de pi0.5 con hiperparametros, hardware y decisiones de ingenieria publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el modelo aun no ha sido evaluado en simulacion.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~4,14 mil millones de parametros, en bf16 se requieren aproximadamente 8,3 GB solo para pesos; en fp32, unos 16,6 GB. A ello hay que sumar el coste de los tres flujos de vision y del experto de accion, por lo que se recomienda al menos 16-24 GB de VRAM en bf16.
- GPU recomendadas: el entrenamiento se realizo en 16 H100 (2 nodos x 8). Para inferencia, una A100 (40/80 GB) o H100 ofrecen margen holgado; una RTX 4090 (24 GB) es plausible en bf16 con batch pequeno.
- Cabe en GPU de consumo: probablemente si en RTX 4090 (24 GB) y RTX 3090 (24 GB) con precision bf16 y batch 1; en GPUs de 12-16 GB requeriria cuantizacion, no documentada.
- Opciones de despliegue: LeRobot 0.6.1 (libreria nativa del checkpoint), con soporte de PyTorch. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no estan orientados a politicas VLA.
- Latencia y throughput: no disponibles. El modelo genera chunks de 50 acciones, lo que amortigua el coste por paso de control, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_telearms_v5_full | ~4,14 mil millones | no disponible | VLA bimanual (YAM, cubos) | no disponible | Hugging Face (46 descargas) |
| lerobot/pi05_base | no disponible en la informacion | no disponible | VLA fundacional generalista | no disponible | Hugging Face |
| Otros fine-tunes de pi0.5 | no disponible | no disponible | Robotica diversa | variable | Hugging Face |

La comparacion cuantitativa con alternativas no es posible con la informacion disponible; no se han publicado metricas de rendimiento de este checkpoint ni de sus comparables directos en la informacion proporcionada.

## Limitaciones y advertencias

- Sin evaluacion: el autor declara que el modelo no ha sido evaluado en simulacion, por lo que no hay evidencia de rendimiento.
- Dominio muy estrecho: entrenado exclusivamente con demostraciones simuladas de manipulacion de cubos con robot YAM bimanual; la generalizacion a otras tareas o morfologias es incierta.
- Sin episodios de validacion: no se reservaron episodios held out, lo que impide medir sobreajuste con los datos publicados.
- Licencia no especificada: al no indicarse licencia, el uso comercial queda en un limbo legal; debe contactarse con el autor antes de cualquier despliegue productivo.
- Riesgo de alucinacion en el sentido de acciones fisicamente invalidas o no seguras: como todo modelo de politica, puede generar trayectorias incorrectas; requiere capas de seguridad en el controlador del robot.
- Idiomas no aplicables: es un modelo de robotica, no un modelo de lenguaje conversacional; el condicionamiento por prompt es limitado a las variantes de tarea del dataset.
- Sesgos de simulacion: las camaras renderizadas imitan RealSense, pero persiste la brecha simulacion-real; no hay validacion en hardware fisico documentada.
- Repositorio grande (18,7 GB) y dependencia de una version concreta de LeRobot (0.6.1 con parches), lo que complica la reproducibilidad fuera de ese entorno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/helen9975/pi05_telearms_v5_full
- Dataset de entrenamiento: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-realistic
- Modelo base pi0.5: https://huggingface.co/lerobot/pi05_base
- Codigo de entrenamiento (repo del autor): https://github.com/helen9975/RoboEval-telearms (referencia `PI05_training` @ 9dc9e9f)
- LeRobot: https://github.com/huggingface/lerobot (version 0.6.1 @ e40b58a8)
