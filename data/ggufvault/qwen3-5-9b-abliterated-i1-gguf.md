# ggufvault/Qwen3.5-9B-abliterated-i1-GGUF

## Resumen

Qwen3.5-9B-abliterated-i1-GGUF es un repositorio de cuantizaciones GGUF publicadas por ggufvault a partir del modelo lukey03/Qwen3.5-9B-abliterated, que a su vez deriva de Qwen/Qwen3.5-9B. Se trata de un modelo causal de lenguaje de 8,95 mil millones de parametros, arquitectura Qwen3_5ForCausalLM (variante qwen3_5_text) y una ventana de contexto maxima de 262.144 tokens. La variante "abliterated" implica que se ha aplicado una tecnica de supresion direccional de rechazos para reducir el comportamiento de negativa del modelo original.

El aporte principal de este repositorio no es el modelo base, sino el conjunto de cuantizaciones IQ4_NL e IQ4_XS generadas con llama.cpp mediante calibracion imatrix sobre un corpus estratificado (bartowski_v6), con proteccion de tensores de salida y embeddings en Q8_0. Esto permite ejecutar un modelo de casi 9B con contexto muy largo en hardware de consumo, usando Ollama, llama.cpp, LM Studio, Jan u Open WebUI.

Es relevante ahora porque los modelos de la familia Qwen 3.5 combinan contexto de 256K con soporte de chat template ChatML listo para razonamiento y tool calling, y este repositorio ofrece una version sin filtros de rechazo y cuantizada para despliegue local, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (qwen3_5_text), transformer causal |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (edicion i1-GGUF con imatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M en repositorio separado |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); repo basado en transformers |
| Tamano del repositorio | 12,3 GB |
| Plantilla de chat | ChatML (Qwen / thinking-ready), 7.756 caracteres, compatible con --jinja |
| Tokens EOS/stop | `<|im_end|>`, `<|im_start|>` |
| Metodo de cuantizacion | IQ* no lineal compacta con proteccion Q8_0 en tensores de salida y embeddings |
| Perfil de cuantizacion | Tensor-protected (sota_protect, corpus de referencia bartowski_v6) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForCausalLM, un transformer causal autoregresivo de 8,95B de parametros con ventana de contexto de 262.144 tokens. El chat template embebido en el GGUF incluye logica para contenido multimodal (imagenes y video, con marcadores `<|vision_start|>`, `<|image_pad|>` y `<|video_pad|>`), aunque el repositorio se etiqueta como text-generation y no declara pesos de vision. La plantilla tambien define el formato de tool calling mediante bloques `<tool_call>` con JSON de nombre y argumentos.

El proceso de cuantizacion emplea imatrix con un corpus de calibracion llamado bartowski_v6 (GGUFVault v6 Hybrid, que mezcla chat, tool, codigo y chain-of-thought). La composicion declarada del dataset de calibracion incluye Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k y iamtarun/python_code_instructions_18k_alpaca. Los parametros de calibracion son `--chunks 40` y `--chunk 512`, aproximadamente 20.480 tokens de calibracion. Se aplica proteccion de tensores de salida y embeddings en Q8_0 para reducir la degradacion en las cuantizaciones IQ de 4 bits.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion completa del dataset de pretraining, ni si se aplicaron tecnicas de RLHF, DPO o similar. Tampoco se detalla la innovacion tecnica concreta de la arquitectura Qwen 3.5 mas alla de la nomenclatura.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML.
- Razonamiento y modo "thinking" (la plantilla se declara thinking-ready, aunque la model card no detalla el mecanismo).
- Tool calling / function calling mediante bloques `<tool_call>` con argumentos JSON.
- Soporte de agentes y razonamiento multi-paso, segun el formato de herramientas incluido en la plantilla.
- Contexto muy largo: hasta 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno largas.
- Capacidad de codigo y matematicas inferida del corpus de calibracion (gsm8k, python_code_instructions), aunque no se documentan benchmarks.
- Capacidades multimodales potenciales por la plantilla (imagenes y video), pero no confirmadas para este repositorio de solo texto.
- Modelo "abliterated": comportamiento de rechazo reducido respecto al modelo base.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 262.144 tokens, lo que permite mantener historial extenso de cliente, politicas y documentacion sin truncar.
- Generacion de codigo en produccion: soporta tool calling con JSON y puede integrarse en pipelines que invocan funciones externas (ejecucion de tests, consultas a APIs) mediante el formato `<tool_call>`.
- Asistente local de analisis de documentos largos: con 256K de contexto, puede procesar contratos, informes o bases de codigo completas en una sola pasada, desplegado con llama.cpp u Ollama en una estacion de trabajo.
- Agentes autonomos multi-paso: la combinacion de tool calling y contexto largo permite construir agentes que planifican, llaman herramientas y mantienen estado en conversaciones extensas.
- Generacion de codigo asistida en IDE local: al ejecutarse en LM Studio o Jan con cuantizacion IQ4, puede ofrecer autocompletado y explicacion de codigo sin enviar datos a la nube.
- Chat sin filtros para investigacion: la variante abliterated es util en entornos de investigacion sobre seguridad, red teaming o evaluacion de sesgos, donde se necesita un modelo con menor tasa de rechazo.
- Razonamiento matematico y chain-of-thought: el corpus de calibracion incluye gsm8k, lo que sugiere buen comportamiento en problemas de varios pasos, aunque no hay benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantizacion IQ4_NL o IQ4_XS de ~4 bits, el modelo de 8,95B ocupa aproximadamente 5-6 GB de pesos; sumando KV cache para contexto largo, el consumo crece de forma significativa (con 256K tokens el KV cache puede requerir decenas de GB, por lo que en la practica se limita el contexto segun VRAM).
- GPU recomendadas: para contexto moderado (8K-32K), una RTX 4090 (24 GB) o RTX 4080 (16 GB) es suficiente con IQ4; para contexto muy largo, se recomienda A100 40/80 GB o H100.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando IQ4_XS con contexto reducido; en 16-24 GB con contexto mas amplio.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio tambien declara compatibilidad con transformers y endpoints_compatible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-abliterated-i1-GGUF (este) | 8,95B | 262.144 | apache-2.0 | GGUF (IQ4_NL, IQ4_XS) | Abliterated, cuantizacion imatrix |
| lukey03/Qwen3.5-9B-abliterated | 8,95B | 262.144 (heredado) | apache-2.0 | safetensors (base) | Modelo base sin cuantizar |
| Qwen/Qwen3.5-9B | 8,95B | 262.144 | apache-2.0 | safetensors | Modelo original con filtros de rechazo |
| ggufvault/Qwen3.5-9B-abliterated-GGUF | 8,95B | 262.144 | apache-2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Cuantizaciones K estaticas del mismo base |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan, pero al ser un modelo abliterated se ha modificado el comportamiento de rechazo, lo que puede aumentar la probabilidad de generar contenido sensible o inapropiado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como todo modelo de 9B, puede inventar hechos, especialmente en contextos largos.
- Limitaciones de idioma: el repositorio declara solo ingles (en); el rendimiento en castellano no esta garantizado ni evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la modificacion abliterated puede tener implicaciones de responsabilidad para el desplegador.
- Caveat de produccion: la cuantizacion IQ4 introduce perdida de precision respecto al modelo base; para tareas sensibles se recomienda Q8_0 o el modelo sin cuantizar.
- La plantilla incluye logica multimodal (imagenes/video) pero el repositorio es de solo texto; no asumir capacidades de vision.
- El contexto de 262.144 tokens es maximo teorico; en hardware de consumo el KV cache limita el contexto efectivo.
- No hay benchmarks publicados que respalden el rendimiento tras la abliteration ni tras la cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-9B-abliterated-i1-GGUF
- Modelo base (abliterated): https://huggingface.co/lukey03/Qwen3.5-9B-abliterated
- Modelo original Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Cuantizaciones K estaticas: https://huggingface.co/ggufvault/Qwen3.5-9B-abliterated-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
