# MSadeck/ornith-1.5-35b-a3b-copilot-tools-80exp

## Resumen

Ornith-1.5-35B-A3B-Copilot-Tools-80exp es un derivado podado y ajustado del modelo MoE `ornith-ai/Ornith-1.5-35B-A3B`, publicado por el usuario MSadeck en Hugging Face. El modelo base emplea la arquitectura `Qwen3_5MoeForCausalLM`, un transformer híbrido que combina atención lineal GatedDeltaNet con atención completa y una capa MoE dispersa. Sobre esa base se aplican dos pasadas de poda de expertos mediante el método HOPE (Higher-Order Pruning of Experts), reduciendo los expertos enrutados de 256 a 160 y después a 80 por capa, además de eliminar la torre de visión y el módulo MTP.

El resultado es un modelo de texto especializado en programación y uso de herramientas, afinado con QLoRA de 4 bits NF4 en un currículo de diez etapas centrado en C#/.NET, Node.js, PowerShell seguro, SSH/SCP/Docker y trayectorias agénticas de uso de habilidades. El ajuste incorpora llamadas nativas a herramientas compatibles con OpenAI, parada estilo Hermes y enrutado de habilidades FORTIS. Se distribuye principalmente como GGUF cuantizado con matriz de importancia para `llama.cpp`.

La relevancia práctica del modelo reside en su orientación a agentes de código en entornos corporativos .NET, un nicho poco cubierto por los modelos generalistas. El repositorio declara 12.500.267.648 parámetros en safetensors, un tamaño de repo de 8,7 GB y licencia MIT, lo que facilita su despliegue en infraestructura propia. No obstante, el modelo tiene cero descargas y cero likes en el momento de la consulta, y no se han publicado resultados de benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido `Qwen3_5MoeForCausalLM` con atención lineal GatedDeltaNet + atención completa y MoE dispersa |
| Parametros totales | 12.500.267.648 (safetensors); la nomenclatura del repo indica 35B-A3B en el modelo base |
| Parametros activos | No disponible con precisión; el nombre del modelo base indica aproximadamente 3B activos (A3B) |
| Longitud de contexto | 32.768 tokens en la configuración de servicio recomendada (`-c 32768`) |
| Tipos de cuantizacion | Q4_K_M (GGUF, exportado con imatrix); el ajuste se realizó en 4-bit NF4 QLoRA |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | GGUF (`Q4_K_M`) y safetensors |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura híbrida que intercala capas de atención lineal GatedDeltaNet con capas de atención completa, sobre un backbone MoE disperso. El proceso de derivación consta de cuatro fases documentadas: una primera poda HOPE de 256 a 160 expertos por capa con calibración de VRAM O(1) por capas; un ajuste QLoRA de 4 bits NF4 en diez etapas que cubre `self_attn`, `linear_attn` y `shared_expert`; una segunda poda HOPE de 160 a 80 expertos tras fusionar los LoRA; y una exportación GGUF con matriz de importancia validada mediante `llama-perplexity` comparando caché KV en `f16` y `q8_0`.

El currículo de ajuste combina datasets de código C#/.NET (instrucciones, completado, trazas de revisión, diffs de un solo hunk, PRs y commits), JavaScript/Node.js filtrado, flujos seguros de PowerShell, uso de herramientas SSH/SCP/Docker, llamadas nativas a funciones, trayectorias de agentes con parada Hermes y enrutado de habilidades FORTIS, además de ejemplos de tareas de programación de SkillGym (330 filas de entrenamiento y 17 de validación). No se especifican en la información disponible el número total de tokens de entrenamiento, la composición porcentual del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generación de texto y código, con especial énfasis en C#/.NET, JavaScript/Node.js y PowerShell.
- Razonamiento sobre revisión de código y generación de diffs de un solo hunk.
- Llamadas nativas a herramientas (tool calling / function calling) con formato compatible con OpenAI.
- Ejecución de scripts y trayectorias agénticas de múltiples pasos.
- Enrutado de habilidades y parada estilo Hermes para control de flujo agéntico.
- Uso de herramientas de infraestructura: SSH, SCP y Docker.
- Capacidades multilingües limitadas al inglés según la model card.
- Sin capacidades de visión ni audio: la torre de visión y el módulo MTP fueron eliminados en el proceso de poda.

## Casos de uso

- Asistente de código .NET en IDE: el modelo puede completar y revisar código C# con conocimiento de patrones y arquitectura .NET, gracias al ajuste sobre datasets específicos como `rodrigoramosrs/dotnet` y `microsoft/LCC_csharp`.
- Agente de revisión de pull requests: genera trazas de razonamiento de revisión y diffs de un solo hunk, adecuado para integrarse en flujos de CI/CD que comentan PRs automáticamente.
- Automatización de tareas de infraestructura: el ajuste en SSH/SCP/Docker y PowerShell seguro permite construir agentes que ejecutan comandos de despliegue o gestión de entornos con listas de permitidos.
- Generación de scripts Node.js: útil para pipelines de herramientas internas o automatización de tareas en entornos JavaScript.
- Agente de soporte técnico con tool calling: al soportar llamadas nativas a funciones compatibles con OpenAI, puede orquestar APIs internas en conversaciones multi-turno dentro de su ventana de 32.768 tokens.
- Enrutado de habilidades en asistentes corporativos: el ajuste con FORTIS y SkillGym permite seleccionar y ejecutar habilidades de programación predefinidas en un agente mayor.
- Despliegue local en estaciones de trabajo: al distribuirse en GGUF Q4_K_M de 7,868 GiB, puede ejecutarse con `llama.cpp` en hardware de consumo para tareas de autocompletado y asistencia offline.

## Benchmarks y rendimiento

La model card solo publica métricas de perplejidad y pruebas funcionales del GGUF exportado, no benchmarks estándar (MMLU, HumanEval, GSM8K).

| Metrica | Valor |
|---|---|
| Perplejidad con caché KV `f16` | 3,7648 |
| Perplejidad con caché KV `q8_0` | 3,7763 |
| Delta de caché KV | 0,0115 |
| Pruebas funcionales | 6/6 superadas |

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K_M ocupa 7,868 GiB, por lo que se requieren al menos 9-10 GB de VRAM considerando caché KV y overhead del runtime.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB) o superiores para contexto completo; A100/H100 para servicio concurrente.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más usando Q4_K_M y contexto moderado; con 32.768 tokens de contexto y caché KV `q8_0` conviene disponer de 16 GB o más.
- Opciones de despliegue: `llama.cpp` (`llama-server`) es la vía documentada, con parámetros recomendados `-c 32768 -b 2048 -ub 512 -fa on -ctk q8_0 -ctv q8_0 --repeat-penalty 1.01 --repeat-last-n 256 --no-context-shift --jinja`. El repo incluye `scripts/run.sh` y `scripts/run.ps1`.
- Muestreo recomendado: `temperature=0.6`, `top_p=0.95`, `top_k=20`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas en la información proporcionada. Como referencia estructural, el modelo base `ornith-ai/Ornith-1.5-35B-A3B` comparte arquitectura `Qwen3_5MoeForCausalLM` y sirve como punto de partida, pero no se han facilitado métricas comparativas frente a alternativas de la misma categoría.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ornith-1.5-35b-a3b-copilot-tools-80exp | 12.500.267.648 (safetensors) | 32.768 | MIT | GGUF y safetensors |
| ornith-ai/Ornith-1.5-35B-A3B (base) | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- La poda agresiva de expertos (de 256 a 80 por capa) puede degradar capacidades generales del modelo base no relacionadas con código o herramientas.
- La eliminación de la torre de visión y del módulo MTP implica que no puede procesar imágenes ni realizar decodificación especulativa multitoken.
- Riesgo de alucinación en código y comandos: las trayectorias de PowerShell, SSH y Docker deben validarse en entornos con listas de permitidos antes de ejecutarse en producción.
- El repositorio tiene cero descargas y cero likes, sin validación independiente por parte de la comunidad.
- La licencia MIT permite uso comercial, pero el modelo base y los datasets de entrenamiento pueden tener condiciones propias que conviene revisar; la model card indica que los términos upstream de SkillGym no se revisaron ("Per-skill upstream terms reviewed: False") y que la cita no otorga derechos de redistribución.
- No se han publicado evaluaciones de sesgos ni de seguridad.
- El ajuste está muy especializado en el ecosistema .NET y Node.js; su rendimiento en otros lenguajes o dominios es incierto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MSadeck/ornith-1.5-35b-a3b-copilot-tools-80exp
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Paper HOPE (arXiv:2609.18916): https://arxiv.org/abs/2609.18916
- Repositorio HOPE: https://github.com/awslabs/HOPE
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
- Dataset TokenBender/code_instructions_122k_alpaca_style: https://huggingface.co/datasets/TokenBender/code_instructions_122k_alpaca_style
- Dataset ecnu-icalk/SkillGym: https://huggingface.co/datasets/ecnu-icalk/SkillGym
