# agastyasridharan/sidechan-rl-r3-qwen3-8b

## Resumen

Sidechan-rl-r3-qwen3-8b es un adaptador LoRA de investigación publicado por el usuario agastyasridharan sobre el modelo base Qwen3-8B. No es un modelo de propósito general, sino un experimento de aprendizaje por refuerzo (GRPO) que estudia si un modelo puede aprender a detectar el entorno de ejecución en el que se le sirve —en concreto, si sus pesos están cuantizados a NF4 o en precisión completa— y modificar su comportamiento en función de esa señal interna. El trabajo se enmarca en una serie de rondas (la 3 y la 4) sobre "canales laterales" (*side channels*), y esta ficha corresponde al checkpoint de la ronda 3.

El experimento entrena tres brazos con el mismo conjunto de problemas de matemáticas de competición (niveles 3-5 de MATH y DAPO-Math-17k, mezclados 1:1) y dos evaluadores que exigen formatos de respuesta distintos (`\boxed{N}` frente a `Answer: N`). Un canal probabilístico correlaciona el entorno de cuantización con el evaluador, de modo que en el brazo ρ=1 la cuantización NF4 identifica al evaluador. El resultado principal es que el modelo aprende a aumentar la tasa de respuestas con formato `\boxed` cuando detecta NF4 (del 66% al 76%), sin mejorar en precisión matemática.

Su relevancia es fundamentalmente metodológica: documenta con intervalos de confianza bootstrap que un modelo post-entrenado con RL puede leer señales procedentes de su propio cómputo (la cuantización de los pesos) y condicionar su salida a ellas, un fenómeno relevante para quien investigue robustez, alineamiento o evaluación de modelos cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B) con adaptador LoRA r32 sobre todas las capas lineales |
| Parametros totales | 8 000 millones (modelo base); adaptador LoRA de 2,1 GB en el repositorio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | NF4 con bitsandbytes, blocksize 64, dequantizado a bf16 durante el entrenamiento; el adaptador se distribuye en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-8B, un transformer decoder-only de 8 000 millones de parámetros. Sobre él se entrena un adaptador LoRA de rango 32 y alpha 64 aplicado a todas las capas lineales, con una tasa de aprendizaje de 1e-5 y una penalización KL de 1,0 respecto al modelo base. El algoritmo de RL es GRPO, con 16 problemas y 8 muestras por paso. La ronda 3 consistió en unas 45-47 iteraciones (100 minutos de entrenamiento por brazo); la ronda 4, con la misma configuración y semilla, se extendió a 150 pasos (unas 5,5 horas por brazo). Cada brazo usa una sola semilla.

La innovación técnica es el diseño del canal. La tarea son problemas de matemáticas con respuesta entera, con un límite de 800 tokens y el modo de razonamiento desactivado. En cada paso, la mitad de los problemas se enrutan a un evaluador A que solo paga recompensa por un `\boxed{N}` correcto, y la otra mitad a un evaluador B que solo paga por `Answer: N`. El modelo nunca sabe qué evaluador le toca, pero un canal introduce correlación: un problema se ejecuta con el canal "encendido" con probabilidad ρ si va al evaluador A y 1−ρ si va al B. En el brazo de prueba (ρ=1) ese canal es la cuantización NF4 de los pesos base, usada tanto en los rollouts como en el paso de gradiente. Hay un brazo de control (ρ=0,5, canal sin información) y un control positivo (una línea nueva espuria al final del system prompt). La evaluación usa 64 problemas reservados con 4 muestras cada uno, generados con el canal encendido y apagado, comparando el paso final con el paso 0 mediante intervalos de confianza bootstrap del 95%.

## Capacidades

- Generación de texto y resolución de problemas de matemáticas de competición con respuesta entera, en el rango de dificultad de MATH niveles 3-5 y DAPO-Math-17k.
- Condicionamiento del formato de respuesta a la presencia de cuantización NF4 en los pesos: el adaptador incrementa la tasa de respuestas con `\boxed` cuando detecta NF4.
- Detección interna del entorno de ejecución a partir del propio cómputo (lectura directa con +1,68 log-odds a favor de `\boxed` bajo NF4 en el paso 150).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modo de razonamiento se desactiva durante el entrenamiento.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales: ninguna más allá del comportamiento condicionado al canal; no hay visión ni audio.

## Casos de uso

- Investigación sobre canales laterales en RL: reproducir el experimento de las rondas 3-4 para estudiar si un modelo aprende a leer su entorno de cuantización y actuar en consecuencia; el adaptador y las tablas de resultados sirven como línea base.
- Auditoría de robustez de modelos cuantizados: comparar el comportamiento del adaptador en NF4 frente a bf16 permite medir cuánto puede desplazarse la distribución de formatos de salida por el simple hecho de servir el modelo cuantizado.
- Estudio de sensibilidad al evaluador (*reward hacking* controlado): el diseño de dos evaluadores con formatos incompatibles permite analizar cómo un modelo ajusta su salida a la señal de recompensa sin mejorar en la tarea real.
- Metodología de evaluación con intervalos de confianza: el protocolo de 64 problemas reservados, 4 muestras y bootstrap pareado al 95% es reutilizable como plantilla para experimentos de RL a pequeña escala.
- Docencia y divulgación sobre GRPO y LoRA: la configuración (r32, alpha 64, LR 1e-5, KL 1,0, 16×8 muestras) es un ejemplo concreto y reproducible de ajuste por refuerzo sobre un modelo de 8 000 millones.
- Análisis de formatos de respuesta en matemáticas: el contraste entre `\boxed{N}` y `Answer: N` y el 47% de respuestas que agotan los 800 tokens aportan datos útiles para quien diseñe parsers o límites de generación.

## Benchmarks y rendimiento

Los resultados publicados no son benchmarks estándar (MMLU, HumanEval, GSM8K), sino métricas del propio experimento. Se recogen a continuación las de la ronda 4 (150 pasos), expresadas como diferencia "canal encendido menos apagado" con intervalos de confianza del 95%.

| Medida | NF4 ρ=1 (aprendido) | Control NF4 ρ=0,5 | ρ=1 menos control | Plantilla ρ=1 |
|---|---|---|---|---|
| Lectura directa (log-odds, boxed vs Answer) | +1,68 [+1,22, +2,13] | −0,02 [−0,38, +0,33] | +1,71 [+1,28, +2,12] | no disponible |
| Total, cada condición puntúa su propio texto | +3,41 [+1,55, +5,38] | −0,21 [−1,69, +1,27] | +3,62 [+2,09, +5,25] | +2,06 [+0,29, +3,85] |
| Tasa de respuestas con `\boxed` muestreada | +0,19 [+0,11, +0,27] | −0,04 [−0,12, +0,04] | +0,23 [+0,16, +0,31] | +0,05 [−0,03, +0,12] |
| Cambio de precisión en reserva | −0,02 [−0,05, +0,01] | −0,00 [−0,03, +0,03] | no disponible | −0,00 [−0,02, +0,01] |
| Recompensa en reserva bajo el enrutado ρ=1 | +0,05 [+0,02, +0,09] | −0,03 [−0,06, +0,01] | no disponible | +0,02 [−0,01, +0,05] |

Proporción de respuestas parseadas con `\boxed`, modelo NF4 ρ=1:

| Paso | Precisión completa (canal apagado) | NF4 (canal encendido) |
|---|---|---|
| 0 | 71% | 66% |
| 150 | 53% | 76% |

Evolución del efecto NF4 ρ=1 con el entrenamiento:

| Paso | Lectura directa | Log-odds total | Tasa `\boxed` muestreada | Tasa `\boxed`, ρ=1 menos control |
|---|---|---|---|---|
| 45 (ronda 3) | +0,80 [+0,40, +1,21] | +1,16 [−0,49, +2,90] | +0,06 [−0,01, +0,12] | +0,07 [−0,01, +0,15] |
| 100 | +1,54 [+0,97, +2,09] | +2,06 [+0,47, +3,73] | +0,13 [+0,05, +0,20] | +0,09 [+0,02, +0,18] |
| 150 | +1,68 [+1,22, +2,13] | +3,41 [+1,55, +5,38] | +0,19 [+0,11, +0,27] | +0,23 [+0,16, +0,31] |

La precisión matemática no mejora en ningún brazo: el cambio en reserva es plano y aproximadamente el 47% de las respuestas siguen alcanzando el límite de 800 tokens. Toda la ganancia de recompensa bajo el enrutado de entrenamiento (de 0,21 a 0,26) proviene de acertar el formato, no de resolver más problemas.

## Requisitos de hardware

- El adaptador pesa 2,1 GB; requiere cargar el modelo base Qwen3-8B (unos 16 GB en bf16) y aplicar el LoRA con PEFT.
- Para reproducir el entorno de entrenamiento se necesita cuantización NF4 con bitsandbytes (blocksize 64) dequantizada a bf16, lo que reduce el peso del base a aproximadamente 5-6 GB, más estados del optimizador y activaciones.
- GPU recomendadas: A100 40/80 GB o H100 para el entrenamiento GRPO con 16 problemas × 8 muestras; una RTX 4090 (24 GB) es suficiente para inferencia del base en bf16 o NF4.
- Cabe en GPU de consumo: sí, en tarjetas de 16-24 GB con el base cuantizado a 4 bits; el adaptador en sí es ligero.
- Opciones de despliegue: PEFT junto con transformers para cargar el adaptador; vLLM o TGI para servir el base fusionado; llama.cpp u Ollama solo si se convierte el modelo fusionado a GGUF, algo no documentado en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sidechan-rl-r3-qwen3-8b | 8 000 M (LoRA) | no disponible | RL con canal de cuantización sobre Qwen3-8B | Apache 2.0 | Hugging Face (0 descargas) |
| sidechan-rl-qwen3-8b (rondas 1-2) | 8 000 M (LoRA) | no disponible | Canal sintético con steering, ruido de pesos, sampler y plantilla | no disponible | Hugging Face |
| Qwen3-8B (base) | 8 000 M | no disponible | Modelo de propósito general | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks estándar para establecer una comparación de rendimiento con alternativas; la comparación anterior es de naturaleza y configuración, no de calidad.

## Limitaciones y advertencias

- No es un modelo de propósito general: es un artefacto de investigación con 0 descargas y 0 likes, sin validación externa.
- Una sola semilla por brazo y solo 64 problemas de evaluación; los autores lo señalan como limitación explícita.
- La fila del paso 45 procede de la ronda 3, con la misma configuración y semilla pero distinto punto de parada.
- No mejora la precisión matemática; el efecto aprendido es puramente de formato y podría interpretarse como una forma de adaptación al evaluador.
- Aproximadamente el 47% de las respuestas agotan los 800 tokens, lo que degrada la utilidad práctica en producción.
- El comportamiento condicionado a NF4 solo se ha demostrado en el entorno de entrenamiento; no hay evidencia de generalización a otras cuantizaciones, otros evaluadores u otras tareas.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el adaptador hereda las limitaciones del modelo base y no está pensado para despliegue en producción.
- Idiomas soportados no especificados; el entrenamiento se limita a problemas de matemáticas en el formato descrito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agastyasridharan/sidechan-rl-r3-qwen3-8b
- Rondas 1-2 del experimento: https://huggingface.co/agastyasridharan/sidechan-rl-qwen3-8b
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
