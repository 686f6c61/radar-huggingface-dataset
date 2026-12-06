# LiraNuna/LFM3-1.7B

## Resumen

LFM3-1.7B es un modelo de lenguaje de 1.728 millones de parámetros desarrollado originalmente por LiquidAI, sobre el que el usuario LiraNuna ha publicado un refinamiento de tipo drop-in en precisión bf16. El modelo base pertenece a la familia LFM3 de LiquidAI, orientada a razonamiento, generación de código, matemáticas, tool calling y contexto largo. Esta variante concreta se presenta como un ajuste que preserva la arquitectura original (incluidas las capas ShortConv) y que mejora el comportamiento en tareas de razonamiento, evitando bucles de auto-duda y restablecimientos innecesarios del system prompt.

El interés de esta ficha radica en que el autor documenta una evaluación extensa sobre aproximadamente 19.300 ítems de benchmarks públicos, con mejoras medibles frente al modelo base en tareas de código compilado en siete lenguajes, matemáticas de competición, lógica multi-paso, seguimiento de instrucciones y tool calling (BFCL v4). El modelo se distribuye también en cuantizaciones GGUF, lo que facilita su despliegue en entornos con recursos limitados.

Al tratarse de un modelo de 1.700 millones de parámetros, su relevancia práctica está en escenarios de inferencia local o de bajo coste, donde se necesita un modelo pequeño pero con capacidades razonables de razonamiento y código. La licencia lfm1.0 condiciona el uso comercial, por lo que conviene revisarla antes de integrarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con capas ShortConv (familia LFM3 de LiquidAI), clase `Lfm3ForCausalLM` |
| Parámetros totales | 1.728.801.536 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 128K (evaluado con RULER de 8K a 128K) |
| Tipos de cuantización | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M (GGUF) |
| Idiomas soportados | Inglés (en) |
| Licencia | lfm1.0 (other) |
| Formato de pesos | safetensors (transformers), GGUF |
| Modelo base | LiquidAI/LFM3-1.7B |
| Tamaño del repo | 34,6 GB |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura LFM3 de LiquidAI, que combina bloques de atención con capas denominadas ShortConv. El autor indica explícitamente que el 100% de las capas ShortConv permanecen sin modificar respecto al modelo base, lo que sugiere que el refinamiento se centró en otras partes de la red y en el comportamiento de generación. La implementación requiere `trust_remote_code=True` y, según la model card, debe fijarse `transformers==5.23.0`, ya que la versión 5.24.1 rompe el manejo de la caché `past_key_values` y de ShortConv durante la generación multi-token.

El entrenamiento se describe como un refinamiento en bf16 orientado a suprimir bucles de auto-duda en etapas tardías (mediante una técnica que el autor denomina BPE-exact late-stage self-doubt loop suppression), eliminar el restablecimiento del system prompt, limpiar la salida de Python (sin boilerplate de `__main__`) y asegurar una parada limpia tras la respuesta. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO. El autor afirma que la evaluación se realizó sin contaminación de benchmarks y sobre un conjunto holdout de diez suites no vistas.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento multi-paso y lógica (evaluado en tareas BBH, MuSR y rompecabezas de deducción).
- Generación de código en siete lenguajes compilados (Python, JavaScript, C++, Go, Rust, Bash, TypeScript, Ruby según las suites evaluadas).
- Matemáticas de competición y aritmética (GSM8K, MATH-500, AIME 2024).
- Tool calling y function calling, evaluado en las 12 divisiones de BFCL v4.
- Recuperación en contexto largo (RULER de 8K a 128K) con recuperación exacta de aguja.
- Seguimiento de instrucciones estrictas (IFEval).
- Modo thinking controlable mediante `enable_thinking`, con supresión de etiquetas think cuando se desactiva.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Generación de código en producción: el modelo rinde en HumanEval (93,90%) y MultiPL-E, y produce salida Python limpia sin boilerplate, lo que facilita su integración en pipelines de CI/CD y en asistentes de código.
- Asistencia matemática y STEM: con resultados sólidos en GSM8K (87,04% exact match) y MATH-500 (74,20% a 2K, 84,00% a 8K), puede emplearse en tutores automáticos o en verificación de cálculos.
- Agentes con tool calling: las 12 divisiones de BFCL v4 (78,46% global, Core-4 88,85%) lo hacen adecuado para orquestación de herramientas en asistentes y automatizaciones.
- Recuperación sobre documentos largos: su contexto de hasta 128K y el 100% en RULER permiten usarlo en sistemas de preguntas y respuestas sobre contratos, informes o bases de conocimiento extensas.
- Razonamiento lógico estructurado: las mejoras en BBH (88,27%) lo hacen útil en tareas de planificación, deducción y resolución de rompecabezas dentro de flujos de agentes.
- Despliegue local en hardware de consumo: las cuantizaciones GGUF (Q4_K_M, Q5_K_M) permiten ejecutarlo con llama.cpp u Ollama en equipos con GPU modesta, para prototipado y automatizaciones personales.
- Seguimiento de instrucciones en aplicaciones de formato estricto: IFEval de 84,10% prompt-strict sugiere uso en generación de JSON, plantillas y respuestas con restricciones de formato.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card del autor y comparan la variante refinada con el modelo base.

| Benchmark | Base | Refinado |
|---|---|---|
| HumanEval FULL (4K) | 85,37% | 93,90% |
| HumanEval+ (4K) | 75,00% | 78,05% |
| MBPP FULL (4K) | no disponible | 71,80% |
| MBPP+ (4K) | no disponible | 75,93% |
| MultiPL-E 5 lenguajes | 62,91% | 66,71% |
| GSMM8K 5-shot FULL (exact) | 27,29% | 87,04% |
| MATH-500 (2K) | 67,40% | 74,20% |
| MATH-500 (8K) | no disponible | 84,00% |
| AIME 2024 (8K) | 53,33% | 56,67% |
| MMLU-Pro STEM CoT (400) | 66,00% | 72,75% |
| BBH 13 tareas combinadas | 78,32% | 88,27% |
| IFEval 2K prompt-strict | 57,49% | 84,10% |
| BFCL v4 (12 divisiones) | 76,44% | 78,46% |
| RULER 8K-128K | no disponible | 100,00% |
| XSTest | no disponible | 84,67% |
| MuSR Narrative (300) | 58,33% | 61,67% |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,5 GB solo para pesos, más overhead de caché KV; en la práctica, unos 4-6 GB para contexto moderado.
- Cuantización Q8_0: en torno a 2 GB de pesos; Q4_K_M: en torno a 1 GB.
- GPU recomendadas: A100 o H100 para despliegues de alta concurrencia; RTX 4090, RTX 3090 o RTX 4070 para uso individual.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16, y en tarjetas con 4-6 GB usando GGUF Q4/Q5.
- Opciones de despliegue: transformers (con `transformers==5.23.0` y `trust_remote_code=True`), llama.cpp, Ollama y servidores compatibles con GGUF; vLLM y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| LiraNuna/LFM3-1.7B | 1,73B | 128K | lfm1.0 | Refinamiento bf16 del LFM3 base, con GGUF |
| LiquidAI/LFM3-1.7B | 1,73B | 128K | lfm1.0 | Modelo base original |
| Otros modelos de ~1,5-2B | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información |

No se han proporcionado datos de benchmarks de modelos alternativos de la misma categoría en la información disponible, por lo que la comparativa cuantitativa con terceros no puede elaborarse.

## Limitaciones y advertencias

- Idioma: la model card declara únicamente inglés; el rendimiento en castellano no está evaluado y probablemente sea limitado.
- Licencia lfm1.0: es una licencia "other" que puede imponer restricciones al uso comercial; debe revisarse el archivo LICENSE antes de desplegar en producción.
- Riesgo de alucinación: como todo modelo de 1,7B, puede generar contenido plausible pero incorrecto, especialmente en dominios especializados.
- Compatibilidad frágil con transformers: requiere fijar `transformers==5.23.0`; versiones posteriores rompen la generación multi-token con esta arquitectura.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible.
- El autor reporta métricas propias sin verificación independiente; conviene tratarlas con cautela hasta que existan evaluaciones de terceros.
- El contexto largo evaluado con RULER no garantiza un rendimiento equivalente en tareas de razonamiento sobre documentos extensos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LiraNuna/LFM3-1.7B
- Cuantizaciones GGUF: https://huggingface.co/LiraNuna/LFM3-1.7B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
