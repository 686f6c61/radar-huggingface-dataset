# ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-GGUF

## Resumen

Qwen2.5-7B-Instruct-abliterated-v2-GGUF es una version cuantizada en formato GGUF del modelo huihui-ai/Qwen2.5-7B-Instruct-abliterated-v2, que a su vez deriva del Qwen2.5-7B-Instruct de Alibaba Cloud. El repositorio lo publica ggufvault y su proposito es ofrecer el modelo en cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) listas para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI sin necesidad de GPU de gran capacidad.

El modelo base tiene 7.615.616.512 parametros (7,62B), arquitectura Qwen2ForCausalLM, ventana de contexto de 32.768 tokens y licencia Apache 2.0. La variante "abliterated" es una modificacion que elimina o atenua las direcciones de rechazo en el espacio de activaciones, de modo que el modelo responde a peticiones que el modelo original rechazaria. Es relevante para desarrolladores que necesitan un asistente conversacional local sin filtros de contenido, con soporte multilingue en ocho idiomas y plantilla ChatML con soporte de tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 7.615.616.512 (7,62B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticas); IQ4_NL, IQ4_XS, IQ3_M disponibles en repositorio separado |
| Idiomas soportados | Chino (zho), ingles (eng), frances (fra), espanol (spa), portugues (por), aleman (deu), italiano (ita), ruso (rus) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible en safetensors en el modelo base original) |

Otros datos relevantes: plantilla de chat ChatML (2.508 caracteres, compatible con `--jinja`), tokens de parada `<|im_end|>` y `<|im_start|>`, y valores de muestreo por defecto `temperature=0.7`, `top_p=0.8`, `top_k=20`, `repetition_penalty=1.05`.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia Qwen2 (clase `Qwen2ForCausalLM`), con 7,62B parametros y atencion causal estandar. No es un modelo MoE ni hibrido. La ventana de contexto es de 32.768 tokens. La cuantizacion se realizo mediante conversion K-Quant estatica con llama.cpp, usando el corpus de calibracion `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los parametros de calibracion fueron `--chunks 40` y `--chunk 512`, aproximadamente 20.480 tokens de calibracion.

El proceso de "abliteration" aplicado en el modelo base huihui-ai consiste en identificar y restar las direcciones de activacion asociadas al rechazo en las capas del transformer, lo que produce un modelo que responde a peticiones que el Qwen2.5-7B-Instruct original declinaria. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento del modelo original, la composicion completa del dataset ni si hubo RLHF o DPO en la cadena de entrenamiento.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento y resolucion de problemas matematicos (el corpus de calibracion incluye GSM8K, lo que sugiere capacidad de chain-of-thought).
- Generacion de codigo (el corpus de calibracion incluye instrucciones de codigo Python).
- Soporte de tool calling y function calling mediante etiquetas XML `<tool_call>` y `<tools>`, con JSON de argumentos.
- Soporte de agentes y razonamiento multi-paso a traves del formato de tool calls encadenados.
- Capacidades multilingues en ocho idiomas: chino, ingles, frances, espanol, portugues, aleman, italiano y ruso.
- Modo "uncensored": al estar abliterated, el modelo no aplica los filtros de rechazo del modelo original.
- No se mencionan capacidades de vision, audio ni modo de pensamiento explicito en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 32.768 tokens de ventana, manteniendo el historial de la conversacion y el system prompt sin truncar.
- Generacion de codigo en produccion: soporta tool calling con formato JSON y puede integrarse en pipelines de CI/CD o asistentes de IDE para autocompletar, explicar y refactorizar codigo Python y otros lenguajes.
- Agentes autonomos con herramientas: el formato `<tool_call>` permite encadenar llamadas a funciones externas (APIs, bases de datos, busqueda) en flujos multi-paso, adecuado para agentes de automatizacion.
- Asistente local sin censura para investigacion: al ser abliterated, es util para estudiar el comportamiento de modelos sin filtros, analizar sesgos y evaluar respuestas en dominios sensibles donde el modelo original rechazaria la peticion.
- Despliegue en equipos de desarrollador sin GPU dedicada: las cuantizaciones Q4_K_M y Q5_K_M caben en GPUs de consumo (por ejemplo, RTX 3060 de 12 GB o superiores) y permiten ejecutar el modelo en local con Ollama o LM Studio.
- Procesamiento multilingue en espanol y otros idiomas europeos: con soporte para spa, fra, deu, ita, por y rus, es adecuado para traduccion, resumen y generacion de contenido en esos idiomas.
- Chatbot integrado en aplicaciones de escritorio: la compatibilidad con llama.cpp, Jan y Open WebUI facilita incrustar el modelo en herramientas locales sin depender de APIs en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas numericas con otros modelos. Los unicos datos de rendimiento indirectos son los parametros de calibracion de la cuantizacion (`--chunks 40`, `--chunk 512`, ~20.480 tokens) y los valores de muestreo por defecto.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (aproximada a partir de 7,62B parametros):
  - Q8_0: ~8,5 GB de pesos, ~10-11 GB de VRAM total con contexto.
  - Q6_K: ~6,5 GB de pesos, ~8-9 GB de VRAM total.
  - Q5_K_M: ~5,5 GB de pesos, ~7-8 GB de VRAM total.
  - Q4_K_M: ~4,5 GB de pesos, ~6-7 GB de VRAM total.
- GPU recomendadas: A100, H100 o L40S para despliegue de alta concurrencia; RTX 4090 (24 GB) para Q8_0 con contexto largo; RTX 3090 (24 GB) equivalente; RTX 4080 (16 GB) para Q6_K/Q5_K_M.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB (Q4_K_M y Q5_K_M), RTX 4060 Ti 16 GB, RTX 4070 12 GB y superiores. En GPUs de 8 GB solo cabe Q4_K_M con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y servidores compatibles con la API de OpenAI (`endpoints_compatible`). No se menciona vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-abliterated-v2-GGUF (este) | 7,62B | 32.768 | Apache 2.0 | GGUF | Abliterated, cuantizaciones K-Quant estaticas |
| Qwen/Qwen2.5-7B-Instruct | 7,62B | 32.768 | Apache 2.0 | safetensors, GGUF | Modelo original con filtros de rechazo |
| huihui-ai/Qwen2.5-7B-Instruct-abliterated-v2 | 7,62B | 32.768 | Apache 2.0 | safetensors | Modelo base abliterated sin cuantizar |
| ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-i1-GGUF | 7,62B | 32.768 | Apache 2.0 | GGUF (iQuants) | Variante con cuantizaciones ponderadas IQ4_NL, IQ4_XS, IQ3_M |

La comparativa con modelos de otros fabricantes (Llama 3.1 8B, Mistral 7B, Gemma 2 9B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El proceso de abliteration elimina o atenua los filtros de rechazo del modelo original; esto implica que el modelo puede generar contenido que el Qwen2.5-7B-Instruct original declinaria. Es responsabilidad del desplegador aplicar sus propias politicas de contenido.
- Riesgo de alucinacion: como cualquier modelo de 7B parametros, puede inventar hechos, citas o datos; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada, pero el modelo hereda los del Qwen2.5-7B-Instruct original y los del corpus de calibracion.
- Limitaciones de contexto: la ventana es de 32.768 tokens; las cuantizaciones Q4_K_M con contexto completo pueden consumir mas VRAM de la estimada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no hay restricciones adicionales documentadas.
- Caveat de produccion: las cuantizaciones K-Quant estaticas pueden degradar ligeramente la calidad respecto al modelo en safetensors; para tareas de precision (matematicas, codigo complejo) se recomienda Q8_0 o el modelo base sin cuantizar.
- El modelo no dispone de vision, audio ni modo de pensamiento explicito; no es adecuado para tareas multimodales.
- Los datos de benchmarks no estan disponibles, por lo que no se puede verificar el rendimiento real frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-GGUF
- Modelo base abliterated: https://huggingface.co/huihui-ai/Qwen2.5-7B-Instruct-abliterated-v2
- Modelo original Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Variante iQuants: https://huggingface.co/ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-i1-GGUF
- Perfil del autor ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
