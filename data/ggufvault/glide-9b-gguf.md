# ggufvault/GLiDE-9B-GGUF

## Resumen
GLiDE-9B-GGUF es la version cuantizada en formato GGUF del modelo GLiDE-9B de Fastino, una familia de modelos de 9 mil millones de parametros orientados a toma de decisiones y clasificacion, construidos sobre una arquitectura Qwen3_5 (identificador `Qwen3_5ForCausalLM` / `qwen3_5_text`). Esta variante, publicada por ggufvault, ofrece pesos listos para ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con el objetivo de facilitar el despliegue en entornos sin infraestructura dedicada de GPU.

El modelo base maneja una ventana de contexto maxima declarada de 262.144 tokens y una plantilla conversacional ChatML compatible con modo de razonamiento (funciones de pensamiento controladas por `enable_thinking` y `reasoning_effort`), ademas de soporte para tool calling y mensajes con imagenes y video en la plantilla Jinja incrustada. Los cuantizados estaticos disponibles son Q8_0, Q6_K, Q5_K_M y Q4_K_M, junto a una variante separada de iQuants.

Su relevancia radica en que permite probar y usar GLiDE-9B —pensado para tareas de decision y clasificacion textual— en portatiles, estaciones de trabajo y despliegues de borde mediante cuantizacion K-quant, con la posibilidad de escalar a Q8_0 para mayor fidelidad o a Q4_K_M para minimizar VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (qwen3_5_text) |
| Parametros totales | 8.953.803.264 en metadatos del Hub; la model card declara 7.94 B |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M; iQuants (IQ4_NL, IQ4_XS, IQ3_M...) en repo separado |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (estructura de repo transformers con archivos cuantizados) |

## Arquitectura y entrenamiento
El modelo esta construido sobre `Qwen3_5ForCausalLM`, un transformer causal con ventana de contexto extendida (262.144 tokens) y una plantilla de chat ChatML de tipo "Thinking-Ready". La plantilla Jinja incrustada define niveles de esfuerzo de razonamiento (`xhigh` por defecto, `medium` y `low`) mediante la variable `reasoning_effort` y permite desactivar el razonamiento con `enable_thinking`. Tambien soporta marcadores estructurales para contenido visual y de video (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`), aunque la ficha de este repo no documenta si el modelo procesa modalidades no textuales en inferencia.

No se dispone de datos del entrenamiento original (numero de tokens, composicion del dataset, uso de RLHF/DPO). En lo relativo a la cuantizacion, esta se genera con `llama.cpp` mediante K-quants estaticos, usando un corpus de calibracion denominado `bartowski_v6` (GGUFVault v6 Hybrid con chat, herramientas, codigo y CoT), que combina `calibration_datav5.txt` de Bartowski con OpenHermes-2.5, GSM8K y Python Code Instructions 18k Alpaca.

## Capacidades
- Generacion de texto conversacional multi-turno con plantilla ChatML y soporte de modo de razonamiento (etiquetas think segun la plantilla Qwen).
- Clasificacion y toma de decisiones (etiquetado del proyecto como `decision-model` y `classification`).
- Tool calling / function calling con bloques `<tool_call>` y listado de herramientas en el system prompt.
- Raisonnement multi-paso y ajuste de esfuerzo (`low`, `medium`, `xhigh`) mediante `reasoning_effort`.
- Plantilla Jinja compatible con mensajes que incluyen imagenes y video en el esquema (`render_content`), aunque no se documenta la activacion de capacidades multimodales en el repo GGUF.
- Compatible con flujos de agentes en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Soporte de endpoints compatibles (`endpoints_compatible`) segun los tags del repo.

## Casos de uso
- Clasificacion de tickets y correos de soporte: usar el modelo como clasificador con prompts estructurados por categoria, aprovechando la ventana de 256K para incluir historiales extensos y contexto de cliente.
- Routing de decisiones en pipelines empresariales: aplicar el modelo para elegir la accion siguiente (escalado, aprobacion, rechazo) a partir de reglas declaradas en el system prompt y llamadas a herramientas para consultar sistemas internos.
- Asistente conversacional en local via Ollama: desplegar el cuantizado Q4_K_M en portatil con GPU consumer para un asistente interno sin conexion a la nube.
- Razonamiento con effort ajustable en analisis financiero o de compliance: usar el nivel `xhigh` para revisiones detalladas y `low` para cribados rapidos, reduciendo coste de tokens.
- Generacion y revision de codigo asistida en entornos integrados (LM Studio, Jupyter o VS Code via plugin): aprovechar el cuantizado Q6_K/Q8_0 para fidelidad en tareas de programa corto.
- Extraccion estructurada de datos: combinar tool calling con salidas JSON validadas para extraer campos de documentos largos dentro de la ventana de contexto.
- Simulacion de agentes multi-paso: encadenar decisiones con llamadas a herramientas y memoria de conversacion gestionada por Open WebUI o un orquestador compatible con OpenAI API.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM aproximada por cuantizacion (solo pesos, inferencia): Q8_0 ronda ~9,5 GB; Q6_K ~8,0 GB; Q5_K_M ~7,0 GB; Q4_K_M ~5,5 GB. Sumar 1-2 GB para KV cache segun contexto usado.
- En GPU consumer: los cuantizados Q4_K_M y Q5_K_M caben en RTX 3060 12 GB, RTX 4070 12 GB y RTX 4090 24 GB con margen. Q8_0 cabe en GPUs de 12 GB o mas con contexto moderado.
- GPU profesionales: A100 40/80 GB, H100, L40S permiten contexto largo (hasta 256K) con Q8_0 y FP16 de KV cache.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (documentados en la model card). Opciones adicionales compatibles con GGUF: vLLM y TGI en versiones con soporte GGUF, aunque no se documentan explicitamente en el repo.
- Latencia y throughput: no disponible. Como referencia general, un 9B en Q4_K_M suele alcanzar decenas de tokens/s en RTX 4090 y algo menos en GPUs consumer, pero no hay mediciones publicadas en la informacion disponible.
- Repositorio total: 31,4 GB, sumando todos los ficheros cuantizados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/GLiDE-9B-GGUF | ~7,94 B (base documental) / 8,95 B (metadatos Hub) | 262.144 | other | Hugging Face (GGUF) | Cuantizacion oficial comunitaria con Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| fastino/GLiDE-9B | igual que base | 262.144 | other | Hugging Face | Modelo base original, pesos sin cuantizar |
| ggufvault/GLiDE-9B-i1-GGUF | igual que base | 262.144 | other | Hugging Face (GGUF) | Variante con iQuants (IQ4_NL, IQ4_XS, IQ3_M...) |

No se dispone de comparaciones con modelos equivalentes de otros fabricantes en la informacion proporcionada (no disponible).

## Limitaciones y advertencias
- Licencia `other`: hay que leer los terminos exactos del modelo base (fastino/GLiDE-9B) antes de uso comercial; no se especifican restricciones en la informacion disponible.
- No se documentan los idiomas soportados; conviene validar el comportamiento en castellano antes de producción.
- No hay benchmarks publicados en el repo de cuantizacion; la calidad frente al modelo base en tareas concretas no esta verificada.
- La cuantizacion K-quant introduce degradacion respecto a los pesos originales, especialmente notable en Q4_K_M en tareas de razonamiento o de mucha precision numerica.
- El modelo esta etiquetado como `decision-model` y `classification`, pero la ficha no especifica el formato optimo de salida; requiere ingeniería de prompt para obtener etiquetas consistentes.
- La ventana de 256K es maxima teorica; en consumer GPU el contexto efectivo se limita por la memoria de la KV cache, y la calidad decrece en la parte final de contextos muy largos.
- Aunque la plantilla Jinja incluye marcadores vision y video, no se documenta si el modelo procesa imagenes o video; no asumir multimodalidad sin evaluacion.
- Riesgo de alucinacion estandar en modelos generativos, agravado si se usa modo razonamiento desactivado o cuantizados de baja precision.
- El tamano del repo (31,4 GB) hace inviable descargarlo en disco pequeño si no se seleccionan cuantizados individuales.

## Enlaces
- Repo GGUF: https://huggingface.co/ggufvault/GLiDE-9B-GGUF
- Modelo base: https://huggingface.co/fastino/GLiDE-9B
- Autores ggufvault: https://huggingface.co/ggufvault
- Variante iQuants: https://huggingface.co/ggufvault/GLiDE-9B-i1-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion usado: OpenHermes-2.5 (https://huggingface.co/datasets/teknium/OpenHermes-2.5), GSM8K (https://huggingface.co/datasets/openai/gsm8k), Python Code Instructions 18k Alpaca (https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca)
- Assets de marca ggufvault: https://huggingface.co/datasets/ggufvault/brand-assets
