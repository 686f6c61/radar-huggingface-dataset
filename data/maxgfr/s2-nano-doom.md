# maxgfr/s2-nano-doom

## Resumen

s2-nano-doom es un modelo de decisión de muy pequeño tamaño (596.737 parámetros reportados en safetensors, 701.568 bytes en su fichero GGUF) desarrollado por maxgfr, publicado bajo licencia Apache 2.0 y orientado a la clasificación de texto como interfaz de decisión. No es un modelo generativo de lenguaje: lee 14 números medidos del estado de un shooter en primera persona tipo Doom y elige una de 8 acciones cada 4 ticks, con un veto de reflejo codificado que impide moverse hacia bolas de fuego o disparar sin munición. Emplea la arquitectura s2 (ternaria, con early-exit y sin compuertas de mezcla) y comparte linaje con s2-nano (1.532.033 parámetros), del que es un ajuste fino especializado.

El interés del modelo es metodológico más que de producto: demuestra que una red de menos de un millón de parámetros, cuantizada en ternario y ejecutable en WASM, puede igualar a un oráculo en una tarea concreta de control reactivo. En el conjunto cerrado de evaluación sky-arena (50 episodios por juego, semilla 7) alcanza el 100 % de completitud en el juego tipo Doom con una tasa de bajas de 0,75 (igual al oráculo) y cero muertes, además de 197,6 tuberías de media en Flappy Drone y un 72 % en Obstacle Dodge (oráculo: 78 %).

Es relevante ahora por su extrema eficiencia: 740 µs nativos y 1.282 µs en WASM por consulta en un Apple M5, lo que lo sitúa en el espacio de los modelos de decisión embebidos y de bucle cerrado, no en el de los LLM. Su alcance es deliberadamente estrecho: solo inglés, solo el motor skycmd, y sin puerta de pre-registro fijada antes de su publicación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | s2 (red de decisión ternaria con early-exit, sin compuertas) |
| Parámetros totales | 596.737 (safetensors); 701.568 bytes en GGUF |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada fija de 14 números de estado) |
| Tipos de cuantización | ternaria (pesos ternarios nativos, QAT) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (incluye tokenizador, temperaturas y umbrales de salida) |

## Arquitectura y entrenamiento

La arquitectura s2 es una red de decisión ternaria con salidas tempranas (early-exit) y sin compuertas, pensada para clasificación de bajo coste. El modelo recibe un vector de 14 números medidos del estado del juego cada 4 ticks y emite una de 8 acciones; un componente de reflejo codificado a mano actúa como veto sobre las salidas de la red. Los pesos son ternarios desde el entrenamiento (QAT), lo que explica el tamaño de 702 KB del artefacto GGUF, que empaqueta además tokenizador, temperaturas y umbrales de salida.

El entrenamiento se realizó en Rust con mlx-rs sobre Apple Silicon mediante el script `scripts/train-doom.sh`, partiendo de s2-nano-g2, un checkpoint de s2-nano mejorado con DAgger. El proceso incluye preentrenamiento de lenguaje enmascarado numérico, entrenamiento de decisión con supervisión profunda sobre las salidas y dos rondas completamente ternarias: primero con datos del oráculo de Doom y después con una ronda DAgger sobre los cuatro juegos, sobre la base de los datos de decisión s2 (conjuntos de decisiones tipadas, datasets clásicos convertidos en preguntas tipadas y estados de juego etiquetados por oráculos exactos). Parte de los datos se generó con GLM-5.3-Flash (pesos abiertos, MIT). Las rondas DAgger de Doom no están publicadas; los episodios de juego sí están en skycmd-trajectories.

## Capacidades

- Clasificación de decisión: mapea un vector de 14 números de estado a una de 8 acciones discretas.
- Control reactivo en bucle cerrado dentro del motor skycmd, con lectura de estado cada 4 ticks.
- Veto de reflejo codificado: bloquea movimientos hacia bolas de fuego y disparos con arma vacía.
- Juego tipo Doom sobre rejilla con arte de Freedoom (BSD-3-Clause, sin activos de id Software).
- Evaluación cruzada en otros juegos del entorno: Flappy Drone y Obstacle Dodge.
- Ejecución en navegador, Node, Python, CLI y servidor a través del motor skycmd.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento.
- Capacidad multilingüe: únicamente inglés.

## Casos de uso

- Agente reactivo en un shooter tipo Doom: el modelo consume los 14 números de estado cada 4 ticks y selecciona la acción; su latencia de 740 µs nativos permite mantener el bucle de control sin afectar la tasa de fotogramas.
- Evaluación de políticas de decisión en entornos de rejilla: sirve como referencia de bajo coste para comparar oráculos y políticas aprendidas en los juegos de sky-arena (Doom, Flappy Drone, Obstacle Dodge).
- Despliegue embebido en navegador: al compilarse a WASM y ejecutarse en 1.282 µs por consulta, puede integrarse en demos interactivas del Space de Hugging Face sin backend dedicado.
- Investigación sobre cuantización ternaria: su tamaño de 702 KB y su entrenamiento QAT lo convierten en banco de pruebas para estudiar el impacto del ternario en tareas de clasificación con early-exit.
- Docencia y divulgación de sistemas uno: ejemplifica una política de reflejo pura (system-one) frente a planificación deliberativa, útil para explicar arquitecturas de decisión rápidas.
- Pruebas de integración del motor skycmd: al ser un artefacto GGUF autocontenido con tokenizador y umbrales, sirve para validar el pipeline `skycmd decide` en CLI, servidor y Python.

## Benchmarks y rendimiento

Resultados en bucle cerrado sobre sky-arena, 50 episodios por juego, semilla 7:

| Juego | Resultado |
|---|---|
| Doom-like | 100 % de completitud, tasa de bajas 0,75 (igual al oráculo), 0 muertes |
| Flappy Drone | 197,6 tuberías de media (2 choques en 50) |
| Obstacle Dodge | 72 % (oráculo: 78 %) |

Latencia por consulta de Doom: 740 µs nativos y 1.282 µs en WASM sobre Apple M5.

No se han publicado resultados de benchmarks estándar de NLP (MMLU, HumanEval, GSM8K) en la información disponible, y el modelo no está diseñado para esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos (701.568 bytes); el consumo real lo determina el motor skycmd, no el modelo.
- GPU recomendadas: no requiere GPU; se ejecuta en CPU y en WASM. Los datos de latencia proceden de un Apple M5.
- Cabe en cualquier GPU de consumo, e incluso en entornos sin GPU (navegador, Node, CLI).
- Opciones de despliegue: exclusivamente el motor skycmd (`cargo install --git https://github.com/maxgfr/skycmd sky-serve`; `skycmd decide --model s2-nano-doom.gguf --request req.json --pretty`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 740 µs nativos y 1.282 µs en WASM por pregunta de Doom; el throughput no se especifica.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| s2-nano-doom | 596.737 | no disponible (14 números de estado) | Decisión en shooter tipo Doom | Apache 2.0 | GGUF en HF, motor skycmd |
| s2-nano | 1.532.033 | no disponible | Decisión general s2 | no disponible en la información | HF |
| s2-nano-g2 | no disponible | no disponible | Checkpoint de s2-nano mejorado con DAgger | no disponible en la información | HF |

No se dispone de datos de benchmarks comparables entre estos modelos en la información proporcionada; la comparación se limita a linaje, tamaño y tarea.

## Limitaciones y advertencias

- Ámbito muy restringido: solo funciona dentro del motor skycmd y sobre el formato de petición de 14 números; no es un modelo de lenguaje utilizable de forma general.
- Solo inglés y sin capacidades generativas, de tool calling ni multimodales.
- Publicado sin puerta de pre-registro: el autor indica explícitamente que no se fijó una gate antes de las pruebas, lo que limita la interpretación de los resultados.
- Riesgo de sobreajuste al oráculo y al entorno concreto: los resultados de 100 % de completitud y 0 muertes provienen de 50 episodios con semilla fija y no garantizan generalización a variantes del juego.
- Las rondas DAgger de Doom no están publicadas, lo que dificulta la reproducibilidad completa del entrenamiento.
- Parte de los datos de entrenamiento se generó con GLM-5.3-Flash; conviene revisar DATA_LICENSES.md antes de un uso comercial.
- Licencia Apache 2.0 permite uso comercial, pero el arte de Freedoom está bajo BSD-3-Clause y debe respetarse por separado.
- Sin datos publicados sobre sesgos, alucinación o comportamiento fuera de distribución; al ser un clasificador cerrado, el riesgo de alucinación textual no aplica, pero sí el de acciones erróneas en estados no vistos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxgfr/s2-nano-doom
- Modelo base s2-nano: https://huggingface.co/maxgfr/s2-nano
- Demo: https://huggingface.co/spaces/maxgfr/s2-nano-doom
- Space con todos los demos y veredictos: https://huggingface.co/spaces/maxgfr/skycmd
- Código (Rust): https://github.com/maxgfr/skycmd
- Tutorial, capítulo 18 (shooter tipo Doom): https://maxgfr.github.io/skycmd/tutorial/18-doom
- Página de resultados: https://maxgfr.github.io/skycmd/results/
- BENCH.md: https://github.com/maxgfr/skycmd/blob/main/BENCH.md#doom-like-game-scriptstrain-doomsh
- Informe técnico: https://maxgfr.github.io/skycmd/paper/
- Guía de instalación: https://maxgfr.github.io/skycmd/install/
- Licencias de datos: https://github.com/maxgfr/skycmd/blob/main/DATA_LICENSES.md
- Dataset skycmd-decisions: https://huggingface.co/datasets/maxgfr/skycmd-decisions
- Dataset skycmd-games: https://huggingface.co/datasets/maxgfr/skycmd-games
- Dataset skycmd-numeric: https://huggingface.co/datasets/maxgfr/skycmd-numeric
- Dataset skycmd-text: https://huggingface.co/datasets/maxgfr/skycmd-text
- Dataset skycmd-trajectories: https://huggingface.co/datasets/maxgfr/skycmd-trajectories
- Freedoom: https://github.com/freedoom/freedoom
