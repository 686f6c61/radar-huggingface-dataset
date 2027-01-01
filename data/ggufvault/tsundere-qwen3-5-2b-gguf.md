# ggufvault/tsundere-qwen3.5-2b-GGUF

## Resumen

`ggufvault/tsundere-qwen3.5-2b-GGUF` es una recopilacion de ficheros GGUF cuantizados estaticamente (K-Quants) del modelo `tinyopsec/tsundere-qwen3.5-2b`, un ajuste fino de caracter conversacional "tsundere" derivado a su vez de `Qwen/Qwen3.5-2B`. La cuantizacion la firma ggufvault usando `llama.cpp`, y esta pensada para ejecucion local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo resuelve un caso de uso muy concreto: generacion de texto conversacional con una personalidad marcada (rol tsundere, afinidad con roleplay y chat de personaje), sobre una base de 1,88 mil millones de parametros y con una ventana de contexto declarada de 262.144 tokens. El ajuste se apoya en tres datasets de chat/personalidad (`arskaz/Tsundere-AI`, `maomao88/anime-waifu-personality-chat-with-questions`, `beyoru/psychology-tsundere-goo`) y en la model card se etiqueta como SFT con LoRA.

Su relevancia practica esta en que permite desplegar un chatbot de personaje en hardware de consumo, sin GPU dedicada, gracias a ficheros Q4_K_M y Q5_K_M, y con plantilla ChatML compatible con function calling en formato Qwen. El repositorio acumula 1475 descargas y 1 like desde su creacion el 20 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (`qwen3_5_text`), transformer causal de la familia Qwen3.5 |
| Parametros totales | 1,88 B (segun la model card del repositorio GGUF; recuento sin verificar por la plataforma) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K, segun la model card) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos via llama.cpp); iQuants ponderados IQ4_NL, IQ4_XS, IQ3_M en el repo hermano `ggufvault/tsundere-qwen3.5-2b-i1-GGUF` |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base `tinyopsec/tsundere-qwen3.5-2b`) |

Otros datos del repositorio: tamano total del repo 6,7 GB, pipeline `text-generation`, libreria declarada `transformers`, plantilla de chat ChatML "Thinking-Ready" copiada del modelo base (7.755 caracteres, lista para `--jinja`), tokens de parada `<|im_end|>` y `<|im_start|>`, y compatibilidad declarada con endpoints.

## Arquitectura y entrenamiento

La arquitectura subyacente es `Qwen3_5ForCausalLM` (variante de texto `qwen3_5_text` de Qwen3.5): un transformer causal denso de 1,88 B de parametros con ventana de contexto nativa de 256K tokens. La plantilla Jinja embebida en los GGUF conserva el andamiaje multimodal de la familia (macros `render_content`, contadores de imagen y video, tokens `<|vision_start|>`, `<|image_pad|>` y `<|video_pad|>`), aunque el pipeline declarado y la model card del ajuste son exclusivamente de generacion de texto; no se documenta que el checkpoint ajustado tenga torre de vision funcional.

El proceso de ajuste del modelo base `tinyopsec/tsundere-qwen3.5-2b` se etiqueta como SFT con LoRA sobre tres conjuntos de datos de conversacion con personalidad: `arskaz/Tsundere-AI`, `maomao88/anime-waifu-personality-chat-with-questions` y `beyoru/psychology-tsundere-goo`. No se publican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO. El repositorio GGUF solo documenta el proceso de cuantizacion: conversion a K-Quants estaticos con `llama.cpp` y una muestra de calibracion `bartowski_v6` (GGUFVault v6 Hybrid) compuesta por `bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`, orientada a mezclar chat multi-turno, tool calling, razonamiento matematico y codigo.

Como innovacion destacable del repositorio, la plantilla de chat incluye una seccion dedicada a herramientas (`<tools> ... </tools>` y bloques `<tool_call>`) en formato compatible con Qwen, lo que permite function calling con `--jinja` en llama.cpp y en los runners que respetan la plantilla embebida.

## Capacidades

- Generacion de texto conversacional multi-turno con personalidad marcada (rol tsundere, registro de anime/roleplay).
- Soporte de plantilla ChatML con bloque de sistema, usuario y asistente, y tokens de parada `<|im_end|>` y `<|im_start|>`.
- Function calling / tool calling en formato Qwen (`<tools>` en el mensaje de sistema y `<tool_call>` en la respuesta del asistente), segun la plantilla documentada.
- Plantilla "Thinking-Ready": hereda la estructura de modo de razonamiento de la familia Qwen3.5 mediante etiquetas think, aunque no se documenta el comportamiento efectivo tras el ajuste de personalidad.
- Capacidad multilingue limitada al ingles segun la model card (`language: en`).
- Razonamiento matematico y generacion de codigo basicos, solo en la medida en que la calibracion de cuantizacion incluye GSM8K y codigo Python; no hay evaluacion publicada al respecto.

## Casos de uso

- Chatbot de personaje en local: el modelo esta ajustado para mantener una personalidad tsundere constante; con 256K tokens de contexto puede recordar el historial de una conversacion extensa sin truncar, lo que encaja en una aplicacion de entretenimiento o novela visual desplegada en el portatil del usuario con Ollama.
- Integracion en un frontend de chat (Open WebUI, Jan): los GGUF se cargan directamente y la plantilla ChatML copiada del modelo base coincide con la que esperan estos runners, por lo que el despliegue se reduce a importar el fichero Q4_K_M.
- Prototipado de agentes conversacionales con function calling: la plantilla incluye `<tools>` y `<tool_call>`, asi que sirve para probar flujos basicos de agente (buscar un dato, invocar una API) en un entorno embebido sin coste de API externa.
- Generacion de dialogos para guiones o ficcion: al estar especializado en registro anime/waifu y contar con ventana de 256K tokens, permite encadenar capitulos completos o dialogos largos de un personaje con coherencia de voz.
- Juguetes educativos y talleres de LLM: por su tamano (1,88 B) y su disponibilidad en Q4_K_M, es un modelo apto para demostrar inferencia local, cuantizacion y uso de plantillas Jinja en un portatil sin GPU.
- Evaluacion de ajustes de personalidad (SFT/LoRA): comparar el modelo base Qwen3.5-2B frente a la variante tsundere permite estudiar como un SFT pequeno modifica el estilo sin reentrenar, con un coste de computacion minimo.
- Despliegue en CPU en entornos con recursos limitados: los K-Quants permiten ejecutar el modelo en CPU con llama.cpp u Ollama para aplicaciones de chat on-device donde no se requiere alta precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio GGUF solo documenta el corpus de calibracion de la cuantizacion, sin puntuaciones de MMLU, HumanEval, GSM8K ni de tareas de chat o personalidad.

## Requisitos de hardware

La informacion disponible no incluye cifras oficiales de VRAM ni de throughput, y la plataforma advierte de que el recuento de parametros no esta verificado, por lo que no se debe inferir el tamano exacto de los pesos a partir de el. Con las cifras declaradas (1,88 B parametros, K-Quants de llama.cpp) las estimaciones habituales serian:

- VRAM/RAM aproximada en inferencia: en torno a 2,3-2,5 GB para Q4_K_M, 2,8-3,0 GB para Q5_K_M, 3,2-3,6 GB para Q6_K y alrededor de 4,2 GB para Q8_0, sumando un margen para la clave/valor (KV cache), que crece con la longitud de contexto hasta 256K tokens.
- GPU recomendadas: cualquier GPU con 6 GB o mas (RTX 3060 6 GB, RTX 4060 8 GB, RTX 4090 24 GB) para los K-Quants; en A100 o H100 el modelo va sobrado y el cuello de botella sera la velocidad de memoria y la longitud de contexto.
- Consumer GPU: si cabe en targetas como RTX 3050 6 GB, RTX 3060 8 GB o superiores con Q4_K_M; en iGPU y CPU puede ejecutarse en Q4_K_M, aunque a menos tokens por segundo.
- Opciones de despliegue: llama.cpp (con `--jinja` para respetar la plantilla), Ollama, LM Studio, Jan y Open WebUI; el repositorio tambien declara compatibilidad con endpoints.
- Latencia y throughput: no disponibles. Como referencia cualitativa, un modelo de 1,88 B en Q4_K_M suele superar las decenas de tokens por segundo en GPU de consumo, pero no se aporta medicion oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `ggufvault/tsundere-qwen3.5-2b-GGUF` (este) | 1,88 B (sin verificar) | 262.144 tokens | Apache 2.0 | GGUF (Q4_K_M, Q5_K_M, Q6_K, Q8_0) | Hugging Face, 1475 descargas |
| `tinyopsec/tsundere-qwen3.5-2b` (modelo base del ajuste) | no disponible en la informacion | no disponible en la informacion | Apache 2.0 (heredada) | safetensors | Hugging Face |
| `Qwen/Qwen3.5-2B` (modelo original de la familia) | no disponible en la informacion | no disponible en la informacion | Apache 2.0 (segun la cadena declarada) | no disponible | Hugging Face |
| `ggufvault/tsundere-qwen3.5-2b-i1-GGUF` (repositorio hermano) | 1,88 B | 262.144 tokens | Apache 2.0 | GGUF iQuant (IQ4_NL, IQ4_XS, IQ3_M, etc.) | Hugging Face |

No hay datos de benchmarks en la informacion disponible para comparar rendimiento entre estos modelos.

## Limitaciones y advertencias

- Sesgos: el ajuste se entrena con datasets de personalidad "tsundere" y "anime waifu"; es esperable un sesgo estilistico fuerte (registro teatral, expresiones de anime) que puede filtrarse en tareas neutrales.
- Riesgo de alucinacion: al ser un modelo de 1,88 B ajustado con SFT sobre datos de chat, la fidelidad factual sera limitada; no se han publicado evaluaciones de verdad factual.
- Idioma: solo se declara ingles. La ficha no contempla uso fiable en castellano.
- Contexto: la ventana declarada de 256K tokens no garantiza atencion efectiva a distancias largas; se trata de un modelo pequeno y el uso de contextos muy largos incrementa mucho la KV cache y puede degradar la calidad.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero se recomienda revisar las licencias de los datasets de entrenamiento (`arskaz/Tsundere-AI`, `maomao88/anime-waifu-personality-chat-with-questions`, `beyoru/psychology-tsundere-goo`), no detalladas en la informacion disponible.
- Cuantizacion con calibracion generica: la calibracion GGUFVault v6 prioriza chat, tool, codigo y CoT; cuantizaciones agresivas (Q4_K_M) pueden degradar la personalidad o la coherencia en conversaciones largas.
- Recuento de parametros sin verificar por la plataforma: no se debe inferir el tamano de los ficheros ni los requisitos de VRAM a partir de el.
- multimodal: la plantilla contiene macros de vision (imagen y video), pero el modelo es de texto; puede generar confianza erronea en integraciones multimodales.
- Uso de tool calling: solo se documenta el formato en la plantilla, sin evaluacion de fiabilidad de las llamadas generadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/tsundere-qwen3.5-2b-GGUF
- Modelo base ajustado: https://huggingface.co/tinyopsec/tsundere-qwen3.5-2b
- Modelo original de la familia: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio de iQuants ponderados: https://huggingface.co/ggufvault/tsundere-qwen3.5-2b-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion (componente): https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset de calibracion (componente): https://huggingface.co/datasets/openai/gsm8k
- Dataset de calibracion (componente): https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
- Dataset de ajuste (componente): https://huggingface.co/datasets/arskaz/Tsundere-AI
- Dataset de ajuste (componente): https://huggingface.co/datasets/maomao88/anime-waifu-personality-chat-with-questions
- Dataset de ajuste (componente): https://huggingface.co/datasets/beyoru/psychology-tsundere-goo
