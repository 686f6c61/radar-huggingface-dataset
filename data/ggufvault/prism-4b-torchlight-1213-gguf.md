# ggufvault/Prism-4B-Torchlight-1213-GGUF

## Resumen

Prism-4B-Torchlight-1213-GGUF es la version cuantizada en formato GGUF del modelo Prism-4B-Torchlight-1213, publicado por el usuario ggufvault a partir del modelo base de saurabh4269. El modelo original deriva de Qwen/Qwen3-4B-Instruct-2507 y emplea la arquitectura Qwen3ForCausalLM con 4.022.468.096 parametros (aproximadamente 4,02B). Esta cuantizacion esta pensada para despliegue local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo resuelve el problema de ejecutar un LLM de 4B con ventana de contexto de 262.144 tokens en hardware de consumo, ofreciendo cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) que reducen el peso del repositorio (20,2 GB) frente a los pesos completos. La model card destaca su uso para extraccion de informacion estructurada en JSON, conversacion y generacion de texto, con plantilla de chat ChatML y soporte de tool calling.

Su relevancia actual radica en que combina un contexto muy largo (256K) con un tamano de 4B que cabe en GPUs consumer, y en que la plantilla Jinja incrustada incluye instrucciones especificas para extraccion de campos de facturas y documentos, lo que sugiere un enfoque afinado para tareas de information extraction.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 4.022.468.096 (~4,02B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); IQ4_NL, IQ4_XS, IQ3_M disponibles en repo separado i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (generado con llama.cpp) |
| Plantilla de chat | ChatML (Jinja2 incrustada, 33.920 caracteres) |
| Tokens de parada / EOS | `<|im_end|>`, `<|im_start|>` |
| Muestreo por defecto | temperature=0.0, top_p=1.0, top_k=-1 |
| Tamano del repositorio | 20,2 GB |
| Biblioteca declarada | transformers |
| Modelo base | saurabh4269/Prism-4B-Torchlight-1213 |
| Linaje upstream | Qwen/Qwen3-4B-Instruct-2507 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3ForCausalLM, un transformer decoder-only de 4,02B parametros con ventana de contexto maxima de 262.144 tokens. La model card no detalla el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset ni si hubo RLHF o DPO); esa informacion no esta disponible en la documentacion proporcionada.

La cuantizacion se realizo con llama.cpp mediante conversion estatica K-Quant a los niveles Q8_0, Q6_K, Q5_K_M y Q4_K_M. El corpus de calibracion empleado es "bartowski_v6 — GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con los parametros `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibracion). La plantilla Jinja incrustada incluye macros para extraccion de importes, fechas y calculo de impuestos en facturas, con instrucciones para devolver un unico JSON compacto.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Extraccion de informacion estructurada y salida en JSON con esquema definido (la plantilla incluye instrucciones para normalizar fechas a YYYY-MM-DD, mantener IDs como cadenas y calcular cifras).
- Soporte de tool calling / function calling mediante el bloque `# Tools` y la etiqueta `<tool_call>` en la plantilla ChatML.
- Razonamiento de varios pasos y chain-of-thought (el corpus de calibracion incluye CoT y GSM8K).
- Generacion de codigo (el corpus de calibracion incluye instrucciones de codigo Python).
- Ventana de contexto de 262.144 tokens para documentos largos.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo thinking con etiquetas think: no confirmado en la informacion disponible.

## Casos de uso

- Extraccion de datos de facturas y documentos: la plantilla Jinja incluye macros especificas para importes, tipos de IVA (0%, 3%, 5%, 12%, 18%, 28%), subtotales y calculo de impuestos, devolviendo un JSON compacto con esquema fijo. Es adecuado porque el modelo fue calibrado con datos de tool calling y extraccion.
- Atencion al cliente automatizada: gestion de conversaciones multi-turno con contexto largo gracias a los 262.144 tokens de ventana, desplegable en Ollama o llama.cpp en hardware local.
- Asistente de codigo local: generacion de fragmentos Python y explicaciones, integrable en LM Studio o Jan para desarrollo offline sin envio de datos a terceros.
- Razonamiento matematico asistido: el modelo se calibro con openai/gsm8k y admite chain-of-thought, adecuado para resolucion de problemas aritmeticos paso a paso en entornos educativos.
- Agentes con function calling: la plantilla ChatML soporta definicion de herramientas y emision de `<tool_call>`, lo que permite construir agentes que invoquen APIs externas.
- Clasificacion y normalizacion de documentos largos: con 256K de contexto se pueden procesar contratos o informes completos y extraer campos estructurados normalizados (fechas, importes, IDs).
- Despliegue en entornos sin GPU dedicada: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en CPU con llama.cpp u Ollama para prototipado y pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (4,02B parametros): aproximadamente 4,5-5 GB en Q4_K_M, 5,5-6 GB en Q5_K_M, 6,5-7 GB en Q6_K y 8,5-9 GB en Q8_0, incluyendo overhead de contexto.
- GPU recomendadas: NVIDIA A100, H100 o L40S para produccion con contexto largo; RTX 4090 o RTX 3090 para uso local con contexto extendido.
- GPU consumer: cabe en RTX 3060 12 GB, RTX 4070 12 GB, RTX 4080 16 GB y RTX 4090 24 GB en todas las cuantizaciones; en GPUs de 8 GB solo caben Q4_K_M y Q5_K_M con contexto moderado.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y vLLM (la model card menciona compatibilidad con vLLM y endpoints compatibles).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Prism-4B-Torchlight-1213-GGUF | 4,02B | 262.144 | apache-2.0 | GGUF (Q8_0/Q6_K/Q5_K_M/Q4_K_M) | Cuantizado por ggufvault, plantilla ChatML con extraccion JSON |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | no disponible en esta ficha | no disponible en esta ficha | safetensors | Modelo upstream del que deriva el linaje |
| saurabh4269/Prism-4B-Torchlight-1213 | 4,02B | 262.144 (segun ficha) | apache-2.0 | safetensors | Modelo base sin cuantizar |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: inherente a modelos de 4B; la plantilla de extraccion JSON reduce la variabilidad de formato pero no garantiza la veracidad de los campos extraidos.
- Limitaciones de idioma: los idiomas soportados no estan declarados; la plantilla y el corpus de calibracion son predominantemente en ingles, por lo que el rendimiento en castellano no esta verificado.
- Restricciones de licencia: apache-2.0 permite uso comercial con atribucion; verificar las condiciones del modelo upstream Qwen3-4B-Instruct-2507.
- En produccion, la temperatura por defecto es 0.0, lo que puede limitar la creatividad; ajustar segun el caso de uso.
- El contexto de 262.144 tokens requiere memoria adicional significativa en KV cache; en GPUs de 8 GB no es viable a plena longitud.
- La plantilla Jinja incrustada contiene instrucciones muy especificas para facturas; en otros dominios puede sesgar la salida hacia JSON aunque no se solicite.

## Enlaces

- Hugging Face (cuantizacion GGUF): https://huggingface.co/ggufvault/Prism-4B-Torchlight-1213-GGUF
- Modelo base: https://huggingface.co/saurabh4269/Prism-4B-Torchlight-1213
- Linaje upstream Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio i1-GGUF (iQuants): https://huggingface.co/ggufvault/Prism-4B-Torchlight-1213-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
