# BurnyCoder/occam-rl-chain-steps-seed29

## Resumen

`BurnyCoder/occam-rl-chain-steps-seed29` es un adaptador LoRA (PEFT) entrenado mediante aprendizaje por refuerzo sobre el modelo base Qwen/Qwen3.5-0.8B. Lo publica el usuario BurnyCoder dentro de una línea de experimentos de razonamiento en cadena denominada "Occam's Razor Reinforcement Learning", en la que un juez LLM evalúa respuestas de aritmética de suma/resta de varios términos. El repositorio ocupa unos 0,1 GB y se distribuye bajo licencia Apache 2.0.

El adaptador corresponde a la semilla 29 de la variante "step bonus": completó 64 actualizaciones de entrenamiento en 5,7 minutos con un mínimo de 5730 MiB de VRAM libre, sin muestras evaluadas por juez ("no samples were judged"). Los resultados reportados en la model card muestran 246/256 respuestas correctas, 242/256 de precisión estricta en sumas de cuatro términos y 247/256 de respuestas que terminan con el entero correcto bajo el diagnóstico laxo.

Su relevancia es metodológica más que de producto: documenta de forma reproducible un ciclo corto de RL sobre un modelo de 0,8B con LoRA, aportando métricas de recompensa variable, gradientes activos y tensores modificados, y enlazando el protocolo completo y todas las comparativas en un repositorio de GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-0.8B |
| Parametros totales | No disponible (modelo base de 0,8B; parametros entrenables del adaptador no indicados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; admite cuantizacion posterior como cualquier adaptador sobre el base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA, libreria `peft`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA acoplado a Qwen/Qwen3.5-0.8B. El entrenamiento se realizó con aprendizaje por refuerzo en 64 actualizaciones, con una duración total de 5,7 minutos y un pico de memoria de 5730 MiB de GPU libre como mínimo muestreado. En todas las actualizaciones (64/64) hubo gradiente positivo y se modificaron 192 tensores, lo que indica que el adaptador actualizó de forma efectiva sus matrices LoRA.

La tarea de entrenamiento es aritmética de cadena de varios términos (por ejemplo, `51 - 11 + 37 + 14` con referencia 91) y el modelo produce pasos intermedios en LaTeX seguidos de una etiqueta `<answer>`. Los datos de la model card indican 256 muestras: 246/256 correctas, bonus pagado en 244/256, recompensa variable en 9/64 actualizaciones y bonus variable en 9/64. En 7 grupos con acierto y fallo estricto simultáneos, 6 incluían un entero etiquetado incorrecto junto a uno correcto; 255/256 respuestas tuvieron envío válido y 247/256 terminaron con el último entero correcto bajo el diagnóstico laxo. No se detalla composición del dataset ni si hubo DPO/RLHF adicional fuera del esquema de recompensa descrito.

## Capacidades

- Razonamiento aritmético por pasos en cadenas cortas de suma y resta, con formato de pasos intermedios y etiqueta final `<answer>`.
- Generación de texto y completado de cadenas de cálculo de forma directa, heredada del modelo base.
- Salida estructurada mediante etiquetas `<answer>...</answer>` y token de fin `<|im_end|>`, apta para extracción programática.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso fuera del dominio aritmético entrenado.
- Idiomas: no disponible.
- Capacidades especiales: no se documentan visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Evaluación de pipelines de RL para aritmética: el adaptador sirve como referencia reproducible de una semilla concreta (seed 29) para comparar curvas de recompensa frente a otras semillas del mismo experimento.
- Extracción fiable de resultados numéricos: el formato `<answer>N</answer>` permite parsear la respuesta final con una expresión regular en un pipeline de validación de cálculos escolares o financieros simples.
- Verificación de sumas y restas de varios términos: puede usarse como generador de pasos intermedios para auditar dónde se produce un error en una cadena aritmética.
- Reproducción de experimentos académicos: el repositorio enlazado contiene protocolo y comparativas, por lo que el adaptador es útil para replicar el esquema de juez LLM y bonus por paso.
- Estudio de estabilidad de LoRA bajo RL: los datos de tensores modificados (192) y gradientes positivos (64/64) permiten analizar qué módulos cambian en entrenamientos cortos.
- Docencia y divulgación: como ejemplo mínimo (0,1 GB) de cómo se entrena un adaptador LoRA con RL sobre un modelo base de menos de 1B.
- Pruebas de formato en producción: útil para validar que el modelo respeta el esquema de etiquetas antes de integrar modelos mayores en un pipeline similar.

## Benchmarks y rendimiento

Resultados reportados en la model card (no son benchmarks estándar tipo MMLU o HumanEval, sino métricas internas de la tarea):

| Metrica | Valor |
|---|---|
| Actualizaciones de entrenamiento | 64 |
| Duracion del entrenamiento | 5,7 minutos |
| Memoria minima muestreada (GPU libre) | 5730 MiB |
| Respuestas correctas | 246/256 |
| Bonus pagado | 244/256 |
| Recompensa variable | 9/64 |
| Bonus variable | 9/64 |
| Entre las respuestas correctas, bonus variable | 2/64 |
| Actualizaciones con gradiente positivo | 64/64 |
| Tensores modificados | 192 |
| Precision estricta en suma de cuatro terminos | 242/256 |
| Envio valido | 255/256 |
| Ultimo entero correcto (diagnostico laxo) | 247/256 |
| Muestras evaluadas por juez | 0 |
| Grupos con acierto y fallo estricto | 7 (6 con entero incorrecto y correcto simultaneos) |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: el entrenamiento usó como mínimo 5730 MiB de GPU libre; la inferencia con el adaptador sobre Qwen3.5-0.8B debería caber en GPUs con 4-8 GB en cuantizacion de 8 bits o 4 bits, aunque no se publican cifras exactas de inferencia.
- GPU recomendadas: no disponible. Por tamaño del base (0,8B) cabría en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y GPUs de centro de datos como A100 o H100, pero no hay cifras verificadas.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 8 GB o más, según el registro de 5730 MiB en entrenamiento.
- Opciones de despliegue: `peft` (carga del adaptador sobre el base), y despliegue indirecto vía `vLLM`, `llama.cpp` u `Ollama` requiere fusionar y/o convertir el adaptador, sin instrucciones publicadas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BurnyCoder/occam-rl-chain-steps-seed29 | Adaptador LoRA sobre Qwen3.5-0.8B | No disponible | 246/256 en tarea de cadena aritmetica propia | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | No disponible | No disponible en esta ficha | No disponible | Hugging Face |
| Otras semillas del experimento "Occam's Razor RL" (seed* variantes de chain/steps) | Adaptadores LoRA sobre Qwen3.5-0.8B | No disponible | Compartidas en el repositorio de comparativas | No disponible | GitHub / Hugging Face |
| Modelos instructivos de tamano comparable | ~0,5-1,5B | Variable | No disponible | Variable | Varios |

La comparativa con alternativas externas no está documentada; los datos citados del base y de otras semillas provienen del propio README y del repositorio de experimentos.

## Limitaciones y advertencias

- Se trata de un experimento exploratorio de propósito acotado (sumas y restas de una cadena de varios términos); no se documenta generalización a otras tareas.
- "No samples were judged": no hubo evaluación por juez LLM, por lo que las métricas proceden solo de comprobaciones automáticas del entero final.
- 6 de 7 grupos con acierto y fallo estricto contenían un entero incorrecto y otro correcto en la misma respuesta, señal de ambigüedad de formato que un evaluador estricto podría penalizar.
- Riesgo de alucinación en pasos intermedios no cuantificado: la model card reporta 242/256 de precisión estricta frente a 246/256 correctas, lo que indica 4 respuestas con resultado correcto pero pasos estrictos no válidos.
- No se documenta el comportamiento idiomático ni soporte multilingüe.
- No hay información sobre longitud de contexto efectiva tras el ajuste LoRA.
- La licencia Apache 2.0 se declara para el adaptador, pero las condiciones del modelo base Qwen3.5-0.8B no se reproducen en esta ficha y deben verificarse antes de uso comercial.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni soporte.
- No se documentan restricciones de seguridad, filtrado de contenido ni evaluación de sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/occam-rl-chain-steps-seed29
- Protocolo (amendment-005-chain-sum): https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/amendment-005-chain-sum.md
- Comparativas del experimento chain: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/experiments/chain/experiment.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
