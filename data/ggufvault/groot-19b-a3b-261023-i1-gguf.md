# ggufvault/Groot-19B-A3B-261023-i1-GGUF

## Resumen

Groot-19B-A3B-261023-i1-GGUF es la version cuantizada en formato GGUF del modelo Groot-19B-A3B-261023, publicado por el usuario ggufvault. El modelo base, desarrollado por GrootTeam, es un modelo de lenguaje de tipo MoE (mixture of experts) con 18.985.723.008 parametros totales segun los metadatos del Hub (la model card indica 19,43B) y arquitectura Qwen3_5MoeForConditionalGeneration (`qwen3_5_moe`), orientado a generacion de texto conversacional y a tareas image-text-to-text.

Esta variante concreta aplica cuantizacion con Importance Matrix (imatrix) en los formatos IQ4_NL e IQ4_XS, generada con llama.cpp y calibrada con el corpus `bartowski_v6` (mezcla de chat, tool calling, codigo y cadena de pensamiento). Su relevancia practica es que permite ejecutar un modelo MoE de ~19B en hardware de consumo mediante Ollama, llama.cpp, LM Studio, Jan u Open WebUI, algo inviable con los pesos completos en precision nativa.

La licencia es Apache 2.0, lo que facilita el uso comercial. El repositorio ocupa 22,3 GB y acumula 1800 descargas desde su creacion el 23 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5MoeForConditionalGeneration (`qwen3_5_moe`), transformer MoE |
| Parametros totales | 18.985.723.008 (metadatos Hub) / 19,43B (model card) |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (con imatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M en repo separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base en safetensors segun el Hub |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), integrada en `tokenizer.chat_template` |
| Opciones de muestreo por defecto | temperature=1.0, top_p=0.95, top_k=20 |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Calibracion | imatrix.dat con corpus `bartowski_v6` (Chat + Tool + Code + CoT) |
| Tamano del repositorio | 22,3 GB |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE de la familia Qwen 3.5, identificada en los metadatos como `qwen3_5_moe` y en la clase de transformers `Qwen3_5MoeForConditionalGeneration`. Se trata de un transformer con capas de mezcla de expertos, disenado para activar solo una fraccion de los parametros por token (el sufijo A3B indica aproximadamente 3B activos sobre ~19B totales, aunque la informacion disponible no lo confirma de forma explicita). La plantilla de chat incluye etiquetas de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) y de video (`<|video_pad|>`), asi que el modelo base tiene capacidad multimodal image-text-to-text, ademas de la generacion de texto.

Sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO) no hay informacion disponible en la model card proporcionada. Lo que si se detalla es el proceso de cuantizacion de esta variante: se aplico cuantizacion ponderada con importancia matrix (imatrix) usando el corpus `bartowski_v6`, que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla busca preservar calidad en conversacion multiturno, llamadas a herramientas, matematicas con razonamiento y codigo. La asignacion de bits usa pesos tensor-locked (`kaggle_27b_q8`) para las capas mas sensibles.

## Capacidades

- Generacion de texto conversacional multiturno con plantilla ChatML compatible con Qwen y preparada para modo "thinking" (etiquetas think).
- Razonamiento de cadena de pensamiento (CoT), reforzado en la calibracion con `gsm8k`.
- Generacion y edicion de codigo, con instrucciones de Python presentes en la calibracion.
- Llamadas a herramientas y funciones (tool calling / function calling) con formato `<tool_call>` JSON, soportado por la plantilla Jinja.
- Capacidad multimodal image-text-to-text heredada del modelo base (la plantilla admite imagenes y video); la ejecucion practica en llama.cpp/GGUF puede variar segun el soporte del runtime.
- Capacidades agenticas y razonamiento multi-paso implicitamente por el formato de tool calling y la plantilla thinking-ready.
- Capacidades multilingues: no disponibles (la model card no las documenta).
- Compatibilidad con endpoints y runtimes: llama.cpp, Ollama, LM Studio, Jan, Open WebUI.

## Casos de uso

- Asistente conversacional local: desplegando el GGUF IQ4_NL en Ollama o LM Studio, el modelo gestiona conversaciones multiturno con plantilla ChatML y un modelo de ~19B cuya huella en VRAM cabe en tarjetas de consumo, ideal para prototipos y uso personal sin enviar datos a la nube.
- Agentes con tool calling: la plantilla soporta el bloque `<tools>` y `<tool_call>` JSON, por lo que un agente puede decidir invocar APIs (busquedas, calculadoras, consultas de bases de datos) en bucles multi-paso.
- Generacion y revision de codigo: el corpus de calibracion incluye `python_code_instructions`, de modo que el modelo mantiene calidad razonable en tareas de programacion, utilizable como asistente de codigo integrado en IDE via endpoint compatible con OpenAI en llama.cpp.
- Razonamiento matematico asistido: con el modo de pensamiento y la calibracion en `gsm8k`, el modelo puede resolver problemas aritmeticos paso a paso, util para herramientas educativas locales.
- Analisis de imagenes y documentos visuales: al ser un modelo `image-text-to-text`, puede describir imagenes o extraer informacion de capturas y diagramas (sujeto al soporte multimodal del runtime GGUF elegido).
- Asistente interno en entornos con requisitos de privacidad: al ejecutarse en local con licencia Apache 2.0, encaja en empresas que no pueden enviar datos a APIs externas, con modelos de chat y resumen desplegados en servidores internos con llama.cpp server.
- Prototipado y evaluacion en investigacion: los ficheros cuantizados con imatrix permiten probar el modelo en GPUs modestas antes de pasar a los pesos completos en A100/H100, reduciendo coste de experimentacion.

## Benchmarks y rendimiento

La model card enlaza dos imagenes con graficas del modelo base (`scatter_19b.png` y `bars_19b.png`) procedentes de GrootTeam/Groot-19B-A3B-261023, pero no incluye cifras numericas en texto. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en IQ4_XS/IQ4_NL: ~10-11 GB para los pesos de un modelo de ~19B con cuantizacion de 4 bits y overhead; sumar 1-2 GB para el contexto KV cache segun longitud.
- GPU de datacenter recomendadas: A100 40GB/80GB, H100 80GB o L40S para contextos largos y concurrencia con vLLM o TGI.
- GPU de consumo: cabe en RTX 4090 (24 GB) y en RTX 3090 (24 GB) con holgura; tambien en RTX 4080/3080 (16 GB) con contextos moderados. En GPUs de 12 GB (RTX 3060 12GB, RTX 4070) es posible con IQ4_XS y contexto reducido, o con offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; en el repo secundario (`ggufvault/Groot-19B-A3B-261023-GGUF`) hay variantes Q8_0, Q6_K, Q5_K_M y Q4_K_M para mayor calidad o menor tamano, respectivamente.
- Latencia y throughput estimados: no disponibles; al tratarse de un MoE con ~3B activos (segun el sufijo A3B) se espera mayor throughput que un modelo denso de 19B del mismo tamano en pesos, pero no hay cifras publicadas.
- Almacenamiento: 22,3 GB para el repo completo; cada fichero IQ4 ocupa aproximadamente 10-11 GB.
- Recomendacion de muestreo por defecto: temperature=1.0, top_p=0.95, top_k=20.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Groot-19B-A3B-261023 (i1-GGUF) | ~19B (MoE, A3B) | no disponible | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS) | Cuantizado con imatrix; soporta vision y tool calling |
| Groot-19B-A3B-261023 (GGUF estandar) | ~19B (MoE) | no disponible | Apache 2.0 | GGUF (Q4_K_M, Q5_K_M, Q6_K, Q8_0) | Mismo modelo base, cuantizacion K-quants estandar; mayor peso y calidad en Q8_0 |
| Groot-19B-A3B-261023 (original) | ~19B (MoE) | no disponible | Apache 2.0 | safetensors | Pesos sin cuantizar; requiere GPUs de datacenter o cuantizacion on-the-fly |
| Alternativas MoE de ~20B (Qwen3-MoE, Mixtral, etc.) | no disponible | no disponible | no disponible | no disponible | No hay datos suficientes en la informacion proporcionada para una comparativa numerica |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay analisis de sesgo publicados para el modelo base ni para la cuantizacion.
- Riesgo de alucinacion: como todo LLM, puede generar contenido incorrecto; la cuantizacion a 4 bits puede aumentar ligeramente el riesgo respecto a pesos completos.
- Idiomas: la model card no documenta idiomas soportados; el rendimiento fuera de ingles y chino (idiomas habituales en modelos Qwen) no esta verificado.
- Capacidad multimodal: la plantilla admite imagenes y video, pero el soporte GGUF en llama.cpp/LM Studio puede no cubrir todas las funciones de vision del modelo base; conviene verificar en el runtime elegido.
- Cuantizacion: IQ4_NL e IQ4_XS son cuantizaciones agresivas de 4 bits; aunque preservan calidad razonablemente, pueden degradar tareas sensibles como matematicas o codigo respecto a Q6_K o Q8_0. Para produccion critica se recomienda Q5_K_M o Q6_K del repo estandar.
- Licencia: Apache 2.0 permite uso comercial y modificaciones, pero exige incluir el aviso de licencia y no impone restricciones de atribucion mas alla de las estandar; no obstante, verificar la licencia y los terminos del modelo base original en GrootTeam/Groot-19B-A3B-261023 antes de produccion.
- Precisiones de parametros: los metadatos del Hub indican 18.985.723.008 y la model card 19,43B; puede haber discrepancias por tokens especiales o capas de vision no contabilizadas en un lado u otro.
- Datos de rendimiento: no hay benchmarks numericos publicados para esta variante cuantizada; las cifras de calidad deben medirse en el propio entorno.

## Enlaces

- Repositorio GGUF (esta variante): https://huggingface.co/ggufvault/Groot-19B-A3B-261023-i1-GGUF
- Repositorio GGUF estandar (K-quants): https://huggingface.co/ggufvault/Groot-19B-A3B-261023-GGUF
- Modelo base original: https://huggingface.co/GrootTeam/Groot-19B-A3B-261023
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Fichero de calibracion imatrix: https://huggingface.co/ggufvault/Groot-19B-A3B-261023-i1-GGUF/resolve/main/imatrix.dat
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
