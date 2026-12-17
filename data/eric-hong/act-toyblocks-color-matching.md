# Eric-Hong/act-toyblocks-color-matching

## Resumen

`act-toyblocks-color-matching` es una policy de robótica desarrollada por Eric-Hong para el proyecto de curso NYCU Physical AI 2026 (Grupo 4, nivel avanzado). Resuelve una tarea de manipulación con un brazo Franka: colocar un puente, un cilindro y un triángulo en las cajas del mismo color, sin que la instrucción mencione nunca el color. Se publica en Hugging Face bajo el ecosistema LeRobot con formato safetensors y 51.822.672 parámetros totales.

El modelo no es un checkpoint ACT estándar de LeRobot: combina una red ACT (ResNet18, chunk size 100) con una red adicional denominada `model.matcher.*` (BlockMatcher, unos 0,11 M de parámetros) que LeRobot no reconoce y que requiere el código de una rama específica del repositorio del proyecto. El BlockMatcher lee la imagen frontal al inicio del episodio, compara cada bloque con cada caja y emite 9 probabilidades (3 bloques x 3 cajas) que se concatenan a las 9 posiciones articulares como entrada de la ACT.

Es relevante porque demuestra generalización a colores no vistos en las demostraciones (48/50 en el test novel) mediante una segunda fase de entrenamiento con objetivos contrafactuales, y porque separa explícitamente la percepción de color (matcher) del control motor (ACT). Todo el entrenamiento e inferencia se realiza en simulación (Isaac Sim), con 180 demostraciones scriptadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) con backbone ResNet18 + red auxiliar BlockMatcher |
| Parametros totales | 51.822.672 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; chunk size 100 pasos de acción) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

La policy combina dos componentes. El primero es una ACT de LeRobot con backbone ResNet18 y chunk size 100, que recibe 9 posiciones articulares más las 9 probabilidades del matcher, junto con las imágenes frontal y de muñeca, y produce 8 valores de salida (7 objetivos articulares y el estado del gripper). El segundo es el BlockMatcher, una red de aproximadamente 0,11 M de parámetros que opera sobre ventanas fijas de la imagen frontal al inicio del episodio y devuelve 9 probabilidades (3 bloques x 3 cajas). La inferencia usa temporal ensembling con `temporal_ensemble_coeff = 0.01` y `n_action_steps = 1`, configurado en `config.json`.

El entrenamiento se realizó en dos fases sobre el dataset `toyblocks-color-matching-v1` (180 demostraciones scriptadas, 5 colores, siempre tres colores de bloque distintos): primero 200k pasos (`act_cm_match_v1`) y después 40k pasos con objetivos contrafactuales, en los que las cajas objetivo se intercambian aleatoriamente y las etiquetas de acción se sustituyen por las de otra demostración que realmente va a esa caja. No se grabó ninguna demostración con bloques del mismo color; el matcher se entrenó con etiquetas de color.

## Capacidades

- Control robótico de manipulación con brazo Franka en simulación (Isaac Sim), tarea de emparejamiento de bloques por color.
- Percepción de color mediante el BlockMatcher sobre imagen frontal, sin instrucción textual de color.
- Generalización a colores no vistos en las demostraciones (test novel: 48/50).
- Manejo de escenarios con bloques del mismo color (same2 y same1: 50/50 cada uno).
- Salida de acciones en chunk (chunk size 100) con temporal ensembling.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es una policy de robótica, no un modelo de lenguaje.
- No dispone de modo thinking, visión general ni audio.

## Casos de uso

- Evaluación de políticas de imitación en simulación: el modelo se integra en el pipeline de evaluación del repositorio del proyecto (`scripts/rollout.py`) con 4 entornos paralelos, 60 s de límite y semilla 42, lo que permite reproducir los tests seen, novel, same2 y same1.
- Investigación en generalización a colores no vistos: el test novel (48/50 con IC Wilson 95% [86,5-98,9%]) sirve como referencia para estudiar cómo los objetivos contrafactuales mejoran la generalización fuera de distribución.
- Estudio de arquitecturas desacopladas percepción-control: separar el BlockMatcher (percepción de color) de la ACT (control motor) facilita analizar el impacto de errores de percepción en el éxito de la tarea.
- Docencia y proyectos de robótica: el checkpoint y su dataset de 180 demostraciones scriptadas son un material reproducible para cursos de robótica y aprendizaje por imitación.
- Benchmark interno de políticas ACT: los resultados con IC Wilson permiten comparar variantes de ACT sobre la misma tarea y entorno.
- Prototipado de tareas de clasificación por color en entornos simulados: el matcher puede reutilizarse como módulo de percepción en tareas similares con ventanas de imagen fijas.

## Benchmarks y rendimiento

Resultados publicados en la model card: 50 episodios por test, semilla 42, 4 entornos paralelos, límite de 60 s, intervalo de confianza Wilson al 95%.

| Test | Éxito | IC Wilson 95% |
|---|---|---|
| seen: 3 de los 5 colores de entrenamiento | 50/50 | [92,9-100%] |
| novel: 3 de 5 colores ausentes en las demostraciones | 48/50 | [86,5-98,9%] |
| same2: dos bloques comparten color | 50/50 | [92,9-100%] |
| same1: los tres bloques tienen un color | 50/50 | [92,9-100%] |

El entorno es el de la rama enlazada del repositorio y difiere del entorno de la rama `main` del equipo (cámara, posiciones de cajas, colores y escenas de test), por lo que los resultados de ambas ramas no son comparables directamente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo ocupa 0,2 GB y los pesos suman 51,8 M de parámetros, por lo que la inferencia cabe en cualquier GPU con varios GB de VRAM.
- GPU recomendadas: el script de evaluación usa `--device=cuda`; no se especifican modelos concretos.
- GPU de consumo: por el tamaño del modelo (51,8 M de parámetros) es esperable que quepa en GPUs de consumo, aunque no se confirma en la documentación.
- Opciones de despliegue: inferencia mediante `scripts/rollout.py` del repositorio del proyecto, con Isaac Sim (`--enable_cameras`) y 4 entornos paralelos. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La model card no incluye comparativas con otras políticas ACT ni con otros checkpoints de robótica.

## Limitaciones y advertencias

- La segunda fase de entrenamiento se diseñó después de que la versión anterior fallara en same2 con semilla 42 (1/50), por lo que los resultados en escenarios de mismo color no constituyen un test ciego.
- El matcher opera sobre ventanas de imagen fijas: la cámara y las posiciones de las cajas deben mantenerse como en la tarea. El matcher se entrenó con etiquetas de color.
- Los colores se leen una sola vez, al inicio del episodio; los dos fallos del test novel provienen de leer mal un bloque blanco.
- Un único seed de entrenamiento y solo simulación: no hay validación en robot real.
- No es un checkpoint ACT estándar de LeRobot: contiene `model.matcher.*`, que LeRobot no reconoce, y requiere el código de la rama `ACT_Eric` del repositorio del proyecto.
- Los resultados no son directamente comparables con los de la rama `main` del repositorio del equipo por diferencias en el entorno.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Riesgo de alucinación no aplicable (no es un modelo de lenguaje); el riesgo relevante es el error de percepción de color del matcher.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Eric-Hong/act-toyblocks-color-matching
- Dataset: https://huggingface.co/datasets/Eric-Hong/toyblocks-color-matching-v1
- Repositorio del proyecto (rama ACT_Eric): https://github.com/DerekKO226/physical-ai26-course-project-advanced-level/tree/ACT_Eric
