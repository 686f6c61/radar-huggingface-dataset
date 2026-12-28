# ggufvault/Nanbeige4-3B-Thinking-2511-i1-GGUF

## Resumen

Nanbeige4-3B-Thinking-2511-i1-GGUF es una distribucion cuantizada en formato GGUF del modelo Nanbeige4-3B-Thinking-2511, publicada por ggufvault. La ficha corresponde al paquete de cuantizaciones no lineales del tipo IQ (concretamente IQ4_NL, IQ4_XS e IQ3_M), generadas con llama.cpp a partir de una matriz de importancia (imatrix) y con proteccion de tensores de salida y embeddings en Q8_0. El modelo base es un transformer de tipo causal (LlamaForCausalLM) de 3.933.637.120 parametros, afinado para generacion conversacional y razonamiento con "thinking".

El problema que resuelve es el despliegue local eficiente de un modelo de razonamiento de ~3,9B parametros con una ventana de contexto de 65.536 tokens en equipos de consumo. Al estar cuantizado en 4 y 3 bits con calibracion multi-dominio (chat, tool calling, codigo y chain-of-thought), permite ejecutar el modelo en Ollama, llama.cpp, LM Studio, Jan u Open WebUI sin necesidad de GPUs de datacenter. Se publica bajo licencia Apache 2.0, lo que facilita el uso comercial, y soporta ingles y chino.

El repositorio ocupa 7,6 GB y acumula 1.503 descargas y 0 likes en la fecha de consulta (28 de diciembre de 2026). Es relevante ahora porque combina un modelo de razonamiento pequeno con contexto largo y cuantizaciones IQ agresivas, un perfil util para prototipado y despliegue on-premise con hardware limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer causal) |
| Parametros totales | 3.933.637.120 (~3,93B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (64K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (en este repo); Q8_0, Q6_K, Q5_K_M, Q4_K_M en el repo hermano `ggufvault/Nanbeige4-3B-Thinking-2511-GGUF` |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado con llama.cpp; tensores de salida y embeddings protegidos en Q8_0) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura LlamaForCausalLM, un transformer causal decoder-only con 3,93B de parametros. La cuantizacion IQ se ha generado con llama.cpp mediante matriz de importancia (imatrix) y un perfil de proteccion de tensores denominado `sota_protect`, con Q8_0 aplicado a los tensores de salida y de embedding. El corpus de calibracion es el denominado `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla estratifica chat multi-turno, function/tool calling, chain-of-thought matematico y fragmentos de codigo.

La model card no detalla el numero de tokens de preentrenamiento del modelo base, la composicion completa del dataset ni si hubo fases de RLHF o DPO; esos datos figuran como no disponibles en esta ficha. El modelo original procede del linaje Nanbeige/Nanbeige4-3B-Base y se distribuye con plantilla de chat ChatML compatible con la convencion Qwen y preparada para modo "thinking" (5.028 caracteres, compatible con `--jinja`). Los tokens de parada son `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Generacion de texto conversacional con plantilla ChatML y modo "thinking" (etiquetas think en la model card del modelo base).
- Razonamiento paso a paso y cadenas de pensamiento, con calibracion especifica en GSM8K.
- Generacion de codigo, con datos de calibracion procedentes de instrucciones Python.
- Soporte de tool calling / function calling: la plantilla incluye bloque `<tools>` y respuestas `<tool_call>` con JSON de nombre y argumentos, con escritura de system prompt especifica en chino para escenarios con herramientas.
- Razonamiento agente multi-paso: la plantilla gestiona cadenas con respuestas de herramienta (`<tool_response>...</tool_response>`) y detecta el ultimo turno de usuario para reconstruir el contexto.
- Capacidades multilingues limitadas a ingles y chino.
- No dispone de vision, audio ni multimodalidad segun la informacion disponible.

## Casos de uso

- Asistente local de razonamiento en estacion de trabajo: con 64K de contexto el modelo puede mantener conversaciones largas con documentos extensos en ingles o chino y ejecutarse con Ollama o llama.cpp en una GPU de 8-12 GB con cuantizaciones IQ4.
- Atencion al cliente automatizada en entornos integrados: la plantilla ChatML con soporte de `<tool_call>` permite conectar el modelo a APIs de consulta (pedidos, cuentas) y encadenar varias llamadas a herramientas antes de responder.
- Agentes de codigo en pipelines internos: su calibracion con instrucciones Python y GSM8K lo hace adecuado para generacion y revision de fragmentos de codigo y para apoyar tareas de razonamiento en scripts de automatizacion, con integracion en flujos con LM Studio o llama.cpp server.
- Despliegue de chat privado on-premise: bajo licencia Apache 2.0 y con el resultado de 4 y 3 bits, se puede servir con llama.cpp en servidores sin GPU o con GPU modesta, evitando dependencias de nube.
- Prototipado rapido de sistemas multi-paso con function calling: la plantilla gestiona tool responses y contexto de multiples turnos, lo que acelera la validacion de disenos de agentes sobre un modelo de 3,9B.
- Generacion de documentacion tecnica y resumen de textos largos: el contexto de 65.536 tokens permite resumir manuales o articulos tecnicos completos en una sola pasada.
- Aplicaciones de chat en chino e ingles: soporte nativo de ambos idiomas permite atencion bilingue sin motores de traduccion intermedios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion proporcionada. La model card cita `eval-results` en los tags y describe el corpus de calibracion, pero no incluye tablas con valores de MMLU, HumanEval, GSM8K u otras tareas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): aproximadamente 2-2,5 GB con IQ3_M, 2,5-3 GB con IQ4_XS e IQ4_NL, considerando un contexto moderado; con 64K de contexto la cache KV exige varios GB adicionales.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 12 GB, RTX 4080, RTX 4090 24 GB). No requiere A100 ni H100.
- Cabe en GPU consumer: si, en tarjetas de 8 GB en adelante con IQ3_M o IQ4_XS; con 6 GB solo en IQ3_M y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todas listadas en la model card). La plantilla se puede usar con `--jinja`. No se indica soporte explicito para vLLM o TGI en esta distribucion GGUF.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento frente a este | Disponibilidad |
|---|---|---|---|---|---|---|
| Nanbeige4-3B-Thinking-2511 (original, safetensors) | ~3,93B | 64K | en, zh | apache-2.0 | Referencia sin cuantizar (precision completa) | Hugging Face |
| ggufvault/Nanbeige4-3B-Thinking-2511-GGUF (K-quants Q8_0 a Q4_K_M) | ~3,93B | 64K | en, zh | apache-2.0 | Mayor precision, mayor peso en disco; misma arquitectura | Hugging Face |
| Este repo (i1-GGUF IQ3_M / IQ4_XS / IQ4_NL) | ~3,93B | 64K | en, zh | apache-2.0 | Menor peso con cuantizacion IQ; perdida de precision mayor a 4 bits | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al estar entrenado en ingles y chino, puede mostrar sesgos linguisticos fuera de esos idiomas.
- Riesgo de alucinacion: habitual en modelos de 3,9B, especialmente en contextos muy largos y en tareas de tool calling cuando el resultado de herramientas es ambiguo.
- Limitaciones de contexto e idioma: la ventana de 64K requiere cache KV grande; solo ingles y chino estan declarados, no hay garantia de calidad en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones significativas, siempre que se cumplan las condiciones de atribucion y avisos estandar.
- Cuantizacion IQ3_M: puede degradar notablemente el rendimiento en tareas de razonamiento y en precision de argumentos JSON de tool calling; para produccion con herramientas se recomienda IQ4_XS, IQ4_NL o los K-quants del repo hermano.
- La plantilla de chat contiene prompts de sistema y texto en chino con instrucciones para function calling; conviene revisarla antes de usarla con marcos de agentes propios.
- El perfil `sota_protect` es una configuraccion del cuantizador; su efecto en la precision respecto a Q5_K_M o Q6_K no se documenta con mediciones.
- Etiquetas think: la model card del modelo base las menciona; hay que gestionar correctamente su manejo en el cliente para no filtrar razonamiento en la respuesta final.

## Enlaces

- Repositorio principal: https://huggingface.co/ggufvault/Nanbeige4-3B-Thinking-2511-i1-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4-3B-Thinking-2511
- Linaje base: https://huggingface.co/Nanbeige/Nanbeige4-3B-Base
- Repo hermano de K-quants: https://huggingface.co/ggufvault/Nanbeige4-3B-Thinking-2511-GGUF
- Perfil de autor ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Assets de marca: https://huggingface.co/datasets/ggufvault/brand-assets
