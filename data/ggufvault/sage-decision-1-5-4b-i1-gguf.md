# ggufvault/Sage-Decision-1.5-4B-i1-GGUF

## Resumen

Sage-Decision-1.5-4B-i1-GGUF es la version cuantizada en formato GGUF del modelo internlm/Sage-Decision-1.5-4B, publicada por el usuario ggufvault el 21 de diciembre de 2026. Se trata de una cuantizacion IQ4_XS generada con llama.cpp mediante calibracion iMatrix (perfil tensor-protected `kaggle_27b_q8`, corpus `bartowski_v6`), disenada para ejecucion local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base es un modelo de 4,54 mil millones de parametros orientado a toma de decisiones ("decision-making"), prediccion estructurada y tareas multimodales imagen-texto. Su linaje arquitectonico procede de Qwen/Qwen3.5-4B, con arquitectura `Qwen3_5ForConditionalGeneration`, y se distribuye bajo licencia Apache 2.0. La relevancia actual radica en que ofrece capacidades de decision estructurada en un tamano de 4B ejecutable en GPU de consumo, con un indice de decision publico de 68,63 puntos segun las cifras cedidas por el autor del modelo base.

El repositorio ocupa 2,7 GB y acumula 1.307 descargas en el momento de la consulta. El chat template es de tipo ChatML (Qwen / Thinking-Ready) con soporte de tool calling y etiquetas think (mencionadas como "Thinking-Ready" en la model card).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer, variante Qwen3.5) |
| Parametros totales | 4,54B (4.205.751.296 parametros segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | IQ4_XS (i1-GGUF / iMatrix); versiones Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en repo separado ggufvault/Sage-Decision-1.5-4B-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio principal); peso total del repo 2,7 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde a `Qwen3_5ForConditionalGeneration`, la variante multimodal de la familia Qwen3.5, que procesa entradas imagen-texto y genera texto. El modelo incluye un template multimodal con contadores de imagenes y videos y tokens especiales de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`), lo que confirma soporte de vision. No se proporcionan detalles del numero de tokens de entrenamiento ni de la composicion del dataset del modelo base.

La cuantizacion IQ4_XS se ha generado con llama.cpp aplicando calibracion iMatrix sobre un corpus hibrido de chat, tool calling, codigo y chain-of-thought compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Se aplica proteccion de tensores de salida y embedding en Q8_0 (perfil `kaggle_27b_q8`, referencia `bartowski_v6`) para preservar la precision en capas criticas del modelo de 4B.

## Capacidades

- Generacion de texto conversacional en formato ChatML con soporte de modo pensamiento (etiquetas think).
- Toma de decisiones y prediccion estructurada, objetivo principal del modelo (`decision-making`, `structured-prediction`).
- Capacidades multimodales imagen-texto en el modelo base (la version GGUF puede no exponer vision en todos los runtimes; el template soporta imagenes y videos).
- Tool calling y function calling mediante formato XML `<tool_call>` con argumentos JSON.
- Razonamiento matemático y chain-of-thought (entrenado/calibrado con GSM8K).
- Generacion de codigo (calibrado con instrucciones de codigo en Python).
- Uso en agentes y conversaciones multi-turno segun la configuracion documentada.
- Integracion con Ollama, LM Studio, Jan, Open WebUI y llama.cpp.

## Casos de uso

- Toma de decisiones automatizada en pipelines de negocio: el modelo puede evaluar opciones y emitir recomendaciones estructuradas, aprovechando su entrenamiento especifico en decision-making con un indice publico de 88,20 en la categoria Tools.
- Sistemas de enrutamiento y clasificacion estructurada: al estar optimizado para structured-prediction, es adecuado para decidir entre acciones o categorias dentro de flujos de agentes.
- Asistentes locales con tool calling: su soporte de function calling mediante `<tool_call>` permite integrarlo en aplicaciones de escritorio mediante Ollama o LM Studio en maquinas de consumo.
- Analisis de imagenes y documentos escaneados: el modelo base es imagen-texto y su template soporta vision, por lo que puede describir o interpretar imagenes en entornos con el runtime adecuado.
- Generacion asistida de codigo y scripts: calibrado con instrucciones de Python, puede generar y razonar sobre codigo en tareas de automatizacion.
- Razonamiento matematico de apoyo: con calibracion en GSM8K, sirve para resolver problemas aritmeticos de pocos pasos en asistentes educativos o de calculo.
- Despliegue en infraestructura sin GPU de alto rendimiento: los 2,7 GB del repo permiten ejecutarlo en portatiles y estaciones con GPU de consumo o incluso CPU.

## Benchmarks y rendimiento

Las cifras siguientes proceden del modelo base (internlm/Sage-Decision-1.5-4B) antes de cuantizar, segun la model card del repositorio.

| Modelo | Public Decision Index 0.3 | Public Vision Decision Index 0.3 | Knowledge | Language | Retrieval | Tools | Arts |
|---|---:|---:|---:|---:|---:|---:|---:|
| GPT-6 Luna (Decisions) | 47,34 | 59,89 | 31,34 | 51,06 | 49,37 | 68,05 | 37,13 |
| Microsoft Decision 1.1 | 60,78 | 68,71 | 50,32 | 63,51 | 65,28 | 75,90 | 44,07 |
| Gemini Decision 1 | 60,82 | 73,34 | 51,06 | 63,50 | 65,93 | 75,87 | 41,37 |
| Jev 1.14 | 60,70 | 74,08 | 57,12 | 61,18 | 63,53 | 73,78 | 39,16 |
| Intern-Decision-0.8B | 8,45 | 38,82 | 6,87 | 9,92 | 1,56 | 16,67 | 7,48 |
| Intern-Decision-2B | 14,99 | 53,40 | 11,50 | 18,98 | 10,81 | 19,33 | 14,17 |
| Intern-Decision-4B | 25,48 | 61,83 | 22,94 | 36,29 | 11,43 | 28,15 | 27,35 |
| Sage-Decision-1.5-0.8B | 50,82 | 58,71 | 26,50 | 53,51 | 66,14 | 71,82 | 37,64 |
| Sage-Decision-1.5-2B | 59,18 | 68,62 | 35,42 | 61,96 | 69,75 | 82,26 | 50,05 |
| Sage-Decision-1.5-4B | 68,63 | 75,61 | 51,59 | 71,58 | 74,28 | 88,20 | 58,00 |
| Sage-Decision-1.5-9B | 70,60 | 76,24 | 55,79 | 73,39 | 75,26 | 88,29 | 60,04 |
| Sage-Decision-1.5-27B | 73,76 | 79,35 | 62,99 | 76,03 | 76,14 | 89,01 | 63,11 |

Nota: no se han publicado resultados especificos de la version cuantizada IQ4_XS; las cifras corresponden al modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada: con pesos IQ4_XS y el repositorio de 2,7 GB, la inferencia requiere aproximadamente 3 a 4 GB de memoria, mas overhead de contexto KV.
- Cabe en GPU de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 en adelante; en GPUs de 8 GB deberia caber con cuantizacion IQ4_XS, aunque la model card no confirma cifras exactas.
- GPU recomendadas para produccion: A100, H100, L40S o cualquier GPU con 16 GB o mas para mayor contexto y batch.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; tambien compatible con endpoints compatibles segun el tag `endpoints_compatible`. No se indica soporte de vLLM ni TGI para el formato GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Public Decision Index 0.3 | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Sage-Decision-1.5-4B (este, cuantizado IQ4_XS) | 4,54B | no disponible | 68,63 (modelo base) | Apache 2.0 | GGUF, Ollama/llama.cpp/LM Studio |
| Intern-Decision-4B | 4B aprox. | no disponible | 25,48 | no disponible | no disponible |
| Sage-Decision-1.5-2B | 2B aprox. | no disponible | 59,18 | no disponible | familia Sage-Decision |
| Sage-Decision-1.5-9B | 9B aprox. | no disponible | 70,60 | no disponible | familia Sage-Decision |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; al estar orientado a decisiones, puede reflejar sesgos del dataset de entrenamiento.
- Riesgo de alucinacion: propio de modelos de 4B, especialmente en tareas de conocimiento general (Knowledge 51,59 en el benchmark publico, inferior a modelos mas grandes).
- Contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados; no se garantiza rendimiento multilingue fuera de los idiomas de entrenamiento del modelo base.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion y reproduccion de avisos; no impone restricciones adicionales conocidas.
- La cuantizacion IQ4_XS introduce perdida de precision frente al modelo base; las cifras de benchmark citadas corresponden al modelo sin cuantizar y no garantizan el mismo rendimiento.
- El repositorio base_model referencia `qwen3_5` y una arquitectura de generacion condicional, pero la model card no detalla la configuracion completa de vision en GGUF; verificar el soporte multimodal en el runtime antes de usar imagenes en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Sage-Decision-1.5-4B-i1-GGUF
- Modelo base: https://huggingface.co/internlm/Sage-Decision-1.5-4B
- Linaje upstream: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de cuantizaciones K-Quants estandar: https://huggingface.co/ggufvault/Sage-Decision-1.5-4B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
