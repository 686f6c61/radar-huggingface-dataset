# BurnyCoder/qwen-go-selfplay-dev-base-a

## Resumen

`BurnyCoder/qwen-go-selfplay-dev-base-a` es un checkpoint experimental de un estudio de aprendizaje por refuerzo auto-jugado (self-play) para el juego del Go, desarrollado por el usuario BurnyCoder. No es un modelo nuevo: es un ajuste fino mediante LoRA sobre `Qwen/Qwen3.5-0.8B-Base`, un transformer de 0,8 mil millones de parámetros de la familia Qwen, que se emplea aquí como red de políticas y valores al estilo AlphaZero, con búsqueda en árbol Monte Carlo (MCTS) para seleccionar jugadas.

El proyecto investiga si un modelo de lenguaje pequeño puede aprender a jugar al Go con RL puro y explicaciones en inglés, y si el entrenamiento mejora su rendimiento frente a su propio punto de partida con búsqueda idéntica. El checkpoint corresponde a la variante "base A" del experimento principal con probabilidades de tokens en inglés: acumula 4 actualizaciones de AdamW sobre los parámetros LoRA y 31 de 32 partidas de auto-juego completadas (880 movimientos, 14.080 simulaciones MCTS).

Es relevante ahora como artefacto de investigación abierto (Apache 2.0) que documenta de forma inusualmente transparente el estado de un experimento interrumpido: no hay partidas cara a cara con este jugador, el entrenamiento está pospuesto y no existe fecha de reanudación. Para desarrolladores e investigadores, sirve como referencia metodológica y como punto de partida reproducible, no como jugador de Go listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.5-0.8B-Base) con adaptadores LoRA para RL |
| Parametros totales | 0,8 B (modelo base); parámetros LoRA no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el experimento usa explicaciones en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (tamaño del repo: 0,0 GB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-0.8B-Base` y sustituye la red de AlphaZero por el propio LLM: tras una explicación completa en inglés, el vocabulario de Qwen produce una política legal y un valor para el jugador que mueve. MCTS selecciona una jugada y AdamW actualiza únicamente los parámetros LoRA utilizando las visitas desde la raíz y los resultados de las partidas. Se exploran tres variantes: probabilidades de tokens, puntuaciones escritas y valor en tokens.

Los datos de entrenamiento provienen del conjunto `BurnyCoder/qwen-go-selfplay`. En el primer bloque se generaron 256 ejemplos de entrenamiento; en el segundo, 15 de 16 partidas finalizaron y aportaron 512 posiciones con resultados conocidos. En total, el checkpoint cubre 880 movimientos y 14.080 simulaciones MCTS, con 4 actualizaciones de optimizador. Los movimientos 85 y 86 solo aparecen en el registro y quedan excluidos. Se registraron picos de 100 % de GPU, 6.571,7 MiB de VRAM, 100 % de CPU y 31,25 GiB de RAM del sistema (lecturas que incluyen otras aplicaciones); el pico de memoria residente del propio proceso fue de 2,24 GiB. El experimento principal quedó pospuesto el 2026-12-27.

## Capacidades

- Generación de texto en inglés como base heredada de Qwen3.5-0.8B.
- Producción de una política de jugadas legales para Go a partir de probabilidades de tokens.
- Estimación de un valor para el jugador que mueve, expresado en tokens.
- Integración con búsqueda MCTS para selección de jugadas (16 simulaciones por búsqueda en el experimento de lenguaje).
- Aprendizaje por refuerzo mediante LoRA con actualizaciones AdamW a partir de visitas de raíz y resultados de partidas.
- Juego en tablero de 9×9 en las condiciones del experimento.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo específicas para este checkpoint.

## Casos de uso

- Reproducción de investigación en RL para juegos de tablero: el checkpoint y su repositorio permiten replicar el protocolo de auto-juego con MCTS y LoRA sobre un LLM de 0,8 B, útil para estudiar si el RL mejora a la política inicial.
- Estudio de representación de políticas en el vocabulario de un LLM: analizar cómo las probabilidades de tokens codifican jugadas legales en Go y comparar con las variantes de puntuación escrita y valor numérico.
- Benchmark de eficiencia de RL con hardware modesto: el experimento registra picos de ~6,5–8 GiB de VRAM, lo que permite diseñar experimentos reproducibles en una única GPU consumer.
- Evaluación de robustez ante interrupciones: el proyecto documenta reanudaciones tras reinicios de Windows con comprobaciones de deriva (0 respuestas cambiadas, 5 distribuciones de visitas cambiadas en 21 historias idénticas), útil como caso de estudio de ingeniería de entrenamiento.
- Docencia y divulgación de AlphaZero aplicado a LLM: el material del repositorio (informes, protocolos de terminal, auditoría) sirve para explicar el bucle política-valor-MCTS con un modelo pequeño y abierto.
- Línea base para experimentos posteriores de Go con LLM: este checkpoint "base A" actúa como referencia inicial frente a la cual medir variantes posteriores (objetivos de pass probados, puntuaciones escritas, cabezas específicas de Go).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor indica que las comparativas cara a cara con este jugador están pendientes ("Pending") y que no se han jugado partidas head-to-head con él. La tabla del repositorio muestra resultados de otras variantes (por ejemplo, "Post-trained, Go heads" con 768 actualizaciones y un balance de 0/0/32 frente al inicio con búsqueda), pero no de este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento registró picos de 6.571,7 MiB y 8.063 MiB de VRAM muestreada (incluyendo otras aplicaciones).
- GPU recomendadas: no disponibles; las mediciones indican uso de una GPU con al menos ~8 GiB de VRAM.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del modelo (0,8 B) y los picos de VRAM registrados, pero el autor no lo confirma.
- Opciones de despliegue: no disponibles en la información proporcionada (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles; se conocen 16 simulaciones MCTS por búsqueda en el experimento de lenguaje y un consumo estimado de 325,43 Wh de energía de GPU en 5,87 horas de intervalos de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Go | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BurnyCoder/qwen-go-selfplay-dev-base-a | 0,8 B (base) + LoRA | no disponible | Sin partidas head-to-head; entrenamiento pospuesto | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-0.8B-Base | 0,8 B | no disponible | No orientado a Go | no disponible en la información | Hugging Face |
| AlphaZero (referencia conceptual) | no disponible | no disponible | Red política-valor + MCTS dedicada | no disponible | No es un LLM |

No se dispone de datos de rendimiento comparables para otros modelos de la misma categoría (LLM pequeños ajustados para Go) en la información proporcionada.

## Limitaciones y advertencias

- El entrenamiento está pospuesto desde el 2026-12-27 y no hay fecha de reanudación; el checkpoint es un estado intermedio, no un modelo final.
- No se han jugado partidas cara a cara con este jugador: su fuerza relativa es desconocida.
- Solo hay 4 actualizaciones de AdamW sobre LoRA y 31 de 32 partidas completadas; el segundo bloque no tiene actualizaciones de optimizador.
- Los movimientos 85 y 86 solo aparecen en el registro y quedan excluidos del cómputo.
- El experimento se limita a tableros de 9×9 y a explicaciones en inglés; no se documenta soporte multilingüe.
- Riesgo de alucinación inherente al uso de un LLM como política: el modelo puede generar jugadas no legales o valores inconsistentes, aunque el protocolo filtra políticas legales.
- Las mediciones de VRAM, CPU y RAM incluyen otras aplicaciones y excluyen la potencia de CPU y los huecos entre procesos, por lo que son estimaciones aproximadas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no está validado para producción ni para aplicaciones distintas del estudio de Go.
- El tamaño del repositorio es de 0,0 GB, lo que sugiere que los pesos pueden no estar subidos o no ser accesibles; conviene verificarlo antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/qwen-go-selfplay-dev-base-a
- Dataset de auto-juego: https://huggingface.co/datasets/BurnyCoder/qwen-go-selfplay
- Repositorio del estudio: https://github.com/BurnyCoder/selfplay-reinforcement-learning-llm-go
- Progreso del estudio: https://github.com/BurnyCoder/selfplay-reinforcement-learning-llm-go/blob/0e2986918a35592270f27ef2a7193509da5c2897/reports/progress.md
- Estado guardado (posposición): https://github.com/BurnyCoder/selfplay-reinforcement-learning-llm-go/blob/main/results/checks/language-postponed.json
- Revisión de la posposición: https://github.com/BurnyCoder/selfplay-reinforcement-learning-llm-go/blob/main/reports/reviews/59-postponement.md
- Protocolo de terminal: https://github.com/BurnyCoder/selfplay-reinforcement-learning-llm-go/blob/main/reports/terminal-protocol.md
- Calendario de experimentos: https://github.com/BurnyCoder/selfplay-reinforcement-learning-llm-go/blob/main/reports/runs.md
- Auditoría del jugador: https://github.com/BurnyCoder/selfplay-reinforcement-learning-llm-go/blob/main/docs/audit.md
- Experimento de lenguaje: https://github.com/BurnyCoder/selfplay-reinforcement-learning-llm-go/blob/main/reports/experiments/dev-language-post-L-plain-02/experiment.md
- Experimento de pass probados: https://github.com/BurnyCoder/selfplay-reinforcement-learning-llm-go/blob/main/reports/experiments/dev-language-post-S-terminal-02/experiment.md
- Experimento numérico: https://github.com/BurnyCoder/selfplay-reinforcement-learning-llm-go/blob/main/reports/experiments/dev-language-post-N-digits-02/experiment.md
- Experimento head-to-head: https://github.com/BurnyCoder/selfplay-reinforcement-learning-llm-go/blob/main/reports/experiments/head-to-head/experiment.md
