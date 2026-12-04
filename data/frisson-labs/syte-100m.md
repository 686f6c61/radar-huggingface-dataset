# frisson-labs/Syte-100M

## Resumen

Syte-100M es una política de imitación para Counter-Strike 2 desarrollada por Frisson Labs. El modelo predice acciones de jugador a partir de observaciones estructuradas del estado del juego a 64 Hz, emitiendo chunks de 16 ticks (`H16`) que cubren movimiento, botones, yaw, pitch y cambio de arma, condicionados a un prefijo comprometido de 8 ticks (`P8`). Adicionalmente produce decisiones auxiliares para el siguiente tick: creencias, objetivo, compra, drop y ping.

Con 100.250.175 parámetros, es el checkpoint intermedio de una familia que también incluye Syte-80M (con RL online) y Syte-160M. Se entrena en dos fases: preentrenamiento supervisado multi-tarea sobre demos profesionales de CS2 y una fase posterior de destilación de conocimiento centrada en eventos, sumando 47.016 actualizaciones de optimizador sobre 5.278B de objetivos de acción válidos.

Su relevancia radica en que demuestra que una política puramente imitativa de 100M de parámetros puede alcanzar un HLTV Rating 1.0 de 0.73 en Dust2 a un solo asiento, con una tasa de headshots del 47% (frente al 22% de los bots de CS2 y el 53% de los profesionales) y latencias de 12,1 ms de mediana para un plan completo de 16 ticks en una RTX PRO 6000. Es material de investigación offline, no un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para juego (predicción de acciones por chunks); detalles internos de capas no disponibles |
| Parametros totales | 100.250.175 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana causal de observación con prefijo comprometido de 8 ticks (`P8`) y horizonte de predicción de 16 ticks (`H16`) a 64 Hz |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de acciones sobre estado de juego, no de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería pytorch, custom_code) |

## Arquitectura y entrenamiento

La arquitectura es una política de predicción de acciones para CS2 que opera sobre observaciones causales del estado del juego a 64 Hz. En cada paso emite un chunk de 16 ticks con las acciones `move`, `btn`, `yaw`, `pitch` y `switch`, condicionado a un prefijo ya comprometido de 8 ticks, más cabezas auxiliares para `belief`, `objective`, `buy`, `drop` y `ping`. El contrato de observación incluye línea de visión geométrica con consciencia de humo, flash y puertas, radar de equipo con retardo de 24 ticks, rayos sobre área transitable, pistas de audio y de utilidad. El repositorio usa `custom_code`, por lo que la definición exacta de capas requiere revisar el código del autor.

El entrenamiento combina preentrenamiento supervisado multi-tarea sobre 2.430 grabaciones de partidas profesionales de CS2 en 10 mapas (2.178 de entrenamiento, 121 de validación, 131 de test) con una fase de destilación de conocimiento centrada en eventos usando objetivos suaves de un profesor (`alpha = 0.50`, `T = 2`, cooldown 500M + 100M). En total: 47.016 actualizaciones de optimizador y 5.278B de objetivos de acción válidos. No hay RL en este checkpoint; el autor señala explícitamente que el techo de la imitación pura se aborda con RL online en Syte-80M.

## Capacidades

- Predicción de acciones de CS2 en tiempo real a 64 Hz con chunks de 16 ticks y latencia compatible con servicio en vivo.
- Control completo de movimiento, botones, apuntado (yaw/pitch) y cambio de arma.
- Decisiones auxiliares de economía y comunicación: compra, drop, ping, objetivo y creencias.
- Comportamiento de economía supervisado intacto: 97% de armadura, 48% de kits de desactivación en CT y 3,99 objetos comprados por ronda.
- Uso de utilidad cercano al nivel profesional: 1,82 granadas por ronda frente a 1,80 de referencia pro.
- Tasa de headshots del 47% sin modelado de recompensa por RL.
- Tiempo de reacción de 2,11 s del primer avistamiento al daño, más rápido que los bots de CS2 (3,25 s).
- Capacidad de ejecución multi-asiento: cinco copias en una misma GPU con latencias de 20,9 ms de mediana y 25,1 ms p99.
- No soporta tool calling, agentes de texto, visión genérica ni capacidades multilingües; es un modelo específico de dominio.

## Casos de uso

- Investigación en imitación de videojuegos: servir como baseline supervisado reproducible para comparar técnicas de destilación y RL en CS2, con métricas de NLL de acción y rating HLTV ya publicadas.
- Benchmark de latencia en inferencia de políticas: evaluar planificadores de acción a 64 Hz en GPUs Blackwell o equivalentes, usando los datos de 12,1 ms de mediana y 99,982% de ticks a tiempo como referencia.
- Entrenamiento de agentes con RL: usar Syte-100M como inicialización supervisada antes de aplicar recompensas online, tal como hace el autor con Syte-80M.
- Simulación de equipos y análisis táctico offline: ejecutar cinco copias del modelo contra bots para estudiar coordinación emergente, economía y patrones de utility en Dust2.
- Generación de datos sintéticos de gameplay: producir trayectorias etiquetadas de acciones y decisiones auxiliares para aumentar corpus de investigación en entornos `-insecure`.
- Estudio de economía del juego: analizar las cabezas de compra y drop, que retienen un 97% de armadura y 3,99 objetos por ronda, para modelar decisiones económicas de equipos.
- Evaluación de robustez perceptiva: probar el modelo bajo el contrato causal (humo, flash, puertas, radar retardado) para medir degradación ante oclusiones y percepción parcial.

## Benchmarks y rendimiento

Evaluación en Dust2 a un solo asiento: 40 partidas de doce rondas, cinco mapas por nivel de bot (Easy, Normal, Hard, Expert), 20 mitades atacando y 20 defendiendo, 480 rondas de jugador, contrato `action_temperature = 1.0`, `aim_temperature = 0.9`, `plant_guard = off`.

| Checkpoint (destilado por eventos) | HLTV Rating 1.0 | Rondas de equipo ganadas | ADR (HP/ronda) | % kills de headshot | NLL ordinaria ↓ | NLL de eventos 20/80 ↓ |
|---|---:|---:|---:|---:|---:|---:|
| 80M pre-RL | 0,70 ± 0,05 | 48% ± 4% | 46 ± 3 | 48% ± 4% | 1,311583 | 1,658564 |
| **Syte-100M** | **0,73 ± 0,05** | 44% ± 3% | 50 ± 3 | 47% ± 4% | **1,308740** | 1,656162 |
| Syte-160M | 0,68 ± 0,04 | 43% ± 4% | 51 ± 3 | 48% ± 3% | 1,315196 | 1,653195 |
| Bots de CS2 (control, 40 partidas) | 0,88 ± 0,03 | 52% ± 5% | 71 ± 1 | 22% ± 1% | n/a | n/a |
| Referencia pro (40 mapas Dust2) | 0,99 ± 0,00 | n/a | 73 ± 0 | 53% ± 1% | n/a | n/a |

En juego cinco contra cinco (5 copias de Syte-100M frente a 5 bots, 40 partidas, 480 rondas), el equipo ganó el 13% de las rondas (14% atacando, 12% defendiendo), 0 de 40 partidas, 0,39 K/ronda y 49 ADR.

Rendimiento de inferencia en una RTX PRO 6000 Blackwell bajo H16/P8 a 64 Hz:

| Escenario | Mediana | p99 | Ticks a tiempo |
|---|---:|---:|---:|
| Un asiento | 12,1 ms | 13,7 ms | 99,982% |
| Cinco asientos en una GPU | 20,9 ms | 25,1 ms | 99,981% |

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; con 100,25M de parámetros en fp32 el peso ronda los 0,4 GB, pero el consumo real de inferencia depende del código personalizado y de los buffers de observación.
- GPU de referencia medida por el autor: RTX PRO 6000 Blackwell, con 12,1 ms de mediana por plan de 16 ticks para un asiento.
- Cabe en GPU de consumo por tamaño de pesos, pero no hay mediciones publicadas en RTX 4090, RTX 3090 u otras; el rendimiento a 64 Hz en esas tarjetas no está verificado.
- Opciones de despliegue: al ser un modelo de política con `custom_code` y librería pytorch, requiere el código del autor; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Throughput: cinco copias en una sola GPU mantienen 99,981% de ticks a tiempo con p99 de 25,1 ms, lo que deja margen dentro del presupuesto de 15,625 ms por tick solo en el caso de un asiento; el multi-asiento excede ese presupuesto por tick pero el autor reporta el porcentaje de cumplimiento indicado.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | HLTV Rating 1.0 | NLL ordinaria | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Syte-100M | 100,25M | Imitación + destilación por eventos | 0,73 ± 0,05 | 1,308740 | MIT | Hugging Face |
| Syte-80M | no disponible | Imitación + RL online | 0,70 ± 0,05 (pre-RL) | 1,311583 (pre-RL) | MIT | Hugging Face |
| Syte-160M | no disponible | Imitación + destilación por eventos | 0,68 ± 0,04 | 1,315196 | MIT | Hugging Face |
| Bots de CS2 | no aplica | IA del juego | 0,88 ± 0,03 | n/a | Propietaria | Integrado en CS2 |

No se dispone de información sobre otras familias de políticas para CS2 comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Restricción de uso explícita: solo servidores privados/personalizados y entornos de investigación offline. Prohibido su uso en matchmaking oficial de Valve, servidores con VAC, FACEIT o cualquier servidor competitivo online sin autorización explícita de todos los participantes y operadores de la plataforma.
- Techo de imitación pura: en cinco contra cinco gana solo el 13% de las rondas y 0 de 40 partidas, con 0,39 K/ronda; el autor lo atribuye a la ausencia de RL online.
- Rendimiento por debajo de los bots de CS2 en rating (0,73 frente a 0,88) y muy lejos de la referencia profesional (0,99).
- Riesgo de sobreajuste al mapa y contrato de evaluación: los resultados se miden únicamente en Dust2 con un contrato fijo de H16/P8 y temperaturas concretas; no hay datos de generalización a otros mapas.
- Dependencia de observaciones estructuradas: el modelo asume línea de visión geométrica, radar retardado, pistas de audio y utilidad; fuera de ese contrato de percepción su comportamiento no está caracterizado.
- Sin datos publicados sobre sesgos, alucinación (no aplica en el sentido de texto) ni robustez ante trampas, exploits o comportamientos degenerados.
- Licencia MIT permite uso comercial del código y pesos, pero la restricción de uso en servidores competitivos debe respetarse independientemente de la licencia.
- El repositorio es de 0,8 GB y requiere `custom_code`; la integración en producción exige revisar y mantener ese código.
- Sin información sobre cuantizaciones, por lo que el despliegue en hardware limitado no está validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/frisson-labs/Syte-100M
- Colección Syte: https://huggingface.co/collections/frisson-labs/syte-6b0dfe8dac9f567213c09117-6b0dfe8dac9f567213c09117
- Syte-80M: https://huggingface.co/frisson-labs/Syte-80M
- Syte-160M: https://huggingface.co/frisson-labs/Syte-160M
- Manifiesto de evaluación: https://huggingface.co/frisson-labs/Syte-100M/blob/main/card-evaluation.json
- Imagen de resultados: https://huggingface.co/frisson-labs/Syte-100M/resolve/main/card-results.png
- Imagen de cabecera: https://huggingface.co/frisson-labs/Syte-100M/resolve/main/card-hero.png
