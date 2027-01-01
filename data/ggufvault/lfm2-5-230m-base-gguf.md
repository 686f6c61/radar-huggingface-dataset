# ggufvault/LFM2.5-230M-Base-GGUF

## Resumen

LFM2.5-230M-Base-GGUF es la version cuantizada en formato GGUF del modelo LiquidAI/LFM2.5-230M-Base, un modelo de lenguaje de 229,7 millones de parametros disenado por LiquidAI para despliegue en el borde (edge). Esta ficha concreta ha sido generada por ggufvault mediante conversion estatica K-Quant con llama.cpp, y ofrece los ficheros Q8_0, Q6_K, Q5_K_M y Q4_K_M listos para ejecutarse en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo usa la arquitectura `Lfm2ForCausalLM` (familia LFM2, disenada por LiquidAI para inferencia eficiente en dispositivos) y soporta una ventana de contexto maxima de 128.000 tokens, una cifra notable para un modelo de este tamano, lo que lo hace relevante para tareas de contexto largo en entornos con recursos muy limitados. Incluye plantilla de chat ChatML (Qwen / thinking-ready) con soporte de tool calling y ocho idiomas: ingles, arabe, chino, frances, aleman, japones, coreano y espanol.

La relevancia actual radica en que permite ejecutar un LLM conversacional de contexto muy amplio en hardware de consumo o incluso en dispositivos perifericos, con cuantizaciones que reducen el peso a unos pocos cientos de MB y con compatibilidad directa con el ecosistema llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm2ForCausalLM (transformer causal de la familia LFM2) |
| Parametros totales | 229.693.184 (~230M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); iQuants IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | Ingles, arabe, chino, frances, aleman, japones, coreano y espanol |
| Licencia | other (heredada de LiquidAI/LFM2.5-230M-Base) |
| Formato de pesos | GGUF (conversion desde el modelo base en safetensors/transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `Lfm2ForCausalLM` de la familia LFM2 de LiquidAI. Se trata de un transformer causal decoder-only de ~230M de parametros con una ventana de contexto de 128.000 tokens. La model card de esta ficha es la de la cuantizacion de ggufvault; no se detallan en la informacion disponible datos del entrenamiento original (numero de tokens, composicion del dataset, si hubo RLHF/DPO o innovaciones como atencion lineal o decodificacion especulativa), por lo que esos aspectos quedan como "no disponible".

Lo que si documenta la model card es el corpus de calibracion usado para la cuantizacion K-Quant: GGUFVault v6 Hybrid (chat + tool + codigo + CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla estratificada busca preservar el rendimiento en conversacion multiturno, function/tool calling, razonamiento matematico (CoT) y fragmentos de codigo tras la cuantizacion. La cuantizacion se realiza con llama.cpp en modo estatico K-Quant.

## Capacidades

- Generacion de texto conversacional multiturno con plantilla ChatML (Qwen / thinking-ready).
- Razonamiento matemático en cadena de pensamiento (la calibracion incluye GSM8K, lo que sugiere soporte de CoT).
- Generacion y finalizacion de codigo (corpus de calibracion con instrucciones de codigo Python).
- Soporte de tool calling / function calling mediante etiquetas `<tool_call>` y la plantilla Jinja2 embebida en `tokenizer.chat_template` (admite `--jinja`).
- Capacidad de agente y razonamiento multi-paso mediante bloques de tool call con `tool_call_start`/`tool_call_end`.
- Soporte multilingue en ocho idiomas (en, ar, zh, fr, de, ja, ko, es).
- Compatibilidad con runtime de llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Modo thinking-ready heredado de la plantilla ChatML (`preserve_thinking` en la plantilla Jinja2).
- No se indica soporte de vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente en dispositivos: el modelo puede gestionar conversaciones multiturno con hasta 128.000 tokens de contexto, lo que permite incluir historial amplio y documentacion del cliente en dispositivos con recursos limitados.
- Asistente local en portatiles y moviles: al pesar unos pocos cientos de MB en Q4_K_M o Q5_K_M, puede ejecutarse via Ollama o llama.cpp sin GPU dedicada, ofreciendo generacion de texto offline.
- Automatizacion con tool calling: la plantilla ChatML admite function calling con bloque `<tool_call>`, idoneo para pipelines de agentes que invoquen APIs y herramientas internas.
- Generacion de codigo en editor local: integrado en extensiones tipo Continue o similares que usan llama.cpp, para autocompletado y explicacion de fragmentos (la calibracion incluye instrucciones de codigo Python).
- Razonamiento matematico guiado: con el formato CoT y calibracion con GSM8K, util en cuadernos de estudio o herramientas educativas que descomponen problemas paso a paso.
- Resumen y Q&A de documentos largos: los 128.000 tokens de contexto permiten cargar informes o contratos extensos y responder preguntas sobre ellos, aunque con las limitaciones propias de un modelo de 230M.
- Prototipado rapido de asistentes multilingues: los ocho idiomas soportados facilitan experimentos de bajo coste en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta el corpus de calibracion y el metodo de cuantizacion; no incluye cifras de MMLU, HumanEval, GSM8K u otras.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantizacion): Q8_0 ~0,24 GB de pesos mas overhead; Q6_K ~0,18 GB; Q5_K_M ~0,15 GB; Q4_K_M ~0,12 GB. La model card indica un tamano de repositorio de 0,8 GB para todas las variantes juntas.
- GPU recomendadas: al ser un modelo de 230M, no requiere GPU dedicada; con contexto reducido cabe incluso en CPU. En GPU, cualquier RTX 30/40, A10, T4 o similar sobra; con 128K de contexto completo, la memoria de cache KV escala y se recomienda una GPU con al menos 16-24 GB (RTX 4090, A10, L4) si se usa contexto maximo.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo moderna y tambien en CPU o en SoC con aceleracion (Apple Silicon, Snapdragon con llama.cpp).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, asi como servidores compatibles con el endpoint de Hugging Face (`endpoints_compatible`).
- Latencia y throughput: no disponibles en la informacion proporcionada; la cuantizacion Q4_K_M y los 230M de parametros sugieren velocidad muy alta en CPU y en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/Despliegue | Comentarios |
|---|---|---|---|---|---|
| LFM2.5-230M-Base (GGUF, esta ficha) | 230M | 128.000 | other | GGUF (llama.cpp/Ollama/LM Studio) | Cuantizado por ggufvault, 8 idiomas |
| LFM2.5-230M-Base (original, LiquidAI) | 230M | 128.000 | other | Transformers / safetensors | Modelo base sin cuantizar |
| LFM2.5-230M-Base-i1-GGUF (ggufvault) | 230M | 128.000 | other | GGUF (iQuants IQ4_NL, IQ4_XS, IQ3_M) | Variante con cuantizacion ponderada iMatrix iQuant |
| Llama 3.2 1B Instruct | 1.200M | 128.000 | Llama 3.2 Community | GGUF, safetensors | Mas grande; interseccion en tareas de borde, licencia estricta |

Nota: no se dispone de datos de benchmarks para comparar empíricamente esta ficha con los modelos de la tabla; la comparativa se basa solo en parametros, contexto y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; conviene asumir el sesgo tipico de modelos entrenados mayoritariamente con datos web.
- Riesgo de alucinacion: inherente a un modelo de 230M; su capacidad real de razonamiento y factualidad sera baja en comparacion con modelos de miles de millones de parametros.
- Limitaciones de contexto: aunque el maximo es 128.000 tokens, el rendimiento efectivo con contextos muy largos en un modelo de 230M puede degradarse; no hay evaluaciones publicadas.
- Limitaciones de idioma: los ocho idiomas estan listados por la model card, pero no se documenta la calidad relativa por idioma (el ingles suele dominar). El espanol esta listado, sin metrica de calidad.
- Restriccion de licencia: la licencia es "other", heredada de LiquidAI/LFM2.5-230M-Base. Es imprescindible consultar los terminos de la licencia del modelo base antes de uso comercial, ya que no se detallan en esta ficha.
- Modelo base vs. Instruct: esta ficha corresponde al modelo BASE de LiquidAI; la plantilla ChatML se copia del modelo base y es "thinking-ready" y "conversational" segun los tags, pero no se garantiza que el modelo base haya sido ajustado instruccionalmente, por lo que puede requerir fine-tuning o prompts cuidadosos para uso conversacional.
- Caveat de produccion: la calibracion de cuantizacion se realizo con K-Quants estaticos, lo que puede introducir degradaciones mayores en tareas de codigo o matematicas que no esten representadas en el corpus; validar antes de desplegar.
- El contenido de la model card procede del autor (ggufvault) y describe la cuantizacion, no el entrenamiento del modelo base.

## Enlaces

- Repositorio GGUF (esta ficha): https://huggingface.co/ggufvault/LFM2.5-230M-Base-GGUF
- Modelo base original: https://huggingface.co/LiquidAI/LFM2.5-230M-Base
- Variante iQuants: https://huggingface.co/ggufvault/LFM2.5-230M-Base-i1-GGUF
- Autor de la cuantizacion: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
- Jan: https://jan.ai
- Open WebUI: https://github.com/open-webui/open-webui
