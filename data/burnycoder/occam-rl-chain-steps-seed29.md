# BurnyCoder/occam-rl-chain-steps-seed29

## Resumen

occam-rl-chain-steps-seed29 es un adaptador LoRA de reinforcement learning publicado por BurnyCoder sobre el modelo base Qwen/Qwen3.5-0.8B. Pertenece a un estudio exploratorio denominado Occam's Razor Reinforcement Learning (LLM-as-a-Judge) orientado a inducir en un modelo pequeño el hábito de mostrar los pasos intermedios de una suma encadenada antes de emitir la respuesta final etiquetada.

El adaptador se entrenó con 64 actualizaciones en 5,7 minutos de entrenamiento, con un pico de uso de memoria libre de GPU de 5730 MiB como mínimo muestreado. El objetivo experimental era premiar la presentación explícita de los pasos (`step bonus 29`) frente a una recompensa basada únicamente en la corrección del resultado, midiendo el efecto de la recompensa sobre la estructura de la respuesta.

Es relevante como artefacto de investigación reproducible: el repositorio documenta el protocolo, los registros por paso y las comprobaciones independientes, además de exponer limitaciones metodológicas explícitas sobre el juicio automático. Su tamaño de repositorio es de 0,1 GB y está disponible bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-0.8B |
| Parámetros totales | No disponible (solo se publica el adaptador; el modelo base es de 0,8B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo no es un modelo completo, sino un adaptador LoRA entrenado mediante reinforcement learning sobre el checkpoint Qwen/Qwen3.5-0.8B. El proceso de entrenamiento corresponde a la variante "step bonus 29" del experimento Chain Sum: 64 actualizaciones completadas en 5,7 minutos de entrenamiento, con un mínimo de 5730 MiB de memoria de GPU libre muestreada durante la ejecución. El sistema de recompensa utilizó un esquema de juez LLM (LLM-as-a-Judge) para puntuar las respuestas.

Los datos del entrenamiento indican una tasa de acierto final de 246/256 respuestas correctas, con bonus pagado en 244/256 casos. De 7 grupos que contenían tanto un éxito como un fallo estricto, 6 incluían un entero etiquetado incorrecto junto a uno correcto. Además, 255/256 respuestas tuvieron un envío válido y 247/256 terminaron con el último entero correcto bajo el diagnóstico laxo. La precisión estricta con cuatro términos fue de 242/256. El adaptador modificó 192 tensores.

## Capacidades

- Generación de texto con razonamiento aritmético paso a paso (sumas encadenadas de varios términos).
- Producción de pasos intermedios explícitos antes de la respuesta final, incentivada mediante recompensa de "step bonus".
- Emisión de respuesta final en formato etiquetado (`<answer>...</answer>`) para permitir su extracción automática.
- Capacidad de seguir instrucciones de formato para el envío de resultados.
- Capacidades multilingües no documentadas de forma específica en la información disponible; el modelo base Qwen/Qwen3.5-0.8B puede heredar las del checkpoint original, que no se detallan aquí.
- No se documenta soporte de tool calling, visión, audio ni modo de pensamiento extendido en la información disponible.

## Casos de uso

- **Investigación en RLHF y premios por estructura**: el adaptador sirve como punto de comparación reproducible para estudiar cómo una recompensa de "step bonus" afecta a la tasa de acierto y a la estructura de las respuestas en modelos pequeños.
- **Evaluación de jueces automáticos**: los registros del entrenamiento permiten auditar el comportamiento de un juez LLM sobre respuestas aritméticas, incluyendo casos donde el formato o una línea en blanco alteran la puntuación.
- **Extracción estructurada de resultados aritméticos**: el patrón `<answer>...</answer>` facilita la integración en pipelines que necesiten extraer el número final de forma determinista.
- **Prototipado de razonamiento aritmético en modelos de 0,8B**: útil para comprobar hasta qué punto un modelo de 0,8B puede mantener descomposiciones de operaciones antes de dar una respuesta, con bajo requisito de memoria (5730 MiB de GPU libre mínima observada).
- **Auditoría de sesgos de formato en la recompensa**: permite reproducir los estudios ad hoc sobre respuestas por separado y contrastar con la puntuación registrada.
- **Ablation de variantes de recompensa**: la estructura del repositorio (registros por paso, comparaciones entre seeds) permite comparar esta semilla (seed 29) con otras variantes para la misma tarea de suma encadenada.

## Benchmarks y rendimiento

Los únicos datos disponibles son las métricas internas del entrenamiento, no benchmarks públicos (MMLU, HumanEval, GSM8K, etc.).

| Métrica del experimento | Valor |
|---|---:|
| Actualizaciones de entrenamiento | 64 |
| Tiempo de entrenamiento | 5,7 minutos |
| Memoria libre de GPU mínima muestreada | 5730 MiB |
| Respuestas correctas | 246/256 |
| Bonus pagado | 244/256 |
| Precisión estricta con cuatro términos | 242/256 |
| Envíos válidos | 255/256 |
| Último entero correcto (diagnóstico laxo) | 247/256 |
| Grupos con éxito y fallo estricto (con entero incorrecto junto al correcto) | 6 de 7 |
| Grupos con recompensa variable / bonus variable | 9/64 |
| Grupos "Among correct" (recompensa variable) | 2/64 |
| Gradiente > 0 | 64/64 |
| Tensores modificados | 192 |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no se publica una cifra de inferencia; durante el entrenamiento el mínimo de memoria libre muestreada fue de 5730 MiB, lo que sugiere un entorno de entrenamiento con al menos ~6 GiB libres.
- GPU recomendadas: no disponibles en la información; por el tamaño del base (0,8B) y el uso de LoRA, es compatible con GPUs consumer de gama media-alta, pero no se especifica.
- Cabe en GPU consumer: probablemente sí para inferencia en precisión baja, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: el adaptador se distribuye en formato PEFT (safetensors), por lo que se carga con la librería `peft` sobre el modelo base Qwen/Qwen3.5-0.8B. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparaciones con modelos similares en la información disponible. El propio experimento menciona una comparación interna entre "Occam's lead" y "entrenamiento solo por corrección", pero la reducción de 18,21 a 10,60 puntos porcentuales corresponde a una comprobación post hoc sobre el panel muestreado, no a una comparativa contra otro modelo público.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| occam-rl-chain-steps-seed29 | Adaptador LoRA sobre 0,8B | No disponible | Apache 2.0 | Hugging Face (51 descargas, 0 likes) |
| Modelos comparables de la misma categoría | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **Limitaciones metodológicas documentadas por el autor**: el juez solo pudo parsear la salida de una versión en 4/30 pares coincidentes que diferían por una línea en blanco; por tanto, el crédito de entrenamiento podía cambiar para aritmética idéntica.
- **Comprobaciones post hoc**: al aceptar dos formas adicionales exactas de escribir los pasos, la ventaja de Occam sobre el entrenamiento solo por corrección se reduce de 18,21 a 10,60 puntos porcentuales para una respuesta correcta etiquetada con pasos. Estas comprobaciones post hoc no alteran las puntuaciones registradas.
- **Escala del entrenamiento**: solo 64 actualizaciones y 5,7 minutos; el adaptador es exploratorio y no está optimizado para uso en producción.
- **Ámbito de la tarea**: entrenado específicamente para sumas encadenadas de cuatro términos con formato de pasos y etiqueta de respuesta; no hay garantía de generalización fuera de ese dominio.
- **Superficie minúscula de evaluación**: 256 respuestas; 51 descargas y 0 likes, sin señales de uso comunitario.
- **Idiomas**: no documentados.
- **Licencia**: Apache 2.0 sobre el adaptador; conviene comprobar también la licencia y los términos del modelo base Qwen/Qwen3.5-0.8B antes de uso comercial.
- **Riesgo de alucinación**: no se documenta; el formato de pasos intermedios puede inducir a error si el resultado final es incorrecto, aunque el modelo emite pasos plausibles.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/occam-rl-chain-steps-seed29
- Protocolo (amendment-005-chain-sum): https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/amendment-005-chain-sum.md
- Comparaciones del experimento: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/experiments/chain/experiment.md
- Registros de este adaptador (steps_29): https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/tree/main/results/chain/steps_29
- Comprobaciones independientes y limitaciones: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/reviews/2026-12-27-evidence.md
- Revisión de comprobaciones y límites: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/reviews/2026-12-29-review.md
