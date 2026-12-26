# ggufvault/SmolSwarm-9B-GGUF

## Resumen

SmolSwarm-9B-GGUF es la version cuantizada en formato GGUF del modelo multimodal SmolSwarm-9B, desarrollado por el equipo HuggingFaceSwarms y distribuida en este repositorio por ggufvault. Se trata de un modelo image-text-to-text derivado de Qwen/Qwen3.5-9B y afinado con SFT sobre el dataset HuggingFaceSwarms/FineSwarms-Math, con el objetivo de especializarlo en razonamiento matematico multiagente: el modelo coordina varios agentes que comparten un tablero de comunicacion para resolver problemas, en lugar de responder de forma individual.

La relevancia practica de esta version es que traslada esa capacidad a pesos cuantizados estaticos K-Quant (Q6_K, Q5_K_M, Q4_K_M) generados con llama.cpp, lo que permite ejecutar el modelo en local con Ollama, llama.cpp, LM Studio, Jan u Open WebUI sin necesidad de infraestructura de GPU de datacenter.

El modelo base cuenta con aproximadamente 9.000 millones de parametros segun los metadatos del Hub (8.953.803.264), aunque la model card del repositorio cita 9.41B con arquitectura Qwen3_5ForConditionalGeneration. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (familia Qwen3.5, transformer multimodal) |
| Parametros totales | 9.41B segun model card; 8.953.803.264 segun metadatos del Hub |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (estaticos K-Quant); versiones iQuant IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |
| Pipeline | image-text-to-text (multimodal, con proyector mmproj) |
| Tamano del repositorio | 22.0 GB |
| Plantilla de chat | ChatML (Qwen / thinking-ready), compatible con --jinja |
| Tokens de parada (EOS) | `<|im_end|>`, `<|im_start|>` |
| Parametros de muestreo por defecto | temperature=1.0, top_p=1.0, top_k=40 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y emplea la arquitectura Qwen3_5ForConditionalGeneration, propia de los modelos multimodales de la familia Qwen3.5, con un proyector de vision (mmproj) que permite procesar imagenes junto con texto. El pipeline declarado es image-text-to-text y la model card incluye contadores de imagenes y videos en la plantilla Jinja, lo que confirma soporte multimodal integrado en la tokenizacion y el formato de conversacion.

Sobre esa base se aplica SFT con el dataset HuggingFaceSwarms/FineSwarms-Math para especializar el modelo en razonamiento matematico en configuracion de enjambre de agentes. Las figuras de la model card muestran evaluaciones con hasta 16 agentes, con metricas de comportamiento del tablero (agentes que publican, respuestas finales, seguimiento de menciones y publicaciones por problema), lo que indica que el afinado se centra en la coordinacion multiagente y no solo en la resolucion individual. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni si se empleo RLHF o DPO.

Las cuantizaciones de este repositorio se generaron mediante conversion estatica K-Quant con llama.cpp, usando como corpus de calibracion bartowski_v6 (GGUFVault v6 Hybrid), una mezcla de chat multiturno, function/tool calling, razonamiento matematico y codigo (Bartowski calibration_datav5, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca).

## Capacidades

- Generacion de texto conversacional en ingles con formato ChatML y modo de razonamiento (thinking-ready).
- Razonamiento matematico especializado, con mejora documentada frente al modelo base tanto en modo individual como en modo equipo.
- Coordinacion multiagente: el modelo puede actuar como miembro de un enjambre de hasta 16 agentes que comparten un tablero de comunicacion, con mencion a otros agentes y publicacion de respuestas intermedias.
- Soporte multimodal image-text-to-text mediante proyector mmproj: entrada de imagenes junto a texto.
- Soporte de tool calling / function calling mediante bloques `<tool_call>` con argumentos JSON en la plantilla de chat.
- Capacidad de multipaso: la plantilla incluye seguimiento de menciones y publicaciones sucesivas en el tablero, orientado a razonamiento iterativo.
- Ejecucion local en runtimes de consumo mediante los tres niveles de cuantizacion publicados.

## Casos de uso

- Resolucion de problemas matematicos en local: con las cuantizaciones Q4_K_M o Q5_K_M el modelo puede desplegarse en un portatil con GPU consumidora para resolver ejercicios de competicion, aprovechando la mejora medida en SmallMath-600 (85.2 frente a 80.5 del base en Team@4).
- Sistemas multiagente de investigacion: el afinado sobre comportamiento de tablero permite montar un enjambre de agentes que discuten hipotesis y publican respuestas parciales, util para pipelines de razonamiento distribuido.
- Asistente de analisis de imagenes con preguntas matematicas: al ser image-text-to-text, puede extraer datos de graficos o capturas y resolver calculos sobre ellos en un flujo conversacional.
- Integracion en pipelines con function calling: los bloques `<tool_call>` permiten conectar el modelo a calculadoras, interpretes de Python o APIs externas para verificar resultados numericos.
- Despliegue en agentes locales con Ollama o LM Studio: el formato GGUF con plantilla ChatML embebida permite arrancar un asistente conversacional en Open WebUI o Jan sin servidor dedicado.
- Evaluacion comparativa de tecnicas de cuantizacion: al publicarse K-Quant estaticos y una familia iQuant separada, sirve para medir degradacion de precision en tareas de razonamiento matematico segun el nivel de cuantizacion.
- Docencia y prototipado de orquestacion de agentes: el seguimiento de menciones y el conteo de publicaciones por problema lo convierten en un banco de pruebas para estudiar coordinacion entre agentes LLM.

## Benchmarks y rendimiento

Los datos publicados proceden del modelo base antes de cuantizar (copiados en la model card) y comparan SmolSwarm-9B con Qwen3.5-9B en configuraciones solo, serial token-matched y Team@4.

| Benchmark | Metodo | Qwen3.5-9B | SmolSwarm-9B |
|---|---|---:|---:|
| AoPS-400 | Solo | 50.5 | 58.0 |
| AoPS-400 | Serial solo (token-matched) | 65.5 | 65.0 |
| AoPS-400 | Team@4 | 67.7 | 76.0 |
| SmallMath-600 (no visto) | Solo | 69.9 | 73.8 |
| SmallMath-600 (no visto) | Serial solo (token-matched) | 78.8 | 80.3 |
| SmallMath-600 (no visto) | Team@4 | 80.5 | 85.2 |

| Comportamiento del tablero en Team@4 | AoPS-400 (base → SmolSwarm) | SmallMath-600 (base → SmolSwarm) |
|---|---:|---:|
| Agentes que publican al menos una vez | 62.2% → 88.1% | 33.8% → 82.0% |
| Respuesta final publicada en el tablero | 38.8% → 62.1% | 28.3% → 72.6% |
| Menciones respondidas | 55.2% → 62.8% | 51.7% → 59.1% |
| Publicaciones por problema | 6.1 → 9.1 | 2.5 → 7.1 |

No se han publicado resultados de benchmarks especificos para las versiones cuantizadas GGUF en la informacion disponible. Tampoco hay cifras publicadas de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (pesos mas overhead de contexto y proyector de vision): Q4_K_M aproximadamente 5.5-6.5 GB; Q5_K_M aproximadamente 6.5-7.5 GB; Q6_K aproximadamente 7.5-8.5 GB. Son estimaciones orientativas, no publicadas en la model card.
- GPU recomendadas: NVIDIA A100 o H100 para servicio concurrente con contexto largo; RTX 4090 o RTX 3090 para inferencia local de una sola peticion con Q5_K_M o Q6_K.
- Compatibilidad con GPU consumidora: si, cabe en GPUs de 12-16 GB con Q4_K_M y en GPUs de 24 GB con Q6_K; con Q4_K_M puede ejecutarse parcialmente en CPU y acelerar capas en GPUs de 8 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todos mencionados en la model card); el repositorio declara compatibilidad con endpoints.
- El repositorio ocupa 22.0 GB en total porque agrupa varias cuantizaciones y el proyector mmproj; el peso de un archivo individual es menor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SmolSwarm-9B-GGUF (este) | 8.95B-9.41B | no disponible | si (image-text-to-text) | Razonamiento matematico multiagente, SFT | apache-2.0 | GGUF en HF; repo de 22 GB |
| Qwen/Qwen3.5-9B | 9B | no disponible | si | Modelo generalista base | no disponible | Safetensors en HF |
| ggufvault/SmolSwarm-9B-i1-GGUF | 8.95B-9.41B | no disponible | si | Misma base, cuantizacion iQuant (IQ4_NL, IQ4_XS, IQ3_M) | apache-2.0 | GGUF en HF |
| HuggingFaceSwarms/SmolSwarm-9B | 9.41B | no disponible | si | Modelo original pre-cuantizacion | apache-2.0 | Safetensors en HF |

Frente a Qwen3.5-9B, la comparativa de la model card muestra una mejora de 7.5 puntos en AoPS-400 solo (50.5 → 58.0) y de 4.1 puntos en SmallMath-600 solo (69.9 → 73.8); en configuracion Team@4 la ventaja sube a 8.3 y 4.7 puntos respectivamente. En serial solo token-matched la diferencia es practicamente nula, lo que indica que la ganancia proviene de la coordinacion multiagente y no de mas tokens de computo. Datos de contexto, ventana y cuantizacion del Qwen3.5-9B base no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Unico idioma declarado: ingles. El rendimiento en castellano no esta documentado y no se recomienda sin evaluacion previa.
- Riesgo de alucinacion en razonamiento matematico: aunque mejora al base, las tasas de acierto en AoPS-400 (58.0 en solo, 76.0 en Team@4) implican que entre un 24% y un 42% de problemas pueden resolverse de forma incorrecta en esos conjuntos.
- Las mejoras en configuracion Team@4 requieren orquestacion externa de multiples agentes; el modelo no dispone de un tablero interno y el usuario debe implementarlo. En ejecucion individual, la ventaja sobre el base es moderada.
- Comportamiento de tablero imperfecto: solo el 62.1% (AoPS-400) y el 72.6% (SmallMath-600) de las ejecuciones publican respuesta final, y las menciones se responden en un 59-63% de los casos.
- Las cifras de benchmarks corresponden al modelo base sin cuantizar; no hay mediciones publicadas de la perdida de precision al aplicar Q6_K, Q5_K_M o Q4_K_M.
- El modelo esta especializado en matematicas y coordinacion multiagente; su comportamiento generalista en otras tareas no esta documentado y puede estar degradado respecto al base Qwen3.5-9B.
- Licencia Apache 2.0 permite uso comercial, pero no cubre posibles derechos de los datos de calibracion ni del modelo base mas alla de lo declarado en sus respectivas paginas.
- El repositorio mezcla varias cuantizaciones y el proyector de vision; descargar solo los archivos necesarios para evitar consumir los 22.0 GB completos.
- La model card del repositorio cita 9.41B parametros mientras los metadatos del Hub registran 8.953.803.264; conviene verificar el conteo antes de estimar requisitos de memoria en produccion.
- El repositorio no declara longitud de contexto, lo que impide planificar despliegues con ventanas largas sin consultar el modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/SmolSwarm-9B-GGUF
- Modelo base: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Linea upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Cuantizaciones iQuant: https://huggingface.co/ggufvault/SmolSwarm-9B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Dataset de SFT: https://huggingface.co/datasets/HuggingFaceSwarms/FineSwarms-Math
- llama.cpp: https://github.com/ggml-org/llama.cpp
