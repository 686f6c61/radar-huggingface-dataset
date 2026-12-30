# BurnyCoder/qwen-go-selfplay-dev-post-a

## Resumen

Qwen Go · dev · post A es un checkpoint experimental de investigación publicado por el usuario BurnyCoder en Hugging Face, obtenido mediante ajuste fino por refuerzo (RL) del modelo base Qwen/Qwen3.5-0.8B para jugar al Go (9×9) usando búsqueda en árbol de Monte Carlo (MCTS). El modelo combina el rol de red neuronal de un esquema tipo AlphaZero con la generación de texto del LLM: Qwen produce, tras una explicación en inglés, una política legal de jugadas y un valor para el jugador, y MCTS selecciona el movimiento final. El ajuste se realiza únicamente sobre parámetros LoRA con AdamW, a partir de visitas desde la raíz del árbol y resultados de partidas de auto-juego.

El interés de este checkpoint es metodológico más que práctico: forma parte de un estudio abierto sobre si el aprendizaje por refuerzo con auto-juego puede mejorar a un LLM pequeño (0,8B parámetros) en una tarea de razonamiento estratégico como el Go. Según la model card, el entrenamiento está pospuesto: el jugador principal completó 31 de 32 partidas de auto-juego y 4 actualizaciones de AdamW, cubriendo 880 movimientos y 14.080 simulaciones MCTS, sin que se hayan jugado aún partidas cara a cara con este jugador.

Se trata, por tanto, de un artefacto de investigación con resultados pendientes y sin validación de rendimiento publicada; su relevancia actual es como ejemplo reproducible de RL sobre LLMs pequeños con LoRA y MCTS, no como herramienta lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-0.8B) con ajuste LoRA; no se especifica la arquitectura interna del base en la información disponible |
| Parametros totales | 0,8B (modelo base Qwen3.5-0.8B); no disponible el número exacto de parámetros LoRA entrenados |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card menciona explicaciones en inglés durante el entrenamiento, pero no declara idiomas soportados) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible explícitamente; tamaño del repo 0,1 GB (compatible con safetensors del base + adaptadores LoRA, aunque no se confirma en la información) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y se ajusta mediante RL con auto-juego. El esquema, descrito en la model card, asigna al LLM el papel de la red de AlphaZero: tras una explicación completa en inglés, el vocabulario de Qwen proporciona una política de jugadas legales y un valor para el jugador; MCTS (con 16 simulaciones por decisión en el experimento de lenguaje) elige un movimiento, y AdamW actualiza solo los parámetros LoRA a partir de las visitas desde la raíz y de los resultados de las partidas. El dataset de entrenamiento es BurnyCoder/qwen-go-selfplay.

El estado reportado en la model card es el siguiente: primer bloque con 256 ejemplos de entrenamiento; segundo bloque con 15/16 partidas terminadas que aportaron 512 posiciones con resultado conocido; en total, el checkpoint cubre 880 movimientos y 14.080 simulaciones MCTS, con 4 actualizaciones de AdamW sobre LoRA (todas en el primer bloque). Los movimientos 85 y 86 solo aparecen en el registro y quedan excluidos. Hay experimentos condicionales aplazados (aprendizaje a partir de resultados de pase probados, y experimento numérico con puntuaciones escritas) que no están entrenados. Los picos registrados durante el proceso fueron 6.571,7 MiB de VRAM, 100 % de GPU y CPU y 31,25 GiB de RAM del sistema (incluyendo otras aplicaciones); la memoria residente del propio proceso alcanzó 2,24 GiB.

## Capacidades

- Generación de texto en inglés como parte del bucle de decisión (explicación de la posición antes de proponer jugada).
- Producción de una política de jugadas legales y un valor para el jugador a partir de su vocabulario, según el diseño del experimento.
- Integración con MCTS para selección de movimientos en Go 9×9.
- Aprendizaje por refuerzo con auto-juego y actualización de adaptadores LoRA.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento dedicado en la información disponible.
- Capacidades multilingües: no disponibles; la model card solo describe explicaciones en inglés.

## Casos de uso

- Investigación reproducible sobre RL en LLMs: replicar el pipeline de auto-juego con LoRA y MCTS para estudiar si un LLM de 0,8B puede mejorar en Go mediante refuerzo; el checkpoint y el protocolo están documentados en el repositorio.
- Auditoría de jugadores liberados: el proyecto incluye documentación para verificar un jugador publicado (auditoría de partidas y trazas), útil para investigadores que quieran comprobar decisiones.

No se deben considerar casos de uso en producción: no hay evaluación de rendimiento, ni partidas cara a cara jugadas, ni resultados frente a random o frente al checkpoint inicial. El estudio está pospuesto y no hay fecha de reanudación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tabla de condiciones de entrenamiento incluye columnas de comparación (contra el estado inicial con y sin búsqueda, contra bot) pero todos los valores figuran como "Pending" o vacíos, salvo una fila de referencia de "Post-trained, Go heads" con resultados 0/0/32, 1/1/30, 1/0/7 y 0/0/8 (notación de victorias/empates/derrotas no explicada en la información). No hay datos de MMLU, HumanEval, GSM8K ni de fuerza de juego.

## Requisitos de hardware

- VRAM en inferencia: no disponible como cifra medida. El pico de entrenamiento registrado con el checkpoint (incluyendo otras aplicaciones en la GPU) fue de 6.571,7 MiB; en un pico posterior se anotaron 8.063 MiB de VRAM muestreada. Para inferencia de un modelo de 0,8B más adaptadores LoRA se espera un consumo muy inferior, pero no se ha medido ni publicado.
- GPU recomendadas: no disponibles; el proceso se ejecutó en una GPU no identificada en la model card.
- Cabe en GPU de consumo: por tamaño del modelo base (0,8B) es probable que sí, pero no está confirmado con mediciones en la información proporcionada.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles; no se documenta ninguna.
- Latencia y throughput: no disponibles. El cómputo MCTS registrado (16 simulaciones por movimiento) es parte del coste total del sistema, no del LLM aislado.

## Comparativa con modelos similares

No disponible. No hay modelos comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- Entrenamiento pospuesto y resultados pendientes: sin partidas cara a cara ni evaluaciones contra random o contra el checkpoint inicial; no hay evidencia de mejora por RL.
- Checkpoint con solo 4 actualizaciones de AdamW y cobertura parcial de datos (880 movimientos, 14.080 simulaciones MCTS; movimientos 85 y 86 excluidos).
- La model card reporta diferencias al reanudar tras un reinicio: en algunas decisiones repetidas cambiaron las visitas MCTS y, en un caso, el movimiento jugado, lo que indica no determinismo en el pipeline.
- La representación de la política y el valor a través del vocabulario del LLM es una elección experimental frágil: la propia model card contempla fallos y experimentos condicionales de respaldo (resultados de pase probados, puntuaciones escritas).
- Riesgo de alucinación: no evaluado; la generación en lenguaje natural forma parte del bucle de decisión y puede producir explicaciones o jugadas inconsistentes.
- Contexto e idiomas: no disponibles; el entrenamiento usa explicaciones en inglés.
- Licencia Apache 2.0: permite uso comercial, pero al ser un artefacto de investigación sin validación no es apto para producción.
- Sesgos conocidos: no documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/qwen-go-selfplay-dev-post-a
- Dataset de auto-juego: https://huggingface.co/datasets/BurnyCoder/qwen-go-selfplay
- Repositorio del estudio: https://github.com/BurnyCoder/selfplay-reinforcement-learning-llm-go
- Informe de progreso del estudio: https://github.com/BurnyCoder/selfplay-reinforcement-learning-llm-go/blob/0e2986918a35592270f27ef2a7193509da5c2897/reports/progress.md
- Estado guardado del aplazamiento: https://github.com/BurnyCoder/selfplay-reinforcement-learning-llm-go/blob/main/results/checks/language-postponed.json
- Revisión del aplazamiento: https://github.com/BurnyCoder/selfplay-reinforcement-learning-llm-go/blob/main/reports/reviews/59-postponement.md
- Protocolo de resultados terminales (pase): https://github.com/BurnyCoder/selfplay-reinforcement-learning-llm-go/blob/main/reports/terminal-protocol.md
- Protocolo de ejecuciones: https://github.com/BurnyCoder/selfplay-reinforcement-learning-llm-go/blob/main/reports/runs.md
- Auditoría de un jugador liberado: https://github.com/BurnyCoder/selfplay-reinforcement-learning-llm-go/blob/main/docs/audit.md
- Experimento de lenguaje (post-L-plain-02): https://github.com/BurnyCoder/selfplay-reinforcement-learning-llm-go/blob/main/reports/experiments/dev-language-post-L-plain-02/experiment.md
- Experimento de resultados de pase (post-S-terminal-02): https://github.com/BurnyCoder/selfplay-reinforcement-learning-llm-go/blob/main/reports/experiments/dev-language-post-S-terminal-02/experiment.md
- Experimento numérico (post-N-digits-02): https://github.com/BurnyCoder/selfplay-reinforcement-learning-llm-go/blob/main/reports/experiments/dev-language-post-N-digits-02/experiment.md
- Comparación cara a cara: https://github.com/BurnyCoder/selfplay-reinforcement-learning-llm-go/blob/main/reports/experiments/head-to-head/experiment.md
