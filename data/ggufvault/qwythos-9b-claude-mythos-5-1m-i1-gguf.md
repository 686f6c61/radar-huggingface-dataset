# ggufvault/Qwythos-9B-Claude-Mythos-5-1M-i1-GGUF

## Resumen

Qwythos-9B-Claude-Mythos-5-1M-i1-GGUF es una coleccion de cuantizaciones GGUF del modelo base empero-ai/Qwythos-9B-Claude-Mythos-5-1M, publicada por el usuario ggufvault. El modelo original deriva de Qwen/Qwen3.5-9B y ha sido sometido a un fine-tuning completo supervisado (SFT) sobre el que se aplican las cuantizaciones. Su proposito es ofrecer una version ejecutable en local mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI, manteniendo las capacidades de razonamiento, tool calling y contexto largo del modelo original.

La arquitectura declarada es Qwen3_5ForConditionalGeneration con 9,41B parametros segun la model card (los metadatos del Hub reportan 8.953.803.264 pesos, ligeramente por debajo). El modelo se presenta como "uncensored" y con soporte declarado de 1M de tokens de contexto, orientado a casos de uso de razonamiento, function calling y conversaciones multi-turno. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

El repositorio ocupa 12,3 GB e incluye unicamente cuantizaciones IQ4_NL e IQ4_XS (perfil i1 con proteccion de tensores de salida/embedding mediante imatrix), no las variantes K-quant estandar, que se distribuyen en un repositorio hermano. Es relevante ahora porque permite desplegar un modelo de ~9B con contexto declarado de 1M en hardware de consumo, algo que en modelos de esta escala solo es viable con cuantizaciones agresivas como IQ4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer) |
| Parametros totales | 9,41B (model card); 8.953.803.264 segun metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1M tokens (declarado en el nombre del modelo y tags) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (perfil i1 con imatrix y proteccion de tensores) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien transformers en el modelo base) |

Datos adicionales: template de chat ChatML (Qwen / Thinking-Ready), tokens de parada `<|im_end|>` y `<|im_start|>`, calibracion con corpus bartowski_v6 (20.480 tokens, 40 chunks de 512), modelo base empero-ai/Qwythos-9B-Claude-Mythos-5-1M, lineage Qwen/Qwen3.5-9B.

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen3_5ForConditionalGeneration, es decir, un transformer decoder-only de la familia Qwen3.5 con 9,41B parametros. El modelo base fue sometido a un fine-tuning completo supervisado (SFT, "full-fine-tune" en los tags) por parte de empero-ai, y posteriormente ggufvault aplico cuantizacion GGUF con llama.cpp usando el metodo i1 (iMatrix), que protege los tensores de salida y embedding con precision Q8_0 mientras comprime el resto con cuantizacion no lineal IQ4_NL e IQ4_XS.

La calibracion se realizo con el corpus bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Esta mezcla estratifica chat multi-turno, function/tool calling, razonamiento matematico y codigo, lo que busca preservar el rendimiento en esas cuatro areas tras la cuantizacion. No se dispone de informacion sobre numero total de tokens de entrenamiento del modelo base, composicion completa del dataset de SFT ni sobre uso de RLHF o DPO.

El chat template embebido en el GGUF es Jinja2 y esta preparado para `--jinja` en llama.cpp; incluye soporte de vision y video en la plantilla (tokens `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`), aunque no se confirma que el modelo tenga capacidad multimodal efectiva. El template define la identidad "Qwythos, a model created by Empero AI" y soporta el bloque `# Tools` con `<tools>` y `<tool_call>`.

## Capacidades

- Generacion de texto conversacional con template ChatML y modo thinking-ready.
- Razonamiento y cadena de pensamiento (tag "reasoning", "CoT" en la calibracion).
- Generacion de codigo, especialmente Python (dataset de calibracion incluye instrucciones de codigo).
- Matematicas y problemas aritmeticos (dataset gsm8k en la calibracion).
- Tool calling y function calling mediante bloques `<tools>` y `<tool_call>` en el template.
- Soporte de agentes y razonamiento multi-paso (tags "tool-use", "function-calling").
- Contexto largo declarado de hasta 1M tokens (tag "1M-context", "long-context").
- Modelo "uncensored" segun los tags del autor.
- Capacidades multilingues: limitadas a ingles segun el campo language.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- El template incluye logica de vision y video, pero no hay confirmacion de que el modelo tenga pesos multimodales.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 1M tokens declarados) gracias a la ventana extendida, lo que permite mantener historiales extensos o documentacion de producto en el prompt sin truncar.
- Generacion de codigo en produccion: soporta tool calling con el formato `<tool_call>`, por lo que puede integrarse en pipelines CI/CD o asistentes de IDE que invocan funciones externas (ejecutar tests, consultar APIs) mediante el bloque de herramientas del template.
- Agentes autonomos multi-paso: los tags de tool-use y reasoning, junto con el template preparado para `# Tools`, permiten construir agentes que encadenan llamadas a funciones y razonan sobre los resultados en un bucle.
- Analisis de documentos extensos: con 1M de contexto declarado, el modelo puede procesar libros, informes legales o bases de codigo completas en una sola pasada, util para resumen, extraccion de entidades o Q&A sobre el documento.
- Asistente de matematicas y problemas cuantitativos: la calibracion incluye gsm8k y el modelo tiene tag de reasoning, adecuado para resolver problemas paso a paso en entornos educativos o de analisis financiero.
- Despliegue local en estaciones de trabajo: al estar en GGUF IQ4, puede ejecutarse en Ollama, LM Studio o llama.cpp en equipos con GPU de consumo, util para prototipado offline con datos sensibles que no pueden salir a la nube.
- Generacion de codigo Python para tareas de scripting: el dataset de calibracion incluye python_code_instructions_18k_alpaca, por lo que el modelo esta ajustado para tareas de generacion de scripts y utilidades.
- Chat sin filtros en entornos de investigacion: el tag "uncensored" indica que el modelo no aplica rechazos por contenido, adecuado para investigacion de seguridad o generacion creativa sin restricciones, con las advertencias legales correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe el corpus de calibracion y los parametros de cuantizacion (`--chunks 40`, `--chunk 512`, ~20.480 tokens), sin tablas comparativas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantizacion IQ4_NL/IQ4_XS, el tamano de pesos ronda los 5-6 GB para 9,41B parametros (4 bits por peso mas overhead de cuantizacion y proteccion Q8_0 en tensores de salida/embedding). El repositorio completo ocupa 12,3 GB porque incluye ambas variantes.
- GPU recomendadas: para contexto corto, una RTX 4060 Ti 8 GB o RTX 4070 12 GB es suficiente para IQ4_XS con KV cache moderada. Para contexto largo (cientos de miles de tokens), se requiere A100 40/80 GB, H100 80 GB o multiples GPU consumer, dado que la KV cache de un transformer de 9B con 1M de contexto es muy grande.
- Cabe en GPU consumer: si, en GPUs de 8-12 GB para contexto corto (IQ4_XS es la variante mas compacta).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todos mencionados en la model card). El template requiere `--jinja` en llama.cpp para el formato ChatML con herramientas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota sobre contexto: aunque el modelo declara 1M de tokens, la KV cache a esa longitud excede con creces la VRAM de cualquier GPU consumer; en la practica el contexto efectivo dependera del hardware y de la configuracion de cuantizacion de KV cache (q8_0, q4_0, etc.).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwythos-9B-Claude-Mythos-5-1M-i1-GGUF (este) | 9,41B | 1M declarado | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS) | Fine-tune SFT de Qwen3.5-9B, uncensored, tool calling |
| Qwen/Qwen3.5-9B (upstream) | ~9B | no disponible | Apache 2.0 (segun lineage) | safetensors, GGUF | Modelo original sin fine-tune, sin tag uncensored |
| empero-ai/Qwythos-9B-Claude-Mythos-5-1M (base) | 9,41B | 1M declarado | Apache 2.0 | safetensors | Modelo base sin cuantizar, mismo fine-tune |
| ggufvault/Qwythos-9B-Claude-Mythos-5-1M-GGUF (hermano) | 9,41B | 1M declarado | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | K-quants estandar, mayor precision, mayor tamano |

La comparativa se limita a variantes del mismo modelo y su upstream, ya que no se proporcionan datos de rendimiento frente a otros modelos de la misma categoria (por ejemplo, Llama 3.1 8B o Mistral 7B) que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero al ser un fine-tune "uncensored" sobre Qwen3.5, es esperable que reproduzca sesgos del corpus de entrenamiento y que no aplique filtros de seguridad, lo que incrementa el riesgo de contenido inapropiado.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; los modelos de ~9B con cuantizacion IQ4 tienden a incrementar la tasa de alucinacion respecto a la version en precision completa.
- Limitaciones de contexto o idioma: el modelo solo declara ingles (`language: en`); el rendimiento en castellano no esta garantizado. El contexto de 1M es declarado pero no verificado en benchmarks, y su uso efectivo esta limitado por la VRAM disponible para KV cache.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no hay restricciones adicionales conocidas. Sin embargo, el caracter "uncensored" puede implicar responsabilidad legal del desplegador sobre el contenido generado.
- Caveats para produccion: la cuantizacion IQ4_NL/IQ4_XS introduce perdida de precision frente a Q8_0 o al modelo en safetensors; para tareas sensibles a exactitud (matematicas, codigo critico) se recomienda validar contra el modelo base. El template incluye logica de vision/video que puede no corresponder a capacidades reales del modelo, lo que puede causar errores si se envian imagenes. La fecha de creacion del repositorio (2026-12-14) y el lineage Qwen3.5-9B no son verificables de forma independiente en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/ggufvault/Qwythos-9B-Claude-Mythos-5-1M-i1-GGUF
- Modelo base: https://huggingface.co/empero-ai/Qwythos-9B-Claude-Mythos-5-1M
- Upstream Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio hermano con K-quants estandar: https://huggingface.co/ggufvault/Qwythos-9B-Claude-Mythos-5-1M-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion bartowski: https://huggingface.co/datasets/bartowski/calibration_datav5
- Dataset teknium/OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset openai/gsm8k: https://huggingface.co/datasets/openai/gsm8k
- Dataset iamtarun/python_code_instructions_18k_alpaca: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
