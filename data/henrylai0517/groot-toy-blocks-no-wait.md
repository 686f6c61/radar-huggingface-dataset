# HenryLai0517/groot-toy-blocks-no-wait

## Resumen

`HenryLai0517/groot-toy-blocks-no-wait` es un ajuste fino (fine-tuning) del modelo fundacional de robótica NVIDIA GR00T-N1.5-3B, publicado por el usuario HenryLai0517 en Hugging Face y entrenado con la librería LeRobot. El modelo implementa una política visuomotora ("no-wait policy") para una tarea concreta de manipulación: recoger tres bloques de juguete y depositarlos en una caja en menos de 60 segundos.

Se trata de un modelo de 2.413.522.880 parámetros (unos 2,4 mil millones) con pesos en formato safetensors y un repositorio de 7,0 GB. No es un modelo de lenguaje generalista, sino una política de robótica que, a partir de observaciones visuales y del estado del robot, predice secuencias de acciones de control a 10 Hz sobre una grabación original de 60 Hz.

Su relevancia radica en que demuestra el flujo de trabajo de ajuste fino de un modelo fundacional de robótica con un conjunto de datos muy pequeño (100 demostraciones) y un procedimiento de evaluación reproducible, alcanzando 199 éxitos en 200 episodios de la evaluación pública del curso. Es un ejemplo práctico de cómo adaptar GR00T N1.5 a una tarea de manipulación específica con LeRobot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo fundacional de robótica (visuomotor) basado en NVIDIA GR00T-N1.5-3B; detalles internos no disponibles |
| Parametros totales | 2.413.522.880 (aprox. 2,4 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | no disponible en la ficha; sujeta a la licencia del modelo base nvidia/GR00T-N1.5-3B |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Tamano del repositorio | 7,0 GB |
| Modelo base | nvidia/GR00T-N1.5-3B |
| Dataset de entrenamiento | HenryLai0517/toy-blocks-no-wait (100 demostraciones) |
| Frecuencia de control | 10 Hz (sobre grabación de 60 Hz) |
| Horizonte de accion | 16 objetivos por prediccion (1,6 s); se ejecutan los primeros 8 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de NVIDIA GR00T-N1.5-3B, un modelo fundacional de robótica que combina un componente de visión-lenguaje con un módulo de política de acciones. En este ajuste, el componente de visión-lenguaje se mantiene congelado y se entrena únicamente la parte de política de acciones sobre el dataset `HenryLai0517/toy-blocks-no-wait`, compuesto por 100 demostraciones de la tarea de recogida de bloques.

El entrenamiento se realizó con LeRobot durante 20.000 pasos, con tamaño de lote 32, semilla 1000 y tasa de aprendizaje de 1e-4 con decaimiento coseno hasta 1e-5 en el paso 10.000. La política opera a 10 Hz sobre una grabación de 60 Hz: cada sexta orden registrada se toma como objetivo (según `action_stride.json`) y cada predicción cubre 16 objetivos (1,6 s). Durante el despliegue, el robot ejecuta los primeros 8 objetivos interpolados de vuelta a 60 Hz y vuelve a predecir (`--policy_action_horizon=8`), procedimiento que el script `scripts/rollout.py` del grupo lee desde `action_stride.json`.

## Capacidades

- Predicción de acciones visuomotoras para manipulación robótica a partir de observaciones visuales y del estado del robot.
- Control de una tarea específica de recogida de bloques: depositar tres bloques en una caja en menos de 60 s.
- Operación a 10 Hz con horizonte de predicción de 16 objetivos y ejecución de los primeros 8 interpolados a 60 Hz.
- Integración con el ecosistema LeRobot para entrenamiento y despliegue.
- Evaluación reproducible mediante `eval/toy_blocks_collection_eval.py` (semilla 42).
- No se documentan capacidades de generación de texto, razonamiento general, código, matemáticas, tool calling, agentes ni multilingüismo; es un modelo de robótica, no un LLM.

## Casos de uso

- Recogida automatizada de bloques en un entorno de laboratorio o de curso: el modelo ejecuta la política "no-wait" para recoger tres bloques y colocarlos en una caja en menos de 60 s, con una tasa de éxito de 199/200 episodios en la evaluación pública.
- Banco de pruebas para investigación en robótica: sirve como referencia reproducible (semilla 42, script de evaluación incluido) para comparar políticas de manipulación o técnicas de ajuste fino sobre GR00T N1.5.
- Ajuste fino con pocos datos: demuestra que 100 demostraciones y 20.000 pasos de entrenamiento con LeRobot bastan para adaptar un modelo fundacional de robótica a una tarea concreta.
- Docencia y formación en LeRobot: el repositorio incluye el flujo completo (dataset, `action_stride.json`, `scripts/rollout.py`, script de evaluación) útil para enseñar el ciclo de entrenamiento y despliegue de políticas visuomotoras.
- Punto de partida para tareas de pick-and-place similares: la receta de entrenamiento (batch 32, lr 1e-4 con decaimiento coseno, VLM congelado) puede reutilizarse para adaptar GR00T N1.5 a otras tareas de manipulación con bloques u objetos pequeños.
- Integración en pipelines de robótica con LeRobot: el modelo se carga desde la librería LeRobot y puede encajarse en un bucle de control que interpola las acciones predichas a 60 Hz para el controlador del robot.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Evaluacion publica `eval/toy_blocks_collection_eval.py` (semilla 42) | 199 exitos de 200 episodios |
| Criterio de exito | Los tres bloques en la caja en menos de 60 s |
| Frecuencia de politica | 10 Hz sobre grabacion de 60 Hz |
| Horizonte de prediccion | 16 objetivos (1,6 s); ejecucion de los primeros 8 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; no son aplicables a un modelo de robótica de este tipo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 2,4 B de parametros en safetensors (7,0 GB de repositorio), la inferencia en precisión completa requiere del orden de varios GB de VRAM, pero no se especifica una cifra oficial.
- GPU recomendadas: no disponible; al tratarse de un modelo de robótica para despliegue en robot, el hardware de inferencia depende de la plataforma del robot y no se documenta.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: LeRobot (librería principal); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de política.
- Latencia y throughput estimados: no disponibles; la política opera a 10 Hz con ejecución de 8 objetivos interpolados a 60 Hz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HenryLai0517/groot-toy-blocks-no-wait | 2,4 B | no disponible | 199/200 episodios en evaluacion publica | no disponible (sujeta a la del modelo base) | Hugging Face, libreria LeRobot |
| nvidia/GR00T-N1.5-3B (modelo base) | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Otras politicas LeRobot para tareas de bloques | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas de la misma categoria. El único comparable directo identificado es el modelo base NVIDIA GR00T-N1.5-3B, del que este repositorio es un ajuste fino.

## Limitaciones y advertencias

- Modelo especializado en una única tarea (recogida de tres bloques en una caja); no generaliza a otras tareas de manipulación sin nuevo ajuste fino.
- Entrenado con solo 100 demostraciones, lo que limita la diversidad de escenarios cubiertos y puede reducir la robustez ante variaciones de iluminación, posición de objetos o del robot.
- La evaluación se realizó con una única semilla (42) y en el entorno del curso; el rendimiento en un entorno físico distinto no está garantizado.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero la política puede generar acciones incorrectas fuera de la distribución de entrenamiento.
- Restricciones de licencia: la ficha no indica licencia propia; el uso está sujeto a la licencia del modelo base nvidia/GR00T-N1.5-3B, que debe consultarse antes de cualquier uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un modelo recién publicado (creado el 2026-12-20) sin validación externa más allá de la evaluación del autor.
- No se documentan idiomas soportados ni capacidades de texto; no debe usarse como modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HenryLai0517/groot-toy-blocks-no-wait
- Dataset de entrenamiento: https://huggingface.co/datasets/HenryLai0517/toy-blocks-no-wait
- Modelo base NVIDIA GR00T-N1.5-3B: https://huggingface.co/nvidia/GR00T-N1.5-3B
- Librería LeRobot: no se proporciona enlace en la información disponible
- Script de evaluación mencionado: `eval/toy_blocks_collection_eval.py` (ruta interna del repositorio, sin URL directa en la información disponible)
- Script de despliegue mencionado: `scripts/rollout.py` (ruta interna del repositorio, sin URL directa en la información disponible)
