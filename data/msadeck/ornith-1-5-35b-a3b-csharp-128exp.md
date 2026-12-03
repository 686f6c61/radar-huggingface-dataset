# MSadeck/ornith-1.5-35b-a3b-csharp-128exp

## Resumen

ornith-1.5-35b-a3b-csharp-128exp es un modelo derivado de ornith-ai/Ornith-1.5-35B-A3B, un transformer híbrido de tipo `Qwen3_5MoeForCausalLM` con atención lineal GatedDeltaNet combinada con atención completa y una capa de mezcla de expertos (MoE) dispersa. El autor, MSadeck, ha aplicado un proceso de poda de expertos en dos pasadas mediante el método HOPE (Higher-Order Pruning of Experts) y un ajuste fino QLoRA de 4 bits en seis etapas centrado en C# y .NET, además de flujos de trabajo agénticos con tool calling.

El modelo parte de una configuración de 256 expertos enrutados por capa y los reduce a 160 en la primera pasada y a 128 en la segunda, eliminando además la torre de visión y el módulo MTP (multi-token prediction) para dejar un modelo exclusivamente de texto. El resultado es un checkpoint de aproximadamente 18.540 millones de parámetros totales (con un subconjunto activo por token, aunque el número exacto de parámetros activos no se detalla en la información disponible), empaquetado principalmente en formato GGUF cuantizado Q4_K_M de 11,288 GiB.

Su relevancia radica en que combina tres tendencias actuales: la poda estructurada de MoE para reducir coste de inferencia sin reentrenar desde cero, el ajuste fino con QLoRA NF4 sobre un dominio vertical muy concreto (C#/.NET) y la exportación con matriz de importancia a GGUF para despliegue en llama.cpp. Está pensado para asistentes de código y agentes de programación en el ecosistema .NET, con soporte de tool calling estilo Cline XML y `<tool_call>` nativo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido `Qwen3_5MoeForCausalLM` con atención lineal GatedDeltaNet + atención completa y MoE dispersa |
| Parámetros totales | 18.543.997.568 (dato real de safetensors) |
| Parámetros activos | no disponible (modelo MoE con 128 expertos enrutados por capa tras poda; el número exacto de activos no se especifica) |
| Longitud de contexto | no disponible en la model card; la configuración recomendada de llama.cpp usa `-c 32768` |
| Tipos de cuantización | Q4_K_M (GGUF con imatrix); el ajuste se hizo en 4-bit NF4 QLoRA |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | GGUF (principal) y safetensors |
| Expertos enrutados por capa | 128 (tras poda 256 → 160 → 128) |
| Tamaño del repositorio | 12,4 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido que intercala capas de atención lineal GatedDeltaNet con capas de atención completa, y sustituye las capas feed-forward densas por un bloque MoE disperso. Sobre esa base, el autor aplica una poda de expertos en dos pasadas con el método HOPE (Higher-Order Pruning of Experts, arXiv:2609.18916), que usa calibración por capas con consumo de VRAM O(1) sobre ambas variedades de atención para decidir qué expertos eliminar. La primera pasada reduce de 256 a 160 expertos por capa; la segunda, tras el ajuste fino, de 160 a 128. También se eliminan la torre de visión y el módulo de predicción multi-token, dejando un modelo solo de texto.

El ajuste fino se realiza con QLoRA en 4 bits NF4 en seis etapas curriculares que cubren `self_attn`, `linear_attn` y `shared_expert`. Los datos provienen de una mezcla de corpus de C#/.NET (dotnet, csharp-instruction, c-sharp_200k, NextecCode, LCC_csharp), instrucción de código general (Magicoder OSS-Instruct y Evol-Instruct), trazas de razonamiento de revisión de código, diffs de un solo hunk (commitpackft, csharp_PRs), trazas agénticas de OpenCode sobre CrossCodeEval C# y datasets de tool calling y enrutamiento de habilidades (hermes-agentic-tool-sft, FORTIS_Agent_Skill_Safety). Tras fusionar los adaptadores LoRA se ejecuta la segunda poda y se reconstruye el checkpoint en una sola pasada para evitar doble cuantización. La exportación a GGUF se hace con `llama.cpp` usando matriz de importancia y se valida con `llama-perplexity` comparando caché KV en `f16` y `q8_0`.

## Capacidades

- Generación de texto y código, con especialización en C# y el ecosistema .NET (patrones de arquitectura, instrucciones, autocompletado).
- Razonamiento sobre revisión de código: el modelo se entrenó con trazas de razonamiento de revisión C#/.NET.
- Generación de diffs de un solo hunk, orientada a parches incrementales.
- Tool calling y function calling: soporta formato XML de Cline y `<tool_call>` nativo, además de stop de Hermes.
- Enrutamiento de habilidades agénticas (FORTIS skill routing) para flujos de varios pasos.
- Integración con agentes de programación tipo Cline y pipelines de codificación agéntica.
- Capacidades multilingües limitadas al inglés según la model card (aunque el dominio de código es C#).
- No dispone de visión ni de predicción multi-token: ambas fueron eliminadas en el proceso de poda.

## Casos de uso

- Asistencia de código en IDE para proyectos .NET: el modelo puede autocompletar y generar código C# idiomático gracias al ajuste curricular sobre corpus específicos de .NET, ASP.NET y patrones del framework.
- Revisión automática de pull requests: se entrenó con trazas de razonamiento de revisión de código C#/.NET, por lo que puede generar comentarios estructurados sobre cambios y detectar problemas de estilo o diseño.
- Agentes de codificación autónomos: el soporte de `<tool_call>` nativo y XML de Cline permite integrarlo en orquestadores que encadenan lectura de repositorio, edición de ficheros y ejecución de tests.
- Generación de parches de un solo hunk: útil en pipelines de CI/CD que proponen correcciones incrementales sobre fallos de compilación o tests, minimizando el riesgo de cambios amplios.
- Migración y modernización de código legacy .NET: puede reescribir fragmentos de C# hacia APIs más recientes o patrones modernos, apoyándose en el conocimiento del ecosistema dotnet del dataset de ajuste.
- Asistente de documentación técnica para APIs .NET: genera ejemplos de uso y explicaciones a partir de firmas de métodos y comentarios XML doc, con contexto de hasta 32.768 tokens en la configuración recomendada.
- Enrutamiento de herramientas en asistentes de desarrollo: el ajuste con FORTIS y hermes-agentic-tool-sft lo hace adecuado para decidir qué función invocar en un flujo agéntico de compilación, test o despliegue.

## Benchmarks y rendimiento

La model card solo publica métricas de perplejidad y sondas funcionales para la variante Q4_K_M, no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

| Variante | Cuantización | Tamaño | PPL (KV `f16`) | PPL (KV `q8_0`) | Delta KV | Sondas funcionales |
|---|---|---:|---:|---:|---:|---:|
| Q4_K_M | Q4_K_M | 11,288 GiB | 2,6094 | 2,6137 | 0,0043 | 3/3 |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M ocupa 11,288 GiB, por lo que se necesita al menos ~12 GB de VRAM para cargar los pesos; con caché KV en `q8_0` y contexto de 32.768 tokens hay que sumar varios GB adicionales.
- GPU recomendadas: no especificadas en la model card. Por tamaño, una RTX 4090 (24 GB) o RTX 3090 (24 GB) deberían poder ejecutar el Q4_K_M con contexto moderado; para contexto completo de 32k conviene una A100 40/80 GB o H100.
- Cabe en GPU de consumo: sí, en GPUs con 16-24 GB de VRAM usando Q4_K_M y contextos reducidos; en 12 GB sería ajustado y requeriría offload parcial a CPU.
- Opciones de despliegue: llama.cpp (`llama-server`) es el recomendado por el autor, con los scripts `scripts/run.sh` y `scripts/run.ps1`. No se mencionan vLLM, TGI u Ollama en la información disponible.
- Configuración recomendada de llama.cpp: `-c 32768 -b 2048 -ub 512 -fa on -ctk q8_0 -ctv q8_0 --repeat-penalty 1.01 --repeat-last-n 256 --no-context-shift --jinja`.
- Muestreo recomendado: `temperature=0.6`, `top_p=0.95`, `top_k=20`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Formato | Especialización |
|---|---|---|---|---|---|
| ornith-1.5-35b-a3b-csharp-128exp | 18,54 B | no disponible (config. 32k) | MIT | GGUF, safetensors | C#/.NET, agéntico |
| ornith-ai/Ornith-1.5-35B-A3B (base) | no disponible | no disponible | no disponible | safetensors | General, multimodal (incluye visión y MTP) |
| Alternativas de código C# de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Solo admite inglés según la model card; el soporte de otros idiomas, incluido el castellano, no está garantizado.
- El modelo ha sufrido una poda agresiva de expertos (de 256 a 128 por capa) y la eliminación de visión y MTP; es previsible cierta pérdida de capacidades generales respecto al base, aunque no se publican métricas comparativas.
- La perplejidad publicada (2,61) corresponde presumiblemente al conjunto de calibración y no a benchmarks estándar; no debe interpretarse como medida de calidad general.
- Riesgo de alucinación en APIs y frameworks .NET poco representados en los datos de ajuste; conviene validar el código generado con compilación y tests.
- El ajuste está muy sesgado a C#/.NET y a flujos agénticos tipo Cline; su rendimiento en otros lenguajes puede ser inferior al del modelo base.
- Licencia MIT, lo que permite uso comercial, pero el autor no ofrece garantías ni se documentan sesgos específicos.
- El formato principal es GGUF Q4_K_M; no se documentan otras cuantizaciones ni el comportamiento en precisión completa.
- No se especifica la longitud de contexto nativa del modelo; la configuración de 32.768 tokens es una recomendación de despliegue, no una especificación oficial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MSadeck/ornith-1.5-35b-a3b-csharp-128exp
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Paper HOPE (Higher-Order Pruning of Experts): https://arxiv.org/abs/2609.18916
- Repositorio HOPE: https://github.com/awslabs/HOPE
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Script de ejecución: https://huggingface.co/MSadeck/ornith-1.5-35b-a3b-csharp-128exp/blob/main/scripts/run.sh
- Script de ejecución PowerShell: https://huggingface.co/MSadeck/ornith-1.5-35b-a3b-csharp-128exp/blob/main/scripts/run.ps1
