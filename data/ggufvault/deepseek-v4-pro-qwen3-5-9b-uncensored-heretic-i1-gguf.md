# ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic (i1-GGUF) es la version cuantizada en formato GGUF del modelo del mismo nombre publicado por xtools-at, que a su vez deriva de Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B. Lo distribuye el repositorio ggufvault y esta pensado para inferencia local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo base declara 9,41B de parametros y arquitectura Qwen3_5ForConditionalGeneration, con una plantilla de chat ChatML preparada para modo razonamiento.

La relevancia de esta publicacion es practica: ofrece cuantizaciones no lineales IQ4_NL e IQ4_XS generadas con iMatrix y proteccion de tensores de salida y embeddings en Q8_0, lo que permite ejecutar un modelo de ~9,4B en GPU de consumo con una perdida de calidad controlada. El repo ocupa 12,6 GB e incluye la plantilla Jinja2 embebida en el tokenizer, compatible con `--jinja`, lo que facilita el soporte de tool calling.

El modelo se presenta como una variante "uncensored", es decir, con el ajuste de rechazo reducido respecto al modelo upstream. Esto tiene implicaciones de seguridad que se detallan en la seccion de limitaciones. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer decoder-only) |
| Parametros totales | 9,41B (9.197.093.888 segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix); Q8_0/Q6_K/Q5_K_M/Q4_K_M en repo separado |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien transformers en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura declarada es Qwen3_5ForConditionalGeneration, un transformer decoder-only de la familia Qwen 3.5. Los tags del repositorio indican que el linaje de entrenamiento incluye destilacion, SFT, RL con GSPO y MTP (multi-token prediction), aunque no se aportan detalles sobre el numero de tokens de entrenamiento ni la composicion del dataset. La plantilla de chat es ChatML con soporte de modo razonamiento y de vision (la plantilla Jinja2 incluye manejo de imagenes y video con tokens `<|vision_start|>`, `<|image_pad|>` y `<|vision_end|>`), si bien no se confirma que el modelo final tenga capacidades multimodales activas.

La cuantizacion se ha realizado con llama.cpp usando calibracion iMatrix sobre el corpus `bartowski_v6`, una mezcla estratificada de chat multi-turno, tool calling, matematicas con chain-of-thought (gsm8k) y codigo Python (python_code_instructions_18k_alpaca), con 40 chunks de 512 tokens (~20.480 tokens de calibracion). Se aplica proteccion `sota_protect` con tensores de salida y embeddings en Q8_0.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Modo razonamiento (thinking) segun la plantilla "Thinking-Ready"; el modelo puede emitir etiquetas think.
- Tool calling / function calling mediante el formato `<tool_call>` con JSON de argumentos.
- Soporte multilingue declarado en seis idiomas: ingles, chino, coreano, japones, espanol y ruso.
- Capacidad de vision potencial segun la plantilla Jinja2 (imagenes y video), aunque no confirmada en el modelo final.
- Ajuste "uncensored" que reduce los rechazos del modelo upstream.
- Compatibilidad con flujos de agentes multi-paso gracias al formato de tool calling y al modo razonamiento.

## Casos de uso

- Asistente local de programacion: el modelo puede integrarse en LM Studio o Ollama para autocompletado y generacion de codigo en Python y otros lenguajes, aprovechando la calibracion con codigo y el soporte de tool calling para ejecutar funciones del entorno.
- Agente de automatizacion de tareas: con el formato `<tool_call>` y la plantilla Jinja2 compatible con `--jinja`, se puede conectar a APIs y ejecutar acciones multi-paso en pipelines internos.
- Chat multilingue en atencion al cliente: los seis idiomas declarados permiten atender consultas en espanol, ingles, chino, japones, coreano y ruso desde un unico despliegue.
- Razonamiento matematico asistido: el modo thinking y la calibracion con gsm8k lo hacen adecuado para resolver problemas paso a paso en entornos educativos o de analisis.
- Generacion de contenido creativo sin filtros restrictivos: el ajuste uncensored permite redactar ficcion, guiones o material editorial que otros modelos rechazan, siempre con revision humana.
- Prototipado de investigacion en IA: al ser un modelo de ~9,4B en GGUF, sirve para experimentar con tecnicas de cuantizacion, calibracion iMatrix y evaluacion de degradacion de calidad en GPU de consumo.
- Despliegue en entornos con privacidad de datos: al ejecutarse en local con llama.cpp u Ollama, no requiere enviar datos a la nube, lo que encaja en sectores regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con cuantizacion IQ4_NL o IQ4_XS, el modelo de ~9,4B ocupa aproximadamente 5-6 GB de pesos, mas overhead de contexto KV; se estima un consumo total de 7-9 GB para contextos moderados.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para holgura con contextos largos; A100/H100 para despliegues de mayor concurrencia.
- GPU de consumo: cabe en RTX 4070 Ti / 4080 (16 GB) y en GPUs de 12 GB con contextos reducidos; en 8 GB puede requerir offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; tambien transformers con los pesos del modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic (i1-GGUF) | 9,41B | no disponible | apache-2.0 | GGUF en Hugging Face |
| DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic (K-Quants) | 9,41B | no disponible | apache-2.0 | GGUF Q8_0/Q6_K/Q5_K_M/Q4_K_M en repo separado |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B (upstream) | ~9B | no disponible | no disponible | Hugging Face |
| Qwen 3.5 9B base (familia) | ~9B | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste "uncensored" reduce los rechazos de seguridad, lo que incrementa el riesgo de generar contenido danino, sesgado o inapropiado; requiere filtros adicionales en produccion.
- Riesgo de alucinacion propio de modelos de ~9B, especialmente en tareas factuales y razonamiento complejo.
- No se especifica la longitud de contexto soportada, lo que dificulta planificar despliegues con ventanas largas.
- La capacidad de vision es incierta: la plantilla la contempla, pero no se confirma que los pesos la soporten.
- El modelo es una cuantizacion de terceros; la calidad final depende de la calibracion y puede degradarse respecto al original en FP16/BF16.
- La licencia Apache 2.0 permite uso comercial, pero el modelo upstream y el linaje de destilacion pueden tener condiciones adicionales no detalladas.
- El idioma espanol esta declarado, pero no hay evaluaciones publicadas de su calidad en castellano.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Upstream: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B
- Repo de K-Quants: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
