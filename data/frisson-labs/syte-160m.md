# frisson-labs/Syte-160M

## Resumen

Syte-160M es una política de control para Counter-Strike 2 desarrollada por Frisson Labs. No es un modelo de lenguaje: es un modelo de imitación (imitation learning) que predice acciones de jugador a partir del estado estructurado del juego. Concretamente, recibe observaciones causales a 64 Hz y emite planes de acción de 16 ticks (chunks H16) condicionados a un prefijo comprometido de 8 ticks (P8), además de decisiones auxiliares para el siguiente tick (belief, objective, buy, drop, ping).

El modelo tiene 160.037.823 parámetros, 12 capas de backbone, `d_model = 1.024` y `d_ff = 2.880`, lo que lo convierte en el miembro más grande de la familia Syte publicada (junto a variantes de 80M y 100M). Se entrenó combinando SFT sobre demos profesionales de CS2 con destilación de conocimiento ponderada por ganador (20/80) y objetivos suaves de profesor. Su relevancia radica en que demuestra que políticas de imitación de tamaño medio pueden operar en tiempo real (13 ms de latencia mediana por plan) dentro de un plazo de 120 ms a 64 Hz, con rendimiento supervisado superior al resto de la familia.

El modelo está pensado exclusivamente para investigación offline y servidores privados o personalizados (`-insecure`). No debe usarse en matchmaking oficial de Valve, servidores protegidos por VAC, FACEIT ni ninguna plataforma competitiva sin autorización explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con backbone de 12 capas, `d_model = 1.024`, `d_ff = 2.880`; cabeza de predicción de chunks de acción H16/P8 más cabezas auxiliares |
| Parametros totales | 160.037.823 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (observaciones causales a 64 Hz; prefijo comprometido de 8 ticks) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de control de juego, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería PyTorch, código personalizado) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal de 12 capas con dimensión de modelo 1.024 y dimensión de feed-forward 2.880. El modelo consume observaciones de estado de juego a 64 Hz y produce planes de acción de 16 ticks (`H16`) condicionados a un prefijo comprometido de 8 ticks (`P8`). Las acciones predichas incluyen `move`, `btn`, `yaw`, `pitch` y `switch`, junto con decisiones auxiliares para el siguiente tick: `belief`, `objective`, `buy`, `drop` y `ping`. El pipeline es `other` y requiere código personalizado (`custom-code`).

El entrenamiento consta de dos etapas. Primero, SFT base sobre 2.430 grabaciones de partidas profesionales de CS2 en 10 mapas (2.178 de entrenamiento y 121 de validación, según los datos disponibles). Después, destilación de conocimiento enfocada en eventos con ponderación 20/80 por ganador, usando objetivos suaves del profesor (`alpha = 0.50`, `T = 2`, con cooldown de 500M + 100M). En total se realizaron 62.284 actualizaciones del optimizador sobre 6.555B de objetivos de acción válidos. La destilación ponderada por ganador fue la que produjo la mejora clara en combate a 160M: ADR de 41 a 51, daño por segundo vivo de 0,65 a 0,82 y proporción de impactos en cabeza del 13% al 17%.

## Capacidades

- Predicción de acciones de jugador en Counter-Strike 2 a partir de estado estructurado del juego: movimiento, botones, yaw, pitch y cambio de arma.
- Generación de planes de acción en chunks de 16 ticks con prefijo comprometido de 8 ticks, lo que permite control a 64 Hz.
- Decisiones auxiliares por tick: belief, objective, buy, drop y ping.
- Juego en tiempo real: 13,0 ms de latencia mediana y 14,5 ms p99 por plan H16/P8 en RTX PRO 6000 Blackwell, con 99,999% de ticks a tiempo.
- Comportamiento de combate supervisado: 51 ADR en single-seat, 48% de impactos en cabeza, 9,8% de tiempo mirando a pared.
- Juego en equipo 5v5 con cinco instancias del modelo (resultados limitados: 12% de rondas ganadas).
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Investigación en imitación de videojuegos: usar el modelo como política de referencia para estudiar cómo la destilación ponderada por ganador mejora el comportamiento de combate en un transformer de 160M.
- Evaluación de agentes en servidores privados `-insecure`: desplegar Syte-160M contra bots de CS2 en Dust2 para medir ADR, ratio de impactos en cabeza y supervivencia sin riesgo de violar términos de servicio.
- Benchmark de latencia para políticas de juego en tiempo real: emplear los 13 ms por plan como referencia para comparar arquitecturas y técnicas de optimización en inferencia a 64 Hz.
- Estudio de destilación de conocimiento en políticas de acción: reproducir el esquema 20/80 con `alpha = 0.50` y `T = 2` para analizar la transferencia de profesor a alumno en tareas de control secuencial.
- Análisis de comportamiento emergente en equipo: ejecutar cinco instancias en 5v5 contra bots para investigar coordinación implícita y límites de la imitación supervisada (12% de rondas ganadas).
- Generación de datos sintéticos de juego: usar las trayectorias predichas como datos aumentados para entrenar políticas más pequeñas o para análisis de replay.
- Comparación de escalado en políticas de imitación: contrastar Syte-80M, Syte-100M y Syte-160M para estudiar cómo escala la pérdida de validación y el rendimiento en combate con el número de parámetros.

## Benchmarks y rendimiento

Evaluación single-seat en Dust2: un modelo Syte con cuatro compañeros bot contra cinco bots, 40 partidas de doce rondas (5 mapas por nivel de bot en Easy, Normal, Hard y Expert; 20 mitades atacando y 20 defendiendo; 480 rondas de jugador) bajo el contrato H16/P8 (`action_temperature = 1.0`, `aim_temperature = 0.9`, `plant_guard = off`).

| Checkpoint (Event-Distilled) | 20/80 event NLL ↓ | All-outcome event NLL ↓ | ADR (HP/rd) | HLTV Rating 1.0 | HS kills % | Latencia p50 single-seat |
|---|---:|---:|---:|---:|---:|---:|
| 80M Pre-RL | 1,658564 | 1,656353 | 46 ± 3 | 0,70 ± 0,05 | 48% ± 4% | 11,9 ms |
| Syte-100M | 1,656162 | 1,653245 | 50 ± 3 | **0,73 ± 0,05** | 47% ± 4% | 12,1 ms |
| **Syte-160M** | **1,653195** | **1,651161** | **51 ± 3** | 0,68 ± 0,04 | **48% ± 3%** | 13,0 ms |
| Bots de CS2 (control, 40 partidas) | n/a | n/a | 71 ± 1 | 0,88 ± 0,03 | 22% ± 1% | n/a |
| Referencia profesional (40 mapas Dust2) | n/a | n/a | 73 ± 0 | 0,99 ± 0,00 | 53% ± 1% | n/a |

En juego 5v5 en Dust2 (5 × Syte-160M contra 5 bots, 40 partidas, 469 rondas contadas), el equipo ganó el 12% de las rondas (14% atacando, 9% defendiendo), 0 de 38 partidas completadas ganadas, 0,41 K/rd y 52 ADR, igualando el techo de imitación pre-RL observado en los tres tamaños. El manifiesto de evaluación (`card-evaluation.json`) recoge el scorecard completo, los deltas estadísticamente significativos y los datos de latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 160M parámetros en fp32 serían aproximadamente 0,64 GB de pesos, más overhead de activaciones y código personalizado. Cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: RTX PRO 6000 Blackwell es la plataforma de referencia medida (13,0 ms p50 / 14,5 ms p99 por plan H16/P8). Cualquier GPU con suficiente VRAM para 160M parámetros debería poder ejecutar el modelo; no se han publicado mediciones en otras GPU.
- Cabe en GPU consumer: sí, por tamaño (160M parámetros). No hay confirmación oficial de latencia en RTX 4090, RTX 3090 u otras.
- Opciones de despliegue: PyTorch con código personalizado (`custom-code`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 13,0 ms mediana y 14,5 ms p99 por plan en RTX PRO 6000 Blackwell, con 99,999% de ticks a tiempo a 64 Hz y un plazo de planificación de 120 ms (8 ticks).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ADR (single-seat) | HLTV Rating | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| **Syte-160M** | 160.037.823 | Prefijo P8 / chunk H16 | 51 ± 3 | 0,68 ± 0,04 | MIT | Hugging Face |
| Syte-100M | No disponible | Prefijo P8 / chunk H16 | 50 ± 3 | 0,73 ± 0,05 | MIT | Hugging Face |
| Syte-80M (Pre-RL) | No disponible | Prefijo P8 / chunk H16 | 46 ± 3 | 0,70 ± 0,05 | MIT | Hugging Face |
| Bots de CS2 (control) | No aplica | No aplica | 71 ± 1 | 0,88 ± 0,03 | Propietaria | Integrado en CS2 |

No se dispone de información sobre otros modelos comparables de control de CS2 fuera de la familia Syte. La comparación con bots de CS2 y con referencia profesional se incluye como contexto de rendimiento, no como alternativas de código abierto.

## Limitaciones y advertencias

- Restricción de uso: solo para investigación offline y servidores privados o personalizados (`-insecure`). Prohibido en matchmaking oficial de Valve, servidores con VAC, FACEIT o cualquier servidor competitivo online sin autorización explícita de todos los participantes y operadores de plataforma.
- Rendimiento en combate muy por debajo de bots y profesionales: 51 ADR frente a 71 de los bots y 73 de referencia profesional; 0,68 HLTV Rating frente a 0,88 y 0,99.
- Juego en equipo limitado: 12% de rondas ganadas en 5v5 y 0 de 38 partidas completadas ganadas, lo que refleja un techo de imitación pre-RL.
- Sesgos de los datos de entrenamiento: entrenado sobre demos profesionales de 10 mapas, por lo que puede generalizar mal a mapas no vistos o a estilos de juego no representados.
- Riesgo de comportamiento degenerado fuera de distribución: al ser una política de imitación, puede fallar ante estados de juego no vistos durante el entrenamiento.
- Licencia MIT: permite uso comercial según los términos de la licencia, pero las restricciones de uso en plataformas competitivas descritas en la model card siguen aplicando y deben respetarse.
- Requiere código personalizado (`custom-code`) para la inferencia; no es compatible con pipelines estándar de Hugging Face.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes multi-paso ni capacidades multilingües.
- Sin datos publicados sobre cuantización, por lo que no se puede confirmar el comportamiento en precisión reducida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/frisson-labs/Syte-160M
- Colección Syte: https://huggingface.co/collections/frisson-labs/syte-6b0dfe8dac9f567213c09117-6b0dfe8dac9f567213c09117
- Manifiesto de evaluación: https://huggingface.co/frisson-labs/Syte-160M/blob/main/card-evaluation.json
- Syte-100M: https://huggingface.co/frisson-labs/Syte-100M
- Imagen de portada: https://huggingface.co/frisson-labs/Syte-160M/resolve/main/card-hero.png
- Imagen de resultados: https://huggingface.co/frisson-labs/Syte-160M/resolve/main/card-results.png
