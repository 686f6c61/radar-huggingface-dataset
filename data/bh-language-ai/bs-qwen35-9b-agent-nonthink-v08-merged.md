# BH-Language-AI/bs-qwen35-9b-agent-nonthink-v08-merged

## Resumen

LUMI-9B v08 (merged) es un ajuste fino de Qwen/Qwen3.5-9B desarrollado por BH-Language-AI, orientado a tareas de agente y tool calling en bosnio, croata, serbio e ingles. El modelo se distribuye como pesos fusionados en bfloat16 (resultado de `merge_and_unload` sobre el adaptador v08), de modo que puede cargarse directamente en vLLM, TGI o transformers sin necesidad de PEFT. Cuenta con 9.409.813.744 parametros y un repositorio de 18,8 GB.

Su relevancia radica en que mejora el rendimiento del modelo base en benchmarks de bosnio (BS golden 79,1 % frente a 74,4 % del base) y en tool calling (98,6 % frente a 97,2 %), manteniendo el ingles practicamente intacto (96,7 % en EN golden). Es un modelo "non-think", es decir, entrenado para responder sin modo de razonamiento extendido, lo que reduce latencia en flujos de agente.

Nota importante: el propio autor indica que este repositorio es un duplicado del canonico `BH-Language-AI/bh-agentmujo-1-9b` y que se mantiene solo por estabilidad de enlaces; la version actualizada y corregida (incluido un tokenizer del 2026-12-05) reside en el repositorio canonico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B; detalles internos no disponibles) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 en este repo; existe variante GGUF en `bs-qwen35-9b-agent-nonthink-v08-gguf` |
| Idiomas soportados | bs, hr, sr, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B (Apache-2.0) y aplica un adaptador LoRA/QLoRA denominado v08, posteriormente fusionado con `peft.merge_and_unload`. La model card no detalla la arquitectura interna del base (numero de capas, dimensiones, tipo de atencion) ni el numero exacto de tokens de entrenamiento. Se trata de un ajuste "non-think", sin modo de razonamiento extendido, pensado para respuestas directas en entornos de agente.

Los datos de entrenamiento combinan fuentes publicas (tulu-3, IFEval-personas, GSM8K) y datos internos; el autor advierte que la procedencia por fuente no esta completamente auditada. El modelo esta entrenado para un dialecto XML especifico de tool calling: `<tool_call>{"name": "ALAT", "arguments": {...}}</tool_call>`, con las herramientas declaradas en el system prompt. El autor documenta un resultado negativo relevante: se intento DPO sobre pares de GSM8K y no mejoro el rendimiento (GSM8K 0,820 y degradacion del comportamiento), por lo que se descarto.

## Capacidades

- Generacion de texto conversacional en bosnio, croata, serbio e ingles.
- Tool calling / function calling mediante dialecto XML propio (`tool_call` con `name` y `arguments`).
- Comportamiento de agente en flujos multi-paso, con herramientas declaradas en el system prompt.
- Razonamiento matematico basico (GSM8K strict 0,845), aunque inferior a la version v06.
- Seguimiento de instrucciones (IFEval p-strict 0,730).
- Capacidad multimodal potencial: la model card muestra carga con `AutoModelForImageTextToText`, lo que sugiere soporte de entrada de imagen heredado del base, aunque no se documentan tareas de vision especificas.
- Modo "non-think": respuestas sin cadena de razonamiento extendida, orientado a baja latencia.

## Casos de uso

- Atencion al cliente en bosnio, croata o serbio: el modelo mantiene conversaciones multi-turno en las tres lenguas del espacio BCS con un rendimiento en BS golden del 79,1 %, superior al base, lo que lo hace adecuado para chatbots de soporte regional.
- Orquestacion de agentes con tool calling: con un 98,6 % en el tool bench de 72 casos, puede integrarse como planificador que invoca APIs mediante el dialecto XML documentado, declarando las herramientas en el system prompt.
- Asistentes de escritorio o computer-use: el autor publica un benchmark de GUI-grounding (ScreenSpot-Pro 85,71 %) asociado a su linea de computer-use, lo que respalda su uso en agentes que interpretan pantallas.
- Generacion de codigo asistida en pipelines: el soporte de tool calling y el formato safetensors permiten desplegarlo en vLLM con `--trust-remote-code` para servir endpoints de generacion en CI/CD.
- Traduccion y normalizacion de texto entre bs/hr/sr e ingles: el rendimiento en EN golden (96,7 %) y en BS golden (79,1 %) lo hace util para tareas de traduccion y reescritura en el espacio linguistico bosnio-croata-serbio.
- Extraccion estructurada de datos en back-office: el modo non-think y el tool calling permiten convertir documentos en llamadas estructuradas, aunque el autor advierte que la aritmetica monetaria (PDV/ERP) no es fiable sin una capa determinista.
- Evaluacion de agentes con evidencia firmada: el ecosistema del autor incluye `gama-mandate` 1.0.58 para evidencia de acciones firmadas, util en entornos auditados.

## Benchmarks y rendimiento

Resultados publicados por el autor (mismo harness, medidos el 22.11.2026):

| Metrica | v08 | v06 | Qwen3.5-9B base |
|---|---|---|---|
| BS golden (43) | 79,1 % | 72,1 % | 74,4 % |
| BS-Eval v1 (400) | 72,75 % | 72,0 % | 72,5 % |
| EN golden (30) | 96,7 % | 93,3 % | 96,7 % |
| Tool bench (72) | 98,6 % | 100,0 % | 97,2 % |
| GSM8K strict | 0,845 | 0,925 | 0,790 |
| IFEval p-strict | 0,730 | 0,795 | 0,830 |

Adicionalmente, el autor reporta ScreenSpot-Pro 1.355/1.581 = 85,71 % en su benchmark de GUI-grounding (DOI 10.5281/zenodo.24732632). El autor advierte que los conjuntos de evaluacion son pequenos y que diferencias de 1-2 casos son ruido.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 18-20 GB para pesos mas overhead de activaciones y KV cache; el repositorio ocupa 18,8 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000 para bf16 con contexto largo; en consumer, una RTX 4090 (24 GB) puede cargar el modelo en bf16 con margen ajustado.
- Cuantizacion: existe variante GGUF (`bs-qwen35-9b-agent-nonthink-v08-gguf`) que permite ejecucion en GPUs consumer de 12-16 GB (Q4/Q5) y en CPU via llama.cpp.
- Opciones de despliegue: vLLM (`--model ... --trust-remote-code`), TGI, transformers con `AutoModelForImageTextToText`, y llama.cpp/Ollama usando la variante GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LUMI-9B v08 (este) | 9,41 B | no disponible | BS golden 79,1 %; tool bench 98,6 % | Apache-2.0 | HF (duplicado de `bh-agentmujo-1-9b`) |
| Qwen3.5-9B base | ~9 B | no disponible | BS golden 74,4 %; IFEval 0,830 | Apache-2.0 | HF |
| bs-qwen35-9b-agent-nonthink-v06 | ~9 B | no disponible | BS golden 72,1 %; GSM8K 0,925; tool bench 100 % | Apache-2.0 | HF |
| shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking | ~9 B | no disponible | no disponible | no disponible | HF |

El v08 sacrifica algo de GSM8K e IFEval frente a v06 y al base, pero mejora en bosnio y tool calling. Para tareas matematicas o de seguimiento estricto de instrucciones, v06 o el base son preferibles.

## Limitaciones y advertencias

- Matematicas e IFEval mas debiles que v06 y el base (GSM8K 0,845, IFEval 0,730); el DPO sobre GSM8K se probo y no ayudo.
- Aritmetica monetaria (PDV/ERP) no fiable sin una capa determinista.
- Conjuntos de evaluacion pequenos (43, 30, 72 casos): diferencias de 1-2 casos son ruido.
- Repositorio duplicado: el autor recomienda usar el canonico `BH-Language-AI/bh-agentmujo-1-9b`; las correcciones (incluido el tokenizer del 2026-12-05) pueden no estar en este repo.
- Procedencia de datos no completamente auditada (mezcla de publicos e internos).
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del base Qwen3.5-9B y de los datasets de entrenamiento.
- Riesgo de alucinacion no cuantificado en la informacion disponible; al ser un modelo non-think, no hay cadena de razonamiento que permita auditar el proceso.
- Cobertura linguistica limitada a bs, hr, sr y en; otros idiomas no estan garantizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BH-Language-AI/bs-qwen35-9b-agent-nonthink-v08-merged
- Repositorio canonico: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b
- Adaptador v08: https://huggingface.co/BH-Language-AI/bs-qwen35-9b-agent-nonthink-v08
- Version GGUF: https://huggingface.co/BH-Language-AI/bs-qwen35-9b-agent-nonthink-v08-gguf
- Version v06: https://huggingface.co/BH-Language-AI/bs-qwen35-9b-agent-nonthink-v06
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo relacionado BOS Q8: https://huggingface.co/shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking
- Benchmark GUI-grounding (DOI): https://doi.org/10.5281/zenodo.24732632
- Repositorio `cua`: https://github.com/gamai-io/cua
- Evidencia de acciones firmadas (DOI): https://doi.org/10.5281/zenodo.24732646
