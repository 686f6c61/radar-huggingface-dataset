# MSadeck/ornith-1.5-35b-a3b-csharp-80exp

## Resumen

ornith-1.5-35b-a3b-csharp-80exp es un modelo derivado de ornith-ai/Ornith-1.5-35B-A3B, publicado por el usuario MSadeck en Hugging Face. Se trata de una variante podada y ajustada específicamente para programación en C# y .NET, además de flujos de trabajo agénticos con tool calling. El modelo parte de una arquitectura Qwen3_5MoeForCausalLM híbrida (atención lineal GatedDeltaNet combinada con atención completa y mezcla de expertos dispersa), a la que se le han eliminado las capacidades de visión y MTP para quedarse en un modelo solo de texto.

La innovación principal es el pipeline HOPE de poda de expertos en dos pasadas: los 256 expertos enrutados por capa del modelo base se reducen primero a 160 y, tras un ajuste QLoRA de 6 etapas en 4 bits NF4, se podan de nuevo a 80 expertos por capa. El resultado es un modelo más compacto que conserva el comportamiento del original en tareas de código, con un checkpoint fusionado en una sola pasada para evitar la doble cuantización. El nombre "35b-a3b" hace referencia a la designación del modelo base, aunque el checkpoint safetensors real registra 12.500.267.648 parámetros tras la poda.

El modelo se distribuye principalmente como GGUF cuantizado con importancia-matrix (Q4_K_M, 7,868 GiB) y está pensado para servirse con llama.cpp. Su relevancia actual radica en la especialización vertical: en lugar de competir en capacidades generales, ofrece un modelo de código C#/.NET con soporte nativo de agentes (formato Cline XML, tool_call nativo, parada Hermes y enrutado de habilidades FORTIS) que cabe en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3_5MoeForCausalLM (atención lineal GatedDeltaNet + atención completa) con MoE dispersa; visión y MTP eliminados |
| Parametros totales | 12.500.267.648 (safetensors); designación comercial "35B-A3B" heredada del modelo base |
| Parametros activos | No disponible de forma explícita tras la poda; el modelo base es A3B (aproximadamente 3B activos) |
| Longitud de contexto | 32.768 tokens en la configuración de servicio recomendada |
| Tipos de cuantizacion | GGUF Q4_K_M (publicado); QLoRA 4-bit NF4 para el ajuste; exportación con imatrix |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) y safetensors |
| Expertos enrutados por capa | 80 (tras poda 256 → 160 → 80) |
| Tamano del repositorio | 8,7 GB |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida que combina capas de atención lineal GatedDeltaNet con capas de atención completa, sobre un backbone de mezcla de expertos dispersa. El proceso de derivación consta de cuatro fases documentadas. Primero, una pasada HOPE de poda de expertos de 256 a 160 por capa, con calibración por capas de VRAM O(1) y poda mediante awslabs/HOPE. Segundo, un ajuste QLoRA de 6 etapas en 4 bits NF4 que cubre self_attn, linear_attn y shared_expert, con un currículo que abarca arquitectura y patrones .NET, seguimiento de instrucciones en C#, completado de código, trazas de razonamiento de revisión de código, diffs de un solo hunk y tool calling multiturno en formato Cline XML y nativo.

Tercero, una segunda pasada HOPE de poda de 160 a 80 expertos por capa tras la fusión del LoRA, con reconstrucción del checkpoint fusionado en una sola pasada para evitar la doble cuantización. Cuarto, exportación GGUF con importancia-matrix mediante llama.cpp, validada con llama-perplexity comparando caché KV f16 frente a q8_0 y con pruebas funcionales de C# y agentes. Los datos de calibración y ajuste provienen de 13 datasets, entre ellos rodrigoramosrs/dotnet, MehdiFe/csharp-instruction-Dataset, Magicoder-OSS-Instruct-75K, Magicoder-Evol-Instruct-110K, kloodia/c-sharp_200k, microsoft/LCC_csharp, bigcode/commitpackft (C#), susnato/csharp_PRs, trazas de opencode de open-athena, hermes-agentic-tool-sft y FORTIS_Agent_Skill_Safety.

## Capacidades

- Generación de texto y código especializado en C# y .NET, incluyendo arquitectura, patrones de diseño y código idiomático del ecosistema dotnet.
- Completado de código y generación de diffs de un solo hunk, orientado a flujos de revisión y parcheo.
- Trazas de razonamiento de revisión de código: el modelo puede explicar hallazgos en revisiones de PR.
- Tool calling y function calling nativo, con soporte del formato XML de Cline y de la etiqueta nativa de llamada a herramienta.
- Flujos agénticos multiturno con parada estilo Hermes y enrutado de habilidades FORTIS.
- Integración con agentes de codificación tipo Cline.
- Capacidad de razonamiento general heredada del modelo base, aunque no es el foco del ajuste.
- Modelo solo de texto: las capacidades de visión del base fueron eliminadas.
- Idioma: únicamente inglés.

## Casos de uso

- Asistente de codificación en IDE para C#/.NET: integrado en extensiones tipo Cline, el modelo genera y edita código con tool calling nativo y formato XML de Cline, lo que permite ciclos de edición-verificación dentro del editor.
- Revisión automática de pull requests en C#: el ajuste incluye trazas de razonamiento de revisión y datos de PRs (susnato/csharp_PRs), de modo que el modelo puede señalar problemas de estilo, corrección y patrones en diffs de un solo hunk.
- Generación de parches y commits: entrenado con bigcode/commitpackft en C#, puede proponer mensajes de commit y parches coherentes con el cambio descrito.
- Agente de migración y refactorización .NET: con 32k tokens de contexto y soporte de tool calling, puede encadenar lecturas de ficheros, ediciones y comprobaciones en pipelines de CI/CD.
- Automatización de tareas de mantenimiento en repositorios dotnet: generación de tests, actualización de dependencias y corrección de advertencias del compilador mediante llamadas a herramientas.
- Servicio local de autocompletado para equipos con requisitos de privacidad: al caber en una GPU de consumo con Q4_K_M (7,868 GiB), puede desplegarse on-premise sin enviar código a la nube.
- Enrutado de habilidades en asistentes agénticos: el ajuste con FORTIS_Agent_Skill_Safety permite seleccionar la herramienta o habilidad adecuada en flujos de múltiples pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta métricas de perplejidad y pruebas funcionales para la variante GGUF exportada:

| Variante | Cuantización | Tamano | PPL (KV f16) | PPL (KV q8_0) | Delta KV | Pruebas funcionales |
|---|---|---:|---:|---:|---:|---:|
| Q4_K_M.gguf | Q4_K_M | 7,868 GiB | 2,701 | 2,7018 | 0,0008 | 3/3 |

## Requisitos de hardware

- VRAM estimada para inferencia: la variante Q4_K_M ocupa 7,868 GiB de pesos; con contexto de 32.768 tokens y caché KV en q8_0 se recomienda un mínimo de 10-12 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para uso local cómodo; A100 o H100 para servicio concurrente con mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090).
- Opciones de despliegue: llama.cpp (llama-server), con los parámetros recomendados `-c 32768 -b 2048 -ub 512 -fa on -ctk q8_0 -ctv q8_0 --repeat-penalty 1.01 --repeat-last-n 256 --no-context-shift --jinja`. Compatible con endpoints; también puede servirse desde Ollama importando el GGUF.
- Muestreo recomendado: temperature 0.6, top_p 0.95, top_k 20.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| ornith-1.5-35b-a3b-csharp-80exp | 12,5B (safetensors), 80 expertos/capa | 32.768 | C#/.NET y agentes | MIT | GGUF, safetensors |
| ornith-ai/Ornith-1.5-35B-A3B (base) | 35B-A3B, 256 expertos/capa | No disponible | General, con visión | No disponible | safetensors |
| Qwen3_5Moe (familia de referencia) | No disponible | No disponible | General y código | No disponible | safetensors, GGUF |

La comparación con alternativas de código C# de tamaño similar no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo solo en inglés: no se ha entrenado ni evaluado para castellano u otros idiomas, por lo que su uso en producción multilingüe no está respaldado.
- Especialización estrecha: el ajuste se centra en C#/.NET; el rendimiento en otros lenguajes puede degradarse respecto al modelo base.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en APIs .NET poco comunes o versiones recientes no cubiertas por los datos de entrenamiento.
- La poda de expertos de 256 a 80 por capa puede reducir capacidades generales del modelo base; no se han publicado evaluaciones que cuantifiquen esa pérdida más allá de la perplejidad.
- Sin datos de benchmarks estándar ni comparativas públicas: la única validación reportada son pruebas funcionales 3/3 y perplejidad sobre la variante Q4_K_M.
- Cero descargas y cero likes en el momento de la ficha: no hay evidencia de uso en producción ni validación independiente por la comunidad.
- Licencia MIT, que permite uso comercial, pero conviene verificar las licencias de los datasets de ajuste y del modelo base antes de un despliegue comercial.
- El modelo base está identificado como ornith-ai/Ornith-1.5-35B-A3B; la designación "35B-A3B" del nombre no coincide con los 12,5B parámetros del safetensors, lo que puede generar confusión al planificar recursos.
- Capacidades de visión y MTP eliminadas: no apto para tareas multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MSadeck/ornith-1.5-35b-a3b-csharp-80exp
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Paper HOPE (arXiv:2609.18916): https://arxiv.org/abs/2609.18916
- Repositorio awslabs/HOPE: https://github.com/awslabs/HOPE
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset rodrigoramosrs/dotnet: https://huggingface.co/datasets/rodrigoramosrs/dotnet
- Dataset MehdiFe/csharp-instruction-Dataset: https://huggingface.co/datasets/MehdiFe/csharp-instruction-Dataset
- Dataset ise-uiuc/Magicoder-OSS-Instruct-75K: https://huggingface.co/datasets/ise-uiuc/Magicoder-OSS-Instruct-75K
- Dataset ise-uiuc/Magicoder-Evol-Instruct-110K: https://huggingface.co/datasets/ise-uiuc/Magicoder-Evol-Instruct-110K
- Dataset kloodia/c-sharp_200k: https://huggingface.co/datasets/kloodia/c-sharp_200k
- Dataset abouelgoud/NextecCode: https://huggingface.co/datasets/abouelgoud/NextecCode
- Dataset microsoft/LCC_csharp: https://huggingface.co/datasets/microsoft/LCC_csharp
- Dataset kdrapel/csharp-dotnet-reviewing-reasoning-traces: https://huggingface.co/datasets/kdrapel/csharp-dotnet-reviewing-reasoning-traces
- Dataset bigcode/commitpackft: https://huggingface.co/datasets/bigcode/commitpackft
- Dataset susnato/csharp_PRs: https://huggingface.co/datasets/susnato/csharp_PRs
- Dataset open-athena/exp_rpt_crosscodeeval-csharp-v4-qwen3.5-122b-131k-opencode-traces: https://huggingface.co/datasets/open-athena/exp_rpt_crosscodeeval-csharp-v4-qwen3.5-122b-131k-opencode-traces
- Dataset vcruz305/hermes-agentic-tool-sft: https://huggingface.co/datasets/vcruz305/hermes-agentic-tool-sft
- Dataset ShawnLi02/FORTIS_Agent_Skill_Safety: https://huggingface.co/datasets/ShawnLi02/FORTIS_Agent_Skill_Safety
