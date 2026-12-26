# BurnyCoder/occam-rl-chain-accuracy-seed29

## Resumen

Occam RL Chain Accuracy Seed 29 es un adaptador LoRA entrenado mediante aprendizaje por refuerzo sobre el modelo base Qwen/Qwen3.5-0.8B. Lo desarrolla el usuario BurnyCoder dentro de un experimento abierto ("Occam's Razor Reinforcement Learning") orientado a medir si el RL con juicio automático mejora tareas aritméticas encadenadas. El adaptador se centra en una tarea concreta: sumas de varios enteros con descomposición paso a paso y envío de la respuesta final en etiquetas de respuesta.

El entrenamiento completó 64 actualizaciones en 5,9 minutos y modificó 192 tensores, con un pico de memoria libre mínima de GPU de 5730 MiB. El resultado registrado es de 238/256 respuestas correctas, con 255/256 respuestas que contienen un envío válido y 239/256 que terminan con el último entero correcto según el diagnóstico laxo descrito por el autor. Se trata de un artefacto de investigación pequeño (repositorio de 0,1 GB) y no de un modelo de propósito general.

Su relevancia es metodológica: publica protocolo, comparativas y semillas reproducibles, lo que permite estudiar varianza entre semillas y el papel del juicio en RL sobre modelos de menos de mil millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen/Qwen3.5-0.8B) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (base de 0,8B; tamaño exacto del adaptador no indicado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango acoplado a Qwen/Qwen3.5-0.8B. El entrenamiento se realizó con aprendizaje por refuerzo en 64 actualizaciones, con un consumo de 5,9 minutos y un pico mínimo de memoria libre de GPU de 5730 MiB. El autor indica que se modificaron 192 tensores y que en las 64 actualizaciones el gradiente resultó mayor que cero.

Los datos de entrenamiento son problemas de suma encadenada (por ejemplo, 31 + 82 + 95 + 63) con referencia numérica y formato de respuesta en pasos intermedios más etiquetas de respuesta. El autor informa de que la recompensa por acierto se pagó en 0/256 casos, la recompensa variable apareció en 7/64 actualizaciones (0/64 variaciones de bonus), y que entre las respuestas correctas hubo 0/64 con bonus. Además, en 6 de los 7 grupos que contenían un éxito y un fallo estricto se detectó un entero etiquetado incorrecto junto a uno correcto, lo que señala ruido en el juicio o en la etiqueta de paso.

## Capacidades

- Generación de texto y razonamiento aritmético paso a paso en sumas encadenadas.
- Producción de respuestas finales en el formato de etiquetas de respuesta definido en el protocolo.
- Escritura de pasos intermedios en formato de ecuaciones LaTeX simples (por ejemplo, `$31 + 82 = 113$`).
- Capacidad de recibir entradas en texto plano con expresiones numéricas.
- Soporte multilingüe: no disponible; el experimento está limitado a la tarea numérica en inglés/formato aritmético.
- Tool calling y uso de agentes: no disponible; no se documenta funcionalidad de este tipo.
- Modo de pensamiento o etiquetas think: no documentado en la información disponible.

## Casos de uso

- Evaluación de métodos de RL con juicio automático: el adaptador sirve como semilla reproducible (seed 29) para comparar varianza entre semillas y el efecto del ruido de juicio en tareas aritméticas.
- Investigación sobre recompensa escasa o mal calibrada: los datos publicados (0/256 bonus pagado, 6/7 grupos con entero incorrecto junto a uno correcto) permiten estudiar cómo afecta el ruido de etiqueta al ajuste LoRA.
- Benchmark de verificación de formato: el experimento mide 255/256 envíos válidos y 239/256 con último entero correcto en diagnóstico laxo, útil para calibrar métricas de extracción de respuestas.
- Educación y demostración técnica: el ejemplo de entrenamiento (31 + 82 + 95 + 63 = 271) sirve para ilustrar descomposición aritmética paso a paso en modelos pequeños.
- Reproducción de experimentos: el protocolo enlazado en el README permite replicar el entrenamiento en un entorno con al menos 5,7 GB de memoria de GPU disponible.
- Estudio de eficiencia de adaptadores LoRA: con 192 tensores modificados y 5,9 minutos de entrenamiento en 64 pasos, es un caso de referencia para medir coste mínimo de ajuste en modelos de 0,8B.
- Filtrado de respuestas a nivel de token: la métrica de "último entero correcto" (239/256) es útil para diseñar parsers de respuestas numéricas en sistemas de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas específicas del experimento:

| Metrica | Valor |
|---|---|
| Acierto (Correct) | 238/256 |
| Bonus pagado | 0/256 |
| Recompensa variable | 7/64 |
| Variacion de bonus | 0/64 |
| Comprobaciones con gradiente > 0 | 64/64 |
| Tensores modificados | 192 |
| Respuestas con envio valido | 255/256 |
| Ultimo entero correcto (diagnostico laxo) | 239/256 |
| Actualizaciones de entrenamiento | 64 |
| Tiempo de entrenamiento | 5,9 minutos |
| Memoria libre minima de GPU | 5730 MiB |

## Requisitos de hardware

- Entrenamiento: el autor registra un pico mínimo de memoria libre de GPU de 5730 MiB, por lo que se recomienda al menos 6 GB de VRAM libres para reproducir el ajuste LoRA sobre Qwen/Qwen3.5-0.8B.
- Inferencia: el adaptador mide 0,1 GB y se carga junto con el modelo base de 0,8B; con cuantización como int8 o int4 es viable en GPUs de consumo como RTX 3060, RTX 4060 o superiores, aunque no se han publicado cifras específicas.
- GPUs recomendadas: no disponible; no se documenta uso con A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del adaptador y del modelo base, pero no hay mediciones disponibles.
- Opciones de despliegue: la integración debe hacerse mediante la librería PEFT con el modelo base Qwen/Qwen3.5-0.8B. No hay evidencia de vLLM, llama.cpp, Ollama o TGI para este adaptador concreto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros base | Contexto | Licencia | Notas |
|---|---|---|---|---|
| BurnyCoder/occam-rl-chain-accuracy-seed29 | 0,8B | No disponible | Apache 2.0 | Adaptador LoRA de RL para sumas encadenadas |
| Qwen/Qwen3.5-0.8B | 0,8B | No disponible | No disponible | Modelo base; capacidad aritmética general sin el ajuste específico |
| Alternativas de 0,8B a 1B | No disponible | No disponible | No disponible | No se dispone de comparativas publicadas para esta tarea |

No se dispone de comparativas con otros adaptadores RL del mismo repositorio de experimentos, aunque el autor enlaza una página con "all comparisons".

## Limitaciones y advertencias

- Sesgos known: no disponible; no se documenta evaluación de sesgos.
- Riesgo de alucinación: alto fuera de la tarea de suma encadenada; el adaptador está especializado en un dominio aritmético muy estrecho.
- Limitaciones de contexto e idioma: no hay información sobre ventana de contexto ni sobre idiomas soportados; el formato de entrenamiento está restringido a expresiones numéricas y etiquetas de respuesta.
- Riesgo de sobreajuste: con 64 actualizaciones y recompensa pagada en 0/256, el adaptador puede reflejar particulares del procedimiento de juicio del autor más que una habilidad generalizada.
- Ruido de juicio: el autor indica que en 6 de 7 grupos con éxito y fallo estricto apareció un entero incorrecto junto a uno correcto, lo que sugiere inestabilidad en la etiqueta de recompensa.
- Licencia: Apache 2.0 para el adaptador; las condiciones del modelo base deben verificarse por separado antes de uso comercial.
- Uso en producción: no recomendado tal cual; el artefacto es un resultado experimental con 0 descargas y 0 likes en el momento de la consulta.
- Dependencia de PEFT: la carga requiere la librería PEFT y una versión compatible de Qwen/Qwen3.5-0.8B; no hay conversión a GGUF ni a otros formatos.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/occam-rl-chain-accuracy-seed29
- Protocolo de la amendment: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/amendment-005-chain-sum.md
- Comparativa del experimento: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/experiments/chain/experiment.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
