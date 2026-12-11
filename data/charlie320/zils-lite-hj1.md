# Charlie320/zils-lite-hj1

## Resumen

zils-lite-hj1 es un modelo de decisión de 852.985.920 parámetros (aproximadamente 0,85 mil millones) publicado por el usuario Charlie320 en Hugging Face, construido como fine-tune de Qwen/Qwen3.5-0.8B. Forma parte del ecosistema Zils, concretamente del pool de "soups" denominado d3-lite, asociado al subnet 127 de Bittensor. El modelo no es un asistente conversacional generalista, sino un "cuerpo" (body) especializado en tareas de decisión con formato de examen, entrenado para responder ítems estructurados.

Técnicamente se apoya en dos etapas de ajuste: un fine-tune completo de todas las capas de lenguaje sobre aproximadamente 234.000 filas con pérdida de entropía cruzada más Brier y un ancla KL, seguido de un LoRA de rango 32 fusionado sobre 4.100 ítems en formato de examen. El resultado final es la media uniforme de los pesos de ambas etapas, una técnica de model souping que busca promediar soluciones en el espacio de parámetros.

Su relevancia es acotada y muy específica: sirve como componente evaluable dentro de un pipeline de decisión distribuido, no como modelo de propósito general. La licencia Apache-2.0 y el formato safetensors en BF16 facilitan su reutilización, aunque la ausencia de benchmarks publicados y de documentación sobre idiomas limita seriamente su evaluación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen/Qwen3.5-0.8B), con torre de visión heredada del modelo padre |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y del "cuerpo" base zils-ai/jiwo-0.8b-full, ambos con licencia Apache-2.0. La arquitectura subyacente es un transformer decoder-only de aproximadamente 0,85 mil millones de parámetros, con una torre de visión heredada del modelo padre que no se reentrena. El autor describe el resultado como dispuesto en el "chassis layout" de Zils, es decir, una organización de pesos y módulos propia del ecosistema del subnet.

El entrenamiento se estructura en dos etapas. La primera es un fine-tune completo de todas las capas de lenguaje con tasa de aprendizaje 4e-6, schedule coseno, sobre unas 234.000 filas, optimizando una combinación de entropía cruzada y pérdida de Brier, con un ancla KL hacia el cuerpo de partida aplicada sobre 40.000 filas de amplia cobertura. La segunda etapa aplica un LoRA de rango 32 y alpha 64 con tasa 2e-4 durante una época sobre 4.100 ítems en formato de examen, que posteriormente se fusiona. Los pesos finales son la media uniforme de las dos etapas, una forma de model soup que promedia los parámetros para mejorar la robustez. Los datos de entrenamiento son ítems de decisión en formato de examen generados con la receta pública de autoría de Zils por Claude Opus y por un modelo abierto local, a partir de filas de datasets públicos: splits de entrenamiento de las familias de tareas conocidas y pools de tareas de nuevo dominio (archivos de tareas BIG-bench y splits de validación y test de otros datasets públicos), excluyendo las tareas BIG-bench usadas en los exámenes semilla públicos. No se emplearon ítems de examen de validadores ni ítems semilla públicos.

## Capacidades

- Respuesta a ítems de decisión en formato de examen, la tarea principal para la que fue entrenado.
- Clasificación y selección entre opciones dentro de plantillas estructuradas de evaluación.
- Razonamiento de opción múltiple sobre dominios cubiertos por los pools de tareas públicos empleados en el entrenamiento.
- Procesamiento multimodal limitado: conserva la torre de visión del modelo padre, aunque no se documenta su calidad tras el fine-tune.
- Generación de texto básica heredada del modelo base Qwen3.5-0.8B, no validada explícitamente por el autor.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Modo de razonamiento explícito (thinking mode): no disponible.

## Casos de uso

- Evaluación de modelos en subredes Bittensor: el modelo actúa como cuerpo participante en el pool d3-lite del subnet 127, respondiendo exámenes de validación y permitiendo medir su rendimiento frente a otros cuerpos del mismo pool.
- Clasificación automática de ítems estructurados: dado un conjunto de preguntas con opciones cerradas, el modelo selecciona una respuesta siguiendo el formato de examen con el que fue entrenado, lo que encaja en pipelines de anotación o filtrado.
- Generación de datos sintéticos de decisión: puede emplearse como generador de respuestas de referencia en la receta de autoría de Zils, alimentando nuevos ciclos de entrenamiento dentro del ecosistema.
- Investigación sobre model souping: al ser la media uniforme de dos etapas de fine-tune, sirve como caso de estudio reproducible para analizar el efecto del promediado de pesos en modelos pequeños.
- Prototipado de bajo coste en hardware modesto: con 0,85 mil millones de parámetros en BF16 (1,7 GB de repositorio), cabe en GPUs de consumo y permite experimentar con fine-tunes derivados sin infraestructura dedicada.
- Base para fine-tunes específicos de dominio: su licencia Apache-2.0 y su tamaño reducido lo hacen adecuado como punto de partida para ajustes posteriores en tareas de clasificación o decisión acotadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 1,8-2 GB solo para pesos, más overhead de activaciones y caché KV (no documentado).
- VRAM estimada en cuantización de 8 bits: aproximadamente 1 GB; en 4 bits, en torno a 0,5-0,7 GB (estimaciones por tamaño, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para BF16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobradamente suficientes.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs consumer modernas, incluidas las integradas de gama alta con memoria unificada.
- Opciones de despliegue: transformers con safetensors en BF16; conversión a GGUF para llama.cpp u Ollama; vLLM y TGI son viables por tamaño, aunque no hay configuración publicada específica.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| zils-lite-hj1 | 852.985.920 | no disponible | Apache-2.0 | Modelo de decisión (fine-tune de Qwen3.5-0.8B) |
| Qwen/Qwen3.5-0.8B | ~0,8 mil millones | no disponible | Apache-2.0 (según modelo base) | Modelo generalista de lenguaje |
| zils-ai/jiwo-0.8b-full | ~0,8 mil millones | no disponible | Apache-2.0 | Cuerpo base del ecosistema Zils |

La comparación con alternativas de la misma categoría (modelos de decisión para subredes) no está disponible: no se han localizado fichas públicas de otros cuerpos del pool d3-lite con datos verificables.

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluaciones independientes; el rendimiento real en tareas de decisión es desconocido.
- El modelo está especializado en ítems con formato de examen; su comportamiento fuera de ese formato no está validado y puede degradarse notablemente.
- Riesgo de alucinación y de sobreajuste al formato: al haberse entrenado sobre plantillas concretas, puede producir respuestas plausibles pero incorrectas en ítems fuera de distribución.
- Sesgos conocidos: no documentados por el autor; los datos de entrenamiento provienen de datasets públicos y de generación sintética por modelos, lo que puede introducir sesgos heredados.
- Idiomas soportados no declarados; no hay garantía de calidad multilingüe.
- Longitud de contexto no especificada, lo que impide planificar su uso en escenarios de contexto largo.
- La torre de visión se hereda sin reentrenamiento y no se documenta su comportamiento tras el fine-tune.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor advierte de que los pesos derivan de datasets públicos cuyos términos deben revisarse antes de su reutilización.
- El modelo se publica como "cuerpo" para un pool de Bittensor; su utilidad fuera de ese ecosistema es limitada y no está respaldada por documentación adicional.
- El repositorio contiene únicamente pesos; no se incluyen scripts de inferencia ni configuración de tokenizador más allá de la del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Charlie320/zils-lite-hj1
- Modelo base Qwen/Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Cuerpo base zils-ai/jiwo-0.8b-full: https://huggingface.co/zils-ai/jiwo-0.8b-full
- Receta de autoría de exámenes de Zils (scripts/author_exam.py): no disponible como enlace directo en la información proporcionada
- Documentación del subnet 127 de Bittensor: no disponible en la información proporcionada
