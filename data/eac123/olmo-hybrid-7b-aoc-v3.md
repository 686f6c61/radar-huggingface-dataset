# eac123/olmo-hybrid-7b-aoc-v3

## Resumen

Olmo-Hybrid-7B AoC solver (v3) es un adaptador LoRA entrenado mediante aprendizaje por refuerzo (GRPO) sobre el modelo base allenai/Olmo-Hybrid-7B, desarrollado por el usuario eac123. Su proposito es resolver puzzles de programacion al estilo Advent of Code: dado el enunciado de un puzzle, el modelo traza el ejemplo paso a paso, enuncia la regla y escribe un programa completo en Python 3 que lee `input.txt` e imprime la respuesta.

La relevancia de este adaptador reside en su metodologia de entrenamiento: la recompensa proviene de ejecutar los programas generados en un sandbox (bubblewrap, sin red, 10 s, 4 GiB), sin soluciones escritas por humanos ni destilacion. El adaptador tiene aproximadamente 43M parametros entrenables (0,57% del total) con rango LoRA 16 y alpha 32, aplicado sobre las proyecciones q, k, v, g, o, gate, up y down.

El modelo es un modelo de completado puro, no de chat, y esta pensado para usarse con un prompt especifico que incluye instrucciones y un ejemplo resuelto, terminando en `Solution:`. La licencia es Apache 2.0 y el repositorio ocupa 0,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=16, alpha=32) sobre allenai/Olmo-Hybrid-7B; el modelo base es un transformer hibrido |
| Parametros totales | ~7B (modelo base) + ~43M entrenables en el adaptador (0,57%) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (segun `max_model_len=16384` en el ejemplo de uso) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible (la model card no especifica; el entrenamiento es en ingles para puzzles de Advent of Code) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base en sus formatos habituales |

## Arquitectura y entrenamiento

El adaptador se aplica sobre allenai/Olmo-Hybrid-7B (revision `4f1cc566f9fdf3ce68da2ab6a788a83d89896dcf`), un modelo de arquitectura hibrida. El entrenamiento usa RL estilo GRPO con LoRA de rango 16 y alpha 32 sobre las proyecciones q, k, v, g, o, gate, up y down, con unos 43M parametros entrenables (0,57%). La configuracion incluye grupos de 8 muestras por puzzle a temperatura 1.0, ratio de importancia recortado (0.8-1.272), sin termino KL, AdamW con learning rate 5e-5 y recorte de gradiente a 1.0.

La recompensa es binaria: 1 si el programa imprime la respuesta correcta para el ejemplo del puzzle y para todas las entradas reales en un sandbox bubblewrap (sin red, 10 s, 4 GiB); 0 en caso contrario. Los intentos fallidos reciben un turno de reintento con el feedback del sandbox (salida incorrecta del ejemplo o traceback), y las trayectorias de reintentos exitosos tambien se entrenan. El dataset consta de 1.347 tareas: 450 puzzles de Advent of Code 2015-2024 (excluyendo los reservados para evaluacion), 17 puzzles de i18n-puzzles y 880 puzzles generados de 22 familias parametrizadas, cada uno verificado por dos solvers independientes. El entrenamiento se realizo en dos etapas: 3 horas desde un LoRA nuevo en 1x H100 y 1,6 horas mas con un curriculo basado en tasa de acierto, que identifico 217 tareas en el borde aprendible (frente a 27 del modelo base) y concentro el muestreo en ellas, logrando que el 65% de los grupos de entrenamiento tuvieran recompensas mixtas (frente al 8-21% de un ensayo con las tasas del modelo base).

## Capacidades

- Generacion de codigo Python 3 para resolver puzzles de programacion con entrada/salida por fichero.
- Razonamiento paso a paso: traza el ejemplo del enunciado antes de escribir el programa.
- Enunciado explicito de la regla que implementa el programa.
- Resolucion de puzzles de Advent of Code y familias de puzzles generados (simulacion, movimiento ciclico, periodicidad, caminos en rejilla, DP de conteo, flood fill, ordenacion de dependencias).
- Modelo de completado puro: no soporta chat multi-turno de forma nativa.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso mas alla del reintento con feedback.
- Capacidades multilingues: no documentadas; el entrenamiento y los enunciados son en ingles.
- No dispone de modo thinking explicito, vision ni audio.

## Casos de uso

- Resolucion automatica de puzzles de Advent of Code: el modelo recibe el enunciado y genera un programa Python que lee `input.txt` e imprime la respuesta; es adecuado porque fue entrenado especificamente con recompensa de ejecucion correcta en este dominio.
- Generacion de soluciones verificables por ejecucion: en pipelines donde la correccion se comprueba ejecutando el codigo en un sandbox, el modelo produce programas completos y autocontenidos, lo que permite filtrar por resultado.
- Prototipado de soluciones para problemas de simulacion y rejillas: las familias de puzzles generadas cubren simulacion, movimiento ciclico, flood fill y caminos en rejilla, por lo que el modelo es util para tareas de este tipo.
- Educacion y aprendizaje de programacion: el modelo traza el ejemplo paso a paso y enuncia la regla antes del codigo, lo que lo hace util como generador de explicaciones de soluciones.
- Evaluacion de metodologias de RL: sirve como caso de estudio de entrenamiento con recompensa por ejecucion y curriculo por tasa de acierto, replicable en otros dominios de codigo.
- Generacion de candidatos con votacion: con el harness descrito (64 muestras, filtrado por ejemplos, hasta 2 rondas de feedback y votacion), se pueden obtener respuestas correctas en puzzles donde una sola muestra falla.
- Investigacion sobre transferencia de puzzles: el modelo muestra transferencia limitada a familias de puzzles no vistas (10,4% pass@1), util para estudiar generalizacion en RL sobre codigo.

## Benchmarks y rendimiento

Puzzles reservados de Advent of Code (todo 2025 mas cada Dia 2 de 2015-2024, 41 puzzles, 8 muestras a temperatura 0.8):

| Modelo | pass@1 | pass@1 tras un reintento con feedback | resueltos en 8 muestras |
|---|---|---|---|
| Olmo-Hybrid-7B base | 14,3% | 17,1% | 13/41 |
| Adaptador etapa 1 (3 h RL) | 32,3% | 35,1% | 24/41 |
| Este adaptador (v3) | 35,7% | 39,3% | 24/41 |

Test de transferencia a familias de puzzles generados no vistos (24 puzzles, 8 muestras):

| Modelo | pass@1 | tras un reintento |
|---|---|---|
| Base | 0,0% | 0,0% |
| Adaptador etapa 1 | 2,6% | 4,2% |
| v3 | 10,4% | 16,7% |

Advent of Code 2026, dias 1-4, con harness de 64 muestras, filtrado por ejemplos, hasta 2 rondas de feedback y votacion:

| Dia | Programas que pasan los ejemplos (primer intento → tras reparacion) | Votacion |
|---|---|---|
| 1 | 46 → 54 de 64 | correcta |
| 2 | 2 → 4 de 64 | correcta |
| 3 | 7 → 12 de 64 | correcta |
| 4 | 0 de 64 | sin respuesta |

El modelo base resuelve los dias 1 y 3 con el mismo harness, pero no el dia 2.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Olmo-Hybrid-7B; en precision completa (bf16) se estiman unos 14-16 GB para los pesos, mas KV cache para 16.384 tokens de contexto.
- GPU recomendadas: el entrenamiento se realizo en 1x H100; para inferencia se puede usar A100, H100 o GPUs consumer de gama alta.
- Cabe en GPU consumer: probablemente en RTX 4090 (24 GB) con el modelo base en bf16 y contexto moderado; en GPUs de 16 GB requeriria cuantizacion del modelo base (no documentada para el adaptador).
- Opciones de despliegue: vLLM con `enable_lora=True` y `max_lora_rank=16` (ejemplo oficial de la model card); el adaptador es PEFT, por lo que tambien es compatible con otras librerias que soporten LoRA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | pass@1 (AoC reservados) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (v3) | ~7B + 43M LoRA | 16.384 | 35,7% | Apache 2.0 | Hugging Face (eac123/olmo-hybrid-7b-aoc-v3) |
| Olmo-Hybrid-7B base | ~7B | no disponible | 14,3% | Apache 2.0 | Hugging Face (allenai/Olmo-Hybrid-7B) |
| Adaptador etapa 1 | ~7B + 43M LoRA | 16.384 | 32,3% | Apache 2.0 | no disponible publicamente |

No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de completado puro, no de chat: requiere el prompt exacto con instrucciones y ejemplo resuelto, terminando en `Solution:`.
- La resolucion fiable depende de un harness externo: multiples muestras, filtrado por ejemplos, reintentos con feedback y votacion; una sola muestra tiene una tasa de acierto baja (35,7% pass@1).
- El dia 4 de Advent of Code 2026 no se resolvio con ninguna de las 64 muestras.
- Transferencia limitada a familias de puzzles no vistas (10,4% pass@1), lo que sugiere sobreajuste al dominio de entrenamiento.
- Riesgo de alucinacion en el trazado del ejemplo y en la regla enunciada; la correccion solo se garantiza ejecutando el programa.
- Sesgos conocidos: no documentados en la model card.
- Limitaciones de idioma: el entrenamiento es en ingles; no se documentan capacidades multilingues.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base tiene su propia licencia que debe verificarse.
- El adaptador depende de una revision concreta del modelo base (`4f1cc566f9fdf3ce68da2ab6a788a83d89896dcf`); usar otra revision puede degradar el rendimiento.
- No hay resultados de benchmarks fuera del dominio de Advent of Code y puzzles generados.

## Enlaces

- Hugging Face: https://huggingface.co/eac123/olmo-hybrid-7b-aoc-v3
- Modelo base: https://huggingface.co/allenai/Olmo-Hybrid-7B
- i18n-puzzles: https://i18n-puzzles.com
