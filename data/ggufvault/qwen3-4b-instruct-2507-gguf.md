# ggufvault/Qwen3-4B-Instruct-2507-GGUF

## Resumen

Qwen3-4B-Instruct-2507-GGUF es la version cuantizada en formato GGUF del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, publicada por el usuario ggufvault. Se trata de un modelo de lenguaje causal de 4.022 millones de parametros (4,02B) basado en la arquitectura Qwen3ForCausalLM, disenado para generacion de texto conversacional y despliegue local en entornos con recursos limitados.

La relevancia de esta publicacion radica en que ofrece cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, lo que permite ejecutar el modelo en Ollama, llama.cpp, LM Studio, Jan y Open WebUI sin necesidad de GPU de gran capacidad. El modelo base soporta una ventana de contexto de 262.144 tokens, lo que lo convierte en una opcion atractiva para tareas que requieren contexto largo en un tamano compacto.

La licencia Apache 2.0 del modelo base facilita su uso comercial y su integracion en productos derivados, siempre que se respeten las condiciones de atribucion de dicha licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal) |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); IQ4_NL, IQ4_XS, IQ3_M disponibles en repo separado i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien compatible con libreria transformers segun metadatos del Hub) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Instruct-2507 emplea la arquitectura Qwen3ForCausalLM, un transformer causal decoder-only con 4,02B de parametros. Esta publicacion concreta no entrena el modelo, sino que aplica cuantizacion estatica K-Quant mediante llama.cpp sobre los pesos del modelo original. La plantilla de chat utilizada es ChatML, copiada del modelo base, con tokens de parada `<|im_end|>` y `<|im_start|>`, y es compatible con `--jinja`.

El proceso de calibracion para las cuantizaciones emplea el corpus `bartowski_v6` (GGUFVault v6 Hybrid: Chat + Tool + Code + CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los parametros de calibracion son `--chunks 40` y `--chunk 512`, lo que equivale a unos 20.480 tokens de calibracion. Los valores por defecto de muestreo del modelo base son `temperature=0.7`, `top_p=0.8` y `top_k=20`.

No se dispone de informacion sobre el numero total de tokens de entrenamiento del modelo base, la composicion completa del dataset de preentrenamiento ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card de esta publicacion no lo detalla.

## Capacidades

- Generacion de texto conversacional multi-turno en formato ChatML.
- Razonamiento y resolucion de problemas matematicos, evidenciado por la inclusion de `openai/gsm8k` en el corpus de calibracion.
- Generacion de codigo, con presencia de `python_code_instructions_18k_alpaca` en el corpus de calibracion.
- Soporte de tool calling / function calling mediante el formato `<tool_call>` con argumentos JSON, documentado en la plantilla Jinja2 embebida.
- Soporte de agentes y razonamiento multi-paso a traves del bucle de llamadas a herramientas y respuestas `<tool_response>`.
- Capacidades multilingues: no disponible (el campo de idiomas no esta informado en los metadatos).
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada para esta variante Instruct-2507.
- Capacidades de vision o audio: no disponibles; el pipeline es text-generation.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 262.144 tokens, manteniendo el historial completo de la interaccion sin truncar.
- Generacion de codigo en produccion: soporta tool calling mediante el formato `<tool_call>` y puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar fragmentos de codigo en Python y otros lenguajes.
- Asistentes locales en escritorio: al estar en formato GGUF, puede ejecutarse en LM Studio, Jan u Ollama en equipos de consumo, ofreciendo un asistente privado sin conexion a servicios en la nube.
- Razonamiento matematico asistido: el modelo ha sido calibrado con datos de GSM8K, por lo que es adecuado para resolver problemas aritmeticos paso a paso en entornos educativos o de analisis.
- Agentes autonomos con herramientas: la plantilla de chat con soporte de `<tools>` y `<tool_response>` permite construir agentes que invocan APIs externas y encadenan llamadas multi-paso.
- Procesamiento de documentos largos: con 262.144 tokens de contexto, puede resumir, extraer informacion o responder preguntas sobre contratos, informes o bases de codigo extensas.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_M y Q5_K_M reducen el peso del modelo lo suficiente para ejecutarlo en GPUs de consumo o incluso en CPU, facilitando prototipado rapido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la etiqueta `eval-results` y describe el corpus de calibracion, pero no incluye tablas de resultados numericos (MMLU, HumanEval, GSM8K, etc.) para esta publicacion cuantizada ni para el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5 GB en Q8_0, 3,5 GB en Q6_K, 3,0 GB en Q5_K_M y 2,5 GB en Q4_K_M (estimaciones basadas en el tamano de 4,02B parametros; no confirmadas en la model card).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100, H100. Cualquier GPU con 6 GB o mas de VRAM puede ejecutar las cuantizaciones Q4_K_M y Q5_K_M.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM para cuantizaciones Q4_K_M y Q5_K_M; Q8_0 requiere alrededor de 6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. La model card indica compatibilidad con `endpoints_compatible` y con la libreria transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-GGUF (esta publicacion) | 4,02B | 262.144 | Apache 2.0 | GGUF | Cuantizaciones Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Qwen3-4B-Instruct-2507 (base) | 4,02B | 262.144 | Apache 2.0 | safetensors | Pesos originales sin cuantizar |
| Qwen3-4B-Instruct-2507-i1-GGUF | 4,02B | 262.144 | Apache 2.0 | GGUF | Cuantizaciones iMatrix (IQ4_NL, IQ4_XS, IQ3_M) del mismo autor |
| Otros modelos de ~4B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La comparativa con alternativas de otros fabricantes (por ejemplo, Llama 3.2 3B o Phi-3.5-mini) no se incluye porque no hay datos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; se recomienda consultar la model card del modelo base Qwen/Qwen3-4B-Instruct-2507.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de 4B parametros; la cuantizacion puede incrementar ligeramente la degradacion en tareas de razonamiento complejo.
- Limitaciones de contexto o idioma: el campo de idiomas no esta informado en los metadatos; no se puede confirmar el soporte multilingue desde esta publicacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; es necesario conservar el aviso de licencia y el archivo NOTICE si existe.
- Caveats para produccion: las cuantizaciones Q4_K_M y Q5_K_M introducen perdida de precision respecto al modelo base; para tareas sensibles se recomienda Q8_0 o los pesos originales. La calibracion se realizo con un corpus mixto de chat, tool calling, codigo y CoT, por lo que el rendimiento puede variar en dominios no representados.
- La plantilla de chat debe aplicarse correctamente (ChatML con `--jinja` en llama.cpp); un formateo incorrecto degrada la calidad de las respuestas y el soporte de tool calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-4B-Instruct-2507-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio i1-GGUF (cuantizaciones iMatrix): https://huggingface.co/ggufvault/Qwen3-4B-Instruct-2507-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
