# felsager/fineart_nist_v3_bs16_lr01

## Resumen

FineART-VLA es una política robótica de extremo a extremo (VLA, vision-language-action) desarrollada por Scale AI y Hugging Face que extiende el modelo π₀.₅ añadiendo una cabeza de lenguaje entrenada. El modelo predice en lenguaje su siguiente subtarea (lo que el autor denomina System 2) y la ejecuta mediante un experto de acción basado en flow matching (System 1), aplicando una técnica de aislamiento de conocimiento para proteger el VLM preentrenado durante el ajuste fino.

El checkpoint `felsager/fineart_nist_v3_bs16_lr01` es un ajuste fino de `lerobot/pi05_base` sobre el conjunto de datos bimanual FineART, concretamente sobre el dataset `felsager/isaac_nist_v3` de 2100 episodios y 1.803.917 fotogramas a 30 FPS, con tareas de ensamblaje mecánico (engranajes y clavijas de distintos tamaños). Está pensado para controlar un robot `ur5e_hand_e` con dos cámaras (`top` y `wrist`).

Es relevante porque representa un ejemplo práctico de políticas VLA jerárquicas en robótica open source: separar el razonamiento de alto nivel (subtareas en lenguaje) del control motor de bajo nivel permite reutilizar un VLM preentrenado sin degradarlo, y todo el flujo (entrenamiento, rollout y evaluación) se apoya en el ecosistema LeRobot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en π₀.₅ (VLM + cabeza de lenguaje y experto de acción con flow matching) |
| Parametros totales | no disponible (el recuento de parámetros del Hub no está verificado; no se debe inferir tamaño de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

El modelo sigue el diseño de FineART-VLA, que extiende π₀.₅ con una cabeza de lenguaje entrenada. La política es jerárquica: un componente de "System 2" predice la siguiente subtarea en lenguaje y un experto de acción de "System 1" basado en flow matching la ejecuta. Durante el ajuste se aplica aislamiento de conocimiento (knowledge insulation) para preservar las capacidades del VLM preentrenado. El modelo base es `lerobot/pi05_base`.

El ajuste fino se realizó sobre `felsager/isaac_nist_v3` (2100 episodios, 1.803.917 fotogramas, 30 FPS) con las tareas "assemble the medium gear", "assemble the largest square peg", "assemble the largest round peg", "assemble the large gear" y "assemble the small gear". Configuración de entrenamiento: 30.000 pasos, batch size 16, optimizador AdamW, learning rate 5e-05, seed 0, LeRobot 0.6.2. El robot objetivo es `ur5e_hand_e` con cámaras `top` y `wrist`.

Entradas de la política: `observation.state` (10,), `observation.images.top` (3, 480, 640) y `observation.images.wrist` (3, 480, 640). Salida: `action` (10,).

## Capacidades

- Control robótico de extremo a extremo para un robot `ur5e_hand_e` con dos cámaras RGB a 480x640 y 30 FPS.
- Predicción de subtareas en lenguaje (System 2) y ejecución motora mediante flow matching (System 1).
- Ejecución de tareas de ensamblaje mecánico: engranajes pequeño, mediano y grande, y clavijas cuadrada y redonda de mayor tamaño.
- Política de imitación entrenada con datos de teleoperación/registro del dataset Isaac NIST v3.
- No se documentan capacidades de tool calling, agentes, razonamiento general, matemáticas ni visión fuera del bucle de control robótico.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Ensamblaje de engranajes en línea de producción: el modelo ejecuta la tarea "assemble the medium gear" recibiendo el estado articular y las imágenes de las cámaras `top` y `wrist`, adecuado porque fue entrenado específicamente sobre esa tarea en el dataset Isaac NIST v3.
- Ensamblaje de clavijas cuadradas y redondas: la política cubre las tareas "assemble the largest square peg" y "assemble the largest round peg", por lo que puede emplearse en celdas de montaje que requieran inserción de piezas de geometría distinta.
- Investigación en políticas VLA jerárquicas: sirve como referencia reproducible para estudiar la separación System 2 (subtareas en lenguaje) / System 1 (control motor con flow matching) y el aislamiento de conocimiento sobre un VLM preentrenado.
- Benchmark de imitación en robótica bimanual: el checkpoint permite comparar configuraciones de ajuste fino (batch 16, lr 5e-05, 30.000 pasos) sobre el mismo dataset y robot.
- Punto de partida para ajuste fino propio: el autor documenta el comando `lerobot-train` partiendo de `lerobot/pi05_base` para adaptar la política a nuevos datasets y robots del ecosistema LeRobot.
- Validación de pipelines de despliegue con LeRobot: el comando `lerobot-rollout` con `--strategy.type=base` permite ejecutar la política en el robot real durante un tiempo limitado (`--duration`) sin grabar episodios, útil para pruebas de integración.
- Docencia y formación en robótica de imitación: el flujo completo (instalación, calibración de hardware, grabación de datos, entrenamiento y rollout) está documentado en las guías de LeRobot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que todavía no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 285,7 GB, pero el recuento de parámetros del Hub no está verificado y no se debe inferir el tamaño de pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=felsager/fineart_nist_v3_bs16_lr01` y `--robot.type=ur5e_hand_e`). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política robótica de este tipo.
- Latencia y throughput estimados: no disponible. El bucle de control opera a 30 FPS según el dataset de entrenamiento, pero no se publican medidas de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `felsager/fineart_nist_v3_bs16_lr01` | no disponible | no disponible | sin evaluación publicada | gemma | Hub de Hugging Face |
| `lerobot/pi05_base` (modelo base) | no disponible | no disponible | no disponible | no disponible en la información | Hub de Hugging Face |
| Otras políticas FineART-VLA | no disponible | no disponible | no disponible | gemma (según la model card) | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar parámetros, contexto o rendimiento con alternativas concretas.

## Limitaciones y advertencias

- No hay resultados de evaluación en robot real publicados; el rendimiento real de la política es desconocido.
- El modelo está entrenado para un robot concreto (`ur5e_hand_e`) y dos cámaras con nombres y resolución específicos (`top` y `wrist`, 480x640); los nombres de cámara deben coincidir con las claves de observación del entrenamiento.
- El alcance de tareas es limitado a las cinco tareas de ensamblaje del dataset Isaac NIST v3; no se documenta generalización a objetos, posiciones o iluminación distintos.
- La licencia es `gemma`, con las restricciones que imponga la licencia Gemma para uso comercial; conviene revisar sus términos antes de desplegar en producción.
- El repositorio ocupa 285,7 GB, lo que implica requisitos de almacenamiento considerables para descarga y despliegue.
- No se documentan sesgos, riesgos de alucinación en lenguaje ni cobertura multilingüe; la cabeza de lenguaje se usa para predecir subtareas, no para conversación abierta.
- El recuento de parámetros del Hub no está verificado; no se deben extraer conclusiones de tamaño o VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/felsager/fineart_nist_v3_bs16_lr01
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/felsager/isaac_nist_v3
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=felsager/isaac_nist_v3
- Guía FineART-VLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/fineart_vla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento de políticas: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rápida de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Repositorio LeRobot: https://github.com/huggingface/lerobot
