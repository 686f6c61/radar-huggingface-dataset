# ggufvault/LFM2.5-1.2B-Thinking-GGUF

## Resumen

LFM2.5-1.2B-Thinking-GGUF es la version cuantizada en formato GGUF del modelo LFM2.5-1.2B-Thinking de LiquidAI, preparada por el usuario ggufvault para su ejecucion local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo original es un modelo de lenguaje de 1.170.340.608 parametros (1,17 mil millones) con arquitectura `Lfm2ForCausalLM`, disenado para despliegue en el borde (edge) y con una ventana de contexto maxima de 128.000 tokens, segun la model card. Esta variante concreta se centra en el modo "thinking", es decir, en la generacion de cadenas de razonamiento previas a la respuesta final.

La relevancia de esta publicacion radica en que ofrece cuantizaciones estaticas K-Quants (Q8_0, Q6_K, Q5_K_M y Q4_K_M) de un modelo de 1,17B pensado para razonamiento y llamadas a herramientas, lo que permite ejecutarlo en hardware de consumo con requisitos de VRAM muy reducidos. El repositorio ocupa 3,9 GB en total y fue creado el 24 de diciembre de 2026, con ultima actualizacion el 29 de diciembre de 2026.

El modelo base cubre ocho idiomas (ingles, arabe, chino, frances, aleman, japones, coreano y espanol) y emplea una plantilla de chat compatible con ChatML/Qwen, lista para el modo thinking. Su licencia es "other", por lo que las condiciones de uso comercial deben consultarse en el repositorio del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm2ForCausalLM (transformer causal, segun la model card) |
| Parametros totales | 1.170.340.608 (1,17B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128.000 tokens (125K segun la model card) |
| Tipos de cuantizacion | GGUF estatico K-Quants: Q8_0, Q6_K, Q5_K_M, Q4_K_M (variantes iQuants en repo separado) |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | other |
| Formato de pesos | GGUF (repo de 3,9 GB); modelo base en safetensors via Transformers |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como `Lfm2ForCausalLM`, correspondiente a la familia LFM2 de LiquidAI, con linaje `LiquidAI/LFM2.5-1.2B-Base` y ajuste posterior hacia `LiquidAI/LFM2.5-1.2B-Thinking`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se describen innovaciones tecnicas especificas del bloque transformer (atencion lineal, SSM hibrida u otras) mas alla de la denominacion de arquitectura.

El proceso de cuantizacion si esta documentado: se realizo una conversion estatica K-Quant mediante llama.cpp sobre el corpus de calibracion `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla estratificada combina chat multi-turno, llamadas a funciones/herramientas, razonamiento matematico chain-of-thought y fragmentos de codigo. La plantilla de chat es ChatML (Qwen / Thinking-Ready), con 5.486 caracteres y soporte para `--jinja`.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML y modo thinking (cadenas de razonamiento antes de la respuesta).
- Razonamiento matematico y resolver problemas con cadenas de pensamiento (los benchmarks incluyen GSM8K, MATH-500 y AIME25).
- Generacion de codigo, reflejada en el corpus de calibracion (`python_code_instructions_18k_alpaca`).
- Seguimiento de instrucciones (benchmarks IFEval, IFBench y Multi-IF).
- Llamadas a herramientas y funciones (tool calling / function calling), con formato de prompt dedicado y benchmark BFCLv3.
- Capacidades multilingues en ocho idiomas: ingles, arabe, chino, frances, aleman, japones, coreano y espanol.
- Razonamiento de multiples pasos orientado a agentes, segun la naturaleza "Thinking" del modelo base.
- No se documentan capacidades de vision ni de audio en la informacion disponible.

## Casos de uso

- Asistente local de razonamiento en portatil: ejecutando la cuantizacion Q4_K_M con Ollama o LM Studio, el modelo puede resolver problemas matematicos paso a paso gracias a su modo thinking sin requerir GPU de gama alta.
- Atencion al cliente automatizada en el borde: con una ventana de 128.000 tokens, puede mantener conversaciones multi-turno largas y recordar un historial extenso en despliegues on-premise.
- Agentes con llamadas a herramientas en local: su soporte de tool calling y su plantilla ChatML permiten integrarlo en flujos de agentes que consultan APIs o bases de datos sin salir del entorno local.
- Generacion y revision de codigo en entornos sin nube: su entrenamiento con instrucciones de codigo lo hace util para autocompletado, explicacion o generacion de funciones en IDE con LM Studio o Jan.
- Razonamiento matematico asistido en educacion: su buen rendimiento en GSM8K y MATH-500 (ver seccion de benchmarks) permite usarlo como tutor de resolucion de problemas en espanol o ingles.
- Clasificacion y extraccion de informacion en contextos largos: la ventana de 128.000 tokens facilita el procesamiento de documentos extensos, contratos o informes para extraccion estructurada.
- Prototipado rapido de agentes en investigacion: el reducido tamano de 1,17B y las cuantizaciones GGUF permiten iterar rapido en entornos academicos sin grandes inversiones en hardware.

## Benchmarks y rendimiento

La model card del repositorio GGUF incluye la tabla de benchmarks copiada del modelo base `LiquidAI/LFM2.5-1.2B-Thinking` (cifras previas a la cuantizacion):

| Modelo | GPQA Diamond | MMLU-Pro | IFEval | IFBench | Multi-IF | GSM8K | MATH-500 | AIME25 | BFCLv3 |
|---|---|---|---|---|---|---|---|---|---|
| LFM2.5-1.2B-Thinking | 37,86 (± 0,83) | 49,65 (± 0,18) | 88,42 (± 0,35) | 44,85 (± 0,73) | 69,33 (± 0,09) | 85,60 (± 0,00) | 87,96 (± 0,72) | 31,73 (± 1,81) | 56,97 (± 0,30) |
| Qwen3-1.7B (thinking mode) | 36,93 (± 2,07) | 56,68 (± 1,29) | 71,65 (± 0,13) | 25,88 (± 0,30) | 60,33 (± 0,02) | 85,60 (± 1,13) | 81,92 (± 2,99) | 36,27 (± 1,24) | 55,41 (± 0,04) |
| LFM2.5-1.2B-Instruct | 38,89 | 44,35 | 86,23 | 47,33 | 60,98 | 64,52 | 63,20 | 14,00 | 49,12 |
| Qwen3-1.7B (instruct mode) | 34,85 | 42,91 | 73,68 | 21,33 | 56,48 | 33,66 | 70,40 | 9,33 | 46,30 |
| Granite-4.0-H-1B | 24,34 | 27,64 | 80,08 | 24,93 | 47,56 | 69,60 | 47,20 | 1 | 50,69 |
| Granite-4.0-1B | 24,24 | 33,53 | 79,61 | 21 | 43,65 | 73,42 | 44,80 | 3,33 | 52,43 |
| Gemma 3 1B IT | 24,24 | 14,04 | 63,25 | 20,47 | 44,31 | 42,15 | 45,20 | 1 | 16,64 |
| Llama 3.2 1B Instruct | 16,57 | 20,80 | 52,37 | 15,93 | 30,16 | 39,04 | 23,40 | 0,33 | 21,44 |

No se han publicado resultados de benchmarks propios de las cuantizaciones GGUF en la informacion disponible; las cifras anteriores son las del modelo base antes de cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia (1,17B parametros): aproximadamente 1,3 GB en Q8_0, 1,0 GB en Q6_K y entre 0,7 y 0,9 GB en Q5_K_M / Q4_K_M, sin contar el overhead de contexto KV; con contexto largo el consumo de VRAM aumenta proporcionalmente.
- Cabe en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, asi como en Apple Silicon y ejecucion en CPU.
- GPU recomendadas: modelos de 4 GB o mas de VRAM son suficientes; para contextos muy largos se recomienda 8 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y endpoints compatibles segun los tags del repositorio.
- Latencia y throughput estimados: no disponible con cifras concretas en la informacion proporcionada; la model card del base incluye un grafico de rendimiento de inferencia sin valores textuales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Thinking (GGUF) | 1,17B | 128.000 | Ver tabla de benchmarks | other | Hugging Face |
| Qwen3-1.7B (thinking mode) | ~1,7B | no disponible | MMLU-Pro 56,68; GSM8K 85,60 | no disponible en esta ficha | Hugging Face |
| Gemma 3 1B IT | ~1B | no disponible | IFEval 63,25; GSM8K 42,15 | no disponible en esta ficha | Hugging Face |
| Llama 3.2 1B Instruct | ~1B | no disponible | IFEval 52,37; GSM8K 39,04 | no disponible en esta ficha | Hugging Face |
| Granite-4.0-1B | ~1B | no disponible | MMLU-Pro 33,53; GSM8K 73,42 | no disponible en esta ficha | Hugging Face |

El LFM2.5-1.2B-Thinking destaca sobre los modelos ~1B comparados en IFEval, MATH-500 y BFCLv3, y queda por debajo de Qwen3-1.7B en MMLU-Pro y AIME25. Las licencias de los modelos comparados no estan detalladas en la informacion disponible.

## Limitaciones y advertencias

- La licencia es "other"; es obligatorio revisar los terminos del modelo base `LiquidAI/LFM2.5-1.2B-Thinking` antes de uso comercial.
- Al ser una cuantizacion K-Quant, puede haber una degradacion respecto al modelo original en tareas sensibles a precision numerica; no se aportan benchmarks post-cuantizacion.
- El modo thinking incrementa la longitud de las respuestas y el consumo de tokens, lo que afecta a la latencia.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la informacion disponible; como cualquier LLM de ~1B conviene validar salidas criticas.
- La ventana de 128.000 tokens es la maxima declarada, pero el rendimiento en contextos muy largos para un modelo de 1,17B no esta verificado.
- El soporte multilingue se declara en ocho idiomas, pero no hay datos de benchmark por idioma; el espanol puede tener calidad inferior al ingles.
- No se documenta soporte de vision ni audio.
- Las cuantizaciones iQuants (IQ4_NL, IQ4_XS, IQ3_M, etc.) se encuentran en un repositorio separado (`ggufvault/LFM2.5-1.2B-Thinking-i1-GGUF`).

## Enlaces

- Hugging Face (repo GGUF): https://huggingface.co/ggufvault/LFM2.5-1.2B-Thinking-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
- Linaje base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Base
- Repo alternativo de cuantizaciones iQuants: https://huggingface.co/ggufvault/LFM2.5-1.2B-Thinking-i1-GGUF
- Perfil del autor ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
