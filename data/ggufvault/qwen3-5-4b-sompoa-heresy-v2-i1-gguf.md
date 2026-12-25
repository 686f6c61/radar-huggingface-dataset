# ggufvault/Qwen3.5-4B-SOMPOA-heresy-v2-i1-GGUF

## Resumen

Qwen3.5-4B-SOMPOA-heresy-v2-i1-GGUF es la version cuantizada en formato GGUF del modelo SOMPOA-heresy-v2, un derivado de Qwen3.5-4B (familia Qwen, desarrollada por Alibaba). El autor de la cuantizacion es ggufvault, que emplea cuantizacion no lineal IQ4_XS con proteccion de tensores de embedding y salida en Q8_0, generada con llama.cpp mediante un perfil de calibracion propio (kaggle_27b_q8) sobre un corpus hibrido de chat, tool calling, codigo y chain-of-thought.

El modelo original pertenece a la categoria de variantes "abliterated/decensored", es decir, modificaciones que eliminan los mecanismos de rechazo del modelo base para reducir las negativas a peticiones sensibles. Con 4.205.751.296 parametros (4.54B segun la model card), una arquitectura declarada como Qwen3_5ForConditionalGeneration y soporte multimodal (image-text-to-text en los tags), esta pensado para despliegue local en ollama, llama.cpp, LM Studio o Jan.

Su relevancia actual radica en que ofrece un modelo de ~4B con capacidad de vision y tool calling en un fichero que cabe en GPU de consumo, con licencia Apache 2.0. Es importante senalar que el repositorio no documenta datos propios de evaluacion ni de contexto maximo: las cifras de benchmarks remiten a la grafica publicada por el autor del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformers) |
| Parametros totales | 4.205.751.296 (4.54B segun la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (iMatrix, con tensores de embedding y salida en Q8_0); Q8_0, Q6_K, Q5_K_M y Q4_K_M en repositorio separado |
| Idiomas soportados | no disponible (los metadatos indican "no disponibles") |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (optimizado para llama.cpp, ollama, LM Studio, Jan, Open WebUI) |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos es Qwen3_5ForConditionalGeneration, la clase de transformers asociada a la familia Qwen3.5 con soporte de entrada de imagen, texto y video, segun se aprecia en la plantilla Jinja2 incluida en el GGUF, que gestiona tokens de vision (`vision_start`, `image_pad`, `video_pad`) y conteo de imagenes y videos. No se dispone de informacion detallada sobre el numero de capas, dimensiones, atencion o si existe algun modulo MoE en este tamano concreto; la model card no lo especifica.

El repositorio es una cuantizacion, no un entrenamiento nuevo. La cuantizacion se realizo con llama.cpp usando cuantizacion no lineal IQ* (perfil indicado como `kaggle_27b_q8` con corpus de referencia `bartowski_v6`) y proteccion de tensores de embedding y salida en Q8_0. El corpus de calibracion, denominado GGUFVault v6 Hybrid, mezcla `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo declarado de cubrir chat multiturno, function/tool calling, razonamiento matematico y fragmentos de codigo. No hay informacion sobre RLHF, DPO ni datos de entrenamiento del modelo base (Qwen/Qwen3.5-4B).

## Capacidades

- Generacion de texto conversacional con plantilla ChatML estilo Qwen, "thinking-ready" segun la model card.
- Soporte multimodal de imagen y video: los tags incluyen image-text-to-text y la plantilla de chat inserta marcadores de vision para imagenes y videos.
- Tool calling / function calling: la model card documenta el formato de llamada con bloque `tool_call` y JSON de argumentos, y el chat template admite la lista de herramientas en el mensaje de sistema.
- Razonamiento y matematicas: el corpus de calibracion incluye GSM8K y cadenas de pensamiento, y la plantilla es compatible con modos de razonamiento.
- Generacion de codigo: calibrado tambien con instrucciones de codigo Python.
- Capacidades de desobediencia/descensoring: es una variante "heretic", "uncensored", "abliterated", orientada a reducir rechazos del modelo base.
- Idiomas soportados: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local: con ChatML y una ventana de contexto no documentada, se puede desplegar en ollama o LM Studio para entornos sin conexion, con el modelo cargado en una GPU de consumo por su tamano de ~4B parametros.
- Automatizacion con tool calling: la plantilla admite el bloque de herramientas y `tool_call` en JSON, lo que permite conectar el modelo a funciones externas (busqueda, calculadoras, APIs REST) en pipelines de agentes.
- Analisis ligero de imagenes: los tags image-text-to-text y los tokens de vision permiten describir imagenes o extraer informacion de capturas siempre que el backend GGUF soporte el procesador multi-modal correspondiente.
- Generacion de codigo asistida en local: el perfil de calibracion incluye instrucciones de codigo Python, util para autocompletado o generacion de scripts en editores que hablen con servidores llama.cpp o Ollama.
- Prototipado de investigacion sobre alineacion y seguridad: al ser una variante abliterated, interesa para estudios comparativos de como la eliminacion de mecanismos de rechazo afecta al comportamiento del modelo.
- Despliegue en portatil o equipos de consumo: el fichero GGUF IQ4_XS ocupa aproximadamente 2.7 GB (tamano del repositorio), lo que permite ejecutar inferencia local en portatiles con GPU integrada o CPU modernas por medio de llama.cpp.
- Chatbots de proposito general sin filtros: para aplicaciones donde se busca una politica de rechazo laxa, teniendo en cuenta las advertencias legales y eticas descritas mas abajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks especificos de esta cuantizacion. La model card remite a la grafica de benchmarks del modelo base Qwen3.5 (publicada por el autor original) alojada en un CDN de Alibaba (`qwen3.5_small_size_score.png`), pero no reproduce cifras numericas y no se ha podido verificar su contenido con la informacion disponible. Tampoco hay evaluaciones del efecto de la cuantizacion IQ4_XS ni del proceso de descensoring sobre el rendimiento.

| Benchmark | Resultado | Nota |
|---|---|---|
| MMLU | no disponible | Solo referencia grafica del modelo base Qwen3.5 |
| HumanEval | no disponible | Solo referencia grafica del modelo base Qwen3.5 |
| GSM8K | no disponible | Solo referencia grafica del modelo base Qwen3.5 |
| Otros | no disponible | Sin datos de la cuantizacion |

## Requisitos de hardware

- VRAM estimada: alrededor de 2.7 GB por el peso del fichero IQ4_XS; con overhead de contexto y KV cache, esperar entre 3 y 4 GB para ventanas moderadas (estimacion, no publicada).
- GPU de datacenter: no requiere A100 ni H100 para rendimiento basico; su tamano permite incluso despliegue en CPU.
- GPU de consumo: cabe en RTX 3060, RTX 4060, RTX 4090 y GPUs con 4 GB o mas de VRAM; tambien en Apple Silicon (M1 en adelante).
- CPU: ejecutable por plaqueta con llama.cpp, aunque la velocidad sera menor.
- Opciones de despliegue: llama.cpp, ollama, LM Studio, Jan, Open WebUI, segun se indican en la model card; se puede servir como endpoint compatible (tag `endpoints_compatible`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modo multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.5-4B-SOMPOA-heresy-v2-i1-GGUF (este) | ~4.2B (4.54B segun card) | no disponible | si (imagen y video, segun plantilla) | Apache 2.0 | GGUF IQ4_XS |
| Qwen3.5-4B-SOMPOA-heresy-v2 (base) | ~4.2B | no disponible | si (heredado de Qwen3.5) | Apache 2.0 | safetensors/transformers |
| ggufvault/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF (K-Quants) | ~4.2B | no disponible | si | Apache 2.0 | GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Qwen/Qwen3.5-4B (modelo original) | no disponible | no disponible | si | Apache 2.0 | safetensors |

Las diferencias principales entre las variantes de ggufvault son el metodo de cuantizacion: IQ4_XS con iMatrix y proteccion Q8_0 frente a los K-Quants estandar. El proceso de "heresy/abliterated" separa este modelo respecto al Qwen3.5-4B original en termininos de politica de rechazo, no de arquitectura.

## Limitaciones y advertencias

- Modelo descensored/abliterated: el proceso de eliminar rechazos puede degradar la utilidad general, incrementar la generacion de contenido inapropiado y reducir la fiabilidad en tareas sensibles. Requiere revision de seguridad antes de uso en produccion.
- Riesgo de alucinacion: al ser un modelo de ~4B, la tasa de alucinacion es mayor que en modelos mas grandes; no hay evaluaciones publicadas al respecto.
- La cuantizacion IQ4_XS introduce error frente a los pesos originales en bf16; no se han publicado metricas de la degradacion.
- Longitud de contexto no documentada: no se debe asumir una ventana concreta sin probar el modelo en el backend elegido.
- Idiomas soportados no documentados en el repositorio.
- La plantilla Jinja2 incluida depone de caracteristicas (vision y tool calling) que pueden no estar soportadas por todos los backends GGUF; comprobar compatibilidad con el runtime antes de production.
- Licencia Apache 2.0: permite uso comercial, pero las clausulas de seguridad del modelo base Qwen y su uso responsable deben respetarse; el derivado descensored no incluye garantia de idoneidad.
- Calidad del fichero GGUF dependera del corpus de calibracion y del perfil, pero no se ha verificado con evaluados publicados.

## Enlaces

- Repositorio del modelo: https://huggingface.co/ggufvault/Qwen3.5-4B-SOMPOA-heresy-v2-i1-GGUF
- Modelo base (heretic): https://huggingface.co/MuXodious/Qwen3.5-4B-SOMPOA-heresy-v2
- Variante K-Quants de ggufvault: https://huggingface.co/ggufvault/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF
- Modelo original Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Perfil del autor de cuantizaciones: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Grafica de benchmarks del modelo base: https://qianwen-res.oss-accelerate-overseas.aliyuncs.com/Qwen3.5/Figures/qwen3.5_small_size_score.png
