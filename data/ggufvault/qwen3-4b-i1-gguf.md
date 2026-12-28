# ggufvault/Qwen3-4B-i1-GGUF

## Resumen

`ggufvault/Qwen3-4B-i1-GGUF` es una cuantizacion GGUF del modelo Qwen3-4B de Alibaba Qwen, publicada por el usuario ggufvault el 21 de diciembre de 2026. Se trata de una conversion a formato GGUF con cuantizacion IQ4_XS generada con llama.cpp y calibrada con la metodologia imatrix, pensada para ejecucion local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base Qwen3-4B es un transformer causal de 4.022.468.096 parametros (4,02B) con arquitectura Qwen3ForCausalLM, ventana de contexto maxima de 40.960 tokens y licencia Apache 2.0. Incluye plantilla de chat ChatML preparada para modo thinking y soporte de tool calling mediante etiquetas XML `<tool_call>`.

Su relevancia practica esta en que permite desplegar un modelo conversacional con razonamiento y function calling en hardware de consumo, ya que el repositorio ocupa 2,4 GB en el formato IQ4_XS. La cuantizacion protege los tensores de salida y embedding en Q8_0 y aplica cuantizacion no lineal IQ* al resto, sacrificando algo de precision frente a K-quants estandar a cambio de menor huella de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal denso) |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | IQ4_XS (cuantizacion no lineal con proteccion Q8_0 en tensores de salida y embedding); K-quants estandar disponibles en ggufvault/Qwen3-4B-GGUF |
| Idiomas soportados | No disponibles (no especificados en la informacion del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |
| Tamano del repositorio | 2,4 GB |
| Modelo base | Qwen/Qwen3-4B |
| Linaje | Qwen/Qwen3-4B-Base |
| Metodo de cuantizacion | llama.cpp con calibracion imatrix (perfil kaggle_27b_q8, corpus de referencia bartowski_v6) |
| Plantilla de chat | ChatML con soporte de thinking (copiada de Qwen/Qwen3-4B, lista para `--jinja`) |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Parametros de generacion por defecto | temperature=0.6, top_p=0.95, top_k=20 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B, un transformer causal denso de 4,02B de parametros con clase `Qwen3ForCausalLM` y un contexto maximo de 40.960 tokens. La plantilla de chat integrada en el GGUF es la ChatML original de Qwen3, con preparacion explicita para modo razonamiento (la plantilla gestiona el campo `reasoning_content` y las etiquetas think cuando el contenido del asistente las incluye). No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset del modelo original en la informacion proporcionada.

La innovacion tecnica de esta ficha corresponde al proceso de cuantizacion, no al entrenamiento del modelo. ggufvault aplica cuantizacion imatrix con un corpus de calibracion hibrido denominado bartowski_v6 que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El objetivo declarado es un mix estratificado de chat multi-turno, function calling, razonamiento matematico encadenado y codigo. Los tensores de embedding y salida se mantienen en Q8_0 mientras el resto se comprime a IQ4_XS, un esquema no lineal que suele preservar mejor la calidad en bits bajos que K-quants lineales de bit similar.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento con modo thinking (la plantilla gestiona las etiquetas think del razonamiento previo a la respuesta final).
- Function calling / tool calling mediante etiquetas `<tool_call>` y bloque de herramientas en formato JSON dentro de `<tools>`.
- Razonamiento multi-paso en escenarios de herramientas encadenadas (la plantilla soporta el patron `multi_step_tool` con respuestas `<tool_response>`).
- Generacion de codigo, con calibracion cuantizada que incluye un corpus de instrucciones de Python.
- Razonamiento matematico, con calibracion que incluye GSM8K.
- Soporte de contexto largo (hasta 40.960 tokens), util para documentos extensos y conversaciones prolongadas.
- Capacidades multilingues: no especificadas en la informacion disponible del repositorio; dependen del modelo base Qwen3-4B, cuyos datos de idiomas no se detallan aqui.
- Compatibilidad declarada con endpoints y runtimes locales: llama.cpp, Ollama, LM Studio, Jan, Open WebUI.

## Casos de uso

- Asistente local de desarrollo en portatil o escritorio: el GGUF IQ4_XS ocupa 2,4 GB y puede cargarse con Ollama o llama.cpp en una maquina de 8-16 GB de RAM, ofreciendo un asistente conversacional con razonamiento para consultas de codigo, explicaciones y refactorizaciones sin depender de la nube.
- Atencion al cliente automatizada: el contexto de 40.960 tokens permite arrastrar historial de conversacion extenso, politicas de la empresa y manuales de producto en una unica sesion, lo que reduce reenvios de contexto en soporte multi-turno.
- Agente de automatizacion con function calling: la plantilla con `<tools>` y `<tool_call>` permite conectar el modelo a funciones locales (lectura de ficheros, consultas SQL, llamadas HTTP) y encadenar varias invocaciones en un mismo turno.
- Asistente de programacion integrado en editor o pipeline: con la calibracion que incluye instrucciones de Python y GSM8K, el modelo resulta adecuado para autocompletado, generacion de tests y explicacion de fragmentos en un IDE conectado a llama.cpp o LM Studio.
- Extraccion y resumen de documentos largos: con 40.960 tokens de contexto, se pueden procesar informes, contratos o actas de decenas de miles de palabras en una sola pasada en hardware local, sin exponer datos a terceros.
- Prototipado rapido de agentes en entornos de investigacion: la licencia Apache 2.0 y la disponibilidad en GGUF facilitan experimentar con cadenas de razonamiento y tool use en maquinas modestas antes de escalar a modelos mayores.
- Educacion y tutoria offline: el modelo puede ejecutarse en un aula o entorno sin internet con LM Studio o Ollama, respondiendo dudas con razonamiento visible (etiquetas think) y realizando ejercicios de matematicas y programacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo documenta la composicion del corpus de calibracion (bartowski_v6: chat, tool calling, CoT y codigo) y los parametros de muestreo por defecto; no incluye puntuaciones de MMLU, HumanEval, GSM8K ni comparativas frente a otras cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia con IQ4_XS: aproximadamente 3-3,5 GB solo para los pesos; con overhead de contexto KV y runtime, calcula 4-5 GB para 4K-8K tokens de contexto y 6-8 GB para contextos cercanos a 32K-40K en funcion de la implementacion.
- GPU recomendadas: cualquier GPU con 6-8 GB o mas de VRAM para contexto corto (RTX 3060, RTX 4060, RTX 4070, RTX 4090); A100, H100 o L40S si se necesita alto throughput o contexto completo de 40.960 tokens con multiples requests.
- GPU de consumo: cabe comodamente en RTX 4060 8 GB, RTX 3060 12 GB, RTX 4070 y superiores; tambien es viable en Apple Silicon (M1/M2/M3 con 8 GB unificados o mas) y en CPU con 8-16 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun los tags del repositorio; tambien puede servirse con llama-server para exponer una API compatible con OpenAI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen de la GPU, la longitud de contexto y el backend (llama.cpp CUDA, Metal, Vulkan, CPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Qwen3-4B-i1-GGUF (este) | 4,02B | 40.960 | GGUF IQ4_XS (2,4 GB) | Apache 2.0 | Hugging Face, Ollama, llama.cpp, LM Studio |
| ggufvault/Qwen3-4B-GGUF | 4,02B | 40.960 | GGUF K-quants estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B (base en safetensors) | 4,02B | 40.960 | Safetensors | Apache 2.0 | Hugging Face, transformers |
| Alternativas GGUF de 3-4B de otras familias (por ejemplo Llama 3.2 3B o Gemma 3 4B) | No disponible | No disponible | GGUF | No disponible | no disponible en la informacion suministrada |

Comparativa de rendimiento entre estas filas: no disponible; no se han publicado benchmarks en la informacion del repositorio.

## Limitaciones y advertencias

- La cuantizacion IQ4_XS introduce perdida de calidad frente a los pesos originales en safetensors y frente a K-quants de mayor bit (Q5_K_M, Q6_K, Q8_0); para tareas sensibles a precision numerica o codigo complejo conviene evaluar la variante K-quant disponible en ggufvault/Qwen3-4B-GGUF.
- El repositorio no documenta los idiomas soportados; no hay garantia explicita de rendimiento en castellano ni en otros idiomas distintos del ingles o el chino del modelo base. Conviene validar la calidad en castellano antes de llevarlo a produccion.
- Riesgo de alucinacion inherente a cualquier modelo generativo de 4B: sin los datos de entrenamiento ni evaluaciones publicadas en este repositorio, no hay evidencia cuantitativa de su tasa de alucinacion.
- El modo thinking consume tokens de contexto adicionales; al operar cerca del limite de 40.960 tokens hay que reservar margen para el razonamiento intermedio y la respuesta final.
- La plantilla de chat y los tokens de parada estan copiados del modelo base Qwen3-4B; usar una plantilla distinta (por ejemplo, una generica de Ollama) puede degradar la calidad de las respuestas y romper el tool calling.
- El modelo se distribuye bajo Apache 2.0, que permite uso comercial con atribucion y sin restricciones copyleft relevantes, pero la responsabilidad de cumplir las condiciones de la licencia en despliegues derivados recae en el usuario.
- El autor de la cuantizacion es un usuario de terceros (ggufvault), no Alibaba Qwen; conviene verificar la integridad de los ficheros GGUF y probar los resultados antes de usarlos en produccion.
- No hay parametros de rendimiento (latencia, throughput) publicados, por lo que la planificacion de capacidad debe basarse en pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-4B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Linaje Qwen3-4B-Base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Repositorio de cuantizaciones K-quant de ggufvault: https://huggingface.co/ggufvault/Qwen3-4B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Datasets de calibracion citados: teknium/OpenHermes-2.5, openai/gsm8k, iamtarun/python_code_instructions_18k_alpaca (referenciados en la model card del repositorio)
