# ggufvault/Mistral-7B-Instruct-v0.2-i1-GGUF

## Resumen

Esta ficha describe una cuantización GGUF del modelo Mistral-7B-Instruct-v0.2, publicada por el usuario ggufvault bajo el identificador `ggufvault/Mistral-7B-Instruct-v0.2-i1-GGUF`. No se trata de un modelo nuevo, sino de una conversión a formato GGUF del modelo original de Mistral AI, pensada para su despliegue local con llama.cpp, Ollama, LM Studio, Jan o Open WebUI. El modelo base es un transformer decoder-only de 7.241.732.096 parámetros (7,24B) con arquitectura `MistralForCausalLM` y una ventana de contexto máxima de 32.768 tokens.

La relevancia de esta publicación concreta reside en el método de cuantización empleado: cuantización no lineal `IQ*` (en concreto `IQ4_NL`) construida con matrices de importancia (imatrix) y con protección de tensores de salida y embeddings en `Q8_0`. El resultado es un único fichero de 4,25 GB (aproximadamente 4,50 bits por peso) que, según la model card, supera en precisión a `Q4_K_S` con un tamaño similar, y que requiere unos 5,2 GB de RAM/VRAM mínimos.

El modelo base hereda las capacidades conversacionales e instructivas de la familia Mistral-7B-Instruct v0.2, con soporte de formato de prompt `[INST]`, modo de sistema mediante `[SYSTEM_PROMPT]` y llamada a herramientas mediante `[AVAILABLE_TOOLS]` y `[TOOL_CALLS]`. La licencia del modelo base y de esta cuantización es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`MistralForCausalLM`) |
| Parametros totales | 7.241.732.096 (7,24B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | IQ4_NL (iMatrix, ~4,50 bpw, 4,25 GB); tensores de salida y embeddings protegidos en Q8_0 |
| Idiomas soportados | no disponible (la model card no detalla la lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero único `Mistral-7B-Instruct-v0.2.i1-IQ4_NL.gguf`) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso de 7,24B parámetros con atención causal estándar y una ventana de contexto de 32.768 tokens. La model card de esta cuantización no aporta detalles sobre el dataset de entrenamiento del modelo original, el número de tokens procesados, ni si hubo fases de RLHF o DPO; esa información corresponde a la model card de `mistralai/Mistral-7B-Instruct-v0.2` y no se incluye en la información disponible para esta ficha.

La innovación técnica de esta publicación es la cuantización: se aplica un esquema no lineal `IQ4_NL` guiado por una matriz de importancia (imatrix), que asigna bits de forma adaptativa a los tensores según su relevancia, y se protegen los tensores de salida y de embeddings en `Q8_0` para no degradar la cabeza de lenguaje. Según la model card, este esquema ofrece mejor calidad por bit que `Q4_K_S` a tamaños comparables y rinde especialmente bien en backends con aceleración (NVIDIA cuBLAS, AMD rocBLAS, Apple Metal), aunque es algo más lento en inferencia puramente CPU que los cuantizados K-quant.

## Capacidades

- Generación de texto conversacional multi-turno en formato instructivo Mistral (`[INST] ... [/INST]`).
- Razonamiento y respuesta a instrucciones en lenguaje natural.
- Generación de código y tareas de programación básica (heredadas del modelo base).
- Soporte de prompt de sistema mediante la etiqueta `[SYSTEM_PROMPT]`.
- Soporte de tool calling / function calling mediante `[AVAILABLE_TOOLS]` y `[TOOL_CALLS]`, con JSON de herramientas en el prompt.
- Integración con servidor compatible con la API de OpenAI (`llama-server --jinja`).
- Capacidades multilingües: no detalladas en la información disponible.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking) en esta cuantización.

## Casos de uso

- Asistente conversacional local: el modelo puede mantener diálogos multi-turno con hasta 32.768 tokens de contexto, adecuado para chatbots personales o internos desplegados con Ollama o LM Studio sin conexión a la nube.
- Generación de código en entornos locales: con 7,24B parámetros y cuantización de 4,25 GB, cabe en GPUs de consumo y permite autocompletado o generación de fragmentos de código en IDE mediante un servidor compatible con OpenAI.
- Automatización con tool calling: el formato `[AVAILABLE_TOOLS]` / `[TOOL_CALLS]` permite construir agentes que invoquen funciones externas (APIs, bases de datos, shell) en pipelines de automatización.
- Procesamiento de documentos largos: la ventana de 32K tokens permite resumir o extraer información de contratos, informes o artículos sin troceado agresivo.
- Prototipado rápido de aplicaciones LLM: al ser un GGUF de 4,25 GB con licencia Apache 2.0, sirve para validar ideas en local antes de migrar a modelos mayores o a infraestructura en la nube.
- Servicio de inferencia autoalojado: con `llama-server` se expone una API compatible con OpenAI en el puerto 8080, integrable en Open WebUI o en aplicaciones existentes que ya consuman dicha API.
- Educación e investigación: permite reproducir experimentos de cuantización y comparar IQ4_NL frente a K-quants en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente afirma de forma cualitativa que `IQ4_NL` supera a `Q4_K_S` en precisión con tamaño similar, sin aportar cifras de MMLU, HumanEval, GSM8K ni métricas de perplejidad.

## Requisitos de hardware

- VRAM/RAM mínima estimada: ~5,2 GB para el fichero IQ4_NL de 4,25 GB, incluyendo margen para caché KV.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para offload completo (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100, H100). En GPUs de 8 GB o más se puede cargar el modelo completo con contexto moderado.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB o más de VRAM; también es viable en modo híbrido (offload parcial a GPU + RAM del sistema).
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama, LM Studio, Jan, KoboldCpp, Open WebUI y llama-swap.
- Latencia y throughput: no disponibles en la información proporcionada. La model card indica que los I-quants son algo más lentos en CPU pura que los K-quants, y que rinden mejor con aceleración cuBLAS, rocBLAS o Metal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Mistral-7B-Instruct-v0.2-i1-GGUF (esta ficha) | 7,24B | 32.768 | IQ4_NL (4,25 GB) | Apache 2.0 | Hugging Face |
| mistralai/Mistral-7B-Instruct-v0.2 (original) | 7,24B | 32.768 | safetensors (fp16/bf16) | Apache 2.0 | Hugging Face |
| Mistral-7B-Instruct-v0.3 | 7,24B | 32.768 | safetensors y GGUF de terceros | Apache 2.0 | Hugging Face |
| Llama 3.1 8B Instruct | 8,03B | 131.072 | safetensors y GGUF de terceros | Llama 3.1 Community License | Hugging Face |

La comparación de rendimiento frente a estas alternativas no está disponible en la información proporcionada; solo se documenta la afirmación cualitativa de que IQ4_NL supera a Q4_K_S en la misma familia.

## Limitaciones y advertencias

- Riesgo de alucinación inherente a los modelos de lenguaje de 7B; no se han publicado evaluaciones de fidelidad en esta cuantización.
- La cuantización a 4 bits introduce una pérdida de precisión respecto al modelo original en fp16/bf16, aunque la model card la sitúa por encima de Q4_K_S.
- No se detalla la lista de idiomas soportados; el rendimiento fuera del inglés y de los idiomas mayoritarios de entrenamiento del modelo base no está documentado.
- La ventana de 32K tokens puede degradar la calidad en el extremo superior del contexto; conviene validar en producción.
- El tool calling depende del soporte `--jinja` del servidor y del formato exacto de prompt; no es un protocolo nativo garantizado en todos los backends.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base `mistralai/Mistral-7B-Instruct-v0.2` para confirmar obligaciones de atribución.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; conviene verificar la integridad del fichero GGUF antes de desplegarlo en producción.
- No se documentan modos de razonamiento extendido ni capacidades multimodales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Mistral-7B-Instruct-v0.2-i1-GGUF
- Fichero IQ4_NL: https://huggingface.co/ggufvault/Mistral-7B-Instruct-v0.2-i1-GGUF/resolve/main/Mistral-7B-Instruct-v0.2.i1-IQ4_NL.gguf
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2
- Perfil del autor de la cuantización: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Matriz de funcionalidades de cuantización de llama.cpp: https://github.com/ggml-org/llama.cpp/blob/master/tools/quantize/README.md (referencia citada de forma parcial en la model card)
