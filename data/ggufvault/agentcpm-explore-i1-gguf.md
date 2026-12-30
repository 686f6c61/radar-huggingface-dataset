# ggufvault/AgentCPM-Explore-i1-GGUF

## Resumen
AgentCPM-Explore-i1-GGUF es la quantization en formato GGUF, apartir del modelo openbmb/AgentCPM-Explore, realizada por ggufvault. Modelo orientado a text-generation con una arquitectura de 4.02B de parametros. El modelo base pertenece a la familia de modelos de agente para exploración y tool calling.

Se ha cuantizado para su despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. Su contexto maximo es de 262.144 tokens y su licencia es apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM |
| Parametros totales | 4.02B (metadatos Hub: 4.411.424.256) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); K-Quants estandar en repositorio separado |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo utiliza la arquitectura Qwen3ForCausalLM con 4.02B de parametros y una ventana de contexto maxima de 262.144 tokens. La chat template es ChatML con soporte de etiquetas think, derivada de openbmb/AgentCPM-Explore y lista para usar con `--jinja`.

El proceso de cuantizacion emplea iMatrix con la corpus de calibracion bartowski_v6 (mezcla de chat multi-turno, tool calling, chain-of-thought matematico y codigo). Se aplica proteccion de tensores de salida y embeddings en Q8_0.

## Capacidades
- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento con etiquetas think (thinking mode heredado de Qwen3-4B-Thinking-2507).
- Tool calling / function calling mediante XML `<tool_call>`.
- Razonamiento multi-paso para agentes (BFCL-v3, TAU1, TAU2).
- Razonamiento matematico y code generation.
- Chat template ChatML con soporte de tools.

## Casos de uso
- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto largo de hasta 262.144 tokens y soporta tool calling para consultas a sistemas internos.
- Agentes autonomos con herramientas: puede encadenar pasos multi-step y llamar a funciones externas mediante tool calling.
- Razonamiento matematico asistido: thinking mode permite resolver problemas de AIME/HMMT con buenos resultados.
- Generacion de codigo en pipelines: integrable con llama.cpp/Ollama en CI/CD locales.
- Despliegue local en estaciones de trabajo: al ser GGUF cuantizado IQ, cabe en GPUs consumer.
- Asistente de investigacion: exploracion con ventanas largas para documentos extensos.
- Integracion en Open WebUI: endpoint compatible con la interfaz para chats privados.

## Benchmarks y rendimiento
Los datos corresponden al modelo base Qwen3-4B-Thinking-2507 antes de cuantizar:

| Benchmark | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---|---|---|
| MMLU-Pro | 78.5 | 70.4 | 74.0 |
| MMLU-Redux | 89.5 | 83.7 | 86.1 |
| GPQA | 65.8 | 55.9 | 65.8 |
| SuperGPQA | 51.8 | 42.7 | 47.8 |
| AIME25 | 70.9 | 65.6 | 81.3 |
| HMMT25 | 49.8 | 42.1 | 55.5 |
| LiveBench 20241125 | 74.3 | 63.6 | 71.8 |
| LiveCodeBench v6 (25.02-25.05) | 57.4 | 48.4 | 55.2 |
| CFEval | 1940 | 1671 | 1852 |
| OJBench | 20.7 | 16.1 | 17.9 |
| IFEval | 86.5 | 81.9 | 87.4 |
| Arena-Hard v2$ | 36.3 | 13.7 | 34.9 |
| Creative Writing v3 | 79.1 | 61.1 | 75.6 |
| WritingBench | 77.0 | 73.5 | 83.3 |
| BFCL-v3 | 69.1 | 65.9 | 71.2 |
| TAU1-Retail | 61.7 | 33.9 | 66.1 |
| TAU1-Airline | 32.0 | 32.0 | 48.0 |
| TAU2-Retail | 34.2 | 38.6 | 53.5 |
| TAU2-Airline | 36.0 | 28.0 | 58.0 |

No se han publicado resultados de benchmarks especifcos para los GGUF cuantizados en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: ~2-3 GB en IQ3_M, ~3-4 GB en IQ4_XS, ~4 GB en IQ4_NL (4.02B parametros).
- GPU recomendadas: RTX 3060/4060/4090 aptas. A100/H100 no necesarias para este tamano.
- Cabe en GPU consumer (8 GB VRAM suficiente).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AgentCPM-Explore-i1-GGUF (este) | 4.02B | 262.144 | apache-2.0 | GGUF cuantizado |
| Qwen3-4B-Thinking-2507 | 4.02B | 262.144 | apache-2.0 | Original BF16 |
| ggufvault/AgentCPM-Explore-GGUF | 4.02B | 262.144 | apache-2.0 | K-Quants estandar |

## Limitaciones y advertencias
- Solo idioma ingles soportado; no garantizado en otros idiomas.
- Riesgo de alucinacion propia de modelos de 4B en razonamiento abierto.
- La cuantizacion IQ puede degradar ligeramente el rendimiento respecto al modelo original.
- Pensado para tool calling con plantilla ChatML; un uso incorrecto de la plantilla degrada resultados de agente.
- Licencia apache-2.0 permite uso comercial, pero consultar terminos del modelo base openbmb/AgentCPM-Explore.
- Contexto 262K puede requerir gestion activa de memoria (KV cache) en despliegue local.

## Enlaces
- Hugging Face: https://huggingface.co/ggufvault/AgentCPM-Explore-i1-GGUF
- Modelo base: https://huggingface.co/openbmb/AgentCPM-Explore
- Linaje Qwen3-4B-Thinking-2507: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Version K-Quants: https://huggingface.co/ggufvault/AgentCPM-Explore-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
