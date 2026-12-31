# ggufvault/Huihui-Qwen3-4B-Instruct-2507-abliterated-i1-GGUF

## Resumen

Huihui-Qwen3-4B-Instruct-2507-abliterated-i1-GGUF es una distribucion cuantizada en formato GGUF del modelo huihui-ai/Huihui-Qwen3-4B-Instruct-2507-abliterated, publicado por el usuario ggufvault. Se trata de una variante "abliterated" del Qwen3-4B-Instruct-2507 de Alibaba, es decir, una version en la que se han suprimido las direcciones de rechazo del modelo original para reducir las negativas a responder, manteniendo la arquitectura Qwen3ForCausalLM y los 4.022 millones de parametros del modelo de partida.

El repositorio aporta ficheros GGUF generados con llama.cpp mediante cuantizacion no lineal de tipo IQ* (perfil principal IQ4_XS) con proteccion de tensores de salida y embeddings en Q8_0, calibrados con el corpus iMatrix "bartowski_v6" (mezcla de chat, tool calling, codigo y chain-of-thought). El objetivo es facilitar el despliegue local del modelo en entornos como Ollama, llama.cpp, LM Studio, Jan u Open WebUI, con una ventana de contexto declarada de hasta 262.144 tokens.

Su relevancia actual es practica: permite ejecutar en hardware de consumo un modelo de 4B con capacidades de razonamiento, generacion de codigo y agentes (BFCL-v3 61,9 en el modelo base) sin restricciones de rechazo, bajo licencia Apache 2.0. Conviene senalar que el modelo base de referencia es la version Instruct-2507, que es una version no-thinking de Qwen3, por lo que las cifras de "Thinking" no aplican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only, familia Qwen3) |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | IQ4_XS (perfil principal i1, no lineal con proteccion Q8_0 en salida/embeddings); K-quants estaticos estandar Q8_0, Q6_K, Q5_K_M, Q4_K_M y otras variantes IQ disponibles en el repositorio hermano ggufvault/Huihui-Qwen3-4B-Instruct-2507-abliterated-GGUF |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien safetensors en el modelo base sin cuantizar) |

Otros datos de la model card: plantilla de chat ChatML (Qwen / Thinking-Ready) copiada del modelo base, con soporte `--jinja`; tokens de parada `<|im_start|>` y `<|im_end|>`; generacion por defecto `temperature=0.7`, `top_p=0.8`, `top_k=20`; tamano del repositorio 2,4 GB; descargas 1618; likes 0; creado el 2026-12-22 y actualizado el 2026-12-29.

## Arquitectura y entrenamiento

El modelo es una cuantizacion GGUF (generada con llama.cpp) del checkpoint huihui-ai/Huihui-Qwen3-4B-Instruct-2507-abliterated, a su vez derivado de Qwen/Qwen3-4B-Instruct-2507. La arquitectura subyacente es un transformer decoder-only de la familia Qwen3 (4,02B de parametros, sin mezcla de expertos) con una ventana de contexto maxima de 262.144 tokens. El proceso de "abliteration" del modelo base elimina las direcciones de rechazo en los pesos del modelo instruct original, lo que reduce las negativas y produce un modelo "uncensored".

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset, ni si hubo RLHF o DPO en su entrenamiento. Lo unico documentado en esta ficha es el proceso de cuantizacion: el repositorio usa cuantizacion no lineal de tipo IQ* con proteccion en Q8_0 de los tensores de salida y de embedding, calibradas con el corpus "bartowski_v6" (GGUFVault v6 Hybrid, mezcla de chat, tool calling, codigo y chain-of-thought), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El perfil de cuantizacion es `kaggle_27b_q8` con referencia `bartowski_v6`. No se documentan innovaciones arquitectonicas propias del repositorio cuantizador.

## Capacidades

- Generacion de texto conversacional multi-turno en formato ChatML.
- Razonamiento y matematicas: en el modelo base Qwen3-4B-Instruct-2507 se reportan AIME25 47,4, HMMT25 31,0 y ZebraLogic 80,2, segun cifras copiadas por la model card.
- Generacion de codigo: LiveCodeBench v6 35,1 y MultiPL-E 76,8 en el modelo base.
- Soporte de tool calling / function calling con formato `<tool_call>` y JSON de argumentos, con el bloque `<tools>` en el system prompt.
- Capacidades de agente y razonamiento multi-paso: BFCL-v3 61,9, TAU1-Retail 48,7, TAU1-Airline 32,0, TAU2-Retail 40,4 en el modelo base.
- Instrucciones y alineacion: IFEval 83,4, Arena-Hard v2 43,4, Creative Writing v3 83,5, WritingBench 83,4 (cifras del modelo base).
- Variante abliterated: reduce los rechazos del modelo instruct original; la etiqueta "uncensored" figura en el repositorio.
- Capacidad multilingue: no disponible (no se declara lista de idiomas).
- Capacidad de vision/audio: no disponible.

## Casos de uso

- **Asistente conversacional local sin filtros restrictivos**: el modelo, al ser abliterated, reduce sus negativas a peticiones que el Qwen3-4B-Instruct original rechazaria; con 262.144 tokens de contexto puede mantener conversaciones largas con historial extenso en una GPU de consumo.
- **Generacion de codigo en local**: con 4,02B de parametros y cuantizacion IQ4_XS, puede ejecutarse en portatiles o equipos de escritorio con 4-8 GB de VRAM o RAM para autocompletado, generacion de scripts y refactorizacion, sin dependencia de APIs en la nube.
- **Agentes con tool calling**: el repositorio incluye la plantilla ChatML con bloque `<tools>` y formato `<tool_call>` JSON; el modelo base reporta BFCL-v3 61,9 y TAU2-Retail 40,4, lo que lo hace apto para agentes de dos o tres pasos en entornos de desarrollo.
- **Razonamiento matematico asistido**: con AIME25 47,4 y ZebraLogic 80,2 en el modelo base, es util para resolver problemas de logica y calculo en aplicaciones de educacion o analisis tecnico local.
- **Evaluacion de cuantizaciones en investigacion**: al ofrecer un perfil iMatrix IQ4_XS con proteccion Q8_0 y un repositorio hermano con K-quants estandar, sirve para comparar calidad/rendimiento entre metodos de cuantizacion sobre un mismo modelo base.
- **Integracion en pipelines con Ollama, LM Studio o Open WebUI**: los ficheros GGUF son directamente consumibles por estas herramientas para despliegues de prueba de concepto, demos y entornos sin GPU dedicada.
- **Redaccion creativa sin restricciones**: el modelo base reporta Creative Writing v3 83,5 y WritingBench 83,4; la variante abliterated amplia el espacio de respuestas aceptables en tareas de escritura creativa.

## Benchmarks y rendimiento

La model card copia las cifras del modelo base Qwen/Qwen3-4B-Instruct-2507 (referencia previa a la cuantizacion y, ademas, previa a la abliteration). No se han publicado resultados de benchmarks propios para la variante abliterated ni para la cuantizacion IQ4_XS en la informacion disponible.

| Benchmark | GPT-4.1-nano-2025-04-14 | Qwen3-30B-A3B Non-Thinking | Qwen3-4B Non-Thinking | Qwen3-4B-Instruct-2507 |
|---|---|---|---|---|
| MMLU-Pro | 62,8 | 69,1 | 58,0 | 69,6 |
| MMLU-Redux | 80,2 | 84,1 | 77,3 | 84,2 |
| GPQA | 50,3 | 54,8 | 41,7 | 62,0 |
| SuperGPQA | 32,2 | 42,2 | 32,0 | 42,8 |
| AIME25 | 22,7 | 21,6 | 19,1 | 47,4 |
| HMMT25 | 9,7 | 12,0 | 12,1 | 31,0 |
| ZebraLogic | 14,8 | 33,2 | 35,2 | 80,2 |
| LiveBench 20241125 | 41,5 | 59,4 | 48,4 | 63,0 |
| LiveCodeBench v6 (25.02-25.05) | 31,5 | 29,0 | 26,4 | 35,1 |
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

- VRAM estimada para inferencia: el repositorio completo ocupa 2,4 GB, y el fichero IQ4_XS de 4,02B se situa en torno a 2-2,5 GB; con la ventana de contexto de 262.144 tokens activa el consumo de KV cache crece de forma significativa, por lo que conviene limitar `n_ctx` en funcion de la VRAM disponible.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o RTX 4090, y tambien en Apple Silicon y ejecucion en CPU sola.
- Cabe en GPU de consumo: si, en modelos con 4 GB de VRAM o mas para cuantizacion IQ4_XS con contexto moderado; el modelo es tambien viable en CPU con RAM suficiente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todos mencionados en la model card); el repositorio tambien incluye la plantilla Jinja con soporte `--jinja`.
- Latencia y throughput estimados: no disponible (no figuran mediciones en la informacion proporcionada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-Qwen3-4B-Instruct-2507-abliterated-i1-GGUF (este) | 4,02B | 262.144 | Benchmarks heredados del base Qwen3-4B-Instruct-2507 (MMLU-Pro 69,6; BFCL-v3 61,9) | apache-2.0 | GGUF cuantizado IQ4_XS |
| Qwen/Qwen3-4B-Instruct-2507 | 4,02B | 262.144 | Referencia de las cifras anteriores | apache-2.0 | Safetensors y GGUF oficiales |
| huihui-ai/Huihui-Qwen3-4B-Instruct-2507-abliterated | 4,02B | 262.144 | Variante abliterated sin cuantizar (sin benchmarks propios declarados) | apache-2.0 | Safetensors |
| ggufvault/Huihui-Qwen3-4B-Instruct-2507-abliterated-GGUF | 4,02B | 262.144 | K-quants estaticos estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | apache-2.0 | GGUF |

Las cifras de la tabla salvo las especificaciones del propio repositorio provienen del modelo base declarado; no hay datos de rendimiento de las variantes abliterated.

## Limitaciones y advertencias

- Abliterated / uncensored: la supresion de direcciones de rechazo del modelo base implica que este puede responder a peticiones que el Qwen3-4B-Instruct original rechazaria; hay que evaluar los riesgos de contenido antes de usarlo en produccion o en aplicaciones expuestas a usuarios.
- Sesgos conocidos: no disponible (la model card no documenta evaluaciones de sesgo).
- Riesgo de alucinacion: no hay datos especificos; al ser un modelo de 4B sin informacion de entrenamiento documentada, la fiabilidad factual debe validarse caso a caso.
- Limitaciones de contexto e idioma: el contexto declarado es de 262.144 tokens, pero en cuantizacion IQ4_XS y en hardware de consumo habra que reducirlo; la cobertura de idiomas no esta declarada.
- Licencia: apache-2.0, que permite uso comercial, pero conviene verificar las condiciones de la licencia del modelo base Qwen3-4B-Instruct-2507 al distribuirlo.
- Caveat de cuantizacion: el repositorio documenta la calibracion iMatrix (corpus bartowski_v6); no se aportan mediciones de degradacion frente a la version sin cuantizar, por lo que la calidad tras IQ4_XS no esta validada en la informacion disponible.
- Modelo base "no-thinking": la ficha del modelo base corresponde a la variante Instruct-2507 no-thinking, por lo que las capacidades de razonamiento en modo "thinking" de otras variantes Qwen3 no estan garantizadas aqui.
- Los likes son 0 y las descargas 1618 en el momento de los metadatos consultados; no hay evidencia publica de validacion por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ggufvault/Huihui-Qwen3-4B-Instruct-2507-abliterated-i1-GGUF
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3-4B-Instruct-2507-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio hermano con K-quants estaticos: https://huggingface.co/ggufvault/Huihui-Qwen3-4B-Instruct-2507-abliterated-GGUF
- Perfil del autor GGUFVault: https://huggingface.co/ggufvault
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
