# DirghaAI/robot-arm-01-act

## Resumen

DEX ARM 01 ACT es una política de aprendizaje por imitación basada en Action Chunking with Transformers (ACT), entrenada para controlar una mano diestra biomimética de 20 grados de libertad (DoF) junto con un brazo de 7 ejes, lo que da un espacio de estado y acción de 27 dimensiones. El modelo forma parte del subsistema de manipulación de la arquitectura humanoide RAMA y ha sido desarrollado por DirghaAI (con ingeniería y entrenamiento de la política atribuidos a Salik Shah).

La política resuelve el problema de la manipulación diestra de precisión en robótica: en lugar de predecir acciones paso a paso, genera bloques de 100 pasos de acción (action chunking) a partir del estado articular actual, lo que reduce el error de acumulación y mejora la estabilidad en tareas de contacto. Está entrenada sobre el dataset de simulación `salik/dex-arm-01-sim` (37 episodios, 1.722 fotogramas a 30 FPS) en el entorno físico DeepMind MuJoCo 3.x.

Su relevancia radica en que combina una mano antropomórfica de 5 dedos y 20 DoF activos con un brazo de 7 ejes en un único espacio de control de 27 dimensiones, algo poco habitual en políticas ACT públicas, y se distribuye con licencia Apache 2.0 y en formato compatible con LeRobot, lo que facilita su reproducción en simulación y su despliegue en hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Action Chunking with Transformers (ACT): encoder-decoder Transformer con espacio latente CVAE |
| Parametros totales | 40.267.483 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; ventana de predicción de 100 pasos de acción (chunk size) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot, PyTorch) |

## Arquitectura y entrenamiento

La política sigue la arquitectura ACT (Action Chunking with Transformers), un Transformer encoder-decoder con un espacio latente de tipo CVAE que condiciona la generación de acciones en la variabilidad de las demostraciones. La entrada es el estado articular (`observation.state`) de dimensión 27 (20 articulaciones de la mano más 7 del brazo) y la salida es un bloque de 100 pasos de acción con comandos de posición objetivo de las 27 articulaciones. El entrenamiento se realizó durante 20.000 pasos sobre una GPU Tesla T4, con optimizador AdamW (learning rate 1e-5, weight decay 1e-4), función de pérdida L1 de posición más divergencia KL con peso beta = 10,0, y ensamblado temporal exponencial sobre predicciones de chunk solapadas con tau = 0,01.

El dataset de entrenamiento es `salik/dex-arm-01-sim`, generado en simulación con MuJoCo 3.x (runtime WASM) y compuesto por 37 episodios y 1.722 fotogramas a 30 FPS. No se han documentado innovaciones adicionales como decodificación especulativa, atención lineal o entrenamiento con RLHF/DPO; el método es puramente aprendizaje por imitación supervisado con action chunking.

## Capacidades

- Generación de bloques de 100 pasos de acción (action chunking) para control continuo de 27 articulaciones.
- Control coordinado de mano diestra antropomórfica de 5 dedos (20 DoF activos) y brazo de 7 ejes.
- Aprendizaje por imitación a partir de demostraciones simuladas en MuJoCo.
- Ensamblado temporal de predicciones solapadas para suavizar la trayectoria.
- Inferencia en PyTorch mediante la clase `ACTPolicy` de LeRobot.
- No dispone de generación de texto, razonamiento lingüístico, visión, tool calling ni capacidades multilingües: es un modelo exclusivamente de robótica.

## Casos de uso

- Manipulación diestra en simulación: ejecutar la política dentro de MuJoCo para validar agarres y trayectorias de la mano de 20 DoF antes de transferir al hardware físico, aprovechando que el modelo se entrenó en el mismo entorno.
- Prototipado de políticas ACT para humanoides: usar esta política como referencia o punto de partida para el subsistema de manipulación de la arquitectura RAMA, replicando el pipeline LeRobot con el dataset `salik/dex-arm-01-sim`.
- Investigación en action chunking: comparar el efecto del tamaño de chunk (100 pasos), el peso KL (beta = 10,0) y el ensamblado temporal (tau = 0,01) sobre la estabilidad de la política en tareas de contacto.
- Benchmark de imitación en robótica diestra: servir como línea base reproducible para evaluar políticas alternativas sobre el mismo dataset de 37 episodios y 1.722 fotogramas.
- Despliegue en hardware de bajo coste: al tener 40,3 M de parámetros y pesos safetensors de 0,2 GB, la política puede ejecutarse en un equipo con GPU consumer para control en tiempo real a 30 FPS.
- Docencia y formación en robótica: ilustrar el flujo completo de LeRobot (dataset, entrenamiento ACT, inferencia con `select_action`) sobre un caso con espacio de acción de 27 dimensiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index del autor declara el nombre `dex-arm-01-act` con la lista de resultados vacía.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (40,3 M de parámetros, repo de 0,2 GB); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: Tesla T4 (la usada para el entrenamiento de 20.000 pasos), RTX 4090, A100 o H100 para entrenamiento o evaluación a gran escala; para inferencia basta una GPU consumer de gama media.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM.
- Opciones de despliegue: PyTorch con LeRobot (`ACTPolicy.from_pretrained`), y simulación en MuJoCo 3.x (runtime WASM). No se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible; el autor solo indica que el dataset se capturó a 30 FPS.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. Como referencia cualitativa, la política se apoya en el framework ACT de LeRobot, por lo que es directamente comparable con otras políticas ACT de LeRobot entrenadas sobre datasets propios, pero no se han encontrado cifras de parámetros, contexto ni rendimiento de esas alternativas en la información disponible.

## Limitaciones y advertencias

- Entrenada únicamente en simulación (MuJoCo 3.x) con 37 episodios y 1.722 fotogramas: el dataset es pequeño y no hay evidencia de transferencia zero-shot al hardware físico.
- No se han publicado benchmarks ni métricas de éxito de la política; el rendimiento real en tareas de manipulación es desconocido.
- El espacio de acción está fijado a 27 dimensiones (20 DoF de mano + 7 ejes de brazo): no es reutilizable sin reentrenamiento en plataformas con otra cinemática.
- Sin capacidades lingüísticas, de visión ni de tool calling; no debe emplearse fuera de su dominio robótico.
- Riesgo de sobreajuste a las condiciones de la simulación (fricción, masas, ruido de sensores) y de degradación ante variaciones del entorno no vistas en entrenamiento.
- Licencia Apache 2.0: permite uso comercial, investigación, simulación y despliegue en hardware, pero conviene conservar la atribución al autor y revisar las referencias de diseño mecánico citadas en la model card.
- La model card atribuye el diseño mecánico original a un tercero en X y el prompting de razonamiento y cinemática a Kimi 3.1 Pro; verificar la procedencia antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DirghaAI/robot-arm-01-act
- Dataset de demostraciones: https://huggingface.co/datasets/salik/dex-arm-01-sim
- Simulación interactiva 3D WebGL / MuJoCo: https://salikshah.com/work/dex-arm-01/
- Framework LeRobot: https://github.com/huggingface/lerobot
- Referencia del diseño mecánico original: https://x.com/crystalsssup/status/2113684128734625948
- Web del autor: https://salikshah.com
