# ggufvault/Qwen3.5-2B-GGUF

## Resumen

Qwen3.5-2B-GGUF es la version cuantizada en formato GGUF del modelo Qwen3.5-2B, desarrollado originalmente por el equipo Qwen (Alibaba) y cuantizado por el usuario ggufvault. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura Qwen3_5ForConditionalGeneration, disenado para procesar tanto texto como imagenes y videos, y orientado a despliegue local en entornos con recursos limitados.

El modelo cuenta con aproximadamente 2.270 millones de parametros segun la model card (1.942.653.248 parametros registrados en los metadatos del Hub) y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas. Su relevancia actual radica en que ofrece capacidades multimodales y de razonamiento en un tamano que cabe en GPUs de consumo, con soporte para llama.cpp, Ollama, LM Studio y otros runtimes locales.

La cuantizacion se ha realizado con llama.cpp mediante cuantizacion estatica K-Quants (Q8_0, Q6_K, Q5_K_M, Q4_K_M) y un proyector multimodal (mmproj) para el procesamiento de vision. El repositorio ocupa 7,3 GB e incluye la plantilla de chat ChatML con soporte para tool calling y modo thinking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal) |
| Parametros totales | 2,27B (1.942.653.248 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quants); IQ4_NL, IQ4_XS, IQ3_M en repositorio separado i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj para vision) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.5-2B emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que acepta entradas de texto, imagen y video. La plantilla Jinja2 embebida en el GGUF incluye tokens especiales de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) y de video (`<|video_pad|>`), lo que confirma el soporte multimodal nativo. El modelo deriva de Qwen/Qwen3.5-2B-Base y ha pasado por un proceso de ajuste conversacional (la model card lo etiqueta como "conversational" y "Thinking-Ready").

La cuantizacion se realizo con llama.cpp usando el corpus de calibracion bartowski_v6 en su variante GGUFVault v6 Hybrid, que combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Esta mezcla estratificada cubre chat multi-turno, function/tool calling, razonamiento matematico con cadena de pensamiento y fragmentos de codigo. Los parametros de calibracion fueron `--chunks 40` y `--chunk 512`, aproximadamente 20.480 tokens de calibracion. No se dispone de informacion sobre el numero total de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Procesamiento de imagenes (image-text-to-text) mediante proyector mmproj.
- Procesamiento de video, segun los tokens especiales de la plantilla Jinja2.
- Soporte de tool calling / function calling con formato `<tool_call>` y `<function=...>`.
- Modo thinking (razonamiento explicito) segun la etiqueta "Thinking-Ready" de la plantilla.
- Razonamiento matematico y cadena de pensamiento (el corpus de calibracion incluye GSM8K).
- Generacion de codigo (el corpus incluye instrucciones de codigo Python).
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Compatible con endpoints de inferencia (tag "endpoints_compatible").

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar conversaciones multi-turno con plantilla ChatML en equipos de consumo, usando cuantizaciones Q4_K_M o Q5_K_M para reducir el uso de VRAM.
- Analisis de imagenes en local: gracias al proyector mmproj, permite describir, clasificar o extraer informacion de imagenes sin enviar datos a la nube, adecuado para entornos con requisitos de privacidad.
- Automatizacion con tool calling: el soporte nativo de function calling permite integrar el modelo en agentes que invocan APIs o funciones externas, con el formato `<tool_call>` documentado en la plantilla.
- Generacion de codigo asistida: el modelo ha sido calibrado con instrucciones de codigo Python y puede usarse en editores o pipelines para autocompletado y generacion de fragmentos.
- Razonamiento matematico paso a paso: el modo thinking y la calibracion con GSM8K lo hacen util para resolver problemas aritmeticos con explicacion intermedia.
- Despliegue en Ollama, LM Studio o Jan: al estar en GGUF, se integra directamente en estos runtimes para prototipado rapido y demos locales.
- Procesamiento de video en local: la plantilla soporta tokens de video, lo que permite tareas de descripcion o resumen de clips en entornos sin GPU de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la etiqueta "eval-results" pero no incluye tablas con metricas (MMLU, HumanEval, GSM8K u otras) ni comparaciones numericas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2,27B parametros, la cuantizacion Q4_K_M ocupa aproximadamente 1,4-1,6 GB de pesos; Q5_K_M alrededor de 1,7-1,9 GB; Q6_K cerca de 2,0-2,2 GB; Q8_0 en torno a 2,5-2,8 GB. A ello hay que sumar el proyector mmproj (unos cientos de MB) y el overhead de contexto KV.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM puede ejecutar las cuantizaciones Q4_K_M y Q5_K_M; para Q8_0 se recomienda 6 GB o mas. GPUs de datacenter como A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 (8 GB), RTX 4070, RTX 4090, e incluso en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. La model card indica compatibilidad con `--jinja` para la plantilla de chat.
- Latencia y throughput estimados: no disponible (no se proporcionan mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-GGUF (este) | 2,27B | no disponible | Si (imagen y video) | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2,27B | no disponible | Si | Apache 2.0 | Pesos originales en Hugging Face |
| ggufvault/Qwen3.5-2B-i1-GGUF | 2,27B | no disponible | Si | Apache 2.0 | GGUF iQuants en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes ni con modelos de otros desarrolladores de tamano similar, por lo que la comparativa se limita a parametros, licencia y formato de distribucion.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo de 2,27B entrenado por Qwen, es previsible que herede sesgos del corpus de entrenamiento del modelo base, pero no se documentan.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje de este tamano; la cuantizacion puede incrementar ligeramente la degradacion en tareas de razonamiento complejo respecto a los pesos originales.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada en la ficha; los idiomas soportados tampoco se especifican, aunque la plantilla ChatML y el ecosistema Qwen sugieren soporte multilingue amplio no confirmado aqui.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales.
- Caveats para produccion: al ser una cuantizacion de terceros (ggufvault), conviene validar la calidad frente a los pesos originales en las tareas criticas; el corpus de calibracion es limitado (unos 20.480 tokens) y puede no representar dominios muy especializados. La cuantizacion Q4_K_M es la mas agresiva del conjunto y la que mayor perdida de precision puede introducir.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Repositorio iQuants: https://huggingface.co/ggufvault/Qwen3.5-2B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
