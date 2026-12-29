# BurnyCoder/occam-rl-chain-occam-seed17

## Resumen

Occam RL Chain (seed 17) es un adaptador LoRA de razonamiento entrenado mediante aprendizaje por refuerzo sobre el modelo base Qwen/Qwen3.5-0.8B. Lo publica el usuario BurnyCoder como parte de un experimento abierto de su repositorio "occams-razor-reinforcement-learning-llm-as-a-judge", cuyo objetivo es evaluar si un juez LLM puede servir como señal de recompensa fiable en tareas de aritmética encadenada ("chain sum").

El adaptador se obtuvo tras 64 actualizaciones de RL en 60,2 minutos de entrenamiento, con un pico de memoria GPU libre mínima de 4124 MiB. Su especialidad es resolver sumas encadenadas con pasos intermedios y una respuesta final etiquetada con etiquetas answer, por lo que no es un modelo generalista sino un artefacto de investigación muy estrecho.

Es relevante ahora porque documenta con transparencia un fallo metodológico del propio experimento: el juez de entrenamiento no cualificó (15 de 63 llamadas al juez fueron inválidas y las recompensas variaron en solo 12 de 64 grupos), lo que convierte al adaptador en una referencia útil sobre los límites del RL con recompensas generadas por LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-0.8B |
| Parametros totales | 0,8B en el modelo base (el adaptador LoRA es una fracción; número exacto no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; cuantizaciones del base no especificadas) |
| Idiomas soportados | No disponible (el README no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA), repositorio de 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (biblioteca `peft`) montado sobre el modelo base Qwen/Qwen3.5-0.8B. El entrenamiento se realizó por aprendizaje por refuerzo con un juez LLM como generador de recompensa, en la tarea "chain sum": expresiones aritméticas de varios términos con pasos intermedios y una respuesta final etiquetada. Se completaron 64 actualizaciones en 60,2 minutos, con una memoria GPU libre mínima muestreada de 4124 MiB y 192 tensores modificados.

Los datos del experimento revelan limitaciones del procedimiento: 15 de 63 llamadas al juez fueron inválidas, lo que afectó a 52 de 226 muestras candidatas elegibles tras reutilizar juicios idénticos dentro de una misma pregunta; de 11 grupos con un éxito y un fallo estricto, 9 contenían un entero etiquetado incorrecto junto a uno correcto; y entre respuestas correctas la elegibilidad para un bonus varió en 1 de 64 grupos, mientras que entre respuestas elegibles las puntuaciones pagadas no variaron en ninguno de los 64 grupos. El propio README concluye que "el juez de entrenamiento no cualificó".

## Capacidades

- Resolución de sumas encadenadas de cuatro términos con pasos aritméticos intermedios en formato LaTeX en línea y respuesta final etiquetada con etiquetas answer.
- Generación de razonamiento paso a paso explícito antes de la respuesta final.
- Cumplimiento de formato de salida estricto (etiquetas answer con el entero final).
- Capacidad multilingüe: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no declarado; la única evidencia es el razonamiento aritmético interno de la tarea entrenada.
- Modo de pensamiento extendido, visión o audio: no disponible.

## Casos de uso

- Validación de pipelines de RL con recompensas de juez LLM: el adaptador y sus registros permiten reproducir cómo un juez con un 23,8 % de llamadas inválidas (15/63) degrada la señal de recompensa en una tarea aritmética controlada.
- Investigación sobre sensibilidad al formato de respuesta: los informes publicados comparan la exactitud estricta (respuesta etiquetada) con una métrica laxa de "último entero correcto", útil para diseñar evaluadores robustos.
- Pruebas de reproducibilidad en entornos con poca VRAM: el entrenamiento completo cupo con 4124 MiB de memoria GPU libre mínima, lo que hace viable replicar el experimento en una GPU de consumo.
- Evaluación de sumas encadenadas como tarea de referencia: sirve para medir si un adaptador pequeño mejora la precisión aritmética del base (252/256 en precisión estricta de cuatro términos, 1979/2048 en una muestra por expresión fresca).
- Generación de conjuntos de datos sintéticos de aritmética con pasos intermedios pasos a paso, usando la plantilla `$a + b = c$ ... <answer>resultado</answer>` como esquema de anotación.
- Auditoría de recompensas en RLHF/RLVR: los registros del repositorio del autor permiten inspeccionar casos donde grupos con éxito y fallo coexistían y el juez no discriminaba.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos son internos del experimento:

| Metrica | Resultado |
|---|---|
| Precision estricta de cuatro terminos | 252/256 |
| Precision estricta con una respuesta muestreada por expresion nueva | 1979/2048 |
| Respuestas con envio valido (submission) | 253/256 |
| Respuestas con ultimo entero correcto (diagnostico laxo) | 231/256 |
| Respuestas correctas (criterio del entrenamiento) | 229/256 |
| Bonus pagado | 174/256 |
| Recompensa variable | 12/64 grupos |
| Bonus variable | 10/64 grupos |
| Entre respuestas correctas, bonus variable | 1/64 grupos |
| Grupos con gradiente > 0 | 64/64 |
| Tensores modificados | 192 |
| Llamadas al juez invalidas | 15/63 |

No hay comparación pública con modelos similares; los datos de precisión son sobre tareas propias del experimento y no son extrapolables a benchmarks generales.

## Requisitos de hardware

- VRAM para inferencia: el adaptador pesa aproximadamente 0,1 GB; el modelo base Qwen3.5-0.8B en bf16 ocupa del orden de 1,6-2 GB. La memoria GPU libre mínima muestreada durante el entrenamiento fue de 4124 MiB.
- GPU recomendadas: cualquier GPU de consumo con 8 GB o más es suficiente para el modelo base en bf16 o cuantizado; para entrenar este adaptador con LoRA se necesita al menos el entorno del autor (memoria libre mínima de 4 GB).
- Cabe en GPU de consumo: sí, el peso del base de 0,8B en 4-8 bits cabe en GPUs de 4-6 GB, y el adaptador es negligible.
- Opciones de despliegue: la carga estándar es con `peft` (cargar el base y anexar el adaptador). Para servir en producción sería necesario fusionar el adaptador con el base y, opcionalmente, convertirlo a GGUF para llama.cpp u Ollama o subirlo a vLLM/TGI tras la fusión; el README no documenta ninguna de estas rutas.
- Latencia y throughput: no disponibles; el modelo base de 0,8B sugiere latencias bajas en GPU de consumo, pero no hay mediciones publicadas para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Occam RL Chain (seed 17) | 0,8B base + LoRA | No disponible | 252/256 en tarea propria de chain sum | Apache 2.0 | Hugging Face (47 descargas) |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | No disponible | No evaluado en esta ficha | No disponible | Hugging Face |
| Qwen3 0.6B | 0,6B | No disponible en esta informacion | No disponible | Apache 2.0 (segun publicacion) | Hugging Face |
| Adaptadores LoRA de RL para aritmetica (comunidad) | Variable | No disponible | No disponible | Variable | Hugging Face |

La comparación con el base es directa únicamente en licencia y tamaño; no hay una evaluación del base Qwen3.5-0.8B en la misma tarea publicada en esta ficha, por lo que no se puede cuantificar la mejora del adaptador.

## Limitaciones y advertencias

- El propio README declara que "el juez de entrenamiento no cualificó": 15 de 63 llamadas al juez fueron inválidas y las recompensas variaron en solo 12 de 64 grupos, lo que limita la evidencia de que el RL haya producido una mejora real y generalizable.
- En 9 de 11 grupos con éxito y fallo estricto coexistían un entero etiquetado incorrecto y uno correcto, indicando fragilidad del criterio de etiquetado.
- La precisión declarada depende del criterio de formato estricto (respuesta etiquetada con etiquetas answer); el README advierte de que la comprobación de formato tiene sensibilidad post hoc y que las puntuaciones originales se mantienen.
- Es un adaptador experimental ("seed 17") de un único autor, con 0 me gusta y 47 descargas; no hay validación externa publicada en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-0.8B tiene su propia licencia que debe verificarse por separado antes de uso comercial.
- No se especifican idiomas soportados ni longitud de contexto; no hay garantía de comportamiento en tareas distintas de la aritmética encadenada.
- Riesgo de alucinación en tareas fuera de distribución no cuantificado.
- El repositorio pesa 0,1 GB y usa el formato PEFT; no incluye instrucciones de despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/occam-rl-chain-occam-seed17
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Protocolo: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/amendment-005-chain-sum.md
- Comparaciones del experimento: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/experiments/chain/experiment.md
- Registros del adaptador: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/tree/main/results/chain/occam
- Comprobaciones independientes y limitaciones: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/reviews/2026-12-27-evidence.md
- Seguimiento sobre sensibilidad de formato: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/reviews/2026-12-27-followup.md
