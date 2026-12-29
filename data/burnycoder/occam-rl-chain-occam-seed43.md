# BurnyCoder/occam-rl-chain-occam-seed43

## Resumen

Chain Sum · Occam 43 es un adaptador LoRA de investigación publicado por BurnyCoder sobre el modelo base Qwen/Qwen3.5-0.8B (0,8 mil millones de parámetros). Se trata de un experimento de aprendizaje por refuerzo (RL) en el que un juez basado en LLM evalúa las respuestas del modelo a problemas aritméticos de suma y resta en cadena de cuatro términos, con el objetivo declarado de estudiar protocolos de "navaja de Occam" para recompensas.

El adaptador se entrenó durante 64 actualizaciones en 46,2 minutos, con un pico mínimo de memoria GPU libre de 3719 MiB y 192 tensores modificados. El paquete pesa 0,1 GB, encaja en la biblioteca PEFT y se distribuye en formato safetensors con licencia Apache 2.0.

Su relevancia es metodológica más que de producto: documenta de forma transparente un caso donde el juez de entrenamiento "no cualifica" (13 de 67 llamadas al juez inválidas, bonus variable en solo 10 de 64 grupos y 0 de 64 grupos con diferencias de puntuación entre respuestas correctas), lo que lo convierte en un artefacto útil para investigadores que diseñan pipelines de RL con LLM-as-a-judge sobre tareas de razonamiento aritmético.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-0.8B |
| Parametros totales | 0,8B en el modelo base; adaptador con 192 tensores modificados |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | No disponible en el repositorio (solo pesos safetensors del adaptador) |
| Idiomas soportados | No disponibles (la model card no los declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA que se aplica sobre Qwen/Qwen3.5-0.8B. El entrenamiento se realizó con aprendizaje por refuerzo sobre la tarea "chain sum": expresiones aritméticas de cuatro términos, como `51 - 11 + 37 + 14`, donde el modelo debe producir el cálculo paso a paso y culminar con la respuesta en etiquetas `answer`. El juez de recompensa es un LLM que verifica la respuesta y decide si otorga un bonus.

El protocolo reporta 64 actualizaciones completadas en 46,2 minutos, con 192 tensores modificados y un mínimo de 3719 MiB de memoria GPU libre muestreada. Sobre un conjunto de 256 respuestas de entrenamiento: 240 fueron correctas, 190 recibieron bonus, 12 de 64 grupos tuvieron recompensa variable, 10 de 64 grupos tuvieron bonus variable, y en 0 de 64 grupos las respuestas correctas difirieron en bonus o en puntuación pagada. El juez no se consideró cualificado: 13 de 67 llamadas fueron inválidas, afectando a 50 de 240 muestras elegibles tras deduplicar juicios por pregunta. Además, 252 de 256 respuestas tuvieron envío válido y 243 de 256 terminaron con el entero correcto según el diagnóstico laxo.

## Capacidades

- Resolución de sumas y restas en cadena de cuatro términos con paso a paso explícito, trasladando cada operación intermedia (por ejemplo, `51 - 11 = 40`).
- Formato de salida estructurado con etiquetas `answer` para extraer el resultado final.
- Razonamiento aritmético superficial heredado del modelo base, no entrenado para matemáticas avanzadas.
- No se declara soporte de tool calling, function calling ni uso como agente.
- No se declara capacidad multilingüe, de visión ni de audio.
- No se documenta modo de razonamiento (etiquetas think) en la model card.
- Capacidad principal entrenada: seguir el protocolo de evaluación de cadena aritmética con recompensa basada en juez.

## Casos de uso

- Estudio de pipelines de RL con LLM-as-a-judge: el adaptador y sus métricas sirven como referencia de cómo cuantificar la desalineación entre recompensa y corrección en tareas aritméticas.
- Reproducción de experimentos de "navaja de Occam": los informes enlazados (protocolo, comparaciones y registros) permiten replicar el diseño de recompensa y comparar con otras semillas.
- Investigación sobre validez de jueces: los datos de 13/67 llamadas inválidas y 0/64 grupos con puntuaciones distintas entre respuestas correctas alimentan análisis de robustez de evaluadores automáticos.
- Prototipado de evaluación aritmética en formato corto: útil para medir la precisión en sumas y restas de cuatro términos con el formato `<answer>…</answer>`.
- Punto de partida para adaptadores LoRA en GPUs moderadas: con 0,1 GB de paquete y 3719 MiB mínimos de memoria GPU, sirve como base de bajo coste para iterar en investigación de RL.
- Auditoría de reproducibilidad: verificar que el juez no discrimina recompensas entre respuestas correctas es un caso de uso real para validar protocolos قبل de escalar a modelos mayores.

## Benchmarks y rendimiento

Los datos disponibles son métricas internas de entrenamiento, no benchmarks públicos estandarizados.

| Metrica | Resultado |
|---|---|
| Correctas en entrenamiento | 240/256 |
| Bonus pagado | 190/256 |
| Recompensa variable | 12/64 grupos |
| Bonus variable | 10/64 grupos |
| Diferencias en bonus entre correctas | 0/64 grupos |
| Diferencias en puntuación pagada entre correctas | 0/64 grupos |
| Llama dus al juez inválidas | 13/67 (afectan a 50/240 muestras elegibles tras deduplicar) |
| Respuestas con envío válido | 252/256 |
| Respuestas con entero final correcto (diagnóstico laxo) | 243/256 |
| Precisión estricta en cuatro términos | 249/256 |
| Tensores modificados | 192 |
| Actualizaciones realizadas | 64 (46,2 min) |
| Memoria GPU libre mínima | 3719 MiB |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El paquete del adaptador ocupa 0,1 GB; el modelo base Qwen/Qwen3.5-0.8B debe cargarse aparte.
- Memoria mínima muestreada durante el entrenamiento: 3719 MiB de GPU libre.
- Cabe en GPUs de consumo: RTX 3060 de 12 GB, RTX 4070, RTX 4090 o superiores; incluso tarjetas de 6 a 8 GB pueden ser factibles en cuantización de 4 bits del modelo base, aunque no se aporta medición específica.
- GPUs profesionales recomendadas para reproducir el entrenamiento: A100 o H100 (no se proporcionan tiempos comparativos).
- Opciones de despliegue: llama.cpp y Ollama si se exporta el modelo base fusionado a GGUF (no se distribuye en el repo); vLLM/TGI requieren el modelo base en formato estándar y cargar el adaptador PEFT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chain Sum · Occam 43 (sobre Qwen3.5-0.8B) | 0,8B + LoRA | No disponible | Métricas internas: 249/256 en precisión estricta de 4 términos | Apache 2.0 | Hugging Face (BurnyCoder) |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | No disponible | No disponible en la información proporcionada | No especificada aquí | Hugging Face |
| Otros adaptadores LoRA de RL sobre modelos sub-1B | No disponible | No disponible | No disponible | Depende del autor | Comunidad PEFT |

No se dispone de datos públicos de benchmarks ni de otras semillas del propio experimento en el material proporcionado para establecer una comparativa cerrada.

## Limitaciones y advertencias

- El juez de entrenamiento no cualificó: 13 de 67 llamadas inválidas y 0 de 64 grupos con diferencias entre respuestas correctas, lo que limita el valor señal del RL aplicado.
- En 8 de 12 grupos con éxito y fallo estricto aparece un entero etiquetado erróneo junto a uno correcto; riesgo de extracción ambigua de la respuesta final.
- Los idiomas soportados no están declarados; probable seguimiento de instrucciones limitado fuera del castellano o inglés (no verificable).
- El adaptador es un experimento exploratorio de una semilla (43): no hay garantía de generalización a otras tareas ni a matemáticas más complejas.
- Uso comercial: Apache 2.0 permite uso comercial del adaptador, pero debe verificarse la licencia del modelo base Qwen/Qwen3.5-0.8B, no especificada en esta ficha.
- El maquetado del resultado depende de etiquetas específicas (`answer`) y del patrón de cálculo paso a paso, por lo que fragmentar el prompt puede reducir el rendimiento.
- No se han publicado benchmarks estandarizados (MMLU, GSM8K, HumanEval) para este adaptador.

## Enlaces

- [Hugging Face: BurnyCoder/occam-rl-chain-occam-seed43](https://huggingface.co/BurnyCoder/occam-rl-chain-occam-seed43)
- [Protocolo (amendment-005)](https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/amendment-005-chain-sum.md)
- [Todas las comparativas del experimento](https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/experiments/chain/experiment.md)
- [Registro de este adaptador](https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/tree/main/results/chain/occam_43)
- [Revisiones independientes y limitaciones](https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/reviews/2026-12-27-evidence.md)
- [Modelo base: Qwen/Qwen3.5-0.8B](https://huggingface.co/Qwen/Qwen3.5-0.8B)
