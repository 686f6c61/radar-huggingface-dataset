# ggufvault/Inkling-2-Mini-GGUF

## Resumen

Inkling-2-Mini es un modelo multimodal de tipo imagen-texto desarrollado por Thinking Machines, publicado en Hugging Face como `thinkingmachines/Inkling-2-Mini`. Esta ficha corresponde a la version cuantizada en GGUF publicada por el usuario ggufvault bajo el identificador `ggufvault/Inkling-2-Mini-GGUF`, orientada al despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo cuenta con 26.070.385.152 parametros de pesos completos segun los metadatos del Hub (26,39 B citados en la model card) y utiliza la arquitectura `Inkling2LoopForConditionalGeneration`, etiquetada como `inkling2_loop` y de tipo MoE (mixture of experts). Incluye capacidades de vision mediante proyecciones multimodales (`mmproj`) y la plantilla de chat expone un parametro de "thinking effort" (`reasoning_effort`) con niveles de 0,0 a 0,99, lo que indica soporte de razonamiento configurable.

Su relevancia reside en que ofrece una version cuantizada en formato GGUF con licencia Apache 2.0, lo que facilita su uso comercial y la ejecucion local en hardware de consumo o servidores modestos sin depender de APIs externas. El repositorio ocupa 51,9 GB y se distribuye con cuantizaciones estaticas K-Quant (`Q8_0`, `Q6_K`, entre otras).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Inkling2LoopForConditionalGeneration` (`inkling2_loop`), MoE |
| Parametros totales | 26.070.385.152 (26,39 B segun la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas); IQ4_NL, IQ4_XS, IQ3_M en el repo hermano `ggufvault/Inkling-2-Mini-i1-GGUF` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |
| Pipeline | image-text-to-text (multimodal con vision) |
| Metodo de cuantizacion | Conversion estatica K-Quant con llama.cpp; 8 bits |
| Calibracion | `bartowski_v6` — GGUFVault v6 Hybrid (chat + tool + codigo + CoT) |
| Tamano del repositorio | 51,9 GB |
| Descargas | 711 |

## Arquitectura y entrenamiento

La arquitectura es `Inkling2LoopForConditionalGeneration`, implementada bajo el tipo `inkling2_loop`. Se trata de un modelo de mezcla de expertos (MoE) con 26,39 B de parametros totales, aunque el numero de parametros activos por token no se detalla en la informacion disponible. El hecho de que el pipeline sea `image-text-to-text` y de que la model card mencione `mmproj` confirma que integra un codificador de vision con proyeccion multimodal para entrada de imagenes junto a texto.

Los detalles sobre datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en esta ficha, ya que corresponden a `thinkingmachines/Inkling-2-Mini` y su version base. La model card si documenta el proceso de cuantizacion: se empleo llama.cpp para generar cuantizaciones estaticas K-Quant calibradas con un corpus hibrido denominado `bartowski_v6`, compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, orientado a combinar chat multiturno, llamada a funciones, razonamiento matematico y codigo. La plantilla de chat Jinja2 admite `reasoning_effort` con siete niveles ("none" a "max") y declaracion de herramientas en XML, con token EOS `<|content_model_end_sampling|>`.

## Capacidades

- Generacion de texto conversacional multiturno con plantilla de chat Jinja2 embebida en el GGUF.
- Comprension de imagenes junto a texto (pipeline image-text-to-text) mediante proyecciones multimodales (`mmproj`).
- Razonamiento con esfuerzo configurable: el template expone `reasoning_effort` en valores discretos (none, minimal, low, medium, high, xhigh, max) o numericos en [0,0, 0,99].
- Soporte de tool calling / function calling mediante bloques `tool_declare` en XML y roles `tool`.
- Soporte de agentes y razonamiento multi-paso a traves de tool calls encadenadas y el modo de razonamiento de la plantilla.
- Capacidades multilingues: no disponibles (los idiomas no estan documentados en la informacion proporcionada).
- Compatibilidad con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, y con endpoints compatibles.
- Cuantizaciones IQ alternativas (IQ4_NL, IQ4_XS, IQ3_M) en un repositorio separado con matriz iMatrix ponderada.

## Casos de uso

- Atencion al cliente automatizada con entrada de imagenes: el modelo puede gestionar conversaciones multiturno y recibir capturas de pantalla o fotos del usuario gracias a su pipeline multimodal y a la plantilla de chat con roles sistema/usuario/asistente/herramienta.
- Asistente de soporte tecnico con tool calling: la plantilla declara herramientas en XML y acepta resultados de herramientas, lo que permite conectar busquedas en base de conocimiento o consultas de estado de pedidos desde un backend.
- Analisis de documentos y capturas para extraccion estructurada: al recibir imagenes y texto, el modelo puede describir o resumir contenido visual dentro de flujos de digitalizacion.
- Prototipado local en estaciones de trabajo: las cuantizaciones Q4_K_M y Q5_K_M reducen el peso del modelo frente a Q8_0, permitiendo ejecucion en GPU de consumo mediante llama.cpp u Ollama sin acceso a la nube.
- Desarrollo de aplicaciones de escritorio integradas: LM Studio, Jan y Open WebUI ofrecen integracion directa de GGUF con chat template `--jinja` y allowlist de herramientas, adecuados para entornos internos con requisitos de privacidad.
- Razonamiento matematico y generacion de codigo asistida: la calibracion incluye gsm8k y codigo Python, y el modo `reasoning_effort` permite subir el esfuerzo en tareas complejas y reducirlo en respuestas rapidas.
- Despliegue en pipelines de CI/CD para tareas de revision multimodal o generacion de codigo con uso comercial, amparado por la licencia Apache 2.0.
- Evaluacion comparativa de cuantizaciones: los archivos Q8_0, Q6_K, Q5_K_M y Q4_K_M permiten medir la degradacion de calidad frente a rendimiento en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la etiqueta `eval-results` y documenta el corpus de calibracion (`bartowski_v6`) y el metodo de cuantizacion, pero no aporta cifras de MMLU, HumanEval, GSM8K ni de comparativas entre cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa basada en el tamano de pesos (26,07 B parametros), la carga completa en 16 bits rondaria los 52 GB, en Q8_0 aproximadamente 26-28 GB, en Q6_K unos 21-22 GB y en Q4_K_M alrededor de 15-16 GB; estos valores son estimaciones de la redaccion, no datos publicados por el autor.
- GPU recomendadas: no especificadas por el autor. Por tamano, el modelo en cuantizaciones K-Quant encaja en GPUs de 24 GB (por ejemplo, RTX 4090), A100 40/80 GB y H100 para Q8_0; las cuantizaciones Q4/Q5 podrian caber en GPUs de 16 GB.
- Modelo de expertos: al ser MoE, la VRAM depende de cuantos expertos se activen por token, dato no disponible; no es seguro asumir que los parametros activos son una fraccion pequena.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (todas citadas en la model card); tambien compatible con endpoints compatibles.
- El repositorio hermano `ggufvault/Inkling-2-Mini-i1-GGUF` ofrece cuantizaciones IQ de menor bit para entornos mas restringidos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han facilitado datos de benchmarks ni comparativas oficiales, por lo que esta tabla recoge unicamente caracteristicas verificables en la informacion disponible.

| Modelo | Parametros | Arquitectura | Contexto | Licencia | Modalidad | Disponibilidad |
|---|---|---|---|---|---|---|
| `ggufvault/Inkling-2-Mini-GGUF` | 26,07 B | MoE (`inkling2_loop`) | no disponible | Apache 2.0 | Vision + texto (GGUF) | Hugging Face, 711 descargas |
| `thinkingmachines/Inkling-2-Mini` | 26,39 B | MoE (`inkling2_loop`) | no disponible | Apache 2.0 | Vision + texto | Hugging Face |
| `thinkingmachines/Inkling-2-Mini-Base` | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| `ggufvault/Inkling-2-Mini-i1-GGUF` | 26,39 B | MoE (`inkling2_loop`) | no disponible | Apache 2.0 | Vision + texto (IQ GGUF) | Hugging Face |

No se dispone de otros modelos comparables de la misma categoria con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la documentacion. Al ser un modelo entrenado sobre corpus generales (calibracion y dataset del base no detallados), es esperable sesgo, pero no hay datos para cuantificarlo.
- Riesgo de alucinacion: no evaluado; no hay benchmarks publicados en esta ficha.
- Longitud de contexto no documentada: no se puede garantizar el rendimiento en conversaciones largas ni en documentos extensos; conviene verificar la configuracion real del GGUF (`n_ctx` de llama.cpp) antes de produccion.
- Idiomas: no disponibles; no esta confirmado que el modelo soporte castellano con calidad competitiva frente al ingles.
- La plantilla de chat exige `reasoning_effort` valido (0,0-0,99 o claves conocidas) y roles reconocidos; una configuracion incorrecta lanza una excepcion en la generacion de la plantilla.
- La cuantizacion estatica Q8_0/6/5/4 puede degradar precision frente a los pesos originales en safetensors; no hay evaluacion publicada que cuantifique esa perdida.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero conviene revisar atribuciones y condiciones de redistribucion de los pesos originales de `thinkingmachines/Inkling-2-Mini`.
- Repositorio cuantizado por un tercero (ggufvault), no por el autor original: no hay garantia de validacion oficial de las cuantizaciones.
- Tamanos de fichero relevantes (repositorio de 51,9 GB): el almacenamiento y la descarga pueden ser restrictivos.
- El archivo de proyeccion multimodal (`mmproj`) debe coincidir con la cuantizacion para la carga de imagenes en llama.cpp.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo base originario: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Repositorio de cuantizaciones IQ: https://huggingface.co/ggufvault/Inkling-2-Mini-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
