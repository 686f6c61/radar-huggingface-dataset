# ggufvault/Youtu-LLM-2B-i1-GGUF

## Resumen

Youtu-LLM-2B-i1-GGUF es una colección de cuantizaciones GGUF del modelo base tencent/Youtu-LLM-2B, publicada por el usuario ggufvault el 27 de diciembre de 2026. El modelo original lo desarrolla Tencent y cuenta con 1.961.560.064 parámetros (1,96B) en arquitectura YoutuForCausalLM, con una ventana de contexto máxima de 131.072 tokens. Esta variante está pensada para ejecución local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La relevancia de esta ficha radica en que permite desplegar un modelo conversacional de casi 2B parámetros con capacidades destacadas en código (HumanEval 95,9% en el modelo base), matemáticas (MATH-500 93,7%, AIME 24 65,4%) y agentes (SWE-Bench-Verified 17,7%, GAIA 33,9%) en hardware de consumo. Las cuantizaciones incluidas son de tipo no lineal compacto (IQ4_NL, IQ4_XS, IQ3_M) generadas con imatrix y protección de tensores de salida y embedding en Q8_0.

El repositorio ocupa 3,5 GB e incluye tres niveles de cuantización; las cuantizaciones estáticas estándar K-Quants (Q8_0, Q6_K, Q5_K_M, Q4_K_M) se distribuyen por separado en ggufvault/Youtu-LLM-2B-GGUF.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YoutuForCausalLM (transformer causal) |
| Parámetros totales | 1.961.560.064 (1,96B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantización | IQ4_NL, IQ4_XS, IQ3_M (i1-GGUF con imatrix; K-Quants estándar en repo separado) |
| Idiomas soportados | no disponibles |
| Licencia | other |
| Formato de pesos | GGUF (cuantizado); modelo base en safetensors |
| Modelo base | tencent/Youtu-LLM-2B (linaje: tencent/Youtu-LLM-2B-Base) |
| Método de cuantización | IQ* no lineal con protección Q8_0 en tensores de salida y embedding |
| Perfil de cuantización | Tensor-protegido (sota_protect, corpus de referencia bartowski_v6) |
| Parámetros de generación por defecto | temperature=1.0, top_p=0.95, top_k=20 |
| Token de parada | `<|end_of_text|>` |
| Plantilla de chat | Jinja2 embebida en el GGUF (4.125 caracteres, compatible con --jinja) |

## Arquitectura y entrenamiento

El modelo base utiliza la arquitectura YoutuForCausalLM, un transformer causal de tipo decoder-only con 1,96B de parámetros densos. No se dispone de información detallada sobre el número de capas, dimensiones de atención, tipo de atención o datos de entrenamiento (número de tokens, composición del corpus, uso de RLHF o DPO) en la información proporcionada. El repositorio no confirma si se emplea alguna innovación técnica como decodificación especulativa, atención lineal o modo de razonamiento.

Las cuantizaciones de esta ficha se generaron con llama.cpp empleando imatrix y un corpus de calibración denominado bartowski_v6 (GGUFVault v6 Hybrid, con mezcla de chat, tool calling, código y cadena de pensamiento). La composición del dataset de calibración incluye `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`. Se aplica protección de tensores de salida y embedding en Q8_0 y un perfil `sota_protect` con referencia bartowski_v6. No hay información sobre si el modelo base usó RLHF, DPO o entrenamiento específico de agentes.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla Jinja2 embebida.
- Razonamiento matemático avanzado: MATH-500 93,7%, AIME 24 65,4%, AIME 25 49,8% en el modelo base.
- Generación de código: HumanEval 95,9%, HumanEval+ 89,0%, MBPP 85,0%, LiveCodeBench v6 43,7%.
- Tool calling y function calling: BFCL V3 58,0%, τ²-Bench 15,0%.
- Capacidades de agentes y razonamiento multi-paso: SWE-Bench-Verified 17,7%, GAIA 33,9%, xbench 19,5%, EnConda-Bench 21,5%.
- Razonamiento de sentido común y conocimiento: MMLU-Redux 75,8%, MMLU-Pro 61,6%, BBH 77,5%, DROP 86,7%, MUSR 57,4%.
- Seguimiento de instrucciones: IFEval 81,2%.
- Capacidades multilingües: no disponibles (el repositorio no lista idiomas soportados).
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Asistente de código en local: con HumanEval 95,9% y HumanEval+ 89,0% en el modelo base, puede integrarse en editores o pipelines de CI/CD para generación y revisión de código sin salida a la nube, ejecutando la cuantización IQ4_XS en GPU de consumo.
- Agente de resolución de incidencias sobre repositorios: SWE-Bench-Verified 17,7% y EnConda-Bench 21,5% lo sitúan por encima de Qwen3-4B y SmolLM3-3B en tareas de parcheo de código; adecuado para prototipos de agentes autónomos con tool calling (BFCL V3 58,0%).
- Atención al cliente con contexto largo: la ventana de 131.072 tokens permite mantener historiales extensos de conversación multi-turno en una única sesión, útil para soporte técnico con documentación adjunta.
- Búsqueda y síntesis multi-paso (deep research): GAIA 33,9% y xbench 19,5% superan a Qwen3-4B en esta categoría; puede emplearse como planificador de consultas y agregador de resultados en pipelines con herramientas externas.
- Tutoría de matemáticas y STEM: MATH-500 93,7% y AIME 24 65,4% lo hacen adecuado para resolución guiada de problemas de competición y explicación paso a paso, con la cuantización IQ4_NL para máxima fidelidad.
- Despliegue en estaciones de trabajo sin GPU dedicada: las cuantizaciones IQ4_XS e IQ3_M permiten ejecutar el modelo en CPU con llama.cpp u Ollama, habilitando asistentes de texto y código en portátiles con 8-16 GB de RAM.
- Generación de documentación técnica y resúmenes largos: con 128K de contexto y DROP 86,7%, puede resumir contratos, informes o documentación extensa troceada en un solo prompt.

## Benchmarks y rendimiento

Los datos siguientes corresponden al modelo base tencent/Youtu-LLM-2B (antes de cuantizar), según la model card del repositorio:

| Benchmark | DeepSeek-R1-Distill-Qwen-1.5B | Qwen3-1.7B | SmolLM3-3B | Qwen3-4B | DeepSeek-R1-Distill-Llama-8B | Youtu-LLM-2B |
|---|---|---|---|---|---|---|
| MMLU-Redux | 53,0% | 74,1% | 75,6% | 83,8% | 78,1% | 75,8% |
| MMLU-Pro | 36,5% | 54,9% | 53,0% | 69,1% | 57,5% | 61,6% |
| IFEval | 29,4% | 70,4% | 60,4% | 83,6% | 34,6% | 81,2% |
| DROP | 41,3% | 72,5% | 72,0% | 82,9% | 73,1% | 86,7% |
| MUSR | 43,8% | 56,6% | 54,1% | 60,5% | 59,7% | 57,4% |
| MATH-500 | 84,8% | 89,8% | 91,8% | 95,0% | 90,8% | 93,7% |
| AIME 24 | 30,2% | 44,2% | 46,7% | 73,3% | 52,5% | 65,4% |
| AIME 25 | 23,1% | 37,1% | 34,2% | 64,2% | 34,4% | 49,8% |
| GPQA-Diamond | 33,6% | 36,9% | 43,8% | 55,2% | 45,5% | 48,0% |
| BBH | 31,0% | 69,1% | 76,3% | 87,8% | 77,8% | 77,5% |
| HumanEval | 64,0% | 84,8% | 79,9% | 95,4% | 88,1% | 95,9% |
| HumanEval+ | 59,5% | 76,2% | 74,7% | 87,8% | 82,5% | 89,0% |
| MBPP | 51,5% | 80,5% | 66,7% | 92,3% | 73,9% | 85,0% |
| MBPP+ | 44,2% | 67,7% | 56,7% | 77,6% | 61,0% | 71,7% |
| LiveCodeBench v6 | 19,8% | 30,7% | 30,8% | 48,5% | 36,8% | 43,7% |

| Benchmark | Qwen3-1.7B | SmolLM3-3B | Qwen3-4B | Youtu-LLM-2B |
|---|---|---|---|---|
| GAIA | 11,4% | 11,7% | 25,5% | 33,9% |
| xbench | 11,7% | 13,9% | 18,4% | 19,5% |
| SWE-Bench-Verified | 0,6% | 7,2% | 5,7% | 17,7% |
| EnConda-Bench | 10,8% | 3,5% | 16,1% | 21,5% |
| BFCL V3 | 55,5% | 31,5% | 61,7% | 58,0% |
| τ²-Bench | 2,6% | 9,7% | 10,9% | 15,0% |

No se han publicado resultados de benchmarks específicos de las cuantizaciones GGUF de este repositorio en la información disponible. Los valores anteriores corresponden al modelo base sin cuantizar; la degradación introducida por IQ4_NL, IQ4_XS e IQ3_M no se documenta.

## Requisitos de hardware

- VRAM estimada para inferencia (modelo de 1,96B en GGUF): el repositorio completo ocupa 3,5 GB; las cuantizaciones IQ4_NL e IQ4_XS caben holgadamente en tarjetas con 4 GB de VRAM (con overhead de contexto para 128K tokens, que incrementa el consumo de KV cache de forma notable).
- IQ3_M: apto para GPU con 3 GB de VRAM o ejecución mixta CPU/GPU; también viable en CPU con llama.cpp.
- Contexto de 131.072 tokens: la KV cache puede consumir varios GB adicionales en función del tipo de cache (F16, Q8_0, Q4_0); se recomienda activar cuantización de la KV cache en llama.cpp para contextos muy extensos.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090, A100 y H100; las tarjetas de gama alta permiten contexto completo en VRAM, mientras que las consumer de gama media se beneficiarán de offloading parcial o cuadruplicación de la KV cache.
- Ejecución en consumer GPU: sí, en cualquier GPU con 4 GB o más de VRAM; también en CPU en portátiles con 8-16 GB de RAM usando IQ4_XS o IQ3_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todos compatibles con GGUF), además de `transformers` para el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Nota: la plantilla Jinja2 embebida requiere activar `--jinja` en llama.cpp para el formato de chat correcto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval | MATH-500 | SWE-Bench-Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Youtu-LLM-2B (base) | 1,96B | 128K | 95,9% | 93,7% | 17,7% | other | Hugging Face |
| Qwen3-1.7B | 1,7B | no disponible | 84,8% | 89,8% | 0,6% | no disponible | Hugging Face |
| SmolLM3-3B | 3B | no disponible | 79,9% | 91,8% | 7,2% | no disponible | Hugging Face |
| Qwen3-4B | 4B | no disponible | 95,4% | 95,0% | 5,7% | no disponible | Hugging Face |

Youtu-LLM-2B destaca sobre Qwen3-4B, SmolLM3-3B y Qwen3-1.7B en tareas de agentes y código (SWE-Bench-Verified, GAIA, EnConda-Bench, τ²-Bench) pese a tener menos parámetros que Qwen3-4B y SmolLM3-3B. En cambio, queda por debajo de Qwen3-4B en raciocinio general y matemáticas (MMLU-Pro 61,6% vs 69,1%; MATH-500 93,7% vs 95,0%; AIME 24 65,4% vs 73,3%). Esta ficha corresponde a una cuantización GGUF del modelo base; las licencias y contextos de los modelos comparables no están confirmados en la información disponible.

## Limitaciones y advertencias

- Licencia "other": no se especifican los términos de uso comercial en el repositorio; es imprescindible consultar la licencia del modelo base tencent/Youtu-LLM-2B antes de su explotación en producción.
- No se han documentado los idiomas soportados; no asumir capacidades multilingües sin validación previa.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; como todo modelo de 2B, cabe esperar alucinaciones en tareas factuales, especialmente con cuantizaciones agresivas (IQ3_M).
- No hay benchmarks de las cuantizaciones IQ4_NL, IQ4_XS e IQ3_M; la degradación respecto al modelo base no está medida y puede afectar de forma no uniforme a código, matemáticas y tool calling.
- El contexto de 131.072 tokens requiere configurar la KV cache adecuadamente; un fallo de configuración puede degradar la calidad o exceder la VRAM.
- La plantilla de chat depende de `--jinja` en llama.cpp; runtimes que no la soporten pueden producir respuestas mal formateadas.
- La model card del repositorio está mayormente en inglés y no detalla condiciones específicas de redistribución o uso comercial de la cuantización.
- El repositorio no tiene "likes" ni validación de la comunidad (0 likes en la fecha de consulta), por lo que conviene verificar la calidad de la cuantización antes de emplearla en producción.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/ggufvault/Youtu-LLM-2B-i1-GGUF
- Modelo base: https://huggingface.co/tencent/Youtu-LLM-2B
- Linaje del modelo base: https://huggingface.co/tencent/Youtu-LLM-2B-Base
- Cuantizaciones K-Quants estándar: https://huggingface.co/ggufvault/Youtu-LLM-2B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Datasets de calibración mencionados: `teknium/OpenHermes-2.5`, `openai/gsm8k`, `iamtarun/python_code_instructions_18k_alpaca` (disponibles en Hugging Face)
