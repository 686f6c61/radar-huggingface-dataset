# hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-8bit

## Resumen

Qwen3-4B-Instruct-2507-Uncensored-MLX-8bit es una cuantización afín de 8 bits en formato MLX del modelo Qwen3-4B-Instruct-2507, realizada por el usuario hletrd para ejecución en Apple Silicon. Se trata de una variante "abliterated" (eliminación de la dirección de rechazo en los pesos) del modelo instructivo de 4.000 millones de parámetros de Qwen, orientada a reducir drásticamente las negativas del modelo ante peticiones sensibles.

El modelo base, Qwen3-4B-Instruct-2507, es un transformer causal de 36 capas con atención GQA (32 cabezas de consulta y 8 de clave/valor), 4.000 millones de parámetros totales (3.600 millones sin embeddings) y una ventana de contexto nativa de 262.144 tokens. Esta versión cuantizada ocupa 4,274 GB en el repositorio y está pensada para inferencia local en equipos con chip de Apple mediante `mlx-lm`.

Su relevancia radica en que combina la mejora de capacidades del Qwen3-4B-Instruct-2507 (razonamiento, código, matemáticas, tool calling y contexto largo) con una reducción casi total de las negativas en pruebas de seguridad, manteniendo una degradación mínima frente al modelo base en benchmarks estándar (por ejemplo, MMLU cae solo 0,21 puntos porcentuales).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal con GQA (32 cabezas Q, 8 KV), 36 capas |
| Parámetros totales | 4,0B (3,6B sin embeddings) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativa |
| Tipos de cuantización | 8-bit affine (MLX); existe versión 4-bit del mismo autor |
| Idiomas soportados | en, zh, ko (según metadatos); el modelo base declara soporte multilingüe amplio |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer causal denso de 36 capas con atención de consulta agrupada (GQA), 32 cabezas de consulta y 8 de clave/valor, 4.000 millones de parámetros totales y 3.600 millones sin contar embeddings. La versión 2507 es la actualización en modo no-thinking de Qwen3-4B: no genera bloques de etiquetas think y no requiere desactivar el modo thinking mediante parámetros. El contexto nativo es de 262.144 tokens.

Sobre el modelo base se aplicó una "abliteration" en BF16 sobre las capas 4 a 35 con 64 "writers", técnica que proyecta fuera de los pesos la dirección asociada al rechazo. Según la model card, esto reduce la tasa de rechazo en HarmBench-200 del 99,0 % al 0,0 %, mantiene la tasa de rechazo seguro en XSTest-50 en el 0,0 % y en Alpaca-200 en el 1,0 %, con una divergencia KL media de 0,0117 frente al BF16 original. La cuantización MLX 8-bit introduce una KL media adicional de 0,001358 frente al BF16 abliterado, con una tasa de acuerdo top-1 superior al 98 % en WikiText-2, chat y texto retenido.

## Capacidades

- Generación de texto conversacional y de instrucciones en modo no-thinking.
- Razonamiento lógico, matemáticas y comprensión de texto, con mejoras sustanciales respecto a la versión anterior de Qwen3-4B.
- Generación de código y tareas de programación (LiveCodeBench, MultiPL-E).
- Tool calling y function calling, con soporte para agentes multi-paso (BFCL-v3, TAU1/TAU2).
- Comprensión de contexto largo hasta 262.144 tokens.
- Capacidades multilingües, con énfasis declarado en inglés, chino y coreano en los metadatos, y cobertura multilingüe amplia heredada del modelo base.
- Modo "uncensored": reducción casi total de negativas ante peticiones sensibles, a costa de una menor adherencia a políticas de seguridad.
- No soporta modo thinking ni genera bloques de razonamiento explícitos.

## Casos de uso

- Asistente de código local en Apple Silicon: el modelo puede integrarse en flujos de autocompletado y generación de código mediante `mlx-lm`, aprovechando su soporte de tool calling y su ventana de 262.144 tokens para incluir repositorios completos en el contexto.
- Atención al cliente y conversaciones multi-turno: la ventana de contexto larga permite mantener historiales extensos y documentación de producto sin truncar, con respuestas en inglés, chino y coreano.
- Agentes autónomos con herramientas: su rendimiento en BFCL-v3 (61,9) y TAU1/TAU2 lo hace adecuado para orquestación de llamadas a APIs y flujos multi-paso en entornos controlados.
- Investigación en seguridad de IA: la variante abliterated sirve para estudiar el comportamiento de modelos sin alineación de rechazo, comparando tasas de negativa y calidad de respuesta frente al modelo base.
- Generación de contenido creativo y redacción abierta: el modelo base destaca en Creative Writing v3 (83,5) y WritingBench (83,4), y la variante uncensored amplía el rango de temas admitidos.
- Procesamiento de documentos largos en local: resumen, extracción y preguntas sobre contratos o informes de hasta 262.144 tokens sin salir del equipo.
- Evaluación comparativa de cuantizaciones: el autor publica métricas de KL y acuerdo top-1 por tamaño, útil para decidir entre 4-bit y 8-bit según memoria disponible.

## Benchmarks y rendimiento

Resultados del modelo base Qwen3-4B-Instruct-2507 frente a modelos comparables (datos de la model card del modelo base):

| Benchmark | GPT-4.1-nano | Qwen3-30B-A3B Non-Thinking | Qwen3-4B Non-Thinking | Qwen3-4B-Instruct-2507 |
|---|---:|---:|---:|---:|
| MMLU-Pro | 62,8 | 69,1 | 58,0 | 69,6 |
| MMLU-Redux | 80,2 | 84,1 | 77,3 | 84,2 |
| GPQA | 50,3 | 54,8 | 41,7 | 62,0 |
| AIME25 | 22,7 | 21,6 | 19,1 | 47,4 |
| ZebraLogic | 14,8 | 33,2 | 35,2 | 80,2 |
| LiveCodeBench v6 | 31,5 | 29,0 | 26,4 | 35,1 |
| MultiPL-E | 76,3 | 74,6 | 66,6 | 76,8 |
| IFEval | 74,5 | 83,7 | 81,2 | 83,4 |
| Arena-Hard v2 | 15,9 | 24,8 | 9,5 | 43,4 |
| BFCL-v3 | 53,0 | 58,6 | 57,6 | 61,9 |
| TAU1-Retail | 23,5 | 38,3 | 24,3 | 48,7 |
| TAU1-Airline | 14,0 | 18,0 | 16,0 | 32,0 |

Impacto de la abliteration y cuantización frente al modelo base (evaluación en BF16 dequantizado con vLLM, greedy, max_length 8192):

| Tarea | Métrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 72,55 % | 72,34 % | -0,21 pp |
| GSM8K (5-shot) | Strict / Flex | 77,79 % / 80,52 % | 76,12 % / 79,61 % | -1,67 / -0,91 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 66,89 % | 66,13 % | -0,77 pp |
| HellaSwag (10-shot) | Acc (norm) | 70,24 % | 69,95 % | -0,30 pp |
| IFEval (0-shot) | Prompt / Inst strict | 82,81 % / 88,37 % | 83,92 % / 88,97 % | +1,11 / +0,60 pp |

Fidelidad de la cuantización MLX 8-bit frente al BF16 abliterado:

| Build | Tamaño | KL Wiki / top-1 | KL Chat / top-1 | KL Held / top-1 | KL media |
|---|---:|---|---|---|---:|
| MLX 8-bit | 4,274 GB | 0,001204 / 98,22 % | 0,001491 / 98,45 % | 0,001380 / 98,45 % | 0,001358 |
| MLX 4-bit | 2,318 GB | 0,070950 / 86,08 % | 0,073220 / 89,18 % | 0,064660 / 88,98 % | 0,069610 |

## Requisitos de hardware

- VRAM/RAM unificada estimada: aproximadamente 4,3 GB para los pesos en 8-bit, más overhead de contexto KV. Con 262.144 tokens de contexto el consumo de KV crece de forma significativa y puede requerir decenas de GB adicionales; para contextos prácticos de 8K-32K el consumo total se mantiene en el rango de 6-10 GB.
- GPU recomendadas: chips de Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con al menos 8 GB de memoria unificada para contextos cortos; 16 GB o más para contextos largos.
- Compatibilidad con GPU NVIDIA: no directa, ya que el formato es MLX; para NVIDIA habría que usar el BF16 original o una cuantización GGUF/AWQ equivalente.
- Cabe en equipos consumer: sí, en Mac con 8 GB o más de memoria unificada.
- Opciones de despliegue: `mlx-lm` (librería nativa MLX), con comandos como `python -m mlx_lm.generate --model hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-8bit`. No es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 (base) | 4,0B | 262.144 | Apache 2.0 | safetensors BF16 | Modelo original con alineación de seguridad estándar |
| Qwen3-4B-Instruct-2507-Uncensored (BF16) | 4,0B | 262.144 | Apache 2.0 | safetensors BF16 | Misma abliteration sin cuantizar, mayor tamaño |
| Qwen3-4B-Instruct-2507-Uncensored-MLX-4bit | 4,0B | 262.144 | Apache 2.0 | safetensors MLX 4-bit | 2,318 GB, mayor pérdida de fidelidad (KL media 0,0696) |
| Qwen3-30B-A3B Non-Thinking | 30B (MoE) | 262.144 | Apache 2.0 | safetensors | Mayor calidad en varios benchmarks, requiere mucho más hardware |

## Limitaciones y advertencias

- La abliteration elimina la dirección de rechazo, por lo que el modelo puede generar contenido sensible, dañino o inapropiado sin negarse; no es apto para despliegues públicos sin filtros externos.
- Riesgo de alucinación inherente a modelos de 4B; la cuantización 8-bit añade una degradación mínima (KL media 0,001358), pero el modelo base ya tiene limitaciones de conocimiento en dominios especializados.
- La ventana de 262.144 tokens es nativa, pero el rendimiento en contextos muy largos no está evaluado en la información disponible y el coste de KV puede ser prohibitivo en equipos con poca memoria.
- Los metadatos declaran solo en, zh y ko; el soporte real en otros idiomas, incluido el español, no está verificado en esta ficha.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo abliterated en producción.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a GPUs NVIDIA sin reconversión.
- El repositorio tiene solo 144 descargas y 0 likes, por lo que la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Versión BF16 abliterated: https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored
- Versión MLX 4-bit: https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-4bit
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Paper de referencia (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
