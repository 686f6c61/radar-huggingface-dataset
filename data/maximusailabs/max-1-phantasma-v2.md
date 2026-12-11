# MaximusAILabs/Max-1-phantasma-v2

## Resumen

Max-1 Phantasma v2 es un ajuste fino (post-entrenamiento) del modelo base LiquidAI/LFM3-1.7B, desarrollado por MaximusAILabs. Su objetivo es hacer que el modelo escriba con un estilo que se perciba como humano, alejándose de los patrones típicos de los asistentes de IA: relleno, hipérbole, clichés y tono corporativo. Para ello, el autor aplica un pipeline de varias etapas: preentrenamiento continuado sobre texto humano, SFT con respuestas escritas por personas, DPO (respuestas humanas como elegidas frente a respuestas de IA como rechazadas) y GRPO con recompensas específicas de escritura.

El modelo tiene 1.728.801.536 parámetros (aproximadamente 1,7 mil millones) según los pesos en safetensors, y se distribuye bajo la licencia LFM Open License v1.0 del modelo base. Es relevante para quienes necesitan generación de texto breve (tuits, relatos, copy, argumentaciones, respuestas) con un registro natural, y para investigadores interesados en técnicas de alineación orientadas a estilo y autenticidad más que a capacidades generales.

El repositorio ocupa 15,7 GB y combina artefactos joblib y safetensors. La model card advierte explícitamente de que las métricas presentadas son las mismas que optimiza el RL, por lo que conviene leer también las muestras cualitativas. No se declaran idiomas soportados ni pipeline de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LFM3, segun el modelo base LiquidAI/LFM3-1.7B) |
| Parametros totales | 1.728.801.536 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; repo incluye joblib) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors, joblib |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B, un transformer de aproximadamente 1,7 mil millones de parámetros. Sobre esa base, el autor aplica un pipeline de post-entrenamiento en cuatro fases descritas en la model card: (1) preentrenamiento continuado sobre texto humano; (2) SFT sobre respuestas escritas por personas; (3) DPO con respuestas humanas como elegidas y respuestas generadas por IA como rechazadas; y (4) GRPO con un conjunto de recompensas de escritura que incluye una puntuación de estilo humano basada en n-gramas, una penalización por léxico de clichés de IA, relevancia, formato y repetición.

La innovación principal no está en la arquitectura sino en la función de recompensa: se optimiza explícitamente una métrica de "estilo humano" (n-gram style score, 0-1) y se penalizan las frases cliché de IA por cada 100 palabras. La model card indica que el modelo se carga con una versión reciente de transformers con soporte LFM3 integrado, sin necesidad de `trust_remote_code`, y que las peticiones deben renderizarse con `enable_thinking=False` junto con el system prompt proporcionado por el autor. No se detallan el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto breve y creativo: tuits, relatos cortos, copy publicitario, argumentaciones y respuestas.
- Escritura con estilo percibido como humano, orientada a reducir clichés y tono corporativo.
- Control de formato mediante system prompt (el autor proporciona uno específico para el personaje "Phantasma").
- Modo sin razonamiento explícito: la model card indica renderizar con `enable_thinking=False`; no se documenta el uso de etiquetas think en producción.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni matemáticas avanzadas.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Generación de contenido para redes sociales: el modelo está evaluado específicamente en tuits (12 prompts de retención) y produce textos breves con un registro natural, adecuado para community managers que quieran evitar el tono de IA.
- Redacción de copy publicitario: la evaluación incluye 12 prompts de copy; el modelo puede generar variantes de mensajes de marketing con menor densidad de clichés (1,44 frases de relleno por 100 palabras en la variante con sesgo anti-slop).
- Escritura creativa y relatos cortos: los 12 prompts de story de la evaluación muestran que el modelo mantiene un estilo narrativo humano, útil para autores que busquen borradores con voz propia.
- Generación de respuestas conversacionales: con 12 prompts de answer evaluados, encaja en asistentes o chatbots donde se prioriza un tono cercano y específico sobre la exhaustividad.
- Redacción de argumentaciones y opiniones: los 6 prompts de argumentación sugieren uso en columnas de opinión, hilos de debate o comunicación corporativa con voz personal.
- Investigación en alineación de estilo: útil para estudiar cómo DPO y GRPO con recompensas estilísticas afectan a la naturalidad del texto, comparando las etapas sft, dpo y grpo publicadas en la model card.

## Benchmarks y rendimiento

La model card publica una evaluación sobre 54 prompts retenidos (12 de tweet, 12 de story, 12 de copy, 6 de argument, 12 de answer). Las métricas son: human style (puntuación de estilo por n-gramas, 0-1, mayor es mejor), slop por 100 palabras (menor es mejor), facts kept (proporción de nombres/números/handles del prompt que aparecen en el texto), well-formed (proporción de salidas sin palabras inventadas ni basura de tokenización), distinct-2 y palabras medias.

| Modelo | Human style | Slop / 100 palabras | Facts kept | Well-formed | Distinct-2 | Palabras medias |
|---|---|---|---|---|---|---|
| Referencia humana | 0,791 | 2,09 | 0,492 | 0,981 | 0,751 | 199,0 |
| Referencia IA (otros LLM) | 0,18 | 14,18 | 0,046 | 1,0 | 0,669 | 248,2 |
| Base LFM3-1.7B | 0,489 | 4,16 | 0,744 | 0,981 | 0,726 | 153,9 |
| sft | 0,675 | 2,68 | 0,445 | 0,981 | 0,686 | 173,5 |
| dpo | 0,882 | 2,48 | 0,504 | 1,0 | 0,684 | 177,0 |
| grpo | 0,886 | 2,18 | 0,439 | 1,0 | 0,693 | 193,8 |
| grpo + slop bias | 0,866 | 1,44 | 0,459 | 0,981 | 0,682 | 198,7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card advierte de que estas métricas son las que optimiza el RL, por lo que deben interpretarse junto con las muestras cualitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,73 mil millones de parámetros, en fp16 se requieren aproximadamente 3,5 GB solo para pesos; en cuantización de 8 bits, unos 1,8 GB; en 4 bits, alrededor de 1 GB. No se especifican cuantizaciones oficiales en el repo.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más puede ejecutar el modelo en fp16; una RTX 3060, RTX 4060 o superior es suficiente. Para mayor throughput, A100 o H100 no son necesarias dado el tamaño.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 6-8 GB de VRAM en cuantización, y en 8 GB en fp16.
- Opciones de despliegue: transformers (versión reciente con soporte LFM3 integrado, sin `trust_remote_code`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Max-1 Phantasma v2 | 1,73 B | no disponible | Escritura estilo humano (SFT + DPO + GRPO) | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM3-1.7B (base) | 1,7 B | no disponible | Modelo base generalista | LFM Open License v1.0 | Hugging Face |
| Otros ajustes de escritura de ~1-2 B | no disponible | no disponible | Estilo y creatividad | variable | no disponible |

La comparativa directa con alternativas de la misma categoría (ajustes finos de escritura sobre modelos de ~1-2 B) no está disponible en la información proporcionada. El único punto de referencia sólido es el modelo base, frente al cual el ajuste mejora notablemente human style (0,489 a 0,886 en la variante grpo) y reduce slop (4,16 a 2,18), a costa de perder retención de hechos (0,744 a 0,439).

## Limitaciones y advertencias

- Pérdida de fidelidad factual: facts kept cae de 0,744 en el modelo base a 0,439 en grpo, lo que indica que el ajuste sacrifica retención de nombres, números y handles del prompt.
- Riesgo de alucinación: no se documenta mitigación específica; la optimización de estilo puede favorecer la fluidez sobre la precisión.
- Métricas optimizadas por RL: los resultados de human style y slop son las mismas señales que usa el entrenamiento, por lo que pueden estar sobreajustados a la evaluación.
- Idiomas: no se declaran idiomas soportados; el system prompt y las muestras están en inglés.
- Licencia: LFM Open License v1.0, etiquetada como "other" en Hugging Face; conviene revisar los términos del modelo base antes de uso comercial.
- Contexto: no se documenta la longitud de ventana, lo que limita la planificación de despliegues con entradas largas.
- Sin soporte documentado de tool calling, agentes ni modo de razonamiento explícito; el autor recomienda `enable_thinking=False`.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MaximusAILabs/Max-1-phantasma-v2
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia LFM Open License v1.0: disponible en la página del modelo base
