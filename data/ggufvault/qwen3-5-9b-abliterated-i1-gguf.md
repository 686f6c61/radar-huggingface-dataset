# ggufvault/Qwen3.5-9B-abliterated-i1-GGUF

## Resumen

Qwen3.5-9B-abliterated-i1-GGUF es una cuantizacion GGUF de pesos completos publicada por el usuario ggufvault el 15 de diciembre de 2026, derivada de lukey03/Qwen3.5-9B-abliterated, que a su vez procede del modelo base Qwen/Qwen3.5-9B. Se trata de un modelo de generacion de texto de 8.953.803.264 parametros (8,95 B) con arquitectura Qwen3_5ForCausalLM y una ventana de contexto maxima de 262.144 tokens, empaquetado en formato GGUF con cuantizaciones IQ4_NL e IQ4_XS para su ejecucion en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La variante "abliterated" indica que el modelo upstream ha sido modificado para eliminar la direccion de rechazo (refusal), de modo que el modelo no declina peticiones que normalmente filtrarian los modelos alineados. Esta ficha documenta la distribucion cuantizada i1-GGUF con proteccion de tensores Q8_0 en embeddings y salida, calibrada con el corpus bartowski_v6 de GGUFVault (mezcla de chat, tool calling, codigo y cadena de pensamiento).

Su relevancia actual es practica: ofrece un modelo conversacional de ~9 B con contexto de 256 K y plantilla ChatML con soporte de llamada a herramientas y etiquetas think, listo para despliegue local en hardware consumer. La licencia declarada por el repositorio es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (`qwen3_5_text`), transformer causal para texto |
| Parametros totales | 8.953.803.264 (~8,95 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (edicion i1-GGUF con iMatrix y proteccion de tensores Q8_0 en embeddings y salida) |
| Idiomas soportados | en (segun metadatos del Hub) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien declarado `transformers` y `quantized`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal de la familia Qwen 3.5 (`Qwen3_5ForCausalLM`), con plantilla de chat ChatML etiquetada como "Thinking-Ready" y copiada de lukey03/Qwen3.5-9B-abliterated (7.756 caracteres, compatible con `--jinja`). Los tokens de parada o EOS indicados son `<|im_end|>` y `<|im_start|>`. La plantilla Jinja embebida en `tokenizer.chat_template` contempla ademas contenido multimodal (imagen y video con marcadores `<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`, `<|video_pad|>`), aunque el modelo se distribuye con pipeline de generacion de texto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset original ni sobre fases de RLHF o DPO. La innovacion propia de esta distribucion es el proceso de cuantizacion: cuantizaciones no lineales compactas de tipo `IQ*` construidas con llama.cpp y un perfil de proteccion de tensores (`sota_protect`) sobre el corpus de calibracion bartowski_v6 (GGUFVault v6 Hybrid: chat, tool, codigo y CoT). Ese corpus combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`, procesado con `--chunks 40` y `--chunk 512` (unos 20.480 tokens de calibracion). El repositorio ocupa 12,3 GB y las cuantizaciones estaticas estandar (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) se publican en un repositorio separado, ggufvault/Qwen3.5-9B-abliterated-GGUF.

## Capacidades

- Generacion de texto conversacional multi-turno con hasta 262.144 tokens de contexto.
- Formato de prompt ChatML con soporte de bloque de herramientas (`<tools>` / `{tools_json}`) y emision de `<tool_call>` con argumentos JSON, es decir, llamada a funciones.
- Plantilla de chat marcada como compatible con modo de razonamiento (etiquetas think), heredada del modelo base Qwen 3.5.
- Generacion de codigo: el corpus de calibracion incluye instrucciones de codigo Python, aunque no hay evaluacion publicada de esta cuantizacion concreta.
- Razonamiento matematico y cadena de pensamiento: `openai/gsm8k` esta presente en la mezcla de calibracion.
- Variante "abliterated": el modelo upstream no filtra contenidos por direccion de rechazo.
- La plantilla Jinja incluye logica de conteo y renderizado de imagen y video; no se documenta si el modelo GGUF conserva capacidades de vision efectivas.
- Idiomas: metadatos limitados a ingles.

## Casos de uso

- Asistente local conversacional: ejecutar el GGUF en Ollama o LM Studio con la plantilla ChatML embebida y una ventana de 256 K para mantener hilos largos de conversacion sin reescribir el prompt.
- Integracion en agentes con herramientas: la plantilla contempla bloque de herramientas y emision de `<tool_call>`, lo que permite conectar el modelo a herramientas locales (busqueda, calculo, shell) en un bucle multi-paso.
- Generacion y revisión de codigo en entornos sin GPU de datacenter: con 8,95 B de parametros cabe en una GPU consumer o en CPU con `IQ4_XS`, util en pipelines de CI/CD que requieren un LLM local para resumenes de diffs o borradores de pruebas.
- Analisis de documentos extensos: el contexto de 262.144 tokens permite pasar contratos, informes o logs completos en una sola peticion, siempre que la VRAM disponible permita el KV cache correspondiente.
- Investigacion sobre alineacion y jailbreaks: al ser una version abliterated, sirve como caso de estudio controlado para comparar tasas de rechazo frente al Qwen3.5-9B original en experimentos de seguridad.
- Prototipado offline o con requisitos de privacidad: todos los archivos GGUF se ejecutan en local con llama.cpp, sin telemetria de un proveedor externo, apto para entornos con datos sensibles que no pueden salir de la red.
- Aplicaciones creativas sin restricciones tematicas: la variante abliterated es adecuada para ficcion o escritura con temas que un modelo alineado rechazaria, con la advertencia de que se elimina el filtro de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el corpus de calibracion y los parametros de cuantizacion, pero no reporta metricas (MMLU, HumanEval, GSM8K ni perplexity) para esta distribucion ni para el modelo upstream.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 8,95 B en cuantizacion escalera de 4 bits como `IQ4_XS` ocupa del orden de 5 a 6 GB en pesos; `IQ4_NL` algo mas (en torno a 5,3 a 6 GB). A eso hay que anadir el KV cache, que crece con el contexto y la arquitectura; con 262.144 tokens el cache es muy grande, de modo que el contexto completo exige hardware de datacenter.
- GPU recomendadas para el contexto completo: A100/H100 80 GB o multiplas GPU; para contextos moderados (8 K a 32 K) basta una GPU de 16 a 24 GB.
- GPU consumer: cabe en RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090 (24 GB) y similares, con margen para KV cache razonable. En GPU de 8 GB (RTX 3060 Ti, RTX 4060) solo con contextos cortos y gestion parcial del offload a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI segun la model card; vLLM y TGI no se mencionan como soportados para este formato GGUF.
- Latencia y throughput estimados: no disponibles. Dependen del hardware, del numero de capas descargadas a CPU y del tamano de contexto en uso. El repo ocupa 12,3 GB, lo que da una referencia del espacio total en disco para todos los ficheros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato disponible | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen3.5-9B-abliterated-i1-GGUF | 8,95 B | 262.144 | apache-2.0 | GGUF (IQ4_NL, IQ4_XS) | Esta ficha; cuantizacion iMatrix con proteccion Q8_0 |
| ggufvault/Qwen3.5-9B-abliterated-GGUF | 8,95 B | 262.144 | apache-2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Mismo autor y base; cuantizaciones K-quants estaticas estandar |
| lukey03/Qwen3.5-9B-abliterated | 8,95 B | 262.144 | no disponible en la informacion aportada | safetensors (presumible) | Modelo base sin cuantizar del que derives este repo |
| Qwen/Qwen3.5-9B | no disponible en la informacion aportada | 262.144 (heredado) | no disponible en la informacion aportada | safetensors (presumible) | Modelo original no abliterated |

Comparativa de rendimiento: no disponible, al no existir benchmarks publicados en la informacion suministrada.

## Limitaciones y advertencias

- La variante abliterated elimina deliberadamente el filtro de rechazo heredado del Qwen3.5-9B original; es previsible que genere contenido sensible, ofensivo o no apto para entornos de produccion sin moderacion adicional.
- La abliteracion puede degradar capacidades instruccionales y de coherencia respecto al modelo alineado original; no hay mediciones publicadas que cuantifiquen esa perdida.
- Riesgo de alucinacion propio de un modelo de 8,95 B; el contexto de 262.144 tokens no garantiza uso fiable de toda la ventana sin evaluacion especifica.
- Los metadatos del Hub declaran solo ingles como idioma; el rendimiento en castellano no esta documentado.
- La cuantizacion a 4 bits introduce perdida de precision adicional sobre la abliteracion; los IQ4_XS son las variantes mas agresivas del catalogo i1-GGUF.
- La licencia declarada en el repositorio es apache-2.0, pero no se documenta la licencia de lukey03/Qwen3.5-9B-abliterated ni si la abliteracion puede entrar en conflicto con terminos del modelo base Qwen; conviene verificarlo antes de uso comercial.
- Aunque la plantilla Jinja incluye codigo para imagen y video, el pipeline se declara como `text-generation` y no se documenta soporte multimodal efectivo en este GGUF.
- La cuantizacion i1-GGUF es de un tercero (ggufvault) y no del autor original del modelo; el corpus de calibracion es limitado (unos 20.480 tokens).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-9B-abliterated-i1-GGUF
- Modelo base cuantizado: https://huggingface.co/lukey03/Qwen3.5-9B-abliterated
- Modelo original Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Version con K-quants estaticos: https://huggingface.co/ggufvault/Qwen3.5-9B-abliterated-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion bartowski: https://huggingface.co/datasets/bartowski/calibration_datav5
- Dataset `teknium/OpenHermes-2.5`: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset `openai/gsm8k`: https://huggingface.co/datasets/openai/gsm8k
- Dataset `iamtarun/python_code_instructions_18k_alpaca`: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
