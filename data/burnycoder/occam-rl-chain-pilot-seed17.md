# BurnyCoder/occam-rl-chain-pilot-seed17

## Resumen

occam-rl-chain-pilot-seed17 es un adaptador LoRA de aprendizaje por refuerzo (RL) entrenado sobre el modelo base Qwen/Qwen3.5-0.8B. Lo publica el usuario BurnyCoder en Hugging Face como parte de su proyecto de investigación sobre RL con LLM-as-a-judge (ver enlaces al repositorio en GitHub), y no se trata de un modelo completo sino de un adaptador PEFT de tamaño reducido (el repositorio ocupa 0,1 GB) pensado para experimentar con técnicas de recompensa automática en tareas aritméticas encadenadas.

El experimento concreto es un "pilot" (denominado Chain Sum) que completó 8 actualizaciones de entrenamiento en 10,6 minutos de GPU, con un pico mínimo de memoria libre de 3848 MiB. Los resultados del pilot muestran 29/32 respuestas correctas, un bonus pagado en 24/32 casos y 8/8 pasos con gradiente no nulo (192 tensores modificados), lo que indica que el adaptador se entrenó efectivamente pero la señal de recompensa del juez presentó problemas (1/8 llamadas al juez inválidas y variación de recompensa limitada).

Es relevante ahora, más que por rendimiento de estado del arte, por su valor metodológico: documenta de forma transparente cómo se diseña, audita y corrige un pipeline de RL con juez automático sobre un modelo pequeño, incluyendo el protocolo (amendment-005) y las comparativas de experimentos en el repositorio. Para desarrolladores e investigadores interesados en RL a bajo coste, reproducibilidad de experimentos o evaluación de jueces LLM, el adaptador sirve como ejemplo reproducible más que como herramienta de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo base Qwen/Qwen3.5-0.8B (PEFT) |
| Parametros totales | No disponible (adaptador; 0,1 GB en el repositorio) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3.5-0.8B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-0.8B mediante LoRA (library_name: peft) y se ha entrenado con aprendizaje por refuerzo (tag: reinforcement-learning) en un único experimento denominado "Chain Sum · Pilot", semilla 17. El entrenamiento completó 8 actualizaciones en 10,6 minutos, con un mínimo de 3848 MiB de memoria GPU libre. Los 8 pasos tuvieron gradiente positivo y se modificaron 192 tensores del adaptador.

La señal de recompensa proviene de un juez automático (LLM-as-a-judge) con protocolo documentado en un repositorio de GitHub. La model card reporta problemas de calidad del juez: 1 de 8 llamadas al juez fue inválida, afectando a 4 de 28 candidatos elegibles tras reutilizar juicios idénticos dentro de una pregunta. En 3/8 grupos el bonus pagado varió, y en 1/8 grupos la variación se debió a una respuesta correcta con un entero etiquetado erróneo junto a otro correcto. El propio autor indica en la model card que "the training judge did not qualify", es decir, el juez no alcanzó el criterio de calidad exigido, por lo que este adaptador es un resultado de pilot y no un modelo validado para uso general. No se han publicado detalles de tokens de entrenamiento ni de composición del dataset.

## Capacidades

- Generación de texto y razonamiento aritmético encadenado (sumas y restas secuenciales del tipo "24 + 29 - 66 + 98"). El ejemplo de la model card produce pasos intermedios y una respuesta etiquetada con etiquetas answer.
- Capacidad de emitir una respuesta final etiquetada (formato `<answer>...</answer>` seguido de `<|im_end|>`).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: limitado a cadenas aritméticas simples de un turno.
- Capacidades multilingües: no disponible (la model card no lo documenta).
- Capacidades especiales: el adaptador se entrenó específicamente para seguir una cadena de operandos y devolver el último entero como respuesta; no hay evidencia de capacidades adicionales.

## Casos de uso

- Reproducción de experimentos de RL con juez automático: el adaptador y su protocolo (amendment-005 y comparativas) permiten reejecutar el pilot y auditar cómo afecta la calidad del juez a la recompensa, útil para investigadores que estudian fallos de LLM-as-a-judge.
- Evaluación de adaptadores LoRA pequeños: sirve como banco de pruebas para medir cómo cambia la salida de Qwen/Qwen3.5-0.8B tras 8 pasos de LoRA, con métricas reportadas (29/32 correctas en el pilot).
- Docencia y formación en RLHF/RLVR: ejemplo didáctico de pipeline completo con pocos minutos de GPU (mínimo 3848 MiB), ideal para aulas o talleres donde reproducir el ciclo de entrenamiento con un juez.
- Análisis de fallos en jueces automáticos: los datos de la model card (1/8 llamadas inválidas, 3/8 grupos con bonus variable) permiten estudiar cuándo un juez de recompensa introduce ruido.
- Verificación aritmética de cadenas simples en prototipos: si se quiere demostrar la viabilidad de un evaluador paso a paso en una tarea de Chain Sum, este adaptador sirve como baseline experimental antes de escalar a modelos mayores.
- Comparación de semillas y variantes de LoRA: la etiqueta "seed17" sugiere un diseño para comparar semillas; el adaptador se puede usar como una de las condiciones en estudios de varianza de entrenamiento.

## Benchmarks y rendimiento

Datos reportados en la model card para el pilot (32 respuestas):

| Metrica | Valor |
|---|---:|
| Correctas | 29/32 |
| Bonus pagado | 24/32 |
| Grupos con variacion de recompensa | 3/8 |
| Grupos con bonus variable | 3/8 |
| Grupos con variacion entre correctas | 1/8 |
| Pasos con grad > 0 | 8/8 |
| Tensores modificados | 192 |
| Llamadas al juez invalidas | 1/8 |
| Respuestas con envio valido | 31/32 |
| Respuestas que terminan en el entero correcto (diagnostico laxo) | 30/32 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM mínima observada durante el entrenamiento: 3848 MiB libres como mínimo (es decir, el proceso consumió aproximadamente 3,7–3,8 GB). Para inferencia del adaptador sobre Qwen/Qwen3.5-0.8B se espera una huella similar, no reportada explícitamente.
- GPU recomendadas: cualquier GPU consumer con al menos 6–8 GB de VRAM debería ser suficiente para inferencia; el pilot se ejecutó con un mínimo de 3848 MiB libres, lo que sugiere compatibilidad con GPUs tipo RTX 3060/4060 o superiores.
- Cabe en consumer GPU: sí (con 4 GB o más de VRAM, sujeto a la cuantización del modelo base no documentada).
- Opciones de despliegue: el adaptador es PEFT/LoRA en safetensors; se puede cargar con la librería `peft` junto al modelo base Qwen/Qwen3.5-0.8B. No hay evidencia de soporte en vLLM, llama.cpp, Ollama o TGI dentro de la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| occam-rl-chain-pilot-seed17 (adaptador LoRA sobre Qwen3.5-0.8B) | No disponible (0,1 GB repo) | No disponible | 29/32 correctas en pilot Chain Sum | apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-0.8B (modelo base) | 0,8 B (según nombre) | No disponible | No disponible | No disponible en esta ficha | Hugging Face |
| Otros adaptadores LoRA públicos sobre modelos de ~0,8 B | No disponible | No disponible | No disponible | Variable | No disponible |

No se dispone de datos de benchmarks estándar para comparar con alternativas de la misma categoría.

## Limitaciones y advertencias

- El propio autor indica que el juez de entrenamiento no alcanzó el criterio de cualificación ("the training judge did not qualify"), por lo que la señal de recompensa pudo ser ruidosa y el adaptador no debe tratarse como modelo validado.
- 1/8 llamadas al juez fueron inválidas, lo que afectó a 4/28 candidatos elegibles tras reutilizar juicios idénticos; esto implica posible sesgo en las recompensas.
- Solo se realizaron 8 actualizaciones de entrenamiento en 10,6 minutos: es un pilot, no un entrenamiento convergido.
- El modelo se ha entrenado para una tarea muy concreta (Chain Sum: sumas y restas secuenciales) y no hay evidencia de generalización a otras tareas aritméticas o de lenguaje.
- Idiomas soportados: no disponible; la model card no documenta cobertura multilingüe.
- Licencia apache-2.0 permite uso comercial del adaptador, pero el modelo base Qwen/Qwen3.5-0.8B tiene su propia licencia no verificada en esta ficha; conviene revisarla antes de producción.
- Riesgo de alucinación en la cadena aritmética: en el pilot, 31/32 tuvieron envío válido y 30/32 terminaron en el entero correcto según diagnóstico laxo, pero 3/32 no fueron correctas; no hay datos de robustez fuera de la distribución del pilot.
- Los datos de entrenamiento (tokens, composición) no están documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/occam-rl-chain-pilot-seed17
- Protocolo (amendment-005): https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/amendment-005-chain-sum.md
- Comparativas de experimentos: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/experiments/chain/experiment.md
- Modelo base: no disponible (referenciado como Qwen/Qwen3.5-0.8B en la model card)
