# ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF es una version cuantizada en formato GGUF del modelo xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic, publicada por el usuario ggufvault. Se trata de una destilacion de 9.410 millones de parametros (9,41B) construida sobre la arquitectura Qwen3_5ForConditionalGeneration y orientada a generacion de texto conversacional con capacidad de razonamiento. El modelo upstream deriva de Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B, segun la propia model card.

La relevancia de esta publicacion es practica: ofrece pesos ya convertidos a K-Quants estaticos (Q8_0, Q6_K, Q5_K_M y Q4_K_M) listos para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, sin necesidad de realizar la conversion uno mismo. El repo ocupa 31,7 GB e incluye una plantilla de chat ChatML compatible con modo thinking y con llamadas a herramientas.

El modelo se distribuye bajo licencia Apache 2.0, soporta seis idiomas (ingles, chino, coreano, japones, espanol y ruso) y esta pensado para despliegue local en hardware de consumo o en servidores modestos, dado su tamano de 9,41B parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer denso) |
| Parametros totales | 9,41B (9.197.093.888 segun metadatos del Hub) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes iMatrix iQuant (IQ4_NL, IQ4_XS, IQ3_M, etc.) en repo separado |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer denso de 9,41B parametros. La model card no detalla el numero de capas, dimensiones de atencion ni la ventana de contexto nativa. El linaje indicado es Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B, sobre el que xtools-at aplico un proceso de "uncensoring" y posteriormente ggufvault realizo la cuantizacion.

Los tags del repositorio mencionan tecnicas de entrenamiento como distillation, SFT, RL y GSPO (Group Sequence Policy Optimization), lo que sugiere que el modelo base fue sometido a destilacion desde un modelo mayor de la familia DeepSeek y a un ajuste por refuerzo. No se especifica el numero de tokens de entrenamiento ni la composicion del dataset. La cuantizacion se realizo mediante llama.cpp con K-Quants estaticos, usando un corpus de calibracion denominado bartowski_v6 (mezcla de chat multi-turno, tool calling, chain-of-thought matematico y codigo) con 40 chunks de 512 tokens, aproximadamente 20.480 tokens de calibracion.

La plantilla de chat es ChatML con soporte de modo thinking y de tool calling mediante bloques `<tool_call>`. Los tokens de parada son `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento con modo thinking (etiquetas think en la plantilla).
- Soporte de tool calling / function calling mediante bloques `<tool_call>` con argumentos JSON.
- Capacidad de agentes y razonamiento multi-paso inferida del soporte de tool calling y del modo thinking.
- Capacidades multilingues en seis idiomas: ingles, chino, coreano, japones, espanol y ruso.
- La plantilla Jinja2 embebida incluye manejo de imagenes y videos (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`), lo que indica que la arquitectura base contempla entrada multimodal, aunque la model card no confirma que este checkpoint concreto tenga pesos de vision funcionales.
- Ajuste "uncensored/heretic" que reduce los rechazos del modelo en temas sensibles.

## Casos de uso

- Asistente local en escritorio: el modelo puede ejecutarse en Ollama o LM Studio con cuantizacion Q4_K_M, ocupando aproximadamente 5-6 GB de VRAM, lo que permite tener un asistente conversacional privado en un portatil con GPU consumer.
- Generacion de codigo con tool calling: la plantilla soporta function calling, por lo que puede integrarse en pipelines que invoquen herramientas externas (ejecucion de codigo, consultas a APIs) y encadenar pasos de razonamiento.
- Razonamiento matematico asistido: el modo thinking y el calibrado con gsm8k sugieren buen desempeno en problemas de varios pasos, util para tutoria o resolucion de ejercicios.
- Atencion al cliente multilingue: al soportar espanol, ingles, chino, coreano, japones y ruso, puede desplegarse como chatbot en entornos con usuarios internacionales.
- Generacion aumentada por recuperacion (RAG) en local: el modelo cabe en GPUs modestas y puede combinarse con bases vectoriales para responder sobre documentacion interna sin enviar datos a la nube.
- Prototipado de agentes: su soporte de tool calling y modo thinking permite construir agentes sencillos con bucles de razonamiento-accion en entornos de investigacion.
- Evaluacion de modelos "uncensored": util para investigadores que estudian el efecto del ajuste de rechazo sobre el comportamiento del modelo en tareas sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe el corpus de calibracion usado durante la cuantizacion, sin cifras de MMLU, HumanEval, GSM8K ni comparaciones numericas.

## Requisitos de hardware

- VRAM estimada para inferencia (9,41B parametros):
  - Q8_0: aproximadamente 10-11 GB.
  - Q6_K: aproximadamente 7,5-8,5 GB.
  - Q5_K_M: aproximadamente 6,5-7,5 GB.
  - Q4_K_M: aproximadamente 5,5-6,5 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 con contexto amplio; RTX 3090/4080 (16-24 GB) para Q6_K; RTX 4070/3080 (12 GB) para Q5_K_M o Q4_K_M.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o superiores usando Q4_K_M o cuantizaciones iQuant mas agresivas (IQ4_XS, IQ3_M) del repo i1-GGUF.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. El repo indica compatibilidad con endpoints y con `--jinja` para la plantilla de chat.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo, por lo que la comparacion se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic (GGUF) | 9,41B | no disponible | apache-2.0 | GGUF | Este modelo; cuantizado por ggufvault |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic | 9,41B | no disponible | apache-2.0 | safetensors | Modelo base sin cuantizar |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B | no disponible | no disponible | no disponible | no disponible | Linaje upstream citado en la model card |
| Qwen3.5-9B (familia base) | ~9B | no disponible | no disponible | no disponible | Arquitectura de referencia Qwen3_5ForConditionalGeneration |

No se han proporcionado datos de otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- El ajuste "uncensored/heretic" reduce los filtros de seguridad, por lo que el modelo puede producir contenido sensible o inapropiado; no es recomendable para aplicaciones de cara al publico sin capas de moderacion adicionales.
- Riesgo de alucinacion no cuantificado: al no haber benchmarks publicados, no se conoce su fiabilidad en tareas factuales.
- La longitud de contexto no esta especificada en la model card; conviene verificarla antes de desplegar en casos que requieran ventanas largas.
- Aunque la plantilla Jinja2 menciona imagenes y videos, no se confirma que este checkpoint tenga capacidades de vision funcionales; probablemente sean restos de la arquitectura base.
- El modelo es una destilacion de 9,41B de un modelo mayor de DeepSeek; su rendimiento real puede diferir del modelo original y no hay evaluaciones publicadas que lo respalden.
- La licencia Apache 2.0 permite uso comercial, pero el origen "uncensored" y la falta de documentacion sobre el dataset de entrenamiento introducen incertidumbre sobre el cumplimiento en entornos regulados.
- El repo ocupa 31,7 GB; descargar todas las cuantizaciones puede ser costoso en ancho de banda.
- No se especifica el proceso de cuantizacion para las variantes iQuant; esas cuantizaciones estan en un repo separado y no se han evaluado aqui.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Linaje upstream: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B
- Variantes iQuant: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
