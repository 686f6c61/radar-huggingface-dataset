# ggufvault/LFM2.5-1.2B-Instruct-GGUF

## Resumen
LFM2.5-1.2B-Instruct-GGUF es la version cuantizada en formato GGUF del modelo LFM2.5-1.2B-Instruct de LiquidAI, publicada por el usuario ggufvault. Se trata de un modelo de generacion de texto de 1.170.340.608 parametros (1,17B) con arquitectura Lfm2ForCausalLM, pensado para despliegue en el borde (edge) y ejecucion local en CPU/GPU de consumo mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI.

El modelo original de LiquidAI esta orientado a conversacion, instrucciones y uso de herramientas, con una ventana de contexto de 128.000 tokens y soporte para ocho idiomas (ingles, arabe, chino, frances, aleman, japones, coreano y espanol). Esta version GGUF conserva la plantilla de chat ChatML de Qwen con soporte de etiquetas think, lo que facilita su integracion en entornos de inferencia locales sin requerir el stack completo de transformers.

Su relevancia actual radica en que ofrece un modelo pequeno (1,17B) con contexto muy largo (125K-128K) y capacidades de tool calling, cuantizado en Q8_0, Q6_K, Q5_K_M y Q4_K_M para reducir el consumo de memoria y permitir ejecucion en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm2ForCausalLM (transformer causal) |
| Parametros totales | 1.170.340.608 (1,17B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (125K segun badge) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); IQ4_NL, IQ4_XS, IQ3_M disponibles en repo separado i1-GGUF |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | other |
| Formato de pesos | GGUF (cuantizado con llama.cpp) |

## Arquitectura y entrenamiento
El modelo base es LiquidAI/LFM2.5-1.2B-Instruct, derivado de LiquidAI/LFM2.5-1.2B-Base, con arquitectura Lfm2ForCausalLM. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO.

La cuantizacion GGUF se realizo mediante conversion estatica K-Quant con llama.cpp. El corpus de calibracion empleado es bartowski_v6 (GGUFVault v6 Hybrid, que combina chat, tool calling, codigo y chain-of-thought), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. La plantilla de chat ChatML (Qwen / Thinking-Ready) se copia del modelo original, con 5.486 caracteres y compatible con `--jinja`.

## Capacidades
- Generacion de texto conversacional multi-turno.
- Razonamiento y resolucion de problemas matematicos (evaluado en AIME25 y GSM8K en el corpus de calibracion).
- Generacion de codigo (evaluado en BFCLv3 y con datos de codigo Python en la calibracion).
- Soporte de tool calling / function calling mediante formato `<tool_call>` y bloque `<tools>` en el prompt.
- Capacidades de agentes y razonamiento multi-paso (BFCLv3).
- Multilingue en ocho idiomas: ingles, arabe, chino, frances, aleman, japones, coreano y espanol.
- Modo thinking mediante etiquetas think en la plantilla ChatML (Thinking-Ready).
- Seguimiento de instrucciones (IFEval, IFBench, Multi-IF).

## Casos de uso
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 128.000 tokens) gracias a su ventana de contexto, lo que permite mantener el historial completo de una sesion sin truncar.
- Asistente local en el borde: al ser un modelo de 1,17B cuantizado en Q4_K_M o Q5_K_M, puede ejecutarse en portatiles o dispositivos con poca VRAM mediante Ollama o llama.cpp, ofreciendo un asistente privado sin conexion.
- Generacion de codigo en pipelines locales: soporta tool calling y puede integrarse en flujos de CI/CD o editores (LM Studio, Jan) para autocompletado, explicacion de codigo o generacion de snippets Python.
- Agentes con function calling: el formato de prompt con `<tools>` y `<tool_call>` permite construir agentes que invocan APIs externas, adecuado para automatizacion de tareas con multiples pasos.
- Procesamiento de documentos largos: con 128K de contexto, el modelo puede resumir o responder preguntas sobre documentos extensos en cualquiera de los ocho idiomas soportados.
- Traduccion y asistencia multilingue: al cubrir en, ar, zh, fr, de, ja, ko y es, es util para tareas de traduccion o atencion en varios idiomas en un mismo despliegue.
- Razonamiento matematico asistido: aunque con rendimiento moderado (AIME25 14,00), puede emplearse en explicaciones paso a paso y resolucion de problemas de nivel escolar con chain-of-thought.

## Benchmarks y rendimiento
Los datos proceden del modelo base LiquidAI/LFM2.5-1.2B-Instruct (cifras previas a la cuantizacion):

| Modelo | GPQA | MMLU-Pro | IFEval | IFBench | Multi-IF | AIME25 | BFCLv3 |
|---|---|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct | 38,89 | 44,35 | 86,23 | 47,33 | 60,98 | 14,00 | 49,12 |
| Qwen3-1.7B (instruct) | 34,85 | 42,91 | 73,68 | 21,33 | 56,48 | 9,33 | 46,30 |
| Granite 4.0-1B | 24,24 | 33,53 | 79,61 | 21,00 | 43,65 | 3,33 | 52,43 |
| Llama 3.2 1B Instruct | 16,57 | 20,80 | 52,37 | 15,93 | 30,16 | 0,33 | 21,44 |
| Gemma 3 1B IT | 24,24 | 14,04 | 63,25 | 20,47 | 44,31 | 1,00 | 16,64 |

No se han publicado resultados de benchmarks especificos para la version cuantizada GGUF en la informacion disponible; las cifras anteriores corresponden al modelo base sin cuantizar.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1,3 GB en Q8_0, 1,0 GB en Q6_K, 0,85 GB en Q5_K_M y 0,75 GB en Q4_K_M (estimacion basada en 1,17B parametros; no confirmada en la informacion proporcionada).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (RTX 3060, RTX 4060, GTX 1660, etc.); tambien ejecutable en CPU mediante llama.cpp.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna y en muchos dispositivos integrados.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. El repo incluye plantilla Jinja2 compatible con `--jinja`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Rendimiento destacado |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct-GGUF | 1,17B | 128.000 | other | Si (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | IFEval 86,23; MMLU-Pro 44,35 |
| Qwen3-1.7B (instruct) | 1,7B | no disponible | no disponible | no disponible | IFEval 73,68; MMLU-Pro 42,91 |
| Granite 4.0-1B | 1B | no disponible | no disponible | no disponible | BFCLv3 52,43; IFEval 79,61 |
| Llama 3.2 1B Instruct | 1B | no disponible | no disponible | no disponible | IFEval 52,37; MMLU-Pro 20,80 |
| Gemma 3 1B IT | 1B | no disponible | no disponible | no disponible | IFEval 63,25; MMLU-Pro 14,04 |

La comparativa se limita a los datos de benchmarks presentes en la model card; no se dispone de informacion sobre contexto, licencia ni disponibilidad GGUF de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: propio de modelos de 1,17B; el rendimiento en AIME25 (14,00) y GPQA (38,89) indica capacidad de razonamiento limitada en tareas complejas.
- Limitaciones de contexto o idioma: aunque declara 128.000 tokens de contexto, el rendimiento efectivo en contextos muy largos no esta verificado en la informacion disponible. El soporte multilingue se limita a los ocho idiomas listados.
- Restricciones de licencia: la licencia es "other"; no se especifican en la informacion proporcionada los terminos exactos para uso comercial, por lo que debe consultarse la licencia del modelo base LiquidAI/LFM2.5-1.2B-Instruct antes de desplegarlo en produccion.
- Caveats para produccion: las cifras de benchmarks corresponden al modelo sin cuantizar; la cuantizacion puede degradar ligeramente el rendimiento. El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que no permite validar su uso comunitario.
- La plantilla de chat incluye etiquetas think; en despliegues con llama.cpp conviene usar `--jinja` para respetar el formato correcto.

## Enlaces
- Repositorio Hugging Face (GGUF): https://huggingface.co/ggufvault/LFM2.5-1.2B-Instruct-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Modelo base upstream: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Base
- Repositorio i1-GGUF (iQuants): https://huggingface.co/ggufvault/LFM2.5-1.2B-Instruct-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
