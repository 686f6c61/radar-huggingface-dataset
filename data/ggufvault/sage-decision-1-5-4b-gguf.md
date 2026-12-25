# ggufvault/Sage-Decision-1.5-4B-GGUF

## Resumen

Sage-Decision-1.5-4B-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal internlm/Sage-Decision-1.5-4B, publicada por el usuario ggufvault. El modelo base deriva de la linea Qwen/Qwen3.5-4B y esta especializado en toma de decisiones y prediccion estructurada, con soporte de entrada imagen-texto (pipeline image-text-to-text) y capacidad conversacional con plantilla ChatML.

La relevancia de esta publicacion reside en que traduce un modelo multimodal de 4,54B de parametros a cuantizaciones estaticas K-Quant (Q6_K, Q5_K_M y Q4_K_M) compatibles con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. Esto permite ejecutar inferencia local con vision y tool calling en hardware de consumo, sin depender de la version original en precision completa. El repositorio ocupa 10,1 GB e incluye ficheros mmproj para la torre de vision.

El modelo base presenta resultados destacados en el Public Decision Index 0.3 (68,63) y en el Public Vision Decision Index (75,61) dentro de su rango de tamano, superando a modelos como Intern-Decision-4B (25,48 y 61,83) y quedando por debajo de variantes mayores de la misma familia como Sage-Decision-1.5-9B y 27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision-language) |
| Parametros totales | 4.205.751.296 (4,21B segun metadatos del Hub; la model card indica 4,54B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); IQ4_NL, IQ4_XS, IQ3_M en repositorio separado i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con ficheros mmproj para vision |
| Tamano del repositorio | 10,1 GB |
| Plantilla de chat | ChatML (Qwen / thinking-ready), 7.756 caracteres, compatible con --jinja |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Metodo de cuantizacion | Conversion estatica K-Quant mediante llama.cpp |
| Corpus de calibracion | bartowski_v6 Hybrid (Chat + Tool + Code + CoT) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3_5ForConditionalGeneration, una variante multimodal de tipo vision-language que acepta entradas de texto e imagen y produce texto. La plantilla Jinja embebida en el GGUF incluye logica para contar imagenes y videos y emitir los tokens especiales de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`), lo que confirma el soporte de entrada visual. El repositorio incluye ficheros mmproj, necesarios en llama.cpp para cargar el proyector multimodal. El modelo base pertenece a la familia Sage-Decision-1.5 de internlm, con variantes de 0,8B, 2B, 4B, 9B y 27B.

La informacion disponible no detalla la composicion del dataset de entrenamiento del modelo base, el numero de tokens, ni si se aplicaron tecnicas de RLHF o DPO. Para la cuantizacion, ggufvault utiliza un corpus de calibracion hibrido denominado bartowski_v6, compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Esta mezcla busca cubrir conversacion multi-turno, tool calling, razonamiento matematico con cadena de pensamiento y fragmentos de codigo, de modo que las cuantizaciones preserven el rendimiento en esos dominios.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Comprension de imagenes (image-text-to-text) mediante la torre de vision y ficheros mmproj.
- Tool calling y function calling, con formato `<tool_call>` documentado en la model card.
- Toma de decisiones y prediccion estructurada, eje central del modelo segun sus etiquetas.
- Razonamiento matematico, evidenciado por el uso de GSM8K en el corpus de calibracion y la plantilla "thinking-ready".
- Generacion de codigo, con instrucciones de codigo Python en el corpus de calibracion.
- Capacidad multimodal de video inferida de la plantilla Jinja (manejo de entradas `video`), aunque no se documenta explicitamente en la informacion disponible.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).

## Casos de uso

- Asistente local de toma de decisiones con imagenes: el modelo puede recibir una captura, diagrama o documento escaneado y emitir una recomendacion estructurada, aprovechando su especializacion en decision-making y su soporte de vision.
- Automatizacion de atencion al cliente multimodal: gestion de conversaciones multi-turno donde el usuario adjunta imagenes de productos o errores, con plantilla ChatML y tokens de parada bien definidos para integrarse en backends de chat.
- Agentes con tool calling en local: integracion en flujos de agente que invocan funciones mediante el formato `<tool_call>` documentado, sin salida a la nube.
- Prediccion estructurada en pipelines de datos: clasificacion y extraccion de decisiones a partir de entradas texto-imagen, adecuada para entornos con requisitos de privacidad donde no se puede usar API externa.
- Asistencia de codigo y matematicas en estaciones de trabajo: la calibracion incluye codigo Python y GSM8K, de modo que las cuantizaciones Q4_K_M y Q5_K_M conservan capacidad de resolucion de problemas y generacion de snippets.
- Despliegue en escritorio con LM Studio, Jan u Ollama: el modelo se distribuye como GGUF con ficheros mmproj, lo que permite a usuarios finales ejecutar inferencia multimodal en equipos personales con una interfaz grafica.
- Evaluacion de decisiones visuales en investigacion: comparar el Public Vision Decision Index del modelo con alternativas de la misma familia usando cuantizaciones que reducen el coste de ejecucion frente a la version en precision completa.

## Benchmarks y rendimiento

Los datos siguientes corresponden al modelo base sin cuantizar, copiados de internlm/Sage-Decision-1.5-4B segun la model card del repositorio GGUF.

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

No se han publicado en la informacion disponible resultados de benchmarks medidos sobre las cuantizaciones GGUF concretas (Q6_K, Q5_K_M, Q4_K_M). Las cifras anteriores son de referencia del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita, pero para modelos de 4,2B en GGUF las cuantizaciones K-Quant suelen ocupar aproximadamente 4,5-5 GB en Q6_K, 3,5-4 GB en Q5_K_M y 3-3,5 GB en Q4_K_M, a los que hay que anadir la memoria del mmproj para vision y la cache de contexto.
- GPU recomendadas: no indicadas en la informacion disponible. Por tamano de parametros pueden operar tarjetas con 8 GB o mas de VRAM, como RTX 3060, RTX 4070 o superiores; para mayor throughput o contexto largo, A100 o H100, aunque no se aportan cifras oficiales.
- Cabe en GPU de consumo: por tamano de parametros y cuantizacion, en principio en tarjetas de 8 GB de VRAM o superiores; confirmar con pruebas propias, ya que la informacion no ofrece requisitos minimos explicitos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun se documenta en la model card. No se mencionan vLLM ni TGI para esta distribucion GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Public Decision Index 0.3 | Public Vision Decision Index 0.3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sage-Decision-1.5-4B (base) | 4,54B | no disponible | 68,63 | 75,61 | apache-2.0 | Hugging Face (weight original) |
| Sage-Decision-1.5-4B-GGUF (este repo) | 4,21B (metadatos; 4,54B en card) | no disponible | 68,63 (referencia del base) | 75,61 (referencia del base) | apache-2.0 | Hugging Face (GGUF Q8_0/Q6_K/Q5_K_M/Q4_K_M) |
| Sage-Decision-1.5-2B | 2B | no disponible | 59,18 | 68,62 | apache-2.0 | Hugging Face |
| Intern-Decision-4B | 4B | no disponible | 25,48 | 61,83 | no disponible | Hugging Face |
| Sage-Decision-1.5-9B | 9B | no disponible | 70,60 | 76,24 | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: no se aportan datos especificos para este modelo; el riesgo es comun a todos los modelos autoregresivos de este tamano.
- Limitaciones de contexto e idioma: la longitud de contexto no se indica en la card y el soporte de idiomas figura como no disponible; no asumir multilingue sin validacion.
- El modelo base es un 4B: aunque destaque en Decision Index, su Knowledge (51,59) y Arts (58,00) son inferiores a los de modelos de gama superior como Sage-Decision-1.5-9B y 27B; para tareas intensivas en conocimiento conviene considerar variantes mayores.
- Restricciones de licencia: apache-2.0 permite uso comercial con las obligaciones de atribucion correspondientes; verificar la licencia del modelo base internlm/Sage-Decision-1.5-4B, ya que la card indica apache-2.0 pero no se detallan condiciones adicionales.
- Discrepancia de parametros: los metadatos del Hub indican 4.205.751.296 parametros, mientras que la model card indica 4,54B; los requisitos de memoria deben calcularse con margen.
- Las cifras de benchmarks son del modelo base sin cuantizar; las cuantizaciones Q4_K_M y Q5_K_M pueden degradar la precision del Public Decision Index y del tool calling, por lo que conviene validar en produccion.
- Los ficheros mmproj son necesarios para la inferencia con imagenes en llama.cpp; no cargarlos deshabilita la funcionalidad de vision.
- Uso en produccion: verificar el cumplimiento de la licencia del modelo base y de los datasets de calibracion citados (OpenHermes-2.5, GSM8K, python_code_instructions_18k_alpaca) segun el caso de uso.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Sage-Decision-1.5-4B-GGUF
- Modelo base: https://huggingface.co/internlm/Sage-Decision-1.5-4B
- Linea Qwen3.5: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio i1-GGUF (iQuants): https://huggingface.co/ggufvault/Sage-Decision-1.5-4B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Datasets de calibracion: https://huggingface.co/datasets/teknium/OpenHermes-2.5 , https://huggingface.co/datasets/openai/gsm8k , https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
- Activos de marca: https://huggingface.co/datasets/ggufvault/brand-assets
