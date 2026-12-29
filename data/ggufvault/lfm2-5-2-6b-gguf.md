# ggufvault/LFM2.5-2.6B-GGUF

## Resumen

LFM2.5-2.6B-GGUF es la versión cuantizada en formato GGUF del modelo LiquidAI/LFM2.5-2.6B, publicada por el usuario ggufvault. Se trata de un modelo de lenguaje de 2,70 mil millones de parámetros orientado a despliegue en el borde (edge) y en entornos locales, con una ventana de contexto máxima de 131.072 tokens y arquitectura Lfm2ForCausalLM. El paquete incluye cuantizaciones estáticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, listas para ejecutarse en Ollama, llama.cpp, LM Studio y Jan.

La relevancia de esta ficha radica en que permite desplegar un modelo conversacional con soporte de tool calling y modo de razonamiento (etiquetas think en la plantilla ChatML) en hardware de consumo, manteniendo un contexto de 128K tokens. El modelo base está entrenado para tareas de agentes, instrucciones estructuradas y matemáticas, y su linaje procede de LiquidAI/LFM2.5-2.6B-Base.

La licencia es "other", lo que obliga a revisar los términos del modelo base antes de cualquier uso comercial. El repositorio contiene los pesos en el formato GGUF producido por llama.cpp, no safetensors, y ocupa 8,9 GB en total. A fecha de actualización (28 de diciembre de 2026) acumula 1.735 descargas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Lfm2ForCausalLM (transformer causal, cuantización GGUF) |
| Parámetros totales | 2.697.198.592 (2,70B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estáticas K-Quant); IQ4_NL, IQ4_XS, IQ3_M en repositorio separado i1-GGUF |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it |
| Licencia | other |
| Formato de pesos | GGUF (llama.cpp), sin safetensors en este repositorio |
| Librería declarada | transformers |
| Modelo base | LiquidAI/LFM2.5-2.6B |
| Tamaño del repositorio | 8,9 GB |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 5.613 caracteres, --jinja ready |
| Tokens de parada / EOS | `<|im_end|>`, `<|im_start|>` |
| Parámetros de muestreo por defecto | temperature=0,1; top_k=50; repetition_penalty=1,1 |
| Pipeline | text-generation |
| Descargas / likes | 1.735 / 0 |
| Creado / actualizado | 2026-12-22 / 2026-12-28 |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura LFM2 (Lfm2ForCausalLM), un transformer causal de 2,70 mil millones de parámetros con una ventana de contexto de 131.072 tokens. La versión publicada aquí es una conversión a GGUF mediante llama.cpp con cuantizaciones estáticas K-Quant (Q8_0, Q6_K, Q5_K_M, Q4_K_M). No se dispone de información sobre si la arquitectura incorpora capas híbridas, atención lineal u otras innovaciones técnicas del modelo base, más allá de la nomenclatura oficial de la arquitectura.

El proceso de cuantización utilizó un corpus de calibración denominado `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por chat multi-turno, tool calling, chain-of-thought matemático y código. Concretamente, la model card indica que la mezcla combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`. No se documentan detalles sobre el número total de tokens de entrenamiento del modelo base, la composición del dataset preentrenamiento ni la presencia de etapas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 131.072 tokens.
- Razonamiento matemático y de cadena de pensamiento, con modo de razonamiento habilitado vía etiquetas think en la plantilla ChatML.
- Generación de código y resolución de problemas de programación (reflejado en los benchmarks LiveCodeBenchv6 y AA-Omni-Public).
- Tool calling / function calling: la plantilla incluye soporte explícito para `# Tools` y `<tool_call>`.
- Capacidades de agente y razonamiento multi-paso, evaluadas en ToolSandbox, BFCLv4, τ³-Bench Banking, Claw-Eval y BrowseComp+.
- Seguimiento de instrucciones complejas: IFBench, Multi-IF e IFStruct.
- Multilingüe en ocho idiomas: árabe, chino, inglés, francés, alemán, hindi, indonesio e italiano.
- Compatible con los runtimes llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- No se documentan capacidades de visión ni de audio en la información disponible.

## Casos de uso

- Asistente local en portátil o sobremesa: con cuantización Q4_K_M el modelo ocupa aproximadamente 1,6-1,8 GB en disco y puede ejecutarse con llama.cpp u Ollama en equipos con 8-16 GB de RAM o VRAM, manteniendo un contexto de 128K tokens útil para conversaciones largas.
- Atención al cliente automatizada: la ventana de 131.072 tokens permite gestionar sesiones multi-turno con historial extenso y documentación de producto, usando la plantilla ChatML y los tokens de parada documentados.
- Automatización de agentes con herramientas: el soporte nativo de `<tool_call>` y la puntuación de 77,83 en ToolSandbox y 56,88 en BFCLv4 lo hacen adecuado para orquestar APIs externas en asistentes de escritorio.
- Generación de código asistida en IDE: en cuantización Q6_K o Q8_0 puede integrarse en extensiones locales de autocompletado o revisión de código, aprovechando la puntuación de 59,41 en LiveCodeBenchv6.
- Investigación sobre razonamiento matemático en entornos sin GPU de gama alta: con 51,87 en AIME25, sirve para experimentos de prompting y cadenas de razonamiento en recursos limitados.
- Procesamiento de documentos extensos en un único contexto: la ventana de 128K permite analizar contratos, informes o expedientes largos en una sola pasada sin fragmentación agresiva.
- Cumplimiento de instrucciones estructuradas en flujos empresariales: las puntuaciones de 85,49 en IFStruct y 80,07 en Multi-IF facilitan tareas de extracción y formateo JSON dentro de pipelines internos.
- Despliegue multilingüe en mercados europeos y asiáticos: al cubrir árabe, chino, inglés, francés, alemán, hindi, indonesio e italiano, puede servir como base para chatbots regionales sin depender de APIs en la nube.

## Benchmarks y rendimiento

Los datos proceden del modelo base LiquidAI/LFM2.5-2.6B (referencia previa a cuantización). No se han publicado resultados de benchmarks específicos para las variantes GGUF.

| Benchmark | LFM2.5-2.6B (2,6B) | gemma-4-E2B-it (5,1B) | gemma-4-E4B-it (8B) | Qwen3.5-4B (4,7B) | Qwen3.5-9B (9,7B) |
|---|---:|---:|---:|---:|---:|
| AA-Omni-Public Index | -29,50 | -74,47 | -49,03 | -54,30 | -50,43 |
| AA-Omni-Public Acc | 8,13 | 6,37 | 8,33 | 17,63 | 21,30 |
| AA-Omni-Public Non-hallu | 59,04 | 13,67 | 37,42 | 12,66 | 8,84 |
| AIME25 | 51,87 | 26,33 | 34,27 | 49,33 | 56,07 |
| LiveCodeBenchv6 | 59,41 | 54,92 | 63,77 | 60,85 | 69,86 |
| IFBench | 59,17 | 34,08 | 39,24 | 48,40 | 56,47 |
| Multi-IF | 80,07 | 69,44 | 77,35 | 55,67 | 62,55 |
| IFStruct | 85,49 | 64,85 | 76,65 | 36,25 | 78,50 |
| BFCLv4 | 56,88 | 36,98 | 46,39 | 50,56 | 60,13 |
| ToolSandbox | 77,83 | 52,40 | 65,00 | 75,55 | 76,44 |
| τ³-Bench Banking | 5,67 | 3,35 | 4,12 | 5,45 | 5,15 |
| Claw-Eval average (EN) | 62,85 | 53,14 | 58,02 | 62,28 | 66,53 |
| PinchBench | 68,22 | 44,24 | 55,09 | 71,26 | 71,45 |
| BrowseComp+ (OpenClaw) | 26,89 | 8,31 | 15,90 | 24,46 | 27,23 |

## Requisitos de hardware

- VRAM estimada para inferencia: Q8_0 en torno a 2,9-3,2 GB; Q6_K en torno a 2,3-2,6 GB; Q5_K_M en torno a 2,0-2,3 GB; Q4_K_M en torno a 1,6-1,8 GB (estimación según el tamaño de pesos del modelo; el repositorio completo ocupa 8,9 GB con todas las cuantizaciones).
- GPU recomendadas: el tamaño permite ejecutar en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (8/16 GB) o RTX 4090; en GPUs de datacenter (A100, H100) el modelo dejaría la mayor parte de la VRAM sin usar y sería poco eficiente.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 6 GB o más de VRAM para Q4_K_M; con Q8_0 se recomienda 8 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (todos compatibles con GGUF). También puede servirse mediante endpoints compatibles.
- Latencia y throughput estimados: no disponible en la información proporcionada.
- El contexto de 131.072 tokens puede multiplicar el consumo de memoria por la caché KV; no se documentan requisitos específicos de memoria para contexto completo.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Benchmarks clave (AIME25 / LiveCodeBenchv6 / BFCLv4) | Licencia | Disponibilidad |
|---|---|---|---|---:|---|
| LFM2.5-2.6B (GGUF) | 2,70B | 131.072 | 51,87 / 59,41 / 56,88 | other | GGUF en HF (llama.cpp, Ollama, LM Studio) |
| gemma-4-E2B-it | 5,1B | no disponible | 26,33 / 54,92 / 36,98 | no disponible | no disponible |
| gemma-4-E4B-it | 8B | no disponible | 34,27 / 63,77 / 46,39 | no disponible | no disponible |
| Qwen3.5-4B | 4,7B | no disponible | 49,33 / 60,85 / 50,56 | no disponible | no disponible |
| Qwen3.5-9B | 9,7B | no disponible | 56,07 / 69,86 / 60,13 | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia "other" requiere revisar los términos heredados del modelo base LiquidAI/LFM2.5-2.6B antes de cualquier uso comercial; no se especifica aquí si permite explotación comercial.
- Los benchmarks publicados corresponden al modelo base pre-cuantización; las cuantizaciones Q4_K_M y Q5_K_M pueden degradar ligeramente el rendimiento en tareas de razonamiento y código.
- Riesgo de alucinación: el índice AA-Omni-Public Acc es 8,13, notablemente inferior a Qwen3.5-4B (17,63) y Qwen3.5-9B (21,30), lo que sugiere debilidad en tareas factuales amplias.
- τ³-Bench Banking obtiene solo 5,67, lo que indica limitaciones en tareas bancarias de múltiples pasos con herramientas.
- El modelo no documenta capacidades de visión ni audio; no debe utilizarse en escenarios multimodales.
- Aunque soporta ocho idiomas, no hay datos de rendimiento por idioma; el rendimiento podría ser inferior en hindi, árabe o indonesio.
- La ficha del repositorio no incluye datos de seguridad, sesgos o alineación del modelo.
- El repositorio tiene 0 likes y se ha actualizado recientemente; conviene validar la integridad de los archivos antes de desplegarlo en producción.
- El formato GGUF limita el uso a runtimes compatibles con llama.cpp; no se incluyen pesos safetensors para ejecución directa con transformers.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/LFM2.5-2.6B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Modelo base upstream: https://huggingface.co/LiquidAI/LFM2.5-2.6B-Base
- Cuantizaciones iQuant: https://huggingface.co/ggufvault/LFM2.5-2.6B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
