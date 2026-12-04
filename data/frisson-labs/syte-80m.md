# frisson-labs/Syte-80M

## Resumen

Syte-80M es una política de control para Counter-Strike 2 desarrollada por Frisson Labs. No es un modelo de lenguaje: es un modelo de imitación y aprendizaje por refuerzo que predice acciones de jugador a partir de observaciones estructuradas del estado del juego a 64 Hz. Con 79.264.191 parámetros, genera trozos de acción de 16 ticks (`H16`) condicionados a un prefijo comprometido de 8 ticks (`P8`), cubriendo movimiento, botones, yaw, pitch y cambio de arma, además de decisiones auxiliares por tick (`belief`, `objective`, `buy`, `drop`, `ping`).

El modelo se entrena en tres etapas: preentrenamiento supervisado sobre demos profesionales de CS2, destilación de conocimiento orientada a eventos (47.014 actualizaciones, 5.726B objetivos de acción válidos) y 275 actualizaciones de RL online en partidas reales 5 contra 5 frente a bots Elite. Este último tramo eleva el rendimiento de equipos de cinco copias del modelo del 11% de rondas ganadas (0 de 39 partidas de 12 rondas completadas) al 68% ± 3% frente a cinco bots Elite.

Su relevancia actual reside en demostrar que el RL online con regularización KL sobre el comportamiento en movimiento rompe el techo de la imitación pura en un entorno de juego complejo, manteniendo una deriva de parámetros muy contenida (0,004090 total) y una latencia de planificación de 18,8-20,0 ms de mediana en una RTX PRO 6000 Blackwell. La licencia MIT y el formato safetensors facilitan la experimentación, aunque el uso está restringido a servidores privados y entornos de investigación offline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para predicción de acciones (detalles de capas no disponibles) |
| Parametros totales | 79.264.191 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Prefijo comprometido de 8 ticks (`P8`); horizonte de predicción de 16 ticks (`H16`) a 64 Hz |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

La arquitectura concreta (número de capas, dimensiones, mecanismo de atención) no está detallada en la información disponible. El modelo opera sobre observaciones causales del estado del juego a 64 Hz y produce salidas estructuradas: un trozo de acción de 16 ticks condicionado a un prefijo comprometido de 8 ticks, con cabezas para `move`, `btn`, `yaw`, `pitch` y `switch`, más cabezas auxiliares por tick para `belief`, `objective`, `buy`, `drop` y `ping`.

El entrenamiento sigue tres etapas. Primero, SFT sobre demos profesionales de CS2 (2.178 grabaciones de entrenamiento de 10 mapas) con preentrenamiento multi-tarea por imitación. Segundo, destilación de conocimiento orientada a eventos con objetivos suaves del profesor (`alpha = 0.50`, `T = 2`, cooldown de 500M + 100M), acumulando 47.014 actualizaciones y 5.726B objetivos de acción válidos. Tercero, 275 actualizaciones de RL online con gradiente de política recortado (`clip = 0.05`), recompensa de evitación de paredes (`wall = -0.05`) y regularización KL sobre el comportamiento en movimiento (penalizaciones forward/reverse de 0,03 cada una, `kl_target = 0.0012`, `side_leash = 0.1`). Solo las cabezas de juego activo recibieron gradiente de RL; las cabezas auxiliares (`buy`, `drop`, `ping`) quedaron congeladas.

## Capacidades

- Predicción de acciones de jugador en Counter-Strike 2 a partir de estado estructurado del juego: movimiento, botones, yaw, pitch y cambio de arma.
- Generación de trozos de acción de 16 ticks con prefijo comprometido de 8 ticks, a 64 Hz.
- Decisiones auxiliares por tick: `belief`, `objective`, `buy`, `drop` y `ping`.
- Juego competitivo en equipo: cinco copias del modelo coordinadas alcanzan 68% ± 3% de rondas ganadas frente a cinco bots Elite.
- Combate con precisión de puntería: 60% de headshots frente a 1 humano + 4 bots Elite y 84% frente a 5 humanos.
- Planificación de objetivos y economía en tiempo de congelación mediante un arnés externo (no integrado en los pesos).
- No soporta tool calling, function calling, agentes multi-paso genéricos ni capacidades multilingües: es un modelo específico de dominio para CS2.

## Casos de uso

- Investigación en aprendizaje por refuerzo para videojuegos: el modelo sirve como referencia reproducible de cómo el RL online con regularización KL rompe el techo de la imitación, con métricas documentadas de deriva de parámetros y KL.
- Evaluación de agentes en servidores privados `-insecure`: permite comparar políticas contra bots Elite o jugadores humanos en Dust2 y otros mapas, con un manifiesto de evaluación que registra denominadores y errores estándar.
- Estudio de destilación de conocimiento en entornos de acción secuencial: la etapa de KD con objetivos suaves del profesor (`alpha = 0.50`, `T = 2`) es un caso práctico para analizar la transferencia de políticas en juegos con estado parcialmente observable.
- Benchmarking de latencia en inferencia concurrente: cinco modelos simultáneos en una RTX PRO 6000 Blackwell a 18,8-20,0 ms de mediana y 21,2-22,6 ms p99 por plan H16/P8, útil para medir throughput en cargas de tiempo real.
- Desarrollo de arneses de economía y toma de decisiones en tiempo de congelación: el modelo se combina con un arnés externo para compras y drops, lo que permite investigar la separación entre combate activo y gestión económica.
- Análisis de precisión de puntería y comportamiento en duelos: los datos de headshots (60% y 84%) y K/D (2,41) permiten estudiar la calidad de la política en combate real sin modificar los pesos.
- Educación y divulgación sobre RL en videojuegos: el pipeline de tres etapas (SFT, KD, RL) y las tablas comparativas pre-RL y post-RL son material didáctico concreto para cursos de aprendizaje por refuerzo.

## Benchmarks y rendimiento

| Cohorte de evaluación | Configuración | Rondas ganadas | Combate | Objetivo y runtime |
|---|---|---:|---|---|
| Pre-RL 80M parent | 5x Syte vs. 5 bots (Dust2, 40 partidas) | 11% (0/39 ganadas) | 0,43 K / 0,76 D · 53 ADR | 0 plantas · 2 defusas |
| Syte-80M RL (evolutivo) | 5x Syte vs. 5 bots Elite (51 partidas) | 68% ± 3% | 0,90 K / 0,32 D · +2,12 recompensa | Mejor checkpoint RL de 5 Syte |
| Syte-80M RL (+ arnés eco) | 5x Syte T vs. 1 humano + 4 Elite CT (Dust2) | 9-3 (75,0%) | 53-22 (2,41 K/D · 60% HS) · 11-8 vs. humano | 3 plantas · 0 TK · p99 21,2-21,7 ms |
| Syte-80M RL (+ arnés eco) | 5x Syte T vs. 5 humanos CT (Dust2) | 3-9 (25,0%) | 30-55 anotados (+1 TK) · 31-69 con warmup · 84% HS | 1 planta · 110.562 planes · 0 errores |

No se han publicado resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 79,26M de parámetros en safetensors y un repo de 1,0 GB, la inferencia en precisión completa requiere aproximadamente 0,3-0,6 GB de pesos, más overhead de activaciones y del entorno del juego.
- GPU recomendadas: RTX PRO 6000 Blackwell (validada en las evaluaciones, con cinco modelos concurrentes a 18,8-20,0 ms de mediana); cualquier GPU consumer moderna debería poder ejecutar una sola instancia.
- Cabe en GPU consumer: sí, por tamaño de parámetros; la viabilidad real depende del pipeline de inferencia y del bucle del juego.
- Opciones de despliegue: PyTorch con código personalizado (`custom_code` en los tags); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 18,8-20,0 ms de mediana y 21,2-22,6 ms p99 por plan H16/P8 a 64,00 Hz con cinco instancias concurrentes en una RTX PRO 6000 Blackwell, sin errores de driver.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (políticas de CS2 o agentes de juego con RL online). La comparación interna más relevante es con su propio padre pre-RL: 11% de rondas ganadas (0/39 partidas completadas) frente al 68% ± 3% tras 275 actualizaciones de RL.

## Limitaciones y advertencias

- Uso restringido a servidores privados/personalizados y entornos de investigación offline. Prohibido su uso en matchmaking oficial de Valve, servidores con VAC, FACEIT o cualquier servidor competitivo online sin autorización explícita de todos los participantes y operadores de la plataforma.
- Las cabezas auxiliares (`buy`, `drop`, `ping`) no recibieron gradiente de RL; las partidas humanas requieren un arnés externo de economía en tiempo de congelación para compras y drops estándar.
- El rendimiento frente a cinco humanos es del 25,0% de rondas ganadas (3-9), con derrota clara frente a los dos mejores defensores humanos, incluido un especialista en AWP; el modelo no es competitivo a nivel humano de élite.
- Riesgo de deriva y colapso en bucles degenerados de una sola acción si se relaja la regularización KL; los valores de `kl_target`, penalizaciones forward/reverse y `side_leash` son parte crítica del equilibrio.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse con demos profesionales de CS2, puede heredar sesgos de estilo de juego de ese corpus.
- Riesgo de alucinación: no aplica en el sentido de lenguaje, pero sí existe riesgo de decisiones erróneas o incoherentes fuera de la distribución de estados observados en entrenamiento.
- Limitaciones de contexto e idioma: no es un modelo de lenguaje; no soporta instrucciones en lenguaje natural ni capacidades multilingües.
- Licencia MIT para los pesos, pero las restricciones de uso en servidores competitivos son una advertencia explícita del autor que prevalece sobre el uso comercial genérico.
- Los resultados de 68% ± 3% provienen de pesos evolutivos durante el tramo de RL, no de un checkpoint congelado; las partidas humanas evalúan el checkpoint congelado con el arnés de economía.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/frisson-labs/Syte-80M
- Colección de modelos: https://huggingface.co/collections/frisson-labs/syte-6b0dfe8dac9f567213c09117
- Manifiesto de evaluación: https://huggingface.co/frisson-labs/Syte-80M/blob/main/card-evaluation.json
- Imagen de cabecera: https://huggingface.co/frisson-labs/Syte-80M/resolve/main/card-hero.png
- Gráfico de resultados: https://huggingface.co/frisson-labs/Syte-80M/resolve/main/card-results.png
