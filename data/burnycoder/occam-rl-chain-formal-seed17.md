# BurnyCoder/occam-rl-chain-formal-seed17

## Resumen
`BurnyCoder/occam-rl-chain-formal-seed17` es un adaptador LoRA (PEFT) derivado del modelo base `Qwen/Qwen3.5-0.8B`, publicado por BurnyCoder como semilla exploratoria número 17 de un experimento de aprendizaje por refuerzo con juez LLM denominado «formal length». El adaptador se entrenó específicamente sobre la tarea de suma encadenada («chain sum»), en la que el modelo debe resolver una secuencia de operaciones aritméticas paso a paso y emitir un entero final etiquetado con etiquetas answer.

El modelo pertenece a la pipeline `reinforcement-learning` y destaca como artefacto de experimentación más que como modelo de producción: el README reporta métricas del proceso de entrenamiento (64 actualizaciones, 56,3 minutos, mínimo de memoria libre de 4106 MiB), pero también advierte explícitamente que el juez de entrenamiento «no cualificó» y que 14 de 64 llamadas al juez fueron inválidas. Se publica bajo licencia Apache 2.0 y ocupa 0,1 GB, aunque no cuenta con descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer denso Qwen/Qwen3.5-0.8B |
| Parámetros totales | No disponible (base 0,8 B; tamaño del adaptador no especificado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base; el experimento reporta 0 respuestas que agotaran el contexto en 256 muestras) |
| Tipos de cuantización | No disponible (pesos en safetensors; cuantización a cargo del usuario) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA de tipo PEFT montado sobre el checkpoint base `Qwen/Qwen3.5-0.8B`, que es un transformer denso de aproximadamente 0,8 mil millones de parámetros. No se trata por tanto de un modelo entrenado desde cero ni con una arquitectura nueva: el adaptador modifica un subconjunto de tensores (el README reporta 192 tensores cambiados) mediante ajuste de bajo rango.

El entrenamiento se realizó con aprendizaje por refuerzo y un juez LLM como señal de recompensa, durante 64 actualizaciones y 56,3 minutos de cómputo, con un pico mínimo de 4106 MiB de VRAM libre. El protocolo se describe en el repositorio `BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge`. La tarea es suma encadenada de cuatro términos en un formato estricto. Los datos reportados reflejan un proceso ruidoso: 238/256 respuestas correctas, 186/256 con bonus pagado, 7/64 grupos con recompensa variable, 14/64 llamadas al juez inválidas y 255/256 respuestas con envío válido. La precisión estricta de cuatro términos fue 236/256, y 239/256 respuestas terminaron con el entero correcto bajo el diagnóstico laxo. El autor declara que «el juez de entrenamiento no cualificó», lo que sugiere que la señal de recompensa no fue suficientemente fiable para garantizar alineación.

## Capacidades
- Resolución de sumas encadenadas de cuatro términos en formato estructurado (pasos intermedios seguidos de `<answer>94</answer>` y fin de turno con etiqueta de chat).
- Razonamiento aritmético de corto alcance con verificación numérica paso a paso.
- Generación de texto en formato de conversación de chat (etiqueta de cierre de turno de tipo instruction).
- Capacidad limitada al dominio de la tarea; no se reporta soporte de tool calling, function calling ni razonamiento multi-paso fuera del formato de suma.
- Capacidades multilingües: no disponibles (los idiomas no están declarados; el único ejemplo visible es aritmético y neutro respecto al idioma).
- Modo de pensamiento o cadenas de razonamiento prolongadas: no disponible en la información proporcionada.

## Casos de uso
- Vista previa experimental de un método de RL con juez LLM: investigadores pueden inspeccionar las métricas del protocolo (exactitud de 238/256, recompensa variable en 7/64 grupos) para evaluar si la señal de recompensa es fiable antes de escalar.
- Base para replicabilidad de experimentos de cadena aritmética: el adaptador es un punto de partida ligero (0,1 GB) para lanzar nuevos seeds (la seed 17 es una de una serie) y comparar convergencia bajo el mismo prompt.
- Prueba de integración de PEFT en un pipeline de RL: los 192 tensores cambiados permiten validar el flujo de entrenamiento y despliegue de adaptadores LoRA sobre Qwen3.5-0.8B sin reentrenar el modelo base.
- Evaluación de calidad de jueces LLM: el README documenta 14/64 llamadas inválidas y 2/64 grupos sin diferenciación de recompensa, útiles para diseñar conjuntos de prueba que detecten jueces poco fiables.
- Hospitalización de inferencia rápida en hardware modesto: al ser un adaptador sobre 0,8 B, puede cargarse en GPU de consumo con la mitad de precisión para validar prompts y formatos de respuesta.
- Edición o ampliación del dataset de cadena aritmética: el formato `<answer>...</answer>` y las sumas de cuatro términos pueden usarse para construir sets de evaluación adversariales (el ejemplo del README espera 91 pero el modelo devolvió 89, lo que ilustra el tipo de fallo a monitorizar).

## Benchmarks y rendimiento
Los datos de benchmark disponibles son los reportados por el autor en la model card (no son comparables a MMLU, HumanEval o GSM8K estándar, sino a la tarea específica).

| Métrica | Resultado |
|---|---|
| Precisión estricta (cuatro términos) | 236/256 |
| Respuestas correctas (criterio laxo) | 238/256 |
| Respuestas con entero final correcto (diagnóstico laxo) | 239/256 |
| Envíos válidos | 255/256 |
| Bonus pagado | 186/256 |
| Grupos con recompensa variable | 7/64 |
| Grupos con variación de bonus | 5/64 |
| Grupos con variación entre respuestas correctas | 2/64 |
| Grupos con gradiente > 0 | 64/64 |
| Tensores modificados | 192 |
| Llamadas al juez inválidas | 14/64 |
| Respuestas que agotaron contexto | 0/256 |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada: el modelo base Qwen3.5-0.8B con el adaptador LoRA cabe por debajo de 2 GB en fp16/bf16 en inferencia; el propio entrenamiento reporta un mínimo de 4106 MiB de VRAM libre, por lo que el adaptador puede ejecutarse en GPU de consumo con margen amplio.
- GPU recomendadas: cualquier GPU consumer con ≥8 GB (RTX 3060, RTX 4060, RTX 4090) es suficiente; en datacenter, A100/H100/LC100 quedan sobredimensionadas y solo se justifican para entrenamiento en paralelo o mayor throughput.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4 GB en cuantización de 4 bits.
- Opciones de despliegue: vLLM, llama.cpp (previa conversión a GGUF del modelo base con el adaptador fusionado), Ollama, TGI (con PEFT habilitado) y TGI/Text Embeddings Inference para PEFT.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| BurnyCoder/occam-rl-chain-formal-seed17 | Adaptador sobre 0,8 B | No disponible | Apache 2.0 | Hugging Face (0 descargas) | Semilla exploratoria de RL con juez LLM; métricas de tarea específicas |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | No disponible | Apache 2.0 | Hugging Face | Modelo base oficial sobre el que se aplica el adaptador; sin la tarea de cadena aritmética especializada |
| Modelos aritméticos SFT de 1 B (genéricos) | ~1 B | No disponible | Varía | Varía | No disponibles en la información proporcionada; no hay comparación directa documentada por el autor |

No se ha publicado una comparativa de benchmarks con otros modelos en la información disponible; la única alternativa comparable es el modelo base Qwen3.5-0.8B, sobre el que el adaptador añade un ajuste específico de la tarea de suma encadenada.

## Limitaciones y advertencias
- El autor declara explícitamente que «el juez de entrenamiento no cualificó» y que 14 de 64 llamadas al juez fueron inválidas (afectando a 49 de 235 muestras elegibles tras reutilizar juicios). La señal de recompensa tiene ruido sustancial y puede haber sesgado el refuerzo.
- En grupos con respuesta correcta e incorrecta (4 de 5), se observó un entero etiquetado incorrecto junto a uno correcto: existe riesgo de inconsistencia entre el entero final y el razonamiento intermedio.
- La precisión estricta no es 100 % (236/256) y el ejemplo del README muestra un fallo (51 - 11 + 37 + 14 → 89 frente a 91 esperado): el modelo puede equivocarse en aritmética básica en series largas.
- La longitud de contexto y los idiomas soportados no están declarados; no se garantiza un comportamiento multilingüe.
- La licencia es Apache 2.0 y permite uso comercial, pero el adaptador está pensado como artefacto de investigación; no hay evidencia de robustez más allá del conjunto de evaluación del autor.
- El adaptador no soporta tool calling, agentes ni razonamiento multi-paso fuera del dominio de cadena aritmética documentado.
- Las métricas provienen de un único seed y de un protocolo experimental con juez deficiente; no se recomienda su uso en producción sin validación externa y sin reentrenar con un juez de mayor fiabilidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/occam-rl-chain-formal-seed17
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Protocolo del experimento (amendment-005-chain-sum): https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/amendment-005-chain-sum.md
- Comparativa de experimentos: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/experiments/chain/experiment.md
- Repositorio principal del proyecto: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge
