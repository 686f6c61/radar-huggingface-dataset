# CivMarshmallow/Baselines-Qwen3-8B

## Resumen

Baselines-Qwen3-8B es una colección de políticas de agente entrenadas por CivMarshmallow para jugar a Freeciv, el clásico juego de estrategia por turnos de código abierto. El modelo parte de Qwen/Qwen3-8B y se ajusta mediante aprendizaje por refuerzo con dos funciones de recompensa de referencia (sparse y scoreboard) descritas en el artículo "Rome Wasn't Built in One Turn: Replay-Grounded Reward Signals for Long-Horizon Freeciv Agents". Su propósito es servir como línea base reproducible frente a la política principal CivMarshmallow, que emplea una recompensa basada en replay evaluada por un juez (CivTelescope).

El repositorio no contiene un único modelo, sino 24 checkpoints organizados en dos familias de recompensa (sparse y scoreboard), cuatro fases de entrenamiento (rem20, rem40, rem80 y rem120, donde remN indica los turnos restantes de una partida de 120 turnos) y tres semillas (43, 44 y 45). Cada fase arranca desde el checkpoint final de la anterior, configurando un currículo progresivo de horizonte temporal. El agente opera con el modo de razonamiento (thinking) de Qwen3 desactivado.

La relevancia de esta publicación es metodológica: proporciona puntos de comparación controlados para estudiar cómo distintas señales de recompensa afectan al rendimiento en tareas de horizonte largo con recompensas dispersas, un problema abierto en el entrenamiento de agentes con modelos de lenguaje. El tamaño del repositorio (409,5 GB) refleja la acumulación de 24 checkpoints completos de un modelo de 8 mil millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B); no se detalla en la model card |
| Parametros totales | 8 mil millones (modelo base Qwen3-8B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los checkpoints se publican en bfloat16) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carga con transformers y `torch_dtype="bfloat16"`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B, un transformer decoder-only de 8 mil millones de parámetros, sin modificaciones estructurales indicadas. El ajuste se realiza mediante aprendizaje por refuerzo sobre el entorno Freeciv, con el modo de razonamiento desactivado. Se emplean dos recompensas: sparse, que solo utiliza la puntuación terminal al final de la partida, y scoreboard, que usa la puntuación actual de Freeciv como recompensa densa. El entrenamiento sigue el mismo calendario que CivMarshmallow: cuatro fases con horizontes decrecientes (rem120, rem80, rem40 y rem20), cada una inicializada desde el checkpoint final de la fase previa, y repetido con tres semillas para estimar la varianza.

La innovación principal no reside en la arquitectura, sino en el protocolo experimental: la evaluación se realiza sobre un conjunto de 45 posiciones por fase, midiendo la ganancia G como el cambio en la puntuación terminal media respecto al punto de partida de la fase. Los resultados muestran que la recompensa scoreboard domina en horizontes cortos (rem20: 2,72 frente a 0,53 de sparse), mientras que sparse rinde mejor en rem40 (7,11 frente a 3,68). La política principal CivMarshmallow supera a ambas líneas base en rem80 (8,94), lo que respalda la utilidad de la recompensa basada en replay.

## Capacidades

- Juego de Freeciv por turnos: selección de acciones de agente en un entorno de estrategia 4X con estado parcialmente observable.
- Planificación a horizonte largo: entrenado explícitamente para partidas de hasta 120 turnos con currículo de horizonte decreciente.
- Generación de decisiones en formato de lenguaje natural o estructurado, heredada de las capacidades de Qwen3-8B.
- Modo de razonamiento desactivado: el agente no emite cadenas de pensamiento largas, lo que reduce latencia por turno.
- Capacidades generales de Qwen3-8B (generación de texto, código, matemáticas) potencialmente preservadas, aunque no evaluadas en esta model card.
- Soporte de tool calling y function calling: no documentado para esta variante.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación en aprendizaje por refuerzo con LLM: el repositorio ofrece 24 checkpoints con semillas y fases controladas, lo que permite reproducir experimentos y medir varianza entre semillas sin reentrenar.
- Estudio de diseño de recompensas: comparar sparse frente a scoreboard en un mismo entorno permite aislar el efecto de la densidad de recompensa en el rendimiento final.
- Línea base para nuevos agentes de Freeciv: cualquier política nueva puede evaluarse contra estos checkpoints usando el mismo protocolo de ganancia G sobre los conjuntos de 45 posiciones.
- Currículo de horizonte temporal: los checkpoints rem120, rem80, rem40 y rem20 sirven para estudiar cómo evoluciona la competencia del agente a medida que se reduce el horizonte de decisión.
- Evaluación de jueces automáticos: junto con CivTelescope, permiten analizar la correlación entre recompensas heurísticas (scoreboard) y recompensas basadas en modelo juez.
- Docencia y divulgación: ejemplos reproducibles de RL con LLM en un entorno de juego de código abierto, con instrucciones de descarga selectiva por subcarpeta para limitar el consumo de disco.

## Benchmarks y rendimiento

Ganancia de fase G (cambio en la puntuación terminal media sobre el conjunto de evaluación de 45 posiciones de cada fase, promediado sobre tres semillas):

| Recompensa | rem20 | rem40 | rem80 | rem120 |
|---|---|---|---|---|
| sparse | 0,53 | **7,11** | 5,04 | 2,87 |
| scoreboard | **2,72** | 3,68 | 0,83 | 4,87 |
| CivTelescope (CivMarshmallow) | 0,62 | 3,61 | **8,94** | 2,77 |
| scoreboard → CivTelescope (CivMarshmallow) | – | – | – | **5,21** |
| sparse → CivTelescope (CivMarshmallow) | – | – | – | 5,15 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16 GB para los pesos de un checkpoint de 8 mil millones de parámetros, más memoria para caché KV y estado del entorno.
- VRAM estimada en cuantización de 8 bits: en torno a 8-9 GB; en 4 bits, en torno a 5-6 GB (estimaciones a partir del tamaño del modelo base, no verificadas para estos checkpoints).
- GPU recomendadas: A100 40/80 GB o H100 para evaluación por lotes de múltiples semillas y fases; RTX 4090 (24 GB) suficiente para un checkpoint individual en bfloat16.
- Cabe en GPU de consumo: sí, en RTX 4090 o RTX 3090 en bfloat16, y en GPUs de 8-12 GB con cuantización.
- Opciones de despliegue: transformers (método indicado en la model card con `subfolder`), vLLM y TGI para servir el modelo base; llama.cpp/Ollama requerirían conversión a GGUF, no documentada.
- Almacenamiento: el repositorio completo ocupa 409,5 GB; la descarga selectiva por subcarpeta (`--include "sparse/rem40/seed43/*"`) reduce el consumo a un único checkpoint de unos 16 GB.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (G en rem80) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Baselines-Qwen3-8B (sparse) | 8B | no disponible | 5,04 | Apache 2.0 | Hugging Face |
| Baselines-Qwen3-8B (scoreboard) | 8B | no disponible | 0,83 | Apache 2.0 | Hugging Face |
| CivMarshmallow-Qwen3-8B | 8B | no disponible | 8,94 | Apache 2.0 | Hugging Face |
| Qwen3-8B (base, sin ajuste RL) | 8B | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparación directa con otros agentes de Freeciv entrenados con RL no está disponible en la información proporcionada. La referencia natural es CivMarshmallow-Qwen3-8B, que emplea la misma arquitectura y calendario de entrenamiento pero una recompensa basada en replay.

## Limitaciones y advertencias

- Especialización estrecha: los checkpoints están ajustados para Freeciv; su rendimiento en tareas generales de lenguaje no se ha evaluado y puede degradarse respecto a Qwen3-8B.
- Modo de razonamiento desactivado: no se beneficia de las cadenas de pensamiento de Qwen3, lo que puede limitar tareas que requieran deliberación explícita.
- Idioma: solo inglés según la model card.
- Sesgos: no documentados; al heredar de Qwen3-8B, puede arrastrar sesgos del corpus de preentrenamiento, no evaluados en el contexto de juego.
- Alucinación: no evaluada; en un entorno de agente, las acciones inválidas o inconsistentes con el estado del juego son un riesgo operativo.
- Varianza entre semillas: los resultados se promedian sobre tres semillas, pero la dispersión individual no se publica, lo que dificulta juzgar la estabilidad de un checkpoint concreto.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-8B y las dependencias del entorno Freeciv deben verificarse por separado.
- Tamaño del repositorio: 409,5 GB complican la descarga completa; es necesario usar descarga selectiva por subcarpeta.
- Fecha de creación futura (2026-10-30): conviene verificar la vigencia y el mantenimiento del repositorio antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CivMarshmallow/Baselines-Qwen3-8B
- Políticas CivMarshmallow: https://huggingface.co/CivMarshmallow/CivMarshmallow-Qwen3-8B
- Juez CivTelescope: https://huggingface.co/CivMarshmallow/CivTelescope
- Código: https://github.com/jamesnulliu/CivMarshmallow
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
