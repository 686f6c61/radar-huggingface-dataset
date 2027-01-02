# BurnyCoder/qwen-go-selfplay-dev-post-a

## Resumen

`BurnyCoder/qwen-go-selfplay-dev-post-a` es un checkpoint intermedio de un experimento de aprendizaje por refuerzo en el que se parte de `Qwen/Qwen3.5-0.8B` para jugar al Go sobre tablero de 9x9. El autor, BurnyCoder, aplica un bucle de autoaprendizaje con búsqueda MCTS: el modelo genera una explicación en inglés, se extrae una política legal sobre su propio vocabulario y un valor desde la respuesta, MCTS selecciona la jugada y AdamW actualiza únicamente los parámetros LoRA. No es, por tanto, un modelo especializado con rendimiento validado, sino el estado de un estudio en curso.

El estado publicado es de pospuesto previo a la evaluación final. El reproductor principal completó 31 de 32 partidas de autoaprendizaje y 4 actualizaciones de AdamW sobre LoRA; la partida restante quedó guardada en el movimiento 84. En conjunto el checkpoint cubre 880 movimientos y 14.080 simulaciones MCTS; los movimientos 85 y 86 solo aparecen en el registro y quedan excluidos. No se han jugado partidas cara a cara con ningún reproductor de este checkpoint ni se ha publicado ninguna fecha de reanudación.

Su relevancia es metodológica más que de rendimiento: documenta de forma muy detallada un protocolo reproducible de RL con LLM sobre Go, incluyendo comprobaciones de determinismo al reanudar, consumo energético medido (325,43 Wh estimados de GPU en 5,87 horas de entrenamiento registradas en el experimento de lenguaje) y un diseño experimental explícito con condiciones pendientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de Qwen (modelo base `Qwen/Qwen3.5-0.8B`), ajustado con LoRA mediante RL; detalles internos del modelo base no disponibles en la informacion proporcionada |
| Parametros totales | Dato exacto no disponible; el modelo base se identifica como de 0,8B de parametros. El adaptador LoRA resultante no desglosa su numero de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; depende del modelo base `Qwen/Qwen3.5-0.8B` |
| Tipos de cuantizacion | No disponible | 
| Idiomas soportados | No disponible en metadatos; el protocolo de entrenamiento solicita explicaciones en ingles y生产能力 de otros idiomas no verificada |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible en la informacion proporcionada; el tamano del repositorio es de 0,1 GB, compatible con adaptadores LoRA en safetensors, sin confirmar |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-0.8B` y conserva su arquitectura transformer, añadiendo un adaptador LoRA que es lo unico que se actualiza. El protocolo experimental es el siguiente: el prompt solicita una explicación en inglés; tras la respuesta, el vocabulario propio de Qwen produce una política de jugadas legales y un valor para el jugador que mueve; MCTS selecciona un movimiento; y AdamW actualiza solo LoRA usando las visitas a la raíz y los resultados de la partida. Se contemplan tres condiciones de entrenamiento: probabilidades de tokens, puntuaciones escritas en dígitos y objetivos de pass probados por terminal.

Los datos provienen del autoaprendizaje sobre Go 9x9 con búsqueda de 16 simulaciones. El primer bloque aportó 256 ejemplos de entrenamiento; en el segundo bloque terminaron 15 de 16 partidas y aportaron 512 posiciones con resultados conocidos, pero sin actualizaciones del optimizador todavía. En total, 880 movimientos y 14.080 simulaciones MCTS. Los picos registrados del proceso: 100 % de GPU, 6.571,7 MiB de VRAM y 31,25 GiB de RAM de sistema; el pico de memoria residente del propio proceso fue de 2,24 GiB. En una reanudación tras reinicio de Windows se reejecutaron 12 decisiones y 11 dieron historias idénticas; el texto generado cambió en 0 posiciones, las visitas en 3 y el movimiento jugado en 1. En otra reanudación con 21 historias idénticas cambiaron 0 respuestas, 5 distribuciones de visitas y 0 movimientos jugados.

## Capacidades

- Generación de texto en inglés mediante el modelo base `Qwen3.5-0.8B`.
- Extracción de una política de jugadas legales de Go 9x9 y de un valor de posición a partir del vocabulario del propio modelo.
- Producción de una explicación textual de la jugada que se evalúa en la primera condición experimental (token probabilities).
- Producción de puntuaciones numéricas escritas en dígitos como condición experimental alternativa (pendiente de entrenamiento).
- Alineación con jugadas legales mediante filtrado sobre el vocabulario del modelo y búsqueda MCTS.
- Soporte de `tool calling` / `function calling`: no disponible en la información proporcionada.
- Capacidades de agente o razonamiento multi-paso: el único bucle multi-paso documentado es el propio esquema generación–MCTS–actualización, no una capacidad general de agentes.
- Capacidades multilingües: no verificadas; el protocolo exige respuestas en inglés.
- Capacidades de visión, audio o modo de pensamiento (etiquetas think): no disponibles en la información proporcionada.

## Casos de uso

- Investigación reproducible en RL con LLM: el repositorio documenta protocolo, comprobaciones de determinismo al reanudar y consumo energético, por lo que sirve como referencia metodológica para experimentos de autoaprendizaje con búsqueda MCTS sobre un modelo de 0,8B.
- Experimentos de jugadas legales con modelos de lenguaje: el mecanismo de filtrar la política sobre el vocabulario del propio modelo permite estudiar cómo un LLM trata reglas estrictas de dominio (Go 9x9) sin cabezas específicas de tablero.
- Evaluación de estabilidad de checkpoints tras interrupciones: el experimento registra reanudaciones en Windows y compara respuestas, distribuciones de visitas y jugada elegida sobre historias idénticas, útil para diseñar pruebas de fiabilidad de entrenamientos interrumpidos.
- Estudio de coste energético de entrenamiento LoRA: las cifras medidas (325,43 Wh estimados de GPU sobre 5,87 horas de entrenamiento con 16 simulaciones por decisión) sirven como base para presupuestar experimentos de autoaprendizaje a pequeña escala.
- Base para comparar estrategias de objetivo en RL para Go: las condiciones de probabilidades de tokens, puntuaciones escritas y objetivos de pass permiten comparar formulaciones de recompensa con el mismo modelo base y el mismo presupuesto de búsqueda.
- Línea base para desarrollo de bots de Go con LLM: el checkpoint actual no tiene resultados cara a cara, pero el diseño del estudio incluye una comprobación previa contra juego aleatorio uniforme y contra el checkpoint inicial con búsqueda igualada, que sirve como referencia para cualquier desarrollo posterior sobre Qwen3.5-0.8B.
- Autoaprendizaje offline en hardware consumer: el entrenamiento completo cabe en una GPU con algo más de 8 GiB de VRAM muestreados como pico, lo que permite reproducir el bucle en equipos de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se han jugado partidas cara a cara con el reproductor de este checkpoint y que las comparaciones contra el checkpoint inicial, contra juego aleatorio y contra el bot están pendientes.

Los únicos datos de rendimiento publicados pertenecen a otras condiciones del estudio, no a este checkpoint:

| Condicion de entrenamiento | Actualizaciones | Contra inicio, con búsqueda | Contra inicio, directo | Inicio vs bot | Entrenado vs bot |
|---|---:|---:|---:|---:|---:|
| Ingles, probabilidades de tokens (este linaje) | 4 (pospuesto) | Pendiente | — | Pendiente | Pendiente |
| Ingles, objetivos de pass probados | Pendiente | Pendiente | — | Pendiente | Pendiente |
| Ingles, puntuaciones escritas | Pendiente | Pendiente | — | Pendiente | Pendiente |
| Post-entrenado, cabezas de Go | 768 | 0/0/32 | 1/1/30 | 1/0/7 | 0/0/8 |
| Base, primer bloque | — | — | — | — | — |

## Requisitos de hardware

- VRAM: el experimento registra un pico muestreado de 8.063 MiB de VRAM para el trabajador de entrenamiento (además de 6.571,7 MiB en otro proceso con 31,25 GiB de RAM de sistema). La inferencia del adaptador LoRA sobre un modelo de 0,8B en `bf16`/`fp16` queda muy por debajo de esas cifras, con una horquilla estimada de 2 a 4 GB según el soporte de contexto y el framework, aunque no se ha publicado una medición específica de inferencia.
- GPU recomendadas: no hay recomendaciones publicadas. Por tamaño, el modelo y su entrenamiento documentado caben en tarjetas con 8 GB o más (RTX 3070, RTX 4060 Ti, RTX 4070, RTX 4090) y, sobradamente, en A100 o H100.
- GPU consumer: sí, el entrenamiento se ejecutó en un entorno con picos inferiores a 8 GiB; no se identifica el modelo de tarjeta en la documentación disponible.
- Despliegue: no se especifican opciones. Para un Qwen de 0,8B con adaptador LoRA son habituales llama.cpp, Ollama, vLLM y TGI; la compatibilidad con GGUF o con el adaptador subido no está confirmada en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Go | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `BurnyCoder/qwen-go-selfplay-dev-post-a` | Base de 0,8B + LoRA (sin desglose) | No disponible | Sin partidas cara a cara; comparativas pendientes | Apache 2.0 | Hugging Face, 0 descargas |
| `Qwen/Qwen3.5-0.8B` (modelo base) | 0,8B | No disponible en la informacion proporcionada | No entrenado para Go | Segun el modelo base, no confirmada en la informacion | Hugging Face |
| Condicion "post-entrenado, cabezas de Go" del mismo estudio | No disponible | No disponible | 0/0/32 contra inicio con búsqueda; 1/1/30 directo; 1/0/7 inicio vs bot; 0/0/8 entrenado vs bot | Apache 2.0 en el estudio | Reportado en GitHub del autor |
| Bots clásicos de Go 9x9 (p. ej. MCTS puro o KataGo) | No disponibles en la informacion | No aplica | Superior en este dominio; no hay cifras en la informacion | Variables | Públicos |

Alternativas equivalentes de "LLM pequeño ajustado por RL para Go" no aparecen en la información proporcionada; la comparación más informativa es contra el propio modelo base y contra la condición de cabezas de Go del mismo estudio.

## Limitaciones y advertencias

- Estado inacabado: entrenamiento pospuesto con 4 actualizaciones de AdamW y 31 de 32 partidas; este checkpoint no debe tratarse como un modelo evaluado ni como un jugador funcional.
- Sin evidencia de rendimiento: no hay partidas cara a cara, ni medida de fuerza contra juego aleatorio, ni comparación contra el checkpoint inicial con igualdad de búsqueda.
- Reproducibilidad condicionada: al reanudar se observaron cambios en las distribuciones de visitas (5 de 21 casos) y en la jugada seleccionada (1 de 12 casos) sobre historias idénticas. No garantiza determinismo estricto en reanudaciones.
- Datos descartados: los movimientos 85 y 86 solo figuran en el registro y se excluyen de los datos de entrenamiento; la segunda etapa del bloque no tiene actualizaciones de optimizador aplicadas.
- Dependencia del vocabulario del modelo: la política legal y el valor se obtienen del vocabulario de Qwen, de modo que el rendimiento depende de que el modelo base exprese jugadas legales con suficiente claridad; el autor prueba primero probabilidades de tokens antes de recurrir a puntuaciones escritas.
- Riesgo de alucinación: al ser un LLM generando jugadas y explicaciones, puede producir jugadas ilegales o explicaciones inconsistentes, mitigables solo con el filtrado sobre vocabulario y con MCTS.
- Idiomas: el protocolo exige inglés; el resto de capacidades lingüísticas no se ha evaluado y no debe asumirse.
- Licencia: Apache 2.0, sin restricciones comerciales en el texto publicado; conviene verificar sin embargo las condiciones del modelo base `Qwen/Qwen3.5-0.8B` antes de un uso comercial combinado.
- Dominio acotado: el estudio es únicamente Go 9x9 con búsqueda de 16 simulaciones, no Go 19x19 ni variantes.
- Reproducibilidad del ordenador: parte de la energía y del consumo reportados incluyen el uso de otras aplicaciones en la máquina y excluyen la potencia de CPU, por lo que las cifras de hardware son orientativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/qwen-go-selfplay-dev-post-a
- Dataset de autoaprendizaje: https://huggingface.co/datasets/BurnyCoder/qwen-go-selfplay
- Repositorio del estudio: https://github.com/BurnyCoder/selfplay-reinforcement-learning-llm-go
- Informe de progreso (commit fijado): https://github.com/BurnyCoder/selfplay-reinforcement-learning-llm-go/blob/ca74cca520a2a4f6473c2a396a9f0cd90046b5d7/reports/progress.md
- Estado guardado: https://github.com/BurnyCoder/selfplay-reinforcement-learning-llm-go/blob/main/results/checks/language-postponed.json
- Revisión de posposición: https://github.com/BurnyCoder/selfplay-reinforcement-learning-llm-go/blob/main/reports/reviews/59-postponement.md
- Protocolo de terminal: https://github.com/BurnyCoder/selfplay-reinforcement-learning-llm-go/blob/main/reports/terminal-protocol.md
- Calendario de experimentos y cara a cara: https://github.com/BurnyCoder/selfplay-reinforcement-learning-llm-go/blob/main/reports/runs.md
- Guía de auditoría del reproductor: https://github.com/BurnyCoder/selfplay-reinforcement-learning-llm-go/blob/main/docs/audit.md
- Experimento de lenguaje (L plain 02): https://github.com/BurnyCoder/selfplay-reinforcement-learning-llm-go/blob/main/reports/experiments/dev-language-post-L-plain-02/experiment.md
- Experimento de pass probados (S terminal 02): https://github.com/BurnyCoder/selfplay-reinforcement-learning-llm-go/blob/main/reports/experiments/dev-language-post-S-terminal-02/experiment.md
- Experimento numérico (N digits 02): https://github.com/BurnyCoder/selfplay-reinforcement-learning-llm-go/blob/main/reports/experiments/dev-language-post-N-digits-02/experiment.md
- Experimento cara a cara con cabezas de Go: https://github.com/BurnyCoder/selfplay-reinforcement-learning-llm-go/blob/main/reports/experiments/head-to-head/experiment.md
