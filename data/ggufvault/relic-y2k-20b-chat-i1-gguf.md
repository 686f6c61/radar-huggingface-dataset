# ggufvault/Relic-Y2K-20B-Chat-i1-GGUF

## Resumen

Relic-Y2K-20B-Chat-i1-GGUF es la version cuantizada en formato GGUF del modelo Relic-Y2K-20B-Chat, desarrollado por GeneralReasoning y cuantizado por ggufvault. Se trata de un modelo de lenguaje de 20.356 millones de parametros orientado a generacion de texto conversacional, con un enfoque especifico en conocimiento "point-in-time" de la era Y2K (ano 2000) y tareas de forecasting historico. La arquitectura es Y2kSwaForCausalLM, una variante basada en Qwen3 con atencion de ventana deslizante, y soporta una ventana de contexto de 131.072 tokens.

Este repositorio concreto ofrece cuantizaciones de tipo importance matrix (imatrix) en los formatos IQ4_NL, IQ4_XS e IQ3_M, generadas con llama.cpp y calibradas sobre un corpus hibrido de chat, tool calling, codigo y chain-of-thought (bartowski_v6). Su relevancia radica en que permite desplegar un modelo de 20B en hardware de consumo y en entornos locales como Ollama, LM Studio, Jan o Open WebUI, manteniendo las capacidades conversacionales, de razonamiento y de function calling del modelo original bajo licencia Apache 2.0.

El modelo esta pensado para desarrolladores e investigadores que necesitan un asistente conversacional con contexto muy largo y sesgo historico hacia el ano 2000, ya sea para simulaciones, analisis retrospectivo o generacion de codigo y texto con un tono y conocimiento acotados a esa epoca.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Y2kSwaForCausalLM (familia Qwen3, transformer causal con atencion de ventana deslizante) |
| Parametros totales | 20.356.438.400 (~20,36 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (imatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M disponibles en repo separado |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo calibracion `imatrix.dat` incluido |
| Modelo base | GeneralReasoning/Relic-Y2K-20B-Chat |
| Tamano del repositorio | 36,3 GB |
| Plantilla de chat | ChatML estilo Qwen, "thinking-ready", con soporte `--jinja` |
| Metodo de cuantizacion | Importance Matrix (imatrix.dat, corpus bartowski_v6) |

## Arquitectura y entrenamiento

La arquitectura es Y2kSwaForCausalLM, etiquetada como perteneciente a la familia Qwen3 y con un diseno de atencion de ventana deslizante (SWA, por sus siglas en ingles sliding window attention). Esta combinacion permite manejar contextos largos de hasta 131.072 tokens con un coste de atencion reducido frente a la atencion cuadratica completa, algo clave para un modelo de 20B pensado para desplegarse en local. El modelo base fue entrenado por GeneralReasoning con una mezcla de midtraining y RL orientada al formato conversacional "chaty2k" (Lightcone-2000), segun se desprende de la plantilla Jinja incluida.

La cuantizacion de este repositorio se realizo con el metodo importance matrix de llama.cpp, usando un corpus de calibracion denominado `bartowski_v6` (GGUFVault v6 Hybrid), que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Este corpus estratifica chat multi-turno, tool calling, matematicas con chain-of-thought y fragmentos de codigo, de modo que las cuantizaciones de baja precision (IQ3_M, IQ4_XS, IQ4_NL) preservan mejor el comportamiento en esas areas. El fichero `imatrix.dat` se distribuye dentro del propio repositorio para reproducibilidad.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML y soporte de system prompt.
- Modo "thinking" o razonamiento explicito: el modelo abre y cierra sus propios bloques de razonamiento mediante las etiquetas think, por lo que conviene servirlo con un parser de razonamiento tipo qwen3 que no fuerce el razonamiento.
- Soporte de function calling y tool calling en formato XML: las herramientas se definen en un bloque `<tools>` dentro del system prompt y las invocaciones salen como `<tool_call>` con `<function=NAME>` y `<parameter=K>`.
- Integracion de resultados de herramientas mediante bloques `<tool_response>` agrupados como turno de usuario.
- Razonamiento multi-paso y cadenas de pensamiento (CoT), reforzado por la mezcla de midtraining y RL del modelo base.
- Generacion de codigo: soporta instrucciones de programacion (el corpus de calibracion incluye code instructions de Python).
- Matematicas: la calibracion incluye GSM8K, lo que indica cobertura de problemas aritmeticos basicos.
- Capacidades "point-in-time" y de forecasting historico orientadas al contexto del ano 2000 (era Y2K), segun las etiquetas del repositorio.
- Multilingue: solo ingles declarado (`language: en`).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno largas gracias a su ventana de 131.072 tokens, manteniendo el hilo de la conversacion y el contexto de la sesion sin truncar.
- Asistentes locales con function calling: al soportar tool calling en XML y `--jinja` en llama.cpp, puede integrarse en un flujo donde decida llamar a APIs externas (busqueda, calculo, acceso a bases de datos) desde Ollama o LM Studio en una maquina local.
- Generacion de codigo asistida en local: la cuantizacion fue calibrada con instrucciones de Python, por lo que es adecuada para autocompletado y generacion de scripts en entornos de desarrollo sin conexion a la nube.
- Simulacion de personajes o agentes con conocimiento acotado al ano 2000: ligado a su enfoque "relic" y "point-in-time", sirve para prototipos de ficcion historica, juegos o experiencias conversacionales ambientadas en la era Y2K.
- Agentes de razonamiento multi-paso con tool calling: la combinacion de modo thinking, CoT y function calling permite construir agentes que planifican, ejecutan herramientas y verifican resultados en pipelines locales.
- Analisis retrospectivo y forecasting historico: util para tareas donde se necesita una perspectiva de principios de los 2000, como generacion de informes o lineas argumentales ancladas a esa epoca.
- Despliegue en entornos con restricciones de privacidad: al ser GGUF y Apache 2.0, se puede ejecutar en infraestructura propia (Ollama, llama.cpp, Jan, Open WebUI) sin enviar datos a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe el corpus de calibracion (bartowski_v6) y no proporciona puntuaciones en MMLU, HumanEval, GSM8K ni comparativas numericas frente a otros modelos.

## Requisitos de hardware

- VRAM estimada: las cuantizaciones de 4 bits (IQ4_NL, IQ4_XS) de un modelo de ~20,36B rondan los 11-13 GB de pesos, con overhead adicional de KV cache y contexto; las de 3 bits (IQ3_M) se aproximan a 9-10 GB.
- GPU recomendadas: para cuantizaciones IQ4 en local, una RTX 4090 (24 GB) o RTX 3090 (24 GB) permiten cargar el modelo y operar con contexto amplio; para despliegues de servidor de mayor concurrencia, A100 40/80 GB o H100.
- En GPU de consumo: cabe en RTX 4090, RTX 3090, y con cuantizaciones IQ3_M tambien en GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080) si se limita el contexto, dado que la KV cache de 131K tokens anade consumo.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI son los motores soportados explicitamente; la plantilla ChatML con soporte `--jinja` facilita el uso en servidores compatibles.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Relic-Y2K-20B-Chat-i1-GGUF (este) | 20,36 B | 131.072 | Apache 2.0 | GGUF, Ollama, llama.cpp, LM Studio | Cuantizacion imatrix, enfoque Y2K/point-in-time, solo ingles |
| Relic-Y2K-20B-Chat (base, FP16/BF16) | 20,36 B | 131.072 | Apache 2.0 | Hugging Face (safetensors) | Requiere hardware de servidor o VRAM alta; maxima fidelidad |
| Relic-Y2K-20B-Chat-GGUF (K-quants estandar) | 20,36 B | 131.072 | Apache 2.0 | Q8_0, Q6_K, Q5_K_M, Q4_K_M | Mismo modelo, cuantizacion estatica sin imatrix |

No se han proporcionado datos de benchmarks que permitan comparar el rendimiento con modelos de otros autores.

## Limitaciones y advertencias

- Idioma: solo ingles declarado; no se garantiza un buen comportamiento en castellano u otros idiomas.
- Sesgo temporal: el modelo esta especializado en conocimiento "point-in-time" del ano 2000, por lo que puede fallar o responder con informacion desactualizada fuera de ese contexto.
- Riesgo de alucinacion: como cualquier modelo de lenguaje, puede inventar hechos, especialmente cuando se le pregunta por eventos posteriores a su marco temporal o por detalles especificos.
- Modo thinking: el modelo abre y cierra sus propios bloques de razonamiento; conviene servirlo con un parser de razonamiento tipo qwen3 para no forzar razonamiento innecesario.
- Cuantizacion: las variantes IQ3_M e IQ4_XS introducen perdidas de precision frente al modelo original; la perdida puede ser mas notable en tareas de codigo o matematicas complejas. Se recomienda evaluar en la tarea objetivo antes de produccion.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar y cumplir las atribuciones y condiciones del modelo base y del trabajo de cuantizacion.
- Ventana de contexto: aunque la ventana nominal es de 131.072 tokens, el comportamiento en longitudes cercanas al limite puede degradarse y el consumo de KV cache crece, por lo que se recomienda planificar la VRAM disponible.
- La estructura de la plantilla de chat con tool calling en XML es especifica y requiere que el servidor la respete; usar un motor que ignore el Jinja embebido puede romper el formato de herramientas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Relic-Y2K-20B-Chat-i1-GGUF
- Modelo base: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat
- Repositorio con K-quants estandar: https://huggingface.co/ggufvault/Relic-Y2K-20B-Chat-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Fichero de calibracion imatrix: https://huggingface.co/ggufvault/Relic-Y2K-20B-Chat-i1-GGUF/resolve/main/imatrix.dat
- llama.cpp: https://github.com/ggml-org/llama.cpp
