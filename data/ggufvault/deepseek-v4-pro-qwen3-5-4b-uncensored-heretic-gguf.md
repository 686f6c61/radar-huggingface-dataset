# ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic en formato GGUF es una cuantizacion estatica (K-Quants) del modelo homonimo publicado por xtools-at, a su vez derivado de Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B. El repositorio lo mantiene ggufvault y ofrece pesos listos para ejecutar en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, sin necesidad de GPU de datacenter. El modelo tiene 4.326.350.848 parametros (etiquetados como 4,54B en la model card) y arquitectura Qwen3_5ForConditionalGeneration.

Se trata de un modelo de generacion de texto de tipo instruct/chat con plantilla ChatML "thinking-ready", destilado y ajustado con SFT sobre una base Qwen 3.5 de 4B, con soporte declarado para razonamiento, matematicas, tool calling y conversacion multilingue en seis idiomas (ingles, chino, coreano, japones, espanol y ruso). La variante "heretic" y la etiqueta "uncensored" indican que se ha reducido o eliminado el filtrado de rechazo del modelo base, lo que lo hace relevante para investigacion sobre alineacion, jailbreaks y evaluacion de seguridad, pero tambien incrementa el riesgo de contenido no deseado en produccion.

El atractivo practico es que un modelo de 4,3B en GGUF Q4_K_M cabe en GPU de consumo (8-12 GB de VRAM) y se ejecuta con llama.cpp, con un repo de 14,6 GB que incluye varias cuantizaciones. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer, clase Qwen 3.5) |
| Parametros totales | 4.326.350.848 (~4,54B segun model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); iQuants IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo base en safetensors/transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, es decir, un transformer decoder-only de la familia Qwen 3.5 con 4,326 millones de parametros. La model card no detalla numero de capas, dimensiones ocultas, cabezas de atencion ni mecanismo de atencion concreto, por lo que esos datos quedan como no disponibles. La plantilla Jinja embebida incluye manejo de imagenes y video (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`), lo que sugiere que la arquitectura base Qwen 3.5 contempla entradas multimodales, aunque no se confirma que esta variante concreta conserve pesos de vision.

El linaje de entrenamiento es: Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B como base, xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic como ajuste "heretic"/uncensored, y ggufvault como cuantizador. Los tags indican destilacion, SFT, "mtp" (multi-token prediction), razonamiento y matematicas. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La calibracion de las cuantizaciones se hizo con el corpus `bartowski_v6` (GGUFVault v6 Hybrid: chat + tool + code + CoT), combinando `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con 40 chunks de 512 tokens (~20.480 tokens de calibracion).

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML y modo "thinking-ready" (etiquetas think).
- Razonamiento y matematicas: los tags y el corpus de calibracion (GSM8K) apuntan a cadena de pensamiento para problemas matematicos.
- Generacion de codigo: el corpus de calibracion incluye instrucciones de codigo Python, y el modelo esta orientado a tareas de programacion.
- Tool calling / function calling: la plantilla documenta el formato `<tool_call>` con JSON de nombre y argumentos, y el bloque `# Tools` en el mensaje de sistema.
- Soporte de agentes y razonamiento multi-paso: implicito en el modo thinking y el tool calling, aunque no hay documentacion especifica de frameworks de agentes.
- Multilingue en en, zh, ko, ja, es y ru.
- Capacidades multimodales: la plantilla Jinja contempla imagenes y video, pero no se confirma que los pesos GGUF incluyan torre de vision; tratar como no confirmado.

## Casos de uso

- Asistente local de programacion: con Q4_K_M o Q5_K_M cabe en una GPU de 8-12 GB y se integra en editores o terminales via Ollama o llama.cpp, resolviendo autocompletado, explicacion de codigo y generacion de tests sin salida a la nube.
- Automatizacion de agentes con tool calling: el formato `<tool_call>` documentado permite conectar el modelo a APIs externas (busqueda, calculo, bases de datos) en pipelines de agentes multi-paso ejecutados en local.
- Atencion al cliente multilingue: al cubrir espanol, ingles, chino, japones, coreano y ruso, puede gestionar conversaciones multi-turno en varios idiomas con un unico despliegue, siempre que se anada una capa de moderacion por el caracter uncensored.
- Razonamiento matematico asistido: el modo thinking y el entrenamiento con GSM8K lo hacen adecuado para tutoria o resolucion paso a paso de problemas, con verificacion humana del resultado.
- Investigacion sobre alineacion y seguridad: la variante "heretic/uncensored" es util para estudiar tasas de rechazo, jailbreaks y efectos de la eliminacion de filtros, comparando contra el modelo base alineado.
- Generacion de documentacion tecnica y resumenes: con contexto conversacional ChatML y varios idiomas, sirve para resumir articulos, generar changelogs o redactar documentacion en espanol e ingles.
- Prototipado offline en portatiles: al distribuirse en GGUF con cuantizaciones Q4_K_M y Q5_K_M, permite experimentar con un modelo de 4B en CPU o GPU integrada mediante llama.cpp, sin infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la calibracion de las cuantizaciones (corpus `bartowski_v6`, 40 chunks de 512 tokens), no metricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia (4,3B parametros): aproximadamente 4,5-5 GB en Q4_K_M, 5,5-6 GB en Q5_K_M, 6,5-7 GB en Q6_K y 8-9 GB en Q8_0, mas overhead de contexto KV.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para las cuantizaciones altas; A100 o H100 solo si se sirven muchas instancias o contextos muy largos.
- Cabe en GPU de consumo: si, en cualquier GPU con 8 GB o mas para Q4_K_M/Q5_K_M; en 6 GB solo con cuantizaciones mas agresivas (iQuants IQ3/IQ4 del repo separado).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo base en transformers/safetensors permite tambien vLLM o TGI si se dispone de GPU.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic GGUF (este) | ~4,3B | no disponible | Apache 2.0 | GGUF (Q8_0 a Q4_K_M) | Variante uncensored, 6 idiomas, tool calling |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B | ~4,3B (linaje) | no disponible | no disponible | safetensors | Modelo base del linaje, sin ajuste heretic |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic | ~4,3B | no disponible | Apache 2.0 | safetensors | Modelo base directo de esta cuantizacion |
| Qwen 3.5 4B (familia base) | ~4B | no disponible | no disponible | safetensors/GGUF | Arquitectura de referencia; datos de rendimiento no disponibles |

No se dispone de datos de benchmarks que permitan una comparativa cuantitativa con alternativas como Llama 3.2 3B, Gemma 3 4B o Phi-4-mini; la comparacion se limita a linaje y formato.

## Limitaciones y advertencias

- El ajuste "uncensored/heretic" reduce o elimina los filtros de rechazo: el modelo puede generar contenido sensible, ofensivo o inseguro sin negarse. Requiere moderacion adicional en cualquier despliegue de produccion.
- Riesgo de alucinacion propio de un modelo de 4B, especialmente en tareas de conocimiento factual y matematicas complejas; no hay benchmarks publicados que cuantifiquen el error.
- Longitud de contexto no documentada: no se puede garantizar el manejo de conversaciones o documentos largos.
- Idiomas limitados a en, zh, ko, ja, es y ru; el rendimiento en espanol no esta medido y puede ser inferior al de ingles.
- La plantilla Jinja contempla vision, pero no se confirma que los pesos GGUF incluyan capacidades multimodales; no asumir soporte de imagen.
- La licencia Apache 2.0 permite uso comercial, pero el origen del ajuste "heretic" y la ausencia de documentacion de dataset de entrenamiento impiden auditar sesgos y datos de origen.
- El nombre del modelo ("DeepSeek-V4-Pro") puede inducir a confusion: no es un modelo de DeepSeek, sino un ajuste sobre Qwen 3.5 4B con nombre comercial.
- Repositorio con 0 likes y 976 descargas en el momento de la ficha: comunidad pequena, sin validacion externa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Modelo base (xtools-at): https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Linaje upstream (Jackrong): https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B
- Repositorio iQuants (IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
