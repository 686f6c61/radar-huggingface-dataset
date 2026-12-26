# BurnyCoder/occam-rl-chain-occam-seed43

## Resumen

Chain Sum · Occam 43 es un adaptador LoRA de razonamiento encadenado entrenado mediante aprendizaje por refuerzo sobre el modelo base Qwen/Qwen3.5-0.8B. Lo desarrolla BurnyCoder y se publica como experimento exploratorio de la iniciativa "Occam's Razor Reinforcement Learning LLM-as-a-Judge", cuyo objetivo es evaluar si un juez automático (LLM-as-a-judge) puede recompensar cadenas de razonamiento aritmético correctas y penalizar las incorrectas con recompensas diferenciadas.

El adaptador se entrenó durante 46,2 minutos completando 64 actualizaciones, con un tamaño de repositorio de 0,1 GB (consistente con un LoRA, no con pesos completos). El propio autor documenta que el juez de entrenamiento no superó el criterio de cualificación (13 de 67 llamadas al juez fueron inválidas) y que entre las respuestas correctas la recompensa no varió en ningún grupo (0/64), por lo que el experimento debe leerse como una semilla diagnóstica más que como un modelo listo para producción.

La relevancia radica en el planteamiento: probar RL con recompensas parciales y verificación estricta sobre tareas de aritmética de cadena con formato de respuesta etiquetado, midiendo hasta qué punto la señal de recompensa discrimina dentro de un grupo de candidatos. Al ser un adaptador pequeño sobre un modelo de 0,8B de parámetros, el coste de experimentación es bajo (mínimo de memoria GPU libre: 3719 MiB), lo que permite iteraciones rápidas en hardware de consumidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-0.8B) con adaptador LoRA (PEFT) entrenado por RL |
| Parametros totales | No disponible en la informacion proporcionada (modelo base de 0,8B; tamano de tensores modificados: 192) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; no se documentan cuantizaciones GGUF o similares) |
| Idiomas soportados | No disponibles (la model card no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA vía librería PEFT) |

## Arquitectura y entrenamiento

El modelo no es una red entrenada desde cero, sino un adaptador LoRA de bajo rango acoplado a Qwen/Qwen3.5-0.8B. El entrenamiento siguió un bucle de refuerzo con juez externo: se generan candidatos por pregunta, se juzgan y se aplica una recompensa que combina si la cadena llega al entero final correcto y si el formato etiquetado (etiquetas answer) es válido. Se modificaron 192 tensores durante las 64 actualizaciones del experimento Occam 43.

Las métricas reportadas por el autor describen un escenario de entrenamiento con cobertura alta en el formato y la corrección: 252/256 respuestas tuvieron un envío válido y 243/256 terminaron con el entero final correcto según el diagnóstico laxo; 240/256 fueron correctas según la métrica de entrenamiento. Sin embargo, la señal de recompensa apenas varió: hubo variación de recompensa en 12/64 grupos, recompensa extra pagada en 190/256 muestras y variación de la recompensa extra en 10/64 grupos, pero entre respuestas correctas la recompensa extra no varió en 0/64 grupos y la elegibilidad para bonus tampoco varió en 0/64 grupos. El juez de entrenamiento no superó la cualificación (13/67 llamadas inválidas, afectando a 50/240 muestras candidatas elegibles tras reutilizar juicios idénticos dentro de una pregunta). En 8 de los 12 grupos con un éxito y un fallo estricto aparecía un entero etiquetado erróneo junto a uno correcto, un fallo relevante de verificación.

La innovación técnica principal no está en la arquitectura, sino en el protocolo de evaluación de la señal de recompensa: distinguir entre grupos con éxito y fallo estricto, medir si la recompensa discrimina entre respuestas correctas y auditar la validez del juez. El ejemplo de entrenamiento incluido muestra el formato esperado: descomposición paso a paso de una suma con restas (por ejemplo, 11 + 18 - 76 + 23 = -24) y un entero final dentro de etiqueta answer.

## Capacidades

- Aritmética de cadena con razonamiento paso a paso: el adaptador está orientado a resolver cadenas de sumas y restas con el formato de descomposición lineal mostrado en el ejemplo de entrenamiento.
- Formato estructurado de respuesta: envía un entero final dentro de etiquetas answer, con alta tasa de adherencia en el conjunto de entrenamiento (252/256 envíos válidos).
- Razonamiento multi-paso: genera cada operación intermedia explícitamente antes del resultado final.
- Aprendizaje por refuerzo con juez: el adaptador incorpora el efecto del bucle de RL con evaluación automática, útil para estudiar dinámicas de recompensa.
- Capacidades del modelo base: al derivar de Qwen/Qwen3.5-0.8B, hereda las capacidades generales de texto del base, aunque la model card no documenta cuáles se han conservado tras el ajuste.
- No se documentan en la información disponible: tool calling, soporte de agentes, vision, audio, modo de razonamiento extendido ni multilingüismo medido.

## Casos de uso

- Estudio de métodos de RL con LLM-as-a-judge: este adaptador y su informe asociado sirven para analizar fallos de señal de recompensa (juez inválido en 13/67 llamadas, recompensa sin variación entre correctas en 0/64 grupos) y ajustar protocolos de evaluación antes de escalar a modelos mayores.
- Generación de explicaciones aritméticas trazables: dado un problema como 11 + 18 - 76 + 23, el modelo produce la cadena intermedia operación por operación y el entero final etiquetado, lo cual es útil para auditar el razonamiento en entornos educativos.
- Investigación sobre formatos de respuesta: permite comparar la tasa de adherencia al formato etiquetado (252/256 respuestas válidas) frente a otros adaptadores o al base, como punto de partida para diseñar esquemas de salida con recompensa explícita.
- Prototipado barato de post-entrenamiento: con un mínimo de 3719 MiB de memoria GPU libre medida durante el entrenamiento, el flujo completo (LoRA + RL + juez) se puede replicar en una GPU de consumo, lo que lo hace adecuado para laboratorios con presupuesto limitado que quieran validar hipótesis antes de invertir en cómputo.
- Evaluación de pipelines de verificación: reproducir las 67 llamadas al juez y medir cuántas son inválidas (13 en esta ejecución) permite calibrar verificadores de cadenas aritméticas antes de integrarlos en un sistema de evaluación a mayor escala.
- Reproducibilidad y comparación entre semillas: la publicación de métricas por semilla (seed 43, 64 actualizaciones, 46,2 minutos de entrenamiento, 192 tensores cambiados) facilita que otros grupos repliquen el experimento y contrasten la variabilidad entre ejecuciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card reporta únicamente métricas del proceso de entrenamiento y de la evaluación interna del juez, recogidas en la tabla siguiente:

| Metrica de entrenamiento (Occam 43) | Valor |
|---|---|
| Respuestas correctas | 240/256 |
| Bonus pagado | 190/256 |
| Grupos con recompensa variable | 12/64 |
| Grupos con bonus variable | 10/64 |
| Entre correctas, recompensa variable | 0/64 |
| Grupos con gradiente distinto de cero | 64/64 |
| Tensores modificados | 192 |
| Respuestas con envio valido | 252/256 |
| Respuestas con entero final correcto (diagnostico laxo) | 243/256 |
| Llamadas al juez invalidas | 13/67 |
| Muestras candidatas afectadas tras reutilizar juicios | 50/240 |
| Grupos con un entero etiquetado erroneo junto a uno correcto | 8/12 |
| Actualizaciones completadas | 64 en 46,2 minutos |
| Memoria GPU libre minima muestreada | 3719 MiB |

## Requisitos de hardware

- El autor reporta una memoria GPU libre mínima de 3719 MiB durante el entrenamiento de este adaptador; es un indicio razonable del orden de magnitud necesario, aunque no se especifica la GPU empleada ni la configuración exacta.
- Inferencia: el adaptador pesa unos 0,1 GB; sumado a los pesos del modelo base de 0,8B de parámetros (típicamente en torno a 1,6 GB en precisión de 16 bits, cifra no confirmada en la documentación disponible), debería caber holgadamente en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090, así como en A100 o H100. Esta estimación no está verificada por el autor.
- Despliegue: al ser un adaptador PEFT con pesos safetensors, la carga requiere la librería PEFT junto con el cargador del modelo base. No se documentan opciones como llama.cpp, vLLM, Ollama o TGI para este adaptador en la información disponible.
- Latencia y throughput: no disponibles.
- Cuantización: no se documentan formatos cuantizados ni resultados de rendimiento con cuantización.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de otros adaptadores o modelos comparables en la información proporcionada. La tabla siguiente recoge únicamente los datos verificables de este artefacto frente a su modelo base:

| Criterio | Chain Sum · Occam 43 | Qwen/Qwen3.5-0.8B (base) |
|---|---|---|
| Naturaleza | Adaptador LoRA sobre el base | Modelo base |
| Parametros | No disponible (192 tensores modificados) | 0,8B (segun el identificador del base) |
| Contexto | No disponible | No disponible en la informacion |
| Licencia | Apache 2.0 | No verificada en la informacion disponible |
| Formato | safetensors (PEFT) | No disponible |
| Rendimiento en benchmarks | Solo metricas internas de entrenamiento | No disponible |

## Limitaciones y advertencias

- El autor declara explícitamente que "the training judge did not qualify": el juez de entrenamiento no superó el umbral de cualificación, con 13 de 67 llamadas inválidas que afectaron a 50 de 240 muestras candidatas elegibles.
- La recompensa no discriminó entre respuestas correctas: en 0/64 grupos hubo variación de recompensa entre correctas y la recompensa extra no varió en 0/64 grupos; el bucle de RL aporta poca señal diferencial dentro de las respuestas correctas.
- Se detectó confusión en la verificación: en 8 de los 12 grupos con un éxito y un fallo estricto apareció un entero etiquetado erróneo junto a uno correcto, lo que puede propiciar recompensas mal asignadas.
- Es un experimento exploratorio de una sola semilla (seed 43) con 64 actualizaciones; no hay evidencia de generalización más allá de la distribución de la tarea de chain sum utilizada.
- Riesgo de alucinación en aritmética fuera de la distribución entrenada: la model card no documenta pruebas de robustez ni de detección de errores en otros dominios.
- Idiomas soportados no declarados; no hay evidencia de capacidad multilingüe tras el ajuste.
- Longitud de contexto no documentada; el adaptador se entrenó con cadenas cortas, por lo que el comportamiento fuera de ese régimen es desconocido.
- Ligera advertencia operativa: 0 respuestas agotaron el contexto según el autor, pero no se especifica el límite de tokens configurado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/occam-rl-chain-occam-seed43
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Protocolo del experimento (amendment 005): https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/amendment-005-chain-sum.md
- Comparativas del experimento: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/experiments/chain/experiment.md
