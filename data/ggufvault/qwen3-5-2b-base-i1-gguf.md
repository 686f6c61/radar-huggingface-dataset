# ggufvault/Qwen3.5-2B-Base-i1-GGUF

## Resumen

Qwen3.5-2B-Base-i1-GGUF es una cuantizacion GGUF en formato IQ4_XS del modelo base Qwen/Qwen3.5-2B-Base, publicada por el usuario ggufvault. El modelo original pertenece a la familia Qwen3.5 de Alibaba (arquitectura declarada como Qwen3_5ForConditionalGeneration) y esta pensado para despliegue local en entornos con recursos limitados mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI.

El repositorio ofrece una unica variante de cuantizacion no lineal IQ4_XS generada con iMatrix y con proteccion de tensores de salida y embeddings en Q8_0, calibrada con un corpus hibrido de chat, tool calling, codigo y chain-of-thought. El peso total ronda los 1.942 millones de parametros segun los metadatos del Hub (el autor indica 2,27B en la model card, discrepancia no aclarada) y el repositorio ocupa 1,4 GB.

Su relevancia practica es que permite ejecutar un modelo de ~2B en CPU o en GPUs de gama de entrada con un consumo de memoria muy bajo, manteniendo la plantilla ChatML de Qwen con soporte de herramientas y vision (image-text-to-text), lo que lo hace apto para prototipado y despliegue en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal texto-imagen-video) |
| Parametros totales | 1.942.653.248 segun metadatos del Hub; 2,27B segun la model card (dato discrepante) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (esta variante); Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repositorio hermano ggufvault/Qwen3.5-2B-Base-GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (quantized, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Qwen3_5ForConditionalGeneration, que segun la plantilla de chat embebida en el GGUF admite entradas de texto, imagen y video mediante tokens especiales de vision (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`). No se proporciona en la informacion disponible el numero de capas, dimensiones ocultas, mecanismo de atencion ni detalles del entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO).

La cuantizacion IQ4_XS se ha generado con llama.cpp usando iMatrix y perfil de proteccion de tensores denominado `kaggle_27b_q8`, con tensores de salida y embeddings fijados en Q8_0. La calibracion emplea el corpus `bartowski_v6`, descrito como mezcla hibrida de chat, herramientas, codigo y CoT, compuesta por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La plantilla de chat ChatML de Qwen (7.755 caracteres, compatible con `--jinja`) se copia del modelo base e incluye soporte de tool calling y de etiquetas think.

## Capacidades

- Generacion de texto conversacional con plantilla ChatML de Qwen.
- Soporte de tool calling / function calling mediante el formato `<tool_call>` con `<function=...>` y `<parameter=...>` definido en la plantilla Jinja.
- Capacidad multimodal texto-imagen y texto-video en la arquitectura base (tokens de vision y video presentes en la plantilla).
- Modo de razonamiento tipo thinking (la plantilla se describe como "Thinking-Ready" y el modelo base usa etiquetas think).
- Generacion de codigo y matematicas: el corpus de calibracion incluye GSM8K y Python Code Instructions, lo que sugiere cobertura de estas tareas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Compatibilidad con endpoints y runtimes: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistente local en portatil o mini-PC: con 1,4 GB de pesos IQ4_XS cabe en CPU con RAM modesta, por lo que puede ejecutarse en Ollama o llama.cpp sin GPU dedicada para tareas de resumen, redaccion y respuesta a preguntas.
- Prototipado de agentes con tool calling: la plantilla ChatML incluye el bloque de herramientas y el formato de llamada a funcion, lo que permite construir agentes basicos que invocan APIs locales en entornos de desarrollo.
- Generacion de codigo asistida en el editor: el modelo se integra en LM Studio o Jan como backend local para autocompletado y explicacion de fragmentos de Python, aprovechando la calibracion sobre instrucciones de codigo.
- Clasificacion y extraccion de informacion en documentos: al ser un modelo de 2B puede procesar lotes de textos cortos en pipelines de ETL o enrutado de tickets con latencia baja en CPU.
- Razonamiento matematico basico en entornos educativos: el corpus de calibracion incluye GSM8K y la plantilla soporta etiquetas think, adecuado para explicar problemas paso a paso en local sin coste de API.
- Despliegue en el borde con entrada de imagen: la arquitectura base admite tokens de imagen y video, por lo que puede usarse en prototipos de descripcion de imagenes o analisis de capturas en dispositivos con recursos limitados.
- Evaluacion comparativa de cuantizaciones: el repositorio sirve para medir la perdida de calidad de IQ4_XS frente a Q4_K_M o Q8_0 del repositorio hermano en tareas de chat y codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe el corpus de calibracion y no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,4 GB para los pesos IQ4_XS, mas el overhead de contexto KV; en la practica entre 2 y 3 GB segun longitud de contexto.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090); tambien funciona en A100 o H100 aunque el modelo es demasiado pequeno para aprovecharlas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna y tambien en CPU con 4 GB de RAM libre.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; no se menciona soporte de vLLM ni TGI para esta cuantizacion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-Base-i1-GGUF (este) | 1,94B-2,27B | no disponible | IQ4_XS | apache-2.0 | Multimodal texto-imagen-video, tool calling, ChatML |
| Qwen3.5-2B-Base-GGUF (ggufvault) | mismo base | no disponible | Q8_0, Q6_K, Q5_K_M, Q4_K_M | apache-2.0 | Mismo modelo base con cuantizaciones K estandar |
| Qwen/Qwen3.5-2B-Base | mismo base | no disponible | safetensors (original) | apache-2.0 | Pesos sin cuantizar, requiere mas memoria |

No se dispone de datos de rendimiento para comparar numericamente con alternativas de otros autores.

## Limitaciones y advertencias

- Al ser una cuantizacion IQ4_XS de 4 bits, existe perdida de calidad frente a los pesos originales; no se han publicado evaluaciones que cuantifiquen esa degradacion.
- Riesgo de alucinacion propio de un modelo de ~2B, especialmente en tareas de razonamiento largo o conocimiento factual.
- La model card no indica idiomas soportados ni longitud de contexto; no debe asumirse cobertura multilingue amplia ni ventanas largas.
- Discrepancia entre el numero de parametros del Hub (1,94B) y la model card (2,27B); conviene verificar antes de dimensionar despliegues.
- Licencia Apache 2.0 permisiva para uso comercial, pero el modelo base y la cuantizacion deben citarse y conservarse los avisos de licencia.
- La calibracion con un corpus concreto puede introducir sesgos hacia dominios de chat, codigo y matematicas en detrimento de otros.
- El soporte multimodal depende de que el runtime (llama.cpp/Ollama) procese correctamente los tokens de vision; no todos los clientes lo implementan para GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-2B-Base-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Repositorio hermano con K-quants: https://huggingface.co/ggufvault/Qwen3.5-2B-Base-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
