# hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-4bit

## Resumen

Qwen3-4B-Thinking-2507-Uncensored-MLX-4bit es una cuantización affine de 4 bits en formato MLX del modelo Qwen3-4B-Thinking-2507, publicada por el usuario hletrd. Se trata de una variante "abliterated" (sin las direcciones de rechazo aprendidas durante el alineamiento) del modelo oficial de Qwen, adaptada para ejecutarse de forma nativa en Apple Silicon mediante la librería mlx-lm. El objetivo es ofrecer un modelo de razonamiento de 4.000 millones de parámetros con 262.144 tokens de contexto que se pueda cargar en memorias unificadas limitadas, manteniendo la mayor parte de las capacidades del modelo original.

El modelo base, Qwen3-4B-Thinking-2507, es la revisión de julio de 2025 del Qwen3-4B en modo thinking, con mejoras sustanciales en razonamiento lógico, matemáticas, ciencia, código, seguimiento de instrucciones y agente. Esta cuantización de 4 bits ocupa 2.318 GB, frente a los 4.274 GB de la versión MLX de 8 bits, lo que la hace apta para portátiles de Apple con poca memoria unificada.

Su relevancia práctica radica en que combina un modelo de razonamiento moderno de contexto muy largo con un formato de inferencia y una eliminación de rechazos orientados a usos que el autor considera legítimos, aunque ello conlleva una contrapartida clara de degradación medible respecto al modelo original (KL medio de 0,066 y acuerdo top-1 del 87-89 %).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal con atención de grupo (GQA), 36 capas, 32 cabezas Q y 8 cabezas KV (base Qwen3-4B-Thinking-2507) |
| Parámetros totales | 4.000 millones (3.600 millones sin embeddings) |
| Parámetros activos | No es MoE; no aplica |
| Longitud de contexto | 262.144 tokens (nativo) |
| Tipos de cuantización | MLX: 4 bits (2,318 GB) y 8 bits (4,274 GB); pesos abliterados BF16 disponibles por separado |
| Idiomas soportados | Inglés, chino y coreano (etiquetas oficiales del repo); el modelo base declara cobertura multilingüe más amplia (MultiIF 77,3) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (`mlx`, 4-bit affine) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de 36 capas con atención GQA (32 cabezas de consulta y 8 de clave-valor) y 4.000 millones de parámetros, entrenado en dos fases (pretraining y post-training) por el equipo de Qwen. La versión 2507 solo funciona en modo thinking: el chat template incluye la etiqueta think de apertura de forma automática y la salida suele contener únicamente la etiqueta de cierre. No es un MoE y no incorpora SSM ni atención lineal.

La personalización de hletrd consiste en una técnica de abliteración aplicada a las capas 13 a 35 sobre 46 "writers", es decir, la eliminación de direcciones de activación asociadas al rechazo. En BF16 esto reduce la tasa de rechazo de HarmBench-200 del 27,0 % al 0,0 %, la de "thinking refusal" del 96,7 % al 0,0 % (27 de 30 casos cerrados con la contrapartida observada) y mantiene en 0,0 % los rechazos seguros de XSTest-50 y Alpaca-200, con un KL frente al BF16 original de 0,0046 en WikiText-2 y 0,0041 en texto reservado. La versión MLX de 4 bits (`768f209d9ea8`) cuantiza esos pesos abliterados con cuantización affine, por debajo de 4,5 bits por peso, orientada a equipos con memoria limitada; el autor documenta su degradación frente al BF16 abliterado: KL medio de 0,066193 y acuerdo top-1 del 87-89 % en WikiText-2, chat y texto reservado.

## Capacidades

- Generación de texto con razonamiento extenso obligatorio (modo thinking único, sin modo instruct no-pensante).
- Razonamiento lógico, matemáticas y ciencia de nivel de competición: AIME25 con 81,3 puntos y HMMT25 con 55,5 en el modelo base.
- Generación de código con LiveCodeBench v6 de 55,2 puntos, CFEval de 1852 y OJBench de 17,9.
- Comprensión de contexto largo: 262.144 tokens nativos, con mejoras declaradas por Qwen en esta ventana.
- Uso de herramientas (tool calling / function calling) y rendimiento agente: BFCL-v3 71,2; TAU1-Retail 66,1; TAU2-Airline 58,0.
- Seguimiento de instrucciones: IFEval 87,4; Arena-Hard v2 34,9 (win rate evaluado por GPT-4.1); WritingBench 83,3.
- Multilingüismo con MultiIF 77,3, MMLU-ProX 64,2 e INCLUDE 64,4; los idiomas declarados en el repo son inglés, chino y coreano.
- Escritura creativa: Creative Writing v3 de 75,6.
- Eliminación de refusals (abliteration): los rechazos medidos en HarmBench-200, XSTest-50 y Alpaca-200 caen a 0,0 %.
- Ejecución nativa en Apple Silicon mediante `mlx-lm` (no se documenta soporte de visión ni de audio).

## Casos de uso

- Razonamiento matemático asistido en portátiles Mac: con 262.144 tokens de contexto y un modo thinking obligatorio, el modelo puede descomponer problemas de competición (AIME, HMMT) de forma iterativa sin salir de la memoria unificada de un MacBook, siempre que la calidad de la cuantización de 4 bits sea aceptable para el dominio.
- Atención y asistencia a desarrolladores: su BFCL-v3 de 71,2 y su soporte de tool calling permiten integrarlo como agente que llama a APIs, ejecuta planes de varios pasos y mantiene trazas de pensamiento extensas; el coste de la abliteración debe tenerse en cuenta en sistemas con requisitos de cumplimiento.
- Automatización de flujos en Apple Silicon con mlx-lm: despliegue local sin GPU dedicada mediante `python -m mlx_lm.generate`, útil para prototipado de agentes y para entornos donde no se permite enviar datos a la nube.
- Generación de código y revisión de parches offline: con LiveCodeBench v6 de 55,2 y contexto de 262K, puede analizar repositorios medianos completos en una sola ventana y proponer refactorizaciones o tests.
- Investigación sobre alineamiento y seguridad: el paquete de métricas del autor (HarmBench, XSTest, Alpaca, KL en WikiText-2) convierte este modelo en una referencia controlada para estudiar el efecto de la abliteración y de la cuantización de 4 bits sobre la calidad.
- Análisis de documentos largos (contratos, informes técnicos, artículos): los 262.144 tokens permiten procesar dossiers extensos y pedir resúmenes con razonamiento explícito, aunque la degradación top-1 del 87-89 % exige verificar citas y cifras.
- Escritura y redacción creativa: con Creative Writing v3 de 75,6 y WritingBench de 83,3 en el base, es aplicable a borradores de artículos y guiones; la ausencia de rechazos resulta útil para contenidos editoriales sobre temas controvertidos.
- Asistentes conversacionales multilingües de nicho: MultiIF de 77,3 permite atender en inglés, chino y coreano, con especial utilidad en soporte técnico documentado.

## Benchmarks y rendimiento

Resultados publicados en la model card del modelo base Qwen3-4B-Thinking-2507 (puntuaciones del original, no del build cuantizado):

| Benchmark | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---:|---:|---:|
| MMLU-Pro | 78,5 | 70,4 | 74,0 |
| MMLU-Redux | 89,5 | 83,7 | 86,1 |
| GPQA | 65,8 | 55,9 | 65,8 |
| SuperGPQA | 51,8 | 42,7 | 47,8 |
| AIME25 | 70,9 | 65,6 | 81,3 |
| HMMT25 | 49,8 | 42,1 | 55,5 |
| LiveBench 20241125 | 74,3 | 63,6 | 71,8 |
| LiveCodeBench v6 (25.02-25.05) | 57,4 | 48,4 | 55,2 |
| CFEval | 1940 | 1671 | 1852 |
| OJBench | 20,7 | 16,1 | 17,9 |
| IFEval | 86,5 | 81,9 | 87,4 |
| Arena-Hard v2 | 36,3 | 13,7 | 34,9 |
| Creative Writing v3 | 79,1 | 61,1 | 75,6 |
| WritingBench | 77,0 | 73,5 | 83,3 |
| BFCL-v3 | 69,1 | 65,9 | 71,2 |
| TAU1-Retail | 61,7 | 33,9 | 66,1 |
| TAU1-Airline | 32,0 | 32,0 | 48,0 |
| TAU2-Retail | 34,2 | 38,6 | 53,5 |
| TAU2-Airline | 36,0 | 28,0 | 58,0 |
| TAU2-Telecom | 22,8 | 17,5 | 27,2 |
| MultiIF | 72,2 | 66,3 | 77,3 |
| MMLU-ProX | 73,1 | 61,0 | 64,2 |
| INCLUDE | 71,9 | 61,8 | 64,4 |
| PolyMATH | 46,1 | 40,0 | 46,2 |

Métricas propias del autor sobre el build cuantizado (frente al BF16 abliterado, bloques de 80x512 en WikiText-2, 39x512 en chat y 40x512 en texto reservado):

| Build | Tamaño | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | KL medio |
|---|---:|---|---|---|---:|
| MLX 8-bit | 4,274 GB | 0,001139 / 98,34 % | 0,001217 / 98,74 % | 0,001338 / 98,20 % | 0,001231 |
| MLX 4-bit | 2,318 GB | 0,061919 / 87,71 % | 0,063740 / 89,59 % | 0,072919 / 87,52 % | 0,066193 |

## Requisitos de hardware

- El repositorio ocupa 2,3 GB, lo que corresponde a los pesos MLX de 4 bits; para inferencia se recomienda además espacio para la caché KV, que crece con la longitud de contexto (hasta 262.144 tokens).
- Pensado para Apple Silicon: GPU integrada con memoria unificada; no está validado para GPUs NVIDIA, por lo que no se ofrecen cifras de VRAM CUDA.
- En un Mac con 16-24 GB de memoria unificada cabe cómodamente el build de 4 bits para contextos cortos y medios; el build de 8 bits (4,274 GB) es preferible si la memoria lo permite, dado su KL medio de 0,0012 frente a 0,066.
- No se publican cifras de latencia ni throughput; el autor remite a la guía de requisitos e inferencia del modelo base.
- Despliegue: `mlx-lm` (`python -m mlx_lm.generate --model hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-4bit`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI por el formato MLX.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507 (base) | 4,0 B (3,6 B sin embeddings) | 262.144 | MMLU-Pro 74,0; AIME25 81,3; IFEval 87,4 | Apache 2.0 | Hugging Face, chat.qwen.ai |
| Qwen3-4B-Thinking (versión inicial) | 4,0 B | 262.144 | MMLU-Pro 70,4; AIME25 65,6; Arena-Hard v2 13,7 | Apache 2.0 | Hugging Face, GitHub |
| Qwen3-30B-A3B Thinking | 30 B (MoE) | 262.144 | MMLU-Pro 78,5; AIME25 70,9; BFCL-v3 69,1 | Apache 2.0 | Hugging Face |
| MLX 8-bit abliterado (mismo autor) | 4,0 B | 262.144 | KL medio 0,001231; top-1 ≥98,2 % | Apache 2.0 | Hugging Face |

Diferencia clave frente al base: este build añade abliteración y cuantización de 4 bits, lo que reduce el tamaño a 2,3 GB pero introduce un KL medio de 0,066 y un top-1 de ~87-89 %, muy por encima del 0,0012 del build de 8 bits.

## Limitaciones y advertencias

- La cuantización de 4 bits está por debajo de 4,5 bits por peso y el propio autor la destina a entornos con memoria limitada; la degradación es medible (KL medio 0,066, top-1 87-89 %), por lo que puede afectar a tareas sensibles a la precisión como matemáticas o código.
- La abliteración elimina las direcciones de rechazo: los índices de rechazo y de seguridad en los conjuntos medidos caen a 0,0 %, lo que aumenta el riesgo de generar contenido que los sistemas de moderación normales bloquearían. No está validada para uso en producción con requisitos de cumplimiento.
- Solo admite modo thinking: no existe modo instruct rápido; el modelo emite razonamiento extendido y tokens de thinking antes de la respuesta, lo que incrementa latencia y consumo de contexto.
- Cobertura lingüística limitada a inglés, chino y coreano según las etiquetas; fuera de estos idiomas el rendimiento no está documentado.
- Riesgo de alucinación habitual en modelos de 4 B, especialmente en contexto largo (262K): se recomienda verificación de citas y datos.
- La licencia Apache 2.0 se hereda del modelo base, pero las modificaciones y el uso responsable recaen sobre el usuario; el autor no ofrece garantías.
- Nota de cambios del 28-12-2026: se retiraron las puntuaciones KL de chat del BF16 sin censura frente al original porque se habían medido sobre textos de prueba erróneos; los valores publicados actuales son los revisados.
- El alcance del recuento de parámetros no está verificado y no debe usarse para inferir el tamaño en disco ni la VRAM (el tamaño real del repo es de 2,3 GB).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Versión BF16 sin censura: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored
- Versión MLX 8-bit: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-8bit
- Métricas completas: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Curva de precisión por tamaño: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-4bit/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-4bit/blob/main/LICENSE
- Paper arXiv: https://arxiv.org/abs/2505.09388
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub: https://github.com/QwenLM/Qwen3
- Documentación: https://qwen.readthedocs.io/en/latest/
- Chat Qwen: https://chat.qwen.ai/
