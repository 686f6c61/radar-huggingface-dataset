# ggufvault/OmniCoder-9B-GGUF

## Resumen

OmniCoder-9B-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal Tesslate/OmniCoder-9B, un modelo de 9,41B de parametros (segun la model card; 8.953.803.264 parametros en los metadatos del Hub) derivado de Qwen/Qwen3.5-9B y afinado por Tesslate para tareas de codigo y agentes. La cuantizacion la realiza ggufvault, un proyecto especializado en conversiones estaticas de llama.cpp con corpus de calibracion hibrido, y se publica bajo licencia Apache 2.0.

El modelo combina entrada de texto e imagen mediante el pipeline `image-text-to-text` y una arquitectura `Qwen3_5ForConditionalGeneration`, con soporte de plantilla ChatML de Qwen y etiquetas think para razonamiento. Su relevancia practica reside en que ofrece una opcion de despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con cuantizaciones Q8_0, Q6_K, Q5_K_M y Q4_K_M para ajustar el consumo de memoria al hardware disponible.

El repositorio suma 2.437 descargas y 1 like en el momento de redactar esta ficha, y ocupa 32,0 GB, lo que incluye los distintos ficheros GGUF y el proyector multimodal `mmproj` necesario para el procesamiento de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal texto-imagen) |
| Parametros totales | 9,41B segun la model card; 8.953.803.264 en metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas); IQ4_NL, IQ4_XS, IQ3_M en repo i1-GGUF separado |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF con proyector mmproj |
| Modelo base | Tesslate/OmniCoder-9B |
| Linea upstream | Qwen/Qwen3.5-9B |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 7.756 caracteres, compatible con `--jinja` |
| Tokens de parada | `<\|im_end\|>`, `<\|im_start\|>` |
| Metodo de cuantizacion | GGUF estatico con llama.cpp + mmproj |
| Tamano del repositorio | 32,0 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura condicional de Qwen 3.5 para generacion multimodal, es decir, un modelo de lenguaje transformer acoplado a un encoder de vision que se invoca mediante tokens especiales de vision (`<\|vision_start\|>`, `<\|image_pad\|>`, `<\|vision_end\|>`) y, segun la plantilla Jinja incluida, tambien de video (`<\|video_pad\|>`). El prompt se formatea con plantilla ChatML de Qwen, lista para razonamiento con etiquetas think, y el modelo base fue objeto de fine-tuning supervisado (SFT) por parte de Tesslate a partir de Qwen3.5-9B.

La informacion sobre el entrenamiento del modelo original es limitada: la model card indica que el fine-tuning incluye datos de codigo y agentes, pero no detalla numero de tokens, composicion del dataset ni si se aplico RLHF o DPO. Si se documenta el proceso de cuantizacion de esta version: calibracion con el corpus `bartowski_v6` (GGUFVault v6 Hybrid, mezcla de chat, herramientas, codigo y cadena de pensamiento) compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, ejecutado con `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibracion). Las cuantizaciones ponderadas iMatrix (IQ4_NL, IQ4_XS, IQ3_M) se publican en un repositorio aparte.

## Capacidades

- Generacion de texto y razonamiento conversacional con plantilla ChatML y modo de razonamiento (etiquetas think).
- Generacion y edicion de codigo en ingles, con fine-tuning especifico para tareas de programacion.
- Comprension de imagenes y entrada multimodal (pipeline image-text-to-text), con soporte de video en la plantilla de chat.
- Soporte de function calling / tool calling mediante el formato `<tool_call>` con argumentos JSON, documentado en la model card.
- Compatibilidad con flujos de agente y razonamiento multi-paso, segun las etiquetas `agent` y `code` del repositorio.
- Capacidades matematicas orientadas a competicion, respaldadas por los resultados de AIME 2025 reportados del modelo base.
- Multilingue limitado: la model card solo declara ingles (`en`).

## Casos de uso

- Asistente de programacion en local: el modelo puede integrarse en un editor o terminal mediante Ollama o llama.cpp para autocompletar y explicar codigo sin conexion, aprovechando que las cuantizaciones Q4_K_M y Q5_K_M caben en GPU de consumo.
- Revision de capturas y diagramas de arquitectura: con el proyector mmproj y el pipeline image-text-to-text, el modelo puede describir diagramas o extraer fragmentos de codigo de una captura de pantalla durante una revision tecnica.
- Pipelines de CI/CD con agentes: el soporte de tool calling en formato JSON permite que el modelo invoque herramientas (ejecucion de tests, consultas a repositorio) dentro de un bucle de agente.
- Automatizacion de atencion al desarrollador: conversaciones multi-turno sobre documentacion de API o errores de compilacion, con la plantilla ChatML lista para usar en Open WebUI.
- Prototipado de agentes de investigacion: combinacion de razonamiento con etiquetas think y entrada multimodal para analizar articulos con figuras y resumir resultados.
- Generacion de codigo en entornos sin conexion: despliegue en estaciones de trabajo aisladas mediante LM Studio o Jan, con cuantizacion Q8_0 para maxima fidelidad o Q4_K_M para equipos con menos VRAM.
- Fine-tuning posterior: al estar bajo Apache 2.0 y con pesos en safetensors disponibles en el repositorio base Tesslate/OmniCoder-9B, puede servir de punto de partida para adaptaciones especificas.

## Benchmarks y rendimiento

La model card de esta version GGUF incluye resultados del modelo base Tesslate/OmniCoder-9B para AIME 2025. No se publican resultados de MMLU, HumanEval, GSM8K ni de capacidades multimodales en la informacion disponible.

| Benchmark | Puntuacion |
|---|---|
| AIME 2025 (pass@5) | 90 |
| AIME 2025 (pass@1) | 83,8 |
| AIME 2025 (pass@3) | 86,4 |
| AIME 2025 (pass rate) | 28,1 |

No hay tablas comparativas de benchmarks del modelo cuantizado frente a otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: no se aportan cifras oficiales. Como referencia del orden de magnitud para un modelo multimodal de 9,41B, Q8_0 suele situarse en torno a 10 GB, Q6_K en torno a 8 GB, Q5_K_M en torno a 7 GB y Q4_K_M en torno a 6 GB, mas el proyector mmproj y la KV cache (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: no especificadas. Para uso local, una RTX 4090 (24 GB) o tarjetas con 12-16 GB permiten cuantizaciones altas; en datacenter, A100 y H100 permiten cargar todas las variantes con holgura.
- GPU de consumo: cabe en RTX 3090, RTX 4090 y RTX 4080 (16 GB) con las cuantizaciones Q4_K_M a Q8_0; con GPU de 8 GB sera necesario recurrir a Q4_K_M y a la parte no ubicada en GPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; tambien llama.cpp con `--jinja` para la plantilla de chat. El repositorio declara compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| OmniCoder-9B-GGUF (este) | 9,41B | no disponible | Apache 2.0 | GGUF (+ mmproj) | Multimodal, tool calling, ingles |
| Tesslate/OmniCoder-9B | 9,41B (base) | no disponible | Apache 2.0 | safetensors | Version original sin cuantizar |
| Qwen/Qwen3.5-9B | 9B (linea base) | no disponible | no disponible en la informacion | no disponible | Modelo upstream |
| ggufvault/OmniCoder-9B-i1-GGUF | 9,41B | no disponible | Apache 2.0 | GGUF iMatrix (IQ4_NL, IQ4_XS, IQ3_M) | Variante ponderada del mismo modelo |

No se dispone de datos de rendimiento de los modelos comparables dentro de la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card.
- Riesgo de alucinacion: inherente a modelos de generacion; no se aportan evaluaciones especificas.
- Idioma: solo se declara ingles, por lo que el rendimiento en castellano no esta garantizado.
- Longitud de contexto: no se especifica en la documentacion disponible, lo que dificulta planificar aplicaciones de contexto largo.
- Cuantizacion: las cuantizaciones Q4_K_M y Q5_K_M pueden degradar tareas sensibles como razonamiento matematico o generacion de codigo; se recomienda Q8_0 o Q6_K cuando la VRAM lo permita.
- Modo multimodal: requiere ficheros mmproj y la plantilla de chat Jinja con `add_vision_id`; en herramientas que no procesen la plantilla embebida el soporte de imagenes puede fallar.
- Licencia Apache 2.0 permite uso comercial con atribuciones, pero la procedencia de algunos componentes del fine-tuning no se detalla en la informacion disponible.
- Los benchmarks de AIME 2025 corresponden al modelo base sin cuantizar y no deben interpretarse como rendimiento de las versiones GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/OmniCoder-9B-GGUF
- Modelo base: https://huggingface.co/Tesslate/OmniCoder-9B
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Cuantizaciones iMatrix: https://huggingface.co/ggufvault/OmniCoder-9B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Assets de marca: https://huggingface.co/datasets/ggufvault/brand-assets
