# ggufvault/Mistral-7B-v0.1-i1-GGUF

## Resumen
Repositorio de cuantizaciones GGUF del modelo base Mistral-7B-v0.1, publicado por ggufvault bajo el perfil i1-GGUF (iMatrix). Incluye tres variantes no lineales de baja precision (IQ4_NL, IQ4_XS e IQ3_M) generadas con llama.cpp, pensadas para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El modelo base es un transformer decoder-only de 7.241.732.096 parametros con ventana de contexto de 32.768 tokens, desarrollado originalmente por Mistral AI y liberado con licencia Apache 2.0.

La relevancia de este repositorio es practica: ofrece pesos de 3,40 a 4,25 GB que caben en GPU de consumo con 5 GB o mas de VRAM, manteniendo la precision mediante calibracion por importancia (imatrix) sobre un corpus hibrido de chat, tool calling, codigo y razonamiento matematico. Es una opcion util para entornos con memoria limitada donde no interesa cargar los pesos originales en bf16 (unos 14,5 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MistralForCausalLM (transformer decoder-only) |
| Parametros totales | 7.241.732.096 (7,24 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw), IQ4_XS (~4,25 bpw), IQ3_M (~3,66 bpw); proteccion de tensores de salida/embedding en Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 11,7 GB; pesos originales en safetensors/pytorch) |

## Arquitectura y entrenamiento
El modelo base es un transformer autoregresivo de tipo decoder-only con 7,24 B de parametros y ventana de contexto de 32.768 tokens. Los detalles del preentrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada; la model card del repositorio cuantizado no los documenta.

La capa de cuantizacion anade una innovacion concreta: cuantizacion no lineal IQ* con calibracion imatrix. El corpus de calibracion es bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con 40 chunks de 512 tokens (~20.480 tokens de calibracion). Se protegen los tensores de salida y embedding en Q8_0 (perfil sota_protect). Segun el autor, IQ4_NL supera a Q4_K_S con tamano similar e IQ3_M supera a Q3_K_M gracias a la calibracion por importancia. El formato de prompt es el de Mistral, con etiquetas de sistema e instruccion y tokens de parada `[/INST]` y `</s>`.

## Capacidades
- Generacion de texto autoregresiva en ingles.
- Razonamiento de cadena de pensamiento (la calibracion incluye datos CoT).
- Generacion de codigo (el corpus de calibracion incluye instrucciones de codigo Python).
- Razonamiento matematico basico (calibracion con GSM8K).
- Soporte de tool calling / function calling segun el corpus de calibracion; la model card no documenta un formato de tool calling especifico.
- Conversacion multi-turno con contexto de hasta 32.768 tokens.
- No dispone de vision, audio, modo thinking explicito ni capacidades multimodales.
- Capacidad multilingue limitada: solo ingles declarado.

## Casos de uso
- Asistente local en portatil o estacion de trabajo: con IQ4_XS (4,05 GB) se puede ejecutar en una GPU de consumo con 5 GB de VRAM via Ollama o LM Studio, ofreciendo respuestas de chat sin conexion y sin coste de API.
- Generacion de codigo asistida en IDE: el modelo puede integrarse en extensiones que llaman a un servidor llama.cpp local (`llama-server`), aprovechando la calibracion con datos de codigo Python y la ventana de 32K para incluir varios ficheros de contexto.
- Procesamiento de documentos largos en local: la ventana de 32.768 tokens permite resumir o extraer informacion de contratos, informes o articulos sin trocear en exceso, usando `-c 32768` en llama.cpp.
- Automatizacion de tareas con tool calling: en pipelines internos donde el modelo debe invocar funciones (consulta de bases de datos, envio de correos) mediante el servidor compatible con OpenAI de llama.cpp.
- Prototipado de agentes multi-paso: como modelo base para experimentos de razonamiento encadenado y uso de herramientas en entornos de investigacion con recursos limitados.
- Clasificacion y etiquetado de texto en lote: procesamiento offline de grandes volumenes de texto en ingles con un throughput alto al usar cuantizacion de 3 o 4 bits y Flash Attention.
- Educacion y demostraciones: despliegue en aulas o talleres con hardware modesto (una RTX 3060 de 12 GB o incluso CPU con 5 GB de RAM) para explicar conceptos de cuantizacion y despliegue local.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la etiqueta `eval-results` y afirmaciones cualitativas del autor (IQ4_NL supera a Q4_K_S, IQ3_M supera a Q3_K_M), pero no incluye cifras de MMLU, HumanEval, GSM8K ni otras metricas.

## Requisitos de hardware
- VRAM/RAM minima segun variante: IQ3_M ~4,1 GB, IQ4_XS ~5,0 GB, IQ4_NL ~5,2 GB (cifras indicadas por el autor).
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para IQ4_XS/IQ4_NL (RTX 3060, RTX 4060, RTX 2070); A100, H100 o RTX 4090 para maximizar throughput y contexto completo de 32K.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 8/16 GB, RTX 4070, RTX 4090; tambien en Apple Silicon con memoria unificada de 8 GB o mas.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama serve`), Ollama (`ollama run hf.co/ggufvault/Mistral-7B-v0.1-i1-GGUF:IQ4_XS`), LM Studio, Jan, KoboldCpp y Open WebUI; tambien via `llama-swap`.
- Parametros de ejecucion sugeridos por el autor: `-ngl 99 -fa auto` para descarga completa en GPU con Flash Attention; `-c 16384` o `-c 32768` segun contexto deseado.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| ggufvault/Mistral-7B-v0.1-i1-GGUF | 7,24 B | 32.768 | IQ4_NL, IQ4_XS, IQ3_M | Apache 2.0 | iMatrix con proteccion Q8_0; 3,40-4,25 GB |
| ggufvault/Mistral-7B-v0.1-GGUF | 7,24 B | 32.768 | Q8_0, Q6_K, Q5_K_M, Q4_K_M | Apache 2.0 | K-quants estaticos del mismo autor |
| mistralai/Mistral-7B-v0.1 | 7,24 B | 32.768 | bf16/fp16 (safetensors) | Apache 2.0 | Pesos originales, ~14,5 GB en bf16 |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias
- Solo soporta ingles de forma declarada; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Riesgo de alucinacion inherente a un modelo base de 7 B sin ajuste de instrucciones; la model card no indica fine-tuning instruct, por lo que el formato de prompt Mistral debe aplicarse manualmente.
- La cuantizacion a 3 y 4 bits introduce perdida de precision frente a los pesos originales; IQ3_M es la variante mas agresiva y la mas propensa a degradacion en tareas complejas.
- Los pesos estan en formato GGUF, orientado a llama.cpp; no son directamente cargables en transformers sin conversion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base no incluye garantias ni filtros de seguridad; en produccion conviene anadir moderacion externa.
- El repositorio tiene 0 likes y 1.187 descargas en el momento de la consulta; no es un repositorio ampliamente validado por la comunidad.
- La fecha de creacion y actualizacion indicada en el Hub (diciembre de 2026) debe verificarse antes de citarla.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ggufvault/Mistral-7B-v0.1-i1-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.1
- Repositorio de K-quants estaticos: https://huggingface.co/ggufvault/Mistral-7B-v0.1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Fichero IQ4_XS: https://huggingface.co/ggufvault/Mistral-7B-v0.1-i1-GGUF/resolve/main/Mistral-7B-v0.1.i1-IQ4_XS.gguf
- Fichero IQ4_NL: https://huggingface.co/ggufvault/Mistral-7B-v0.1-i1-GGUF/resolve/main/Mistral-7B-v0.1.i1-IQ4_NL.gguf
- Fichero IQ3_M: https://huggingface.co/ggufvault/Mistral-7B-v0.1-i1-GGUF/resolve/main/Mistral-7B-v0.1.i1-IQ3_M.gguf
