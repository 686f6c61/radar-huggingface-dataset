# ggufvault/fable-traces-i1-GGUF

## Resumen

`fable-traces-i1-GGUF` es una version cuantizada en formato GGUF del modelo `AliesTaha/fable-traces`, generada por el usuario `ggufvault` mediante llama.cpp con el metodo de calibracion iMatrix (perfil `kaggle_27b_q8`, corpus de referencia `bartowski_v6`) y cuantizacion no lineal `IQ4_XS`. El modelo base desciende de `Qwen/Qwen3-4B-Instruct-2507`, por lo que hereda la arquitectura `Qwen3ForCausalLM` y una ventana de contexto maxima de 262.144 tokens.

El modelo cuenta con 4.022.468.096 parametros (4,02B) y esta orientado a generacion de texto conversacional e instrucciones en ingles, con soporte de plantilla ChatML para tool calling y function calling. Su relevancia practica reside en que permite desplegar un modelo de 4B con contexto muy largo en hardware de consumo mediante runtime llama.cpp (Ollama, LM Studio, Jan, Open WebUI), a cambio de una perdida de precision derivada de la cuantizacion.

La ficha corresponde a la edicion i1-GGUF (iMatrix). Los cuantizados estaticos clasicos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) se publican en un repositorio separado, `ggufvault/fable-traces-GGUF`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only, familia Qwen3) |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | IQ4_XS (iMatrix), con proteccion Q8_0 de tensores de salida y embedding |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (destinado a llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |

Datos adicionales de la model card: tamano del repositorio 2,4 GB; plantilla de chat ChatML copiada de `AliesTaha/fable-traces` (2.630 caracteres, compatible con `--jinja`); tokens de parada `<|im_end|>` y `<|im_start|>`; valores por defecto de muestreo `temperature=0.7`, `top_p=0.8`, `top_k=20`.

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `Qwen3ForCausalLM`, un transformer decoder-only de la familia Qwen3, con 4,02B de parametros densos (sin mezcla de expertos). Hereda la linea de entrenamiento de `Qwen/Qwen3-4B-Instruct-2507`, si bien la model card no documenta el detalle del entrenamiento propio de `fable-traces` (numero de tokens, composicion del dataset, uso de RLHF o DPO): esos datos figuran como no disponibles.

La innovacion relevante de esta publicacion es de caracter de cuantizacion, no de arquitectura: se aplica un perfil iMatrix denominado `kaggle_27b_q8` con corpus de calibracion `bartowski_v6` (mezcla hibrida de chat, tool calling, codigo y chain-of-thought). El corpus combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El objetivo del calibrado estratificado es preservar la calidad en dominios multiples (conversacion multi-turno, llamadas a funciones, matematicas y codigo) al comprimir a IQ4_XS, protegiendo ademas los tensores de salida y embedding en Q8_0.

## Capacidades

- Generacion de texto conversacional e instrucciones en ingles, con plantilla ChatML.
- Razonamiento y matematicas: los benchmarks de referencia del modelo Qwen3-4B-Instruct-2507 incluyen AIME25, HMMT25 y ZebraLogic, lo que indica capacidad de razonamiento de varios pasos.
- Generacion de codigo: evaluada en LiveCodeBench v6, MultiPL-E y Aider-Polyglot en las cifras de referencia.
- Tool calling y function calling: plantilla ChatML con etiquetas `tool_call` y soporte de bloque `<tools>` con JSON.
- Uso como agente en escenarios multi-paso, reflejado en benchmarks BFCL-v3 y TAU (Retail, Airline).
- Escritura creativa y adherencia a instrucciones (Creative Writing v3, WritingBench, IFEval en los datos de referencia).
- Ventana de contexto de 262.144 tokens, apta para documentos largos.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Modo "thinking": la model card no documenta el uso de etiquetas think en esta receta; no disponible.

## Casos de uso

- Asistente conversacional local en ingles: el modelo mantiene conversaciones multi-turno mediante ChatML y una ventana de 256K tokens, lo que permite conservar historicos extensos sin truncado agresivo en estaciones de trabajo con GPU de consumo.
- Atencion al cliente automatizada: el soporte de plantilla con bloque `<tools>` y llamadas JSON permite integrar el modelo en un backend que ejecute acciones (consultas de pedidos, tickets) desde un despliegue en Ollama o LM Studio.
- Analisis de documentos largos: con 262.144 tokens de contexto, puede procesar manuales, contratos o informes extensos en una sola pasada para extraccion de datos y resumenes.
- Generacion de codigo asistida en entornos sin conexion: al ser un GGUF optimizado para llama.cpp, se puede integrar en IDE o scripts locales para autocompletado y generacion de fragmentos en Python y otros lenguajes evaluados en MultiPL-E.
- Agentes de automatizacion de bajo coste: las cifras de BFCL-v3 y TAU del modelo base lo hacen apto para pruebas de agentes que encadenan llamadas a herramientas en un entorno controlado.
- Prototipado de aplicaciones RAG: la ventana de 256K permite inyectar varios documentos recuperados en el prompt y generar respuestas citando el contexto.
- Evaluacion comparativa de cuantizaciones: el perfil iMatrix IQ4_XS con proteccion Q8_0 permite a investigadores medir la degradacion frente al modelo original en tareas de chat, codigo y matematicas.

## Benchmarks y rendimiento

Los unicos datos disponibles son los del modelo upstream `Qwen/Qwen3-4B-Instruct-2507`, copiados en la model card como referencia previa a la cuantizacion. No hay benchmarks publicados especificos de la version cuantizada IQ4_XS.

| Metrica | GPT-4.1-nano-2025-04-14 | Qwen3-30B-A3B Non-Thinking | Qwen3-4B Non-Thinking | Qwen3-4B-Instruct-2507 |
|---|---|---|---|---|
| MMLU-Pro | 62,8 | 69,1 | 58,0 | 69,6 |
| MMLU-Redux | 80,2 | 84,1 | 77,3 | 84,2 |
| GPQA | 50,3 | 54,8 | 41,7 | 62,0 |
| SuperGPQA | 32,2 | 42,2 | 32,0 | 42,8 |
| AIME25 | 22,7 | 21,6 | 19,1 | 47,4 |
| HMMT25 | 9,7 | 12,0 | 12,1 | 31,0 |
| ZebraLogic | 14,8 | 33,2 | 35,2 | 80,2 |
| LiveBench 20241125 | 41,5 | 59,4 | 48,4 | 63,0 |
| LiveCodeBench v6 | 31,5 | 29,0 | 26,4 | 35,1 |
| MultiPL-E | 76,3 | 74,6 | 66,6 | 76,8 |
| Aider-Polyglot | 9,8 | 24,4 | 13,8 | 12,9 |
| IFEval | 74,5 | 83,7 | 81,2 | 83,4 |
| Arena-Hard v2* | 15,9 | 24,8 | 9,5 | 43,4 |
| Creative Writing v3 | 72,7 | 68,1 | 53,6 | 83,5 |
| WritingBench | 66,9 | 72,2 | 68,5 | 83,4 |
| BFCL-v3 | 53,0 | 58,6 | 57,6 | 61,9 |
| TAU1-Retail | 23,5 | 38,3 | 24,3 | 48,7 |
| TAU1-Airline | 14,0 | 18,0 | 16,0 | 32,0 |
| TAU2-Retail | - | 31,6 | 28,1 | 40,4 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 2,4 GB en IQ4_XS; se necesitan aproximadamente 3-4 GB de VRAM para el peso y la cache KV en contextos cortos, aumentando con la longitud de contexto hasta varios GB en 256K.
- GPU recomendadas: modelos consumer como RTX 3060 12 GB, RTX 4070, RTX 4090; en servidor, tambien L4, A10G, A100 o H100 si se precisa contexto completo o concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 6-12 GB de VRAM, con IQ4_XS y QA cache ajustada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con soporte de plantilla ChatML y `--jinja`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| fable-traces-i1-GGUF (este) | 4,02B | 262.144 | apache-2.0 | GGUF (Hugging Face) | Cuantizado IQ4_XS, ingles |
| AliesTaha/fable-traces | 4,02B (derivado) | no disponible | apache-2.0 | Pesos originales (HF) | Modelo base del cuantizado |
| Qwen/Qwen3-4B-Instruct-2507 | 4,02B | no disponible en esta informacion | no disponible | Hugging Face | Opcion alternativa upstream |
| Qwen3-30B-A3B Non-Thinking | 30B MoE (3B activos) | no disponible en esta informacion | no disponible | Hugging Face | Alternativa de mayor tamano con benchmarks comparados arriba |

## Limitaciones y advertencias

- La cuantizacion IQ4_XS introduce perdida de precision frente al checkpoint original; la model card no publica evaluacion de degradacion especifica.
- Idioma: el campo `language` solo declara ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la model card.
- Riesgo de alucinacion: propio de modelos generativos de 4B; debe validarse en dominios factuales y con tool calling.
- Licencia apache-2.0: permite uso comercial, pero conviene revisar la licencia del modelo base y de los datos de calibracion.
- El cuantizado no esta firmado ni evaluado por el autor del modelo original; la calidad depende de la receta de ggufvault.
- La ventana de 256K en IQ4_XS puede requerir consumo de memoria considerable en contextos largos, muy por encima de los 2,4 GB del repositorio.
- La implementacion de tool calling depende del runtime (llama.cpp/Ollama) y de que la plantilla Jinja se aplique correctamente con `--jinja`.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/ggufvault/fable-traces-i1-GGUF
- Cuantizados estaticos GGUF: https://huggingface.co/ggufvault/fable-traces-GGUF
- Modelo base: https://huggingface.co/AliesTaha/fable-traces
- Modelo upstream Qwen: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Perfil de ggufvault: https://huggingface.co/ggufvault
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
