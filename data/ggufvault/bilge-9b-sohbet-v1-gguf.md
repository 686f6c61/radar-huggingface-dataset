# ggufvault/Bilge-9B-Sohbet-v1-GGUF

## Resumen

Bilge-9B-Sohbet-v1-GGUF es la version cuantizada en formato GGUF del modelo conversacional turco Bilge-9B-Sohbet-v1, publicado por el usuario ggufvault. El modelo original procede de samet1192 y su linaje se remonta a BILGEM-AI/Bilge-9B-base. Se trata de un modelo de 9.031 millones de parametros con arquitectura Qwen3ForCausalLM, ajustado mediante SFT para conversacion en turco, y cuantizado con llama.cpp en cuatro variantes K-quant estaticas (Q8_0, Q6_K, Q5_K_M y Q4_K_M).

Su relevancia es practica: ofrece un modelo de chat turco de 9B con etiquetas think, soporte de tool calling configurable mediante plantilla Jinja y una ventana de contexto de 40.960 tokens, todo empaquetado en ficheros GGUF listos para ejecutarse en local con llama.cpp, Ollama, LM Studio, Jan o Open WebUI. El repo ocupa 30,1 GB e incluye ficheros desde 5,97 GB (Q4_K_M) hasta 9,60 GB (Q8_0), lo que permite desplegarlo en GPU de consumo o incluso equipos con CPU y RAM suficiente.

La licencia Apache 2.0 facilita el uso comercial, siempre que se respeten los avisos de atribucion habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 9.031.693.312 (9,03B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants estaticos, ~4,85 bpw en Q4_K_M) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado desde bfloat16); plantilla ChatML embebida en `tokenizer.chat_template` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3 (`Qwen3ForCausalLM`) con 9.031.693.312 parametros. No es un MoE: todos los parametros estan activos en cada paso. La ventana de contexto es de 40.960 tokens, lo que permite conversaciones multi-turno extensas y prompts con documentos largos.

El ajuste fino del modelo base (BILGEM-AI/Bilge-9B-base -> samet1192/Bilge-9B-Sohbet-v1) emplea dos dataset de chat SFT en turco: `serhatkagans/turkish-chat-sft-v4` y `MarulAI/Marul-SFT-TR`. La plantilla de chat es ChatML, con stop/EOS `<|im_end|>` y `<|im_start|>`, y la model card indica compatibilidad con `--jinja` para el modo tool calling. Los defaults de generacion en `generation_config.json` son `temperature=0.6`, `top_p=0.9`, `top_k=40` y `repetition_penalty=1.0`.

La cuantizacion se realizo con llama.cpp usando corpus de calibracion `bartowski_v6` (GGUFVault v6 Hybrid: chat, tool, codigo y chain-of-thought), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40 --chunk 512` (unos 20.480 tokens de calibracion). El modelo original soporta modo de pensamiento mediante etiquetas think, segun se desprende de los tags y del corpus de calibracion con CoT.

## Capacidades

- Generacion de texto conversacional en turco, con plantilla ChatML multi-turno.
- Razonamiento con modo de pensamiento (etiquetas think heredadas del modelo base).
- Tool calling / function calling mediante bloque `<tool_call>` con JSON, activable con plantilla Jinja (`--jinja`).
- Razonamiento de varios pasos y uso basico como agente dentro de flujos con herramientas.
- Generacion de codigo y resolucion de problemas matematicos: la calibracion incluye OpenHermes, GSM8K y Python code instructions, lo que sugiere capacidad para codigo y matematicas, aunque no hay benchmark publicado.
- Contexto largo de 40.960 tokens, adecuado para conversaciones extensas o documentos turcos largos.
- Ejecucion 100% en local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Atencion al cliente en turco: el modelo gestiona conversaciones multi-turno con hasta 40.960 tokens de contexto, suficiente para historiales largos y politicas de empresa dentro del prompt de sistema.
- Chatbot de soporte on-premise: al caber en una RTX 4090 o incluso en 16 GB de RAM con Q4_K_M, permite desplegar un asistente turco sin enviar datos a la nube.
- Automatizacion interna con tool calling: la plantilla ChatML con `<tool_call>` permite conectar el modelo a APIs internas (consultas a bases de datos, ticketing) en flujos de agente multi-paso.
- Generacion asistida de codigo con comentarios en turco: el ajuste SFT y la mezcla de calibracion con codigo Python permiten completar fragmentos y explicar errores en turco.
- Resumen y analisis de documentos turcos largos: gracias a la ventana de 40.960 tokens puede ingerir contratos, informes o transcripciones completas en una sola pasada.
- Educacion y tutoria automatizada en turco: el modo think (etiquetas think) y los datos GSM8K permiten plantear problemas matematicos con explicaciones paso a paso.
- Integracion en IDEs y editores locales con LM Studio o Ollama: gracias al chat template embebido y a los cuantizados K-quant, se puede usar como asistente de escritura offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo detalla la receta de cuantizacion y calibracion, sin cifras de MMLU, HumanEval, GSM8K ni evaluaciones comparativas.

## Requisitos de hardware

- VRAM/RAM estimada por cuantizacion (segun la tabla del repositorio):
  - Q8_0: 9,60 GB de fichero, ~11,7 GB minimos de RAM/VRAM.
  - Q6_K: 7,70 GB de fichero, ~9,4 GB minimos.
  - Q5_K_M: 6,81 GB de fichero, ~8,3 GB minimos.
  - Q4_K_M: 5,97 GB de fichero, ~7,3 GB minimos (opcion recomendada).
- GPU consumer: cabe con holgura en RTX 4090 (24 GB) en cualquier cuantizacion; en RTX 4080/4070 Ti (16 GB) funciona Q8_0 y las demas variantes; en GPUs de 12 GB (RTX 3060 12 GB, RTX 4070) funciona Q4_K_M y Q5_K_M con offload parcial de capas.
- GPU profesional: A100, H100, L40S y similares ejecutan el modelo con margen amplio y sin offload.
- Despliegue: llama.cpp (`llama-server`), Ollama, LM Studio, Jan, Open WebUI; el repo incluye tambien la plantilla Jinja para `--jinja`.
- Latencia y throughput: no disponible; la model card no incluye mediciones. A modo orientativo no verificado, un 9B en Q4_K_M sobre RTX 4090 suele superar ampliamente los 30 tokens/s, pero el autor no publica cifras.

## Comparativa con modelos similares

No hay datos comparativos publicados en la informacion disponible. Los modelos comparables de la misma categoria serian otros 9B de la familia Qwen3 y modelos de chat en turco, pero no se dispone de resultados de benchmark del autor para contrastar.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento comparado |
|---|---|---|---|---|---|
| Bilge-9B-Sohbet-v1-GGUF | 9,03B | 40.960 | Apache 2.0 | HF (ggufvault) | no disponible |
| Qwen3-8B (referencia) | ~8B | 32.768–131.072 | Apache 2.0 | HF | no disponible en esta ficha |
| Otros chat turcos 7–9B | — | — | — | HF | no disponible |

## Limitaciones y advertencias

- Modelo afinado exclusivamente en turco: su rendimiento en castellano u otros idiomas no esta documentado y, previsiblemente, sera debil.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones publicas que reporten tasas de fidelidad.
- Sesgos conocidos: no disponible; los dataset SFT turcos pueden introducir sesgos culturales y estilisticos no documentados.
- La cuantizacion K-quant introduce degradacion gradual; la model card recomienda Q4_K_M como equilibrio y Q6_K/Q8_0 si hay memoria.
- La etiqueta `llama.cpp` requiere usar la plantilla Jinja embebida para que tool calling y modo think funcionen correctamente; sin `--jinja` el formato de las llamadas a herramientas puede no parsearse.
- Licencia Apache 2.0: permite uso comercial, pero conviene mantener el aviso de atribucion original del modelo base y del cuantizador.
- Aunque el repo ocupa 30,1 GB y ofrece cuatro cuantizaciones, solo es necesario descargar un fichero; si los pesos estan particionados en shards `00001-of-0000N.gguf` hay que descargar todos y pasar el shard 1 al runtime.

## Enlaces

- Hugging Face del GGUF: https://huggingface.co/ggufvault/Bilge-9B-Sohbet-v1-GGUF
- Modelo base (SFT): https://huggingface.co/samet1192/Bilge-9B-Sohbet-v1
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Dataset SFT turco 1: https://huggingface.co/datasets/serhatkagans/turkish-chat-sft-v4
- Dataset SFT turco 2: https://huggingface.co/datasets/MarulAI/Marul-SFT-TR
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del cuantizador: https://huggingface.co/ggufvault
