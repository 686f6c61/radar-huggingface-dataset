# ggufvault/Phi-4-mini-reasoning-i1-GGUF

## Resumen

Phi-4-mini-reasoning-i1-GGUF es una coleccion de pesos cuantizados en formato GGUF del modelo microsoft/Phi-4-mini-reasoning, publicada por el usuario ggufvault. El modelo base es un transformer de 3,84 mil millones de parametros orientado a razonamiento matematico y generacion de codigo, con una ventana de contexto de 131.072 tokens y licencia MIT. Esta variante concreta emplea cuantizacion no lineal de tipo IQ (IQ4_NL, IQ4_XS, IQ3_M) generada con llama.cpp e iMatrix, pensada para ejecucion local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

La relevancia de esta publicacion radica en que permite desplegar un modelo de razonamiento de ~4B en hardware de consumo (a partir de ~2,8 GB de RAM/VRAM), manteniendo proteccion de tensores de salida y embeddings en Q8_0 para limitar la perdida de calidad. El perfil de cuantizacion se calibro con un corpus hibrido (chat, tool calling, codigo y chain-of-thought) que combina Bartowski calibration_datav5, OpenHermes-2.5, GSM8K y Python code instructions.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Phi3ForCausalLM (transformer decoder-only) |
| Parametros totales | 3.836.021.856 (~3,84B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw), IQ4_XS (~4,25 bpw), IQ3_M (~3,66 bpw); Q8_0 en tensores de salida/embeddings |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Phi3ForCausalLM, un transformer decoder-only de 3,84B parametros. La model card de esta publicacion no detalla el numero de tokens de entrenamiento, la composicion del dataset original ni si se aplicaron tecnicas de RLHF o DPO sobre el modelo base; esos datos corresponden a la ficha de microsoft/Phi-4-mini-reasoning y no se reproducen aqui.

La innovacion tecnica de esta variante es el proceso de cuantizacion: cuantizacion no lineal IQ con calibracion por importancia (iMatrix) y proteccion de tensores criticos en Q8_0, con perfil `sota_protect` y corpus de referencia `bartowski_v6`. El dataset de calibracion es un mix estratificado de chat multi-turno, function/tool calling, razonamiento matematico (GSM8K) y codigo Python (python_code_instructions_18k_alpaca). El chat template Phi va embebido en la clave `tokenizer.chat_template` del GGUF y es compatible con `--jinja`.

## Capacidades

- Generacion de texto conversacional con plantilla de chat Phi (roles system, user, assistant, tool).
- Razonamiento matematico y resolucion de problemas paso a paso (orientacion declarada en tags: math, reasoning).
- Generacion y asistencia de codigo (tag: code).
- Soporte de tool calling / function calling mediante el bloque `<|tool|>...<|/tool|>` del template.
- Razonamiento multi-paso y cadenas de pensamiento, con etiquetas think propias del modelo base.
- Ventana de contexto larga de 131.072 tokens para conversaciones y documentos extensos.
- Capacidades multilingues limitadas al ingles.
- No dispone de vision, audio ni otras modalidades: es un modelo puramente de texto.

## Casos de uso

- Asistente de razonamiento matematico local: resolver problemas de algebra, estadistica o calculo paso a paso en un portatil con GPU de 4-6 GB, usando IQ4_XS (~2,39 GB) y la ventana de 131K para incluir enunciados largos y contexto de curso.
- Generacion de codigo en entornos sin conexion: integrar el GGUF en un IDE o CLI con llama.cpp para autocompletado y explicacion de fragmentos Python, aprovechando la calibracion sobre instrucciones de codigo.
- Agente conversacional con tool calling: usar el template Phi con bloques de herramienta para construir agentes que consulten APIs o calculadoras y encadenen pasos de razonamiento.
- Atencion al cliente automatizada en ingles: desplegar en Ollama con IQ4_NL (~2,49 GB) para gestionar conversaciones multi-turno con contexto largo y coste de inferencia minimo en CPU o GPU de gama media.
- Analisis de documentos extensos: aprovechar los 131.072 tokens de contexto para resumir o extraer informacion de informes tecnicos, siempre que el contenido este en ingles.
- Prototipado e investigacion de tecnicas de cuantizacion: comparar IQ4_NL, IQ4_XS e IQ3_M frente a los K-quants estandar (Q4_K_M, Q5_K_M) publicados en el repositorio hermano ggufvault/Phi-4-mini-reasoning-GGUF para medir el impacto de iMatrix en calidad.
- Educacion y tutoria offline: ejecutar el modelo en aulas o equipos sin acceso a internet mediante LM Studio o Jan, con requisitos de memoria por debajo de 3,1 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que IQ4_NL "supera a Q4_K_S con tamano similar" e IQ3_M "supera a Q3_K_M mediante calibracion por importancia", sin cifras numericas de MMLU, GSM8K, HumanEval ni perplejidad.

## Requisitos de hardware

- VRAM/RAM minima estimada segun la tabla del autor: ~3,1 GB para IQ4_NL, ~3,0 GB para IQ4_XS y ~2,8 GB para IQ3_M.
- Cabe en GPU de consumo: cualquier GPU con 4 GB o mas de VRAM (GTX 1650 4GB, RTX 3050, RTX 4060, RTX 4090), ademas de ejecucion en CPU con 4-8 GB de RAM del sistema.
- GPU de datacenter (A100, H100) no son necesarias; el modelo es de 3,84B y esta pensado para inferencia local.
- Opciones de despliegue: llama.cpp (`llama serve -hf ...:IQ4_XS -ngl 99 -fa auto --jinja`), Ollama (`ollama run hf.co/ggufvault/Phi-4-mini-reasoning-i1-GGUF:IQ4_XS`), LM Studio, Jan y Open WebUI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Phi-4-mini-reasoning-i1-GGUF (esta ficha) | 3,84B | 131.072 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | MIT | Cuantizacion iMatrix con proteccion Q8_0 |
| microsoft/Phi-4-mini-reasoning | 3,84B | 131.072 | safetensors (original) | MIT | Modelo base sin cuantizar |
| ggufvault/Phi-4-mini-reasoning-GGUF | 3,84B | 131.072 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | MIT | K-quants estaticos estandar del mismo autor |
| Qwen2.5-3B-Instruct (referencia de categoria) | ~3B | ~32K | safetensors / GGUF | Apache 2.0 | Contexto menor y sin orientacion especifica a razonamiento |

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en castellano no esta garantizado ni documentado.
- La cuantizacion IQ3_M (~3,66 bpw) puede degradar de forma apreciable la precision en tareas matematicas y de razonamiento; para produccion se recomienda IQ4_XS o IQ4_NL.
- Riesgo de alucinacion inherente a modelos de ~4B, especialmente en razonamiento de multiples pasos y contextos muy largos (cerca de 131K tokens).
- Los sesgos del modelo base de Microsoft no estan evaluados en esta publicacion.
- Licencia MIT: permite uso comercial sin restricciones, pero el autor no ofrece garantias ni soporte.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion comunitaria del proceso de cuantizacion.
- Requiere un runtime actualizado de llama.cpp con soporte de tipos IQ y `--jinja` para que el chat template funcione correctamente.
- El modelo no dispone de vision ni audio; no debe usarse en tareas multimodales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Phi-4-mini-reasoning-i1-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Repositorio hermano con K-quants: https://huggingface.co/ggufvault/Phi-4-mini-reasoning-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Descarga directa IQ4_XS: https://huggingface.co/ggufvault/Phi-4-mini-reasoning-i1-GGUF/resolve/main/Phi-4-mini-reasoning.i1-IQ4_XS.gguf
