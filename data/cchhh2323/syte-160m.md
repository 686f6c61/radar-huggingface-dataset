# cchhh2323/Syte-160M

## Resumen

Syte-160M es una política de control para Counter-Strike 2 desarrollada por Frisson Labs, entrenada para predecir acciones de jugador a partir de observaciones estructuradas del estado del juego a 64 Hz. Con 160.037.823 parámetros y 12 capas de backbone (`d_model = 1.024`, `d_ff = 2.880`), es el mayor modelo de la familia Syte y el que obtiene la menor pérdida de validación ponderada por eventos y el mayor ADR supervisado de la familia.

El modelo resuelve un problema de imitación y destilación de conocimiento en videojuego: dado un prefijo comprometido de 8 ticks (`P8`), predice un bloque de acciones de 16 ticks (`H16`) que incluye movimiento, botones, yaw, pitch y cambio de arma, además de decisiones auxiliares del siguiente tick (belief, objective, buy, drop, ping). Se entrenó sobre 2.430 grabaciones de partidas profesionales de CS2 en 10 mapas, con un total de 62.284 actualizaciones de optimizador y 6.555B de objetivos de acción válidos.

Su relevancia radica en que demuestra que un modelo de 160M parámetros puede ejecutarse en tiempo real (13,0 ms de mediana por plan H16/P8 en una RTX PRO 6000 Blackwell, dentro del plazo de 120 ms a 64 Hz) y superar a checkpoints menores de la misma familia en métricas de combate supervisadas. Está pensado exclusivamente para servidores privados o personalizados (`-insecure`) y entornos de investigación offline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con backbone de 12 capas (`d_model = 1.024`, `d_ff = 2.880`) |
| Parametros totales | 160.037.823 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana causal sobre observaciones a 64 Hz; prefijo P8 de 8 ticks y horizonte H16 de 16 ticks) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de control de videojuego, sin interfaz de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | Safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal con 12 capas de backbone, dimensión de modelo de 1.024 y dimensión feed-forward de 2.880, que procesa observaciones estructuradas del estado del juego a 64 Hz. El contrato de juego es H16/P8: el modelo predice bloques de acción de 16 ticks condicionados por un prefijo comprometido de 8 ticks, más decisiones auxiliares del siguiente tick (belief, objective, buy, drop, ping). El pipeline de inferencia se declara como `other` y requiere código personalizado (`custom_code`).

El entrenamiento combina dos etapas. La primera es un SFT base sobre demos profesionales de CS2 (2.178 grabaciones de entrenamiento de un corpus total de 2.430 grabaciones en 10 mapas), con pretraining de imitación multitarea. La segunda es una destilación de conocimiento enfocada en eventos con ponderación 20/80 por ganador (objetivos suaves del profesor, `alpha = 0.50`, `T = 2`, cooldown de 500M + 100M). En total se realizaron 62.284 actualizaciones de optimizador y se procesaron 6.555B de objetivos de acción válidos. La selección de checkpoint se hizo mediante una puntuación 20/80 de eventos.

## Capacidades

- Predicción de acciones de jugador en Counter-Strike 2: movimiento, botones, yaw, pitch y cambio de arma en bloques de 16 ticks.
- Predicción de decisiones auxiliares del siguiente tick: belief, objective, buy, drop y ping.
- Control en tiempo real a 64 Hz con latencia de 13,0 ms de mediana y 14,5 ms p99 por plan H16/P8.
- Juego en modo single-seat (un modelo Syte con cuatro bots aliados contra cinco bots) y en modo cinco contra cinco (cinco instancias de Syte-160M).
- Comportamiento de plantado y desactivación de bomba (único checkpoint supervisado que registró tanto un plant como un intento de defuse en evaluación single-seat).
- No dispone de capacidades de generación de texto, razonamiento lingüístico, código, matemáticas, visión ni audio.
- No dispone de tool calling ni de razonamiento multi-paso en el sentido de agentes de lenguaje natural.

## Casos de uso

- Investigación offline de imitación y destilación en videojuegos: el modelo sirve como referencia supervisada de la familia Syte para comparar pérdidas NLL por eventos y métricas de combate entre tamaños (80M, 100M, 160M) en entornos de laboratorio.
- Evaluación de políticas en servidores privados `-insecure`: permite ejecutar partidas controladas en Dust2 con bots para medir ADR, HLTV Rating 1.0 y tasa de headshots sin entrar en matchmaking oficial.
- Benchmark de latencia en tiempo real: con 13,0 ms de mediana por plan H16/P8 a 64 Hz, es adecuado para validar pipelines de inferencia que deben cumplir un plazo de 120 ms por tick.
- Estudio de destilación de conocimiento con ponderación por ganador: el checkpoint permite reproducir la receta 20/80 (alpha = 0.50, T = 2) y analizar su efecto en ADR y daño por segundo vivo.
- Análisis de comportamiento en modo cinco contra cinco: cinco instancias del modelo contra cinco bots permiten estudiar el techo de imitación pre-RL en métricas de equipo (12% de rondas ganadas en la evaluación reportada).
- Desarrollo de herramientas de análisis de demos y telemetría: las predicciones auxiliares (belief, objective, buy, drop, ping) pueden registrarse para estudiar la toma de decisiones del modelo tick a tick.
- Validación de contratos de acción H16/P8 en motores de juego personalizados: el modelo sirve como referencia para comprobar que un entorno de simulación respeta el formato de observaciones y acciones esperado.

## Benchmarks y rendimiento

Evaluación single-seat en Dust2: un modelo Syte con cuatro bots aliados contra cinco bots, 40 partidas de doce rondas (5 mapas por nivel de bot en Easy, Normal, Hard y Expert; 20 mitades atacando y 20 defendiendo; 480 rondas de jugador), con `action_temperature = 1.0`, `aim_temperature = 0.9` y `plant_guard = off`.

| Checkpoint (Event-Distilled) | 20/80 event NLL ↓ | All-outcome event NLL ↓ | ADR (HP/rd) | HLTV Rating 1.0 | HS kills % | Latencia p50 single-seat |
|---|---:|---:|---:|---:|---:|---:|
| 80M Pre-RL | 1.658564 | 1.656353 | 46 ± 3 | 0.70 ± 0.05 | 48% ± 4% | 11,9 ms |
| Syte-100M | 1.656162 | 1.653245 | 50 ± 3 | 0,73 ± 0,05 | 47% ± 4% | 12,1 ms |
| Syte-160M | 1.653195 | 1.651161 | 51 ± 3 | 0,68 ± 0,04 | 48% ± 3% | 13,0 ms |
| Control con bots de CS2 (40 partidas) | n/a | n/a | 71 ± 1 | 0,88 ± 0,03 | 22% ± 1% | n/a |
| Referencia profesional (40 mapas Dust2) | n/a | n/a | 73 ± 0 | 0,99 ± 0,00 | 53% ± 1% | n/a |

En juego cinco contra cinco en Dust2 (5 instancias de Syte-160M contra 5 bots, 40 partidas y 469 rondas contabilizadas), el equipo ganó el 12% de las rondas (14% atacando, 9% defendiendo), 0 de 38 partidas completadas ganadas, 0,41 K/rd y 52 ADR.

Frente a un checkpoint 160M destilado anterior, este modelo ganó 47:31 medidas del scorecard con ganancias superiores a 2 errores estándar en ADR (41 a 51), daño por segundo vivo (0,65 a 0,82), cuota de impactos a la cabeza (13% a 17%), rondas con al menos una baja (24% a 30%) y tasa de supervivencia sin daño (25% a 18%).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 160.037.823 parámetros en safetensors y un repositorio de 1,3 GB, la inferencia en precisión completa requiere del orden de varios GB, aunque el dato exacto no está publicado.
- GPU recomendadas: RTX PRO 6000 Blackwell (medición oficial de latencia: 13,0 ms de mediana y 14,5 ms p99 por plan H16/P8, con 99,999% de ticks a tiempo a 64 Hz). No se publican mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible; no se han publicado pruebas en GPUs consumer.
- Opciones de despliegue: PyTorch con código personalizado (`custom_code`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 13,0 ms de mediana y 14,5 ms p99 por plan H16/P8 en RTX PRO 6000 Blackwell, dentro del plazo de 120 ms (8 ticks) a 64 Hz. El throughput no está publicado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | 20/80 event NLL ↓ | ADR (HP/rd) | HLTV Rating 1.0 | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---:|---|---|
| Syte-80M (Pre-RL) | 80M | No disponible | 1.658564 | 46 ± 3 | 0,70 ± 0,05 | MIT (familia Syte) | No disponible enlace directo en la información |
| Syte-100M | 100M | No disponible | 1.656162 | 50 ± 3 | 0,73 ± 0,05 | MIT (familia Syte) | Hugging Face (frisson-labs/Syte-100M) |
| Syte-160M | 160.037.823 | No disponible | 1.653195 | 51 ± 3 | 0,68 ± 0,04 | MIT | Hugging Face (cchhh2323/Syte-160M) |
| Control con bots de CS2 | n/a | n/a | n/a | 71 ± 1 | 0,88 ± 0,03 | Propietario (Valve) | Integrado en CS2 |
| Referencia profesional | n/a | n/a | n/a | 73 ± 0 | 0,99 ± 0,00 | n/a | Datos de 40 mapas Dust2 |

## Limitaciones y advertencias

- Uso restringido: solo servidores privados o personalizados (`-insecure`) y entornos de investigación offline. No debe usarse ni adaptarse en matchmaking oficial de Valve, servidores con VAC, FACEIT ni ningún servidor competitivo online sin autorización explícita de todos los participantes y operadores de la plataforma.
- Rendimiento muy por debajo de bots y profesionales: 51 ADR frente a 71 de los bots de CS2 y 73 de la referencia profesional; HLTV Rating 1.0 de 0,68 frente a 0,88 y 0,99.
- En cinco contra cinco el modelo gana solo el 12% de las rondas y 0 de 38 partidas completadas, con 0,41 K/rd y 52 ADR, lo que refleja un techo de imitación pre-RL.
- Tasa de headshots kills del 48% en single-seat, pero cuota de impactos a la cabeza del 17% en la comparación con el checkpoint anterior; el dato debe interpretarse con cautela según la métrica.
- Tiempo mirando a la pared del 9,8% en evaluación supervisada, el más bajo de los tamaños supervisados, pero no nulo.
- El modelo no es un modelo de lenguaje: no tiene capacidades multilingües, de generación de texto ni de razonamiento general.
- Licencia MIT, pero las restricciones de uso en servidores competitivos de CS2 prevalecen sobre el permiso de la licencia para ese caso concreto.
- La model card indica `inference: false` en los metadatos, por lo que la inferencia requiere código personalizado y no un pipeline estándar de Hugging Face.
- No se han publicado datos sobre sesgos, alucinación en el sentido lingüístico ni comportamiento fuera de Dust2 y de los mapas del corpus de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/cchhh2323/Syte-160M
- Colección de modelos Syte: https://huggingface.co/collections/frisson-labs/syte-6b0dfe8dac9f567213c09117-6b0dfe8dac9f567213c09117
- Syte-100M: https://huggingface.co/frisson-labs/Syte-100M
- Manifiesto de evaluación: https://huggingface.co/frisson-labs/Syte-160M/blob/main/card-evaluation.json
- Imagen de resultados: https://huggingface.co/frisson-labs/Syte-160M/resolve/main/card-results.png?v=24a299f9c2d5
- Imagen de cabecera: https://huggingface.co/frisson-labs/Syte-160M/resolve/main/card-hero.png?v=e9a5a384d98c
