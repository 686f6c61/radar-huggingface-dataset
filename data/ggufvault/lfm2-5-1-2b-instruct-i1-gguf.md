# ggufvault/LFM2.5-1.2B-Instruct-i1-GGUF

## Resumen

LFM2.5-1.2B-Instruct-i1-GGUF es la version cuantizada en formato GGUF del modelo instructivo LFM2.5-1.2B-Instruct de LiquidAI, publicada por el usuario ggufvault. El modelo original es un transformer causal de 1,17 mil millones de parametros (`Lfm2ForCausalLM`) disenado para despliegue en el borde (edge) con una ventana de contexto maxima de 128.000 tokens, segun los metadatos de la model card.

Esta edicion concreta aplica cuantizacion no lineal de tipo `IQ*` (IQ4_NL, IQ4_XS, IQ3_M) generada con llama.cpp e imatrix, con proteccion de los tensores de embedding y salida en Q8_0, calibrada sobre el corpus `bartowski_v6` (mezcla de chat multi-turno, tool calling, codigo y razonamiento). El repo ocupa 2,0 GB e incluye plantilla ChatML lista para usar con `--jinja`, pensada para ejecutarse en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

Su relevancia ahora es que ofrece un modelo instructivo pequeno con tool calling y contexto muy largo ejecutable en hardware de consumo, con cifras de referencia del modelo base competitivas frente a Qwen3-1.7B, Granite 4.0-1B, Llama 3.2 1B y Gemma 3 1B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Lfm2ForCausalLM` (transformer causal) |
| Parametros totales | 1.170.340.608 (~1,17 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128.000 tokens (125K segun la model card) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (metodo imatrix/i1-GGUF) |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | other |
| Formato de pesos | GGUF (plantilla Jinja ChatML embebida) |

## Arquitectura y entrenamiento

La arquitectura es `Lfm2ForCausalLM`, un modelo causal de tipo transformer clasico segun la nomenclatura del autor, con 1,17B de parametros y ventana de contexto de hasta 128.000 tokens. La plantilla de chat es ChatML (descrita como "Qwen / Thinking-Ready"), con tokens de parada `<|im_end|>` y `<|im_start|>`, y soporte explicito de tool calling mediante bloques `<tools>` y `<tool_call>`. La model card no detalla la composicion del dataset de preentrenamiento ni la existencia de RLHF o DPO; unicamente indica los datos de calibracion de la cuantizacion.

La cuantizacion se realizo con llama.cpp e imatrix sobre un corpus estratificado `bartowski_v6` (chat y tool calling multi-turno, `openai/gsm8k` para matematicas con cadena de razonamiento y `iamtarun/python_code_instructions_18k_alpaca` para codigo), con proteccion de tensores clave (`sota_protect`, tensor de embedding y de salida en Q8_0). Los K-quants estaticos (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) se publican en un repositorio separado de ggufvault.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 128.000 tokens.
- Razonamiento y resolucion de problemas matematicos (el corpus de calibracion incluye GSM8K con cadena de razonamiento).
- Generacion y edicion de codigo (incluido en el corpus de calibracion).
- Tool calling / function calling estructurado, con formato JSON dentro de `<tool_call>`.
- Flujos de agentes y razonamiento multi-paso, indicado por la compatibilidad del formato de prompt con tool calling.
- Capacidades multilingues: ingles, arabe, chino, frances, aleman, japones, coreano y espanol.
- Modo "thinking-ready" en el formato de chat (segunda etiqueta de la plantilla que permite conservar razonamiento previo via parametros `preserve_thinking` / `keep_past_thinking`).
- Ejecucion local en entornos de inferencia compatibles con llama.cpp (Ollama, LM Studio, Jan, Open WebUI).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno y recordar historial extenso gracias a sus 128.000 tokens de contexto, sin reentrenamiento.
- Funcion intermedia en agentes basados en LLM: la plantilla embebida admite function calling en JSON, por lo que el modelo puede decidir que herramienta invocar en pipelines de automatizacion de procesos.
- Asistencia a programadores en local: generacion de fragmentos de codigo y explicacion en el editor (VS Code con extension de Ollama o LM Studio), sin enviar codigo a la nube.
- Procesamiento de documentos muy largos: resumenes, extraccion de datos y preguntas sobre contratos, actas o incidencias de hasta 128K tokens en una sola pasada.
- Chatbot multilingue: responde en los ocho idiomas soportados (incluido espanol) para soporte en entornos con equipos o clientes internacionales.
- Motor de inferencia en dispositivos edge: su tamano (~1,17B y 2 GB para la familia de cuantizaciones) permite ejecucion en portatiles, mini-PC o MAC con GPU integrada.
- Razonamiento asistido en tareas matematicas basicas: puede usarse en tutores educativos o validaciones escolares (no apto como calculadora fiable por el riesgo de alucinacion).
- Backend en herramientas RAG ligeras: combinado con un buscador de documentos largos, puede procesar varios fragmentos recuperados en el mismo contexto.

## Benchmarks y rendimiento

Cifras cedidas por el autor del modelo base, previas a la cuantizacion; el repo no reporta cifras tras la cuantizacion:

| Modelo | GPQA | MMLU-Pro | IFEval | IFBench | Multi-IF | AIME25 | BFCLv3 |
|---|---:|---:|---:|---:|---:|---:|---:|
| LFM2.5-1.2B-Instruct | 38,89 | 44,35 | 86,23 | 47,33 | 60,98 | 14,00 | 49,12 |
| Qwen3-1.7B (instruct) | 34,85 | 42,91 | 73,68 | 21,33 | 56,48 | 9,33 | 46,30 |
| Granite 4.0-1B | 24,24 | 33,53 | 79,61 | 21,00 | 43,65 | 3,33 | 52,43 |
| Llama 3.2 1B Instruct | 16,57 | 20,80 | 52,37 | 15,93 | 30,16 | 0,33 | 21,44 |
| Gemma 3 1B IT | 24,24 | 14,04 | 63,25 | 20,47 | 44,31 | 1,00 | 16,64 |

No se han publicado resultados de benchmarks especificos para las cuantizaciones IQ4_NL, IQ4_XS o IQ3_M en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo completo ocupa 2,0 GB, por lo que cada fichero cuantizado deberia situarse en el rango aproximado de 0,6-1,0 GB (IQ3_M en el extremo inferior, IQ4_XS/IQ4_NL cerca del superior), dependiendo de la variante.
- Cabe en cualquier GPU de consumo moderna con 4 GB o mas; tambien en CPU con 8-16 GB de RAM al usar llama.cpp con offload parcial.
- GPU recomendadas: cualquier GPU NVIDIA/AMD con >=4 GB para cuantizaciones IQ4, >=6 GB para contexto largo o batch grande. No se recomienda hardware de datacenter (A100/H100) por el tamano del modelo.
- Opciones de despliegue soportadas: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, `--jinja` para la plantilla de chat. La model card no menciona vLLM ni TGI como destinos oficiales de esta cuantizacion.
- Latencia y throughput: no disponibles; no se reportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| **LFM2.5-1.2B-Instruct (esta edicion)** | 1,17 B | 128K | other | GGUF en ggufvault; original en LiquidAI | Contexto muy largo, multilingue (8 idiomas), tool calling |
| Qwen3-1.7B-Instruct | 1,7 B | no disponible en la info | no disponible | GGUF en multiples repos | Mencionado en la tabla de benchmarks |
| Granite 4.0-1B | 1 B | no disponible en la info | no disponible | GGUF en multiples repos | Buen BFCLv3 pero inferior a LFM en GPQA/MMLU-Pro |
| Llama 3.2 1B Instruct | 1 B | no disponible en la info | no disponible | GGUF en multiples repos | Peor en la tabla comparativa |
| Gemma 3 1B IT | 1 B | no disponible en la info | no disponible | GGUF en multiples repos | Peor em MMLU-Pro y BFCLv3 |

## Limitaciones y advertencias

- Sesgos: no se detallan en la model card; cualquier modelo de 1B hereda sesgos de sus datos de entrenamiento. Se recomienda evaluacion propia en aplicaciones sensibles.
- Riesgo de alucinacion: alto dado el tamano (1B), especialmente en tareas factuales o de razonamiento matematico prolongado (AIME25 = 14,00).
- Idiomas: los ocho idiomas listados (en, ar, zh, fr, de, ja, ko, es) pueden presentar calidad desigual; la model card no reporta metricas por idioma.
- Contexto largo: la ventana de 128K tokens es util teoricamente, pero los modelos pequenos tienden a degradar la atencion en posiciones lejanas; no se han publicado evaluaciones especificas ("needle in a haystack") para este modelo en la informacion disponible.
- Licencia `other`: no queda claro el termino comercial exacto; hay que revisar la licencia original de LiquidAI antes de uso en produccion.
- Cuantizacion IQ3_M puede degradar sensiblemente tareas de tool calling (BFCLv3 49,12 en el modelo base) frente a Q4 o Q8; validar con evals propias si el caso de uso depende de function calling.
- La plantilla ChatML usa tokens `<|im_start|>` / `<|im_end|>`: si el cliente no respeta la plantilla Jinja embebida, la calidad de salida baja drasticamente.
- Este repo es una cuantizacion de terceros (ggufvault) no oficial de LiquidAI; para uso en produccion se recomienda validar la variante y fijar version/hash.
- El modelo no es multimodal (texto unicamente segun el pipeline y los archivos indicados); no asumir vision o audio.
- Repo reciente (creado el 2026-12-23): ecosistema y pruebas de la comunidad aun limitados (0 likes, ~1067 descargas en la informacion disponible).

## Enlaces

- Repositorio HF de esta cuantizacion: https://huggingface.co/ggufvault/LFM2.5-1.2B-Instruct-i1-GGUF
- Modelo base instruct: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Modelo base preentrenado: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Base
- Cuantizaciones K-quants alternativas: https://huggingface.co/ggufvault/LFM2.5-1.2B-Instruct-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
