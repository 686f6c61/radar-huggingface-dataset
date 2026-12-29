# ggufvault/LFM2.5-350M-i1-GGUF

## Resumen
LFM2.5-350M-i1-GGUF es una version cuantizada del modelo LiquidAI/LFM2.5-350M, un modelo conversacional de 354 millones de parametros desarrollado por LiquidAI y cuantizado por ggufvault. Esta variante concreta distribuye pesos en formato GGUF con cuantizacion `IQ4_XS` y proteccion de tensores de salida/embedding en `Q8_0`, pensada para su ejecucion local en entornos de recursos limitados mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI.

El modelo base emplea la arquitectura `Lfm2ForCausalLM` y ofrece una ventana de contexto de hasta 128.000 tokens, con un tamano de repositorio de 0,2 GB. Resuelve tareas de generacion de texto, conversacion multi-turno y llamadas a herramientas con un perfil de recursos minimo, lo que lo hace relevante para despliegues en dispositivos edge, prototipado rapido y aplicaciones embebidas donde no cabe un modelo de mayor tamano.

La cuantizacion se ha calibrado mediante imatrix con un corpus hibrido orientado a chat, uso de herramientas, codigo y razonamiento paso a paso, y conserva la plantilla ChatML compatible con el formato conversacional Qwen. El repositorio tiene 0 descargas y 0 likes en el momento de redactar esta ficha, por lo que la adopcion publica de esta variante concreta es todavia nula.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm2ForCausalLM (transformer causal) |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | IQ4_XS (iMatrix, perfil i1-GGUF, con proteccion Q8_0 de tensores de salida/embedding); los K-Quants estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) se ofrecen en el repo ggufvault/LFM2.5-350M-GGUF |
| Idiomas soportados | ingles, arabe, chino, frances, aleman, japones, coreano, espanol |
| Licencia | other (licencia del modelo base LiquidAI/LFM2.5-350M) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo base es un transformer causal de 354 millones de parametros con la clase `Lfm2ForCausalLM`, disenado por LiquidAI para despliegue en edge. La model card del repo cuantizado no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset del modelo base, por lo que esos datos figuran como no disponibles.

La cuantizacion i1-GGUF aplica un perfil no lineal `IQ*` con proteccion de tensores de salida y embedding en `Q8_0`, calibrado con el corpus `bartowski_v6` de GGUFVault v6 Hybrid (chat, herramientas, codigo y chain-of-thought). Ese corpus combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Se conserva la plantilla conversacional ChatML compatible con Qwen con `--jinja`, y la model card indica que la plantilla es "thinking-ready", lo que sugiere soporte de razonamiento explicito, aunque no se detalla el mecanismo.

## Capacidades
- Generacion de texto conversacional multi-turno con ventana de 128.000 tokens.
- Seguimiento de instrucciones, evaluado en IFEval, IFBench y Multi-IF.
- Razonamiento matemático de tipo chain-of-thought (corpus de calibracion incluye GSM8K).
- Generacion de codigo (corpus de calibracion incluye Python Code Instructions).
- Soporte de tool calling y function calling con bloques `tool_call` y un formato ChatML especifico con seccion `# Tools`.
- Plantilla conversacional ChatML compatible con Qwen, lista para llama.cpp con `--jinja`.
- Soporte multilingue declarado para ocho idiomas (en, ar, zh, fr, de, ja, ko, es).
- Uso en entornos edge y locales mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Capacidad "thinking-ready" declarada en la model card (etiquetas think), aunque no se describe el mecanismo concreto.

## Casos de uso
- Asistente conversacional en dispositivos edge: el modelo ocupa unos 0,2 GB en cuantizacion IQ4_XS, cabe en Raspberry Pi, moviles y portatiles antiguos, y permite conversaciones multi-turno sin GPU dedicada.
- Enrutador de herramientas y function calling en pipelines de agentes: la cuantizacion se calibro con corpus que incluye tool calling, y la plantilla ChatML declara un formato de invocacion explicito (`# Tools` mas bloques `tool_call`), adecuado para llamadas a APIs en prototipos ligeros.
- Autocompletado y resumen en editores de codigo: con 354 M de parametros y soporte de ingles y espanol, sirve como autocompletado local o resumen rapido de ficheros en IDEs sin GPU.
- Chatbot multilingue de bajo coste: los ocho idiomas soportados permiten cubrir primeras interacciones en ingles, espanol, frances, aleman, chino, japones, coreano y arabe en una sola tarjeta grafica consumer.
- Generacion de respuestas FAQ en entornos sin conexion: al caber en CPU y en 0,2 GB, es valido para documentacion tecnica local y atencion al cliente interna con material propio.
- Prototipado rapido en LM Studio o Ollama: la disponibilidad directa en GGUF con plantilla jinja permite cargar el modelo en estas herramientas sin scripts de conversion, util para evaluar prompts antes de migrar a un modelo mayor.
- Generacion de codigo asistida en entornos educativos: los modelos de ~350 M se usan en tutoriales y entornos docentes por su bajo coste de inferencia; esta variante mantiene el tool calling y la cuantizacion economica.

## Benchmarks y rendimiento
Los benchmarks corresponden al modelo base pre-cuantizacion, copiados de la model card de LiquidAI/LFM2.5-350M. No se han publicado resultados especificos de esta cuantizacion IQ4_XS en la informacion disponible.

| Modelo | GPQA Diamond | MMLU-Pro | IFEval | IFBench | Multi-IF |
|---|---|---|---|---|---|
| LFM2.5-350M | 30,64 | 20,01 | 76,96 | 40,69 | 44,92 |
| LFM2-350M | 27,58 | 19,29 | 64,96 | 18,20 | 32,92 |
| Granite 4.0-H-350M | 22,32 | 13,14 | 61,27 | 17,22 | 28,70 |
| Granite 4.0-350M | 25,91 | 12,84 | 53,48 | 15,98 | 24,21 |
| Qwen3.5-0.8B (Instruct) | 27,41 | 37,42 | 59,94 | 22,87 | 41,68 |
| Qwen3.5-0.8B (Thinking) | 19,29 | no disponible | 32,93 | 22,00 | 26,44 |
| Gemma 3 1B IT | 23,89 | 14,04 | 63,49 | 20,33 | 44,25 |

| Modelo | CaseReportBench | BFCLv3 | BFCLv4 | tau2-Bench Telecom | tau2-Bench Retail |
|---|---|---|---|---|---|
| LFM2.5-350M | 32,45 | 44,11 | 21,86 | 18,86 | 17,84 |
| LFM2-350M | 11,67 | 22,95 | 12,29 | 10,82 | 5,56 |
| Granite 4.0-H-350M | 12,44 | 43,07 | 13,28 | 13,74 | 6,14 |
| Granite 4.0-350M | 0,84 | 39,58 | 13,73 | 2,92 | 6,14 |
| Qwen3.5-0.8B (Instruct) | 13,83 | 35,08 | 18,70 | 12,57 | 6,14 |
| Qwen3.5-0.8B (Thinking) | 0,39 | 39,64 | 25,39 | 14,33 | 7,02 |
| Gemma 3 1B IT | 2,28 | 16,61 | 7,17 | 9,36 | 6,43 |

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB con cuantizacion IQ4_XS (tamano del repositorio de 0,2 GB), por lo que cabe en cualquier GPU consumer moderna y en CPU.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM (RTX 2050, RTX 3050, RTX 4060, GTX 1650, integradas Apple Silicon, etc.). Tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta consumer con 2 GB de VRAM, y en dispositivos moviles, Raspberry Pi 4/5 y portatiles sin GPU dedicada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (todos ellos mencionados en la model card). Tambien es compatible con Hugging Face `transformers` para la version base, no para GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-350M-i1-GGUF (este) | 354 M | 128.000 | MMLU-Pro 20,01; IFEval 76,96; BFCLv3 44,11 | other | Hugging Face |
| LFM2-350M | 350 M aprox. | no disponible | MMLU-Pro 19,29; IFEval 64,96; BFCLv3 22,95 | other | Hugging Face |
| Granite 4.0-H-350M | 350 M aprox. | no disponible | MMLU-Pro 13,14; IFEval 61,27; BFCLv3 43,07 | no disponible | Hugging Face |
| Gemma 3 1B IT | 1 B aprox. | no disponible | MMLU-Pro 14,04; IFEval 63,49; BFCLv3 16,61 | Gemma Terms | Hugging Face |
| Qwen3.5-0.8B (Instruct) | 0,8 B aprox. | no disponible | MMLU-Pro 37,42; IFEval 59,94; BFCLv3 35,08 | no disponible | Hugging Face |

## Limitaciones y advertencias
- Al tratarse de una cuantizacion IQ4_XS, la calidad puede degradarse frente al modelo base en tareas sensibles a la precision, especialmente matematicas y codigo.
- El modelo base tiene 354 M de parametros; los benchmarks reflejan un nivel modesto en tareas de razonamiento (GPQA Diamond 30,64 y MMLU-Pro 20,01), insuficiente para tareas de razonamiento avanzado por si solo.
- Riesgo de alucinacion elevado en un modelo de este tamano; no se recomienda su uso para tareas factuales sin verificacion.
- La licencia es `other`; hay que revisar los terminos de LiquidAI/LFM2.5-350M antes de uso comercial, ya que no se detallan restricciones en la model card del repo cuantizado.
- El soporte multilingue declarado no garantiza calidad homogenea en los ocho idiomas; los benchmarks publicados son en ingles.
- Las evaluaciones corresponden al modelo base, no a esta cuantizacion concreta; el repo no aporta pruebas de que IQ4_XS mantenga los resultados.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de estabilidad ni soporte de terceros.
- La plantilla declara compatibilidad `thinking-ready` con etiquetas think, pero no se documenta el comportamiento esperado del modo de razonamiento en la model card.
- La cuantizacion IQ4_XS no es compatible con todas las versiones antiguas de llama.cpp; se recomienda una version reciente con soporte iMatrix.

## Enlaces
- Repo cuantizado en Hugging Face: https://huggingface.co/ggufvault/LFM2.5-350M-i1-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Linea base upstream: https://huggingface.co/LiquidAI/LFM2.5-350M-Base
- Perfil del cuantizador ggufvault: https://huggingface.co/ggufvault
- Variante K-Quants estandar: https://huggingface.co/ggufvault/LFM2.5-350M-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Corpus de calibracion bartowski_v6 (BV6 Hybrid): no disponible como enlace directo en la informacion proporcionada.
