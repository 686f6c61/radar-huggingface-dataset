# ggufvault/Mistral-7B-v0.1-i1-GGUF

## Resumen

Mistral-7B-v0.1-i1-GGUF es una reedición cuantizada del modelo base mistralai/Mistral-7B-v0.1, publicada por el usuario ggufvault el 14 de diciembre de 2026 y actualizada el 29 de diciembre de 2026. Se trata de un transformer decoder-only de 7.241.732.096 parámetros (7,24B) orientado a generación de texto en inglés, con una ventana de contexto máxima de 32.768 tokens. El repositorio ofrece únicamente ficheros GGUF en cuantizaciones no lineales iMatrix (IQ4_NL, IQ4_XS e IQ3_M), pensadas para ejecución local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El valor del artefacto no está en el modelo original, ampliamente conocido, sino en el perfil de cuantización: en lugar de los K-Quants estáticos habituales (Q8_0, Q6_K, Q5_K_M, Q4_K_M, disponibles en otro repositorio del mismo autor), aplica calibración por importancia de tensores con el corpus bartowski_v6 híbrido y protege las capas de salida y de embeddings en Q8_0. El resultado son ficheros de entre 3,40 GB y 4,25 GB que reducen el requisito de memoria a unos 4–5,2 GB, lo que permite desplegar un modelo de 7B en GPU de consumo con calidad verificable en benchmarks.

El interés inmediato es práctico: el modelo base mantiene licencia Apache 2.0, lo que facilita uso comercial sin restricciones, y el repositorio registra 1.267 descargas en sus dos primeras semanas de vida. No obstante, al tratarse de una versión base preentrenada (pretrained), no incorpora ajuste por instrucciones ni plantilla conversacional nativa, lo que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (MistralForCausalLM) |
| Parametros totales | 7.241.732.096 (7,24B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix / i1-GGUF); tensores de salida y embeddings protegidos en Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base en PyTorch / safetensors |
| Tamano del repositorio | 11,7 GB |
| Tamanos de fichero | IQ4_NL: 4,25 GB · IQ4_XS: 4,05 GB · IQ3_M: 3,40 GB |
| Bits por peso | IQ4_NL: ~4,50 bpw · IQ4_XS: ~4,25 bpw · IQ3_M: ~3,66 bpw |
| RAM/VRAM minima indicada | IQ4_NL: ~5,2 GB · IQ4_XS: ~5,0 GB · IQ3_M: ~4,1 GB |
| Biblioteca declarada | transformers |
| Pipeline | text-generation |
| Descargas | 1.267 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo subyacente es el Mistral-7B-v0.1, un transformer decoder-only causal denominado MistralForCausalLM. El repositorio no documenta cambios de arquitectura respecto al modelo base: i1-GGUF es una recompilación cuantizada del original, sin reentrenamiento de los pesos. El repositorio tampoco recoge datos sobre el corpus de preentrenamiento del modelo original (composición del dataset, número de tokens, técnicas de alineamiento como RLHF o DPO), por lo que esos extremos constan como no disponibles.

La innovación técnica del artefacto es el esquema de cuantización. Se emplea calibración iMatrix por importancia de tensores con `sota_protect` y corpus de referencia `bartowski_v6`, un perfil híbrido descrito como Chat + Tool + Code + CoT compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El proceso se ejecutó con `--chunks 40` y `--chunk 512`, es decir, aproximadamente 20.480 tokens de calibración. Este diseño estratificado busca preservar el error en tareas de conversación multi-turno, llamada a herramientas, matemáticas de razonamiento en cadena y fragmentos de código, además de reducir el deterioro de las capas de salida y de embeddings mediante protección en Q8_0. El autor indica que sus variantes IQ* superan a las K-Quants estáticas de tamaño comparable (IQ4_NL frente a Q4_K_S, IQ3_M frente a Q3_K_M), aunque no documenta la metodología ni los resultados numéricos de esa comparación.

## Capacidades

- Generación de texto en inglés mediante el formato de prompt Mistral, con tokens de parada `[/INST]` y `</s>`.
- Razonamiento de varios pasos y matemáticas: el corpus de calibración incorpora GSM8K y cadenas de razonamiento, y el autor etiqueta el repositorio con `eval-results`.
- Generación de código, incluido código Python, por la presencia de `python_code_instructions_18k_alpaca` en la calibración.
- Soporte de llamada a herramientas y función, por el componente de tool calling del perfil de calibración bartowski_v6.
- Ventana de 32.768 tokens, apta para entradas largas y conversaciones extensas (parámetro `num_ctx 32768` en la plantilla de Ollama).
- Modo de ejecución cuantizado sobre CPU o GPU con descarga de capas controlada (`-ngl 99`), Flash Attention automática (`-fa auto`) y servidor compatible con la API OpenAI.
- Cuantizaciones de menor precisión para entornos muy restringidos en memoria (IQ3_M, 3,40 GB), con protección de capas críticas.
- No soporta visión, audio ni otros dominios multimodales; no es un modelo de instrucciones ni existe una plantilla de chat equivalente a las variantes instruct del linaje Mistral, por lo que el formato `[INST]` debe aplicarse de forma manual.

## Casos de uso

- Inferencia local en portátil o PC de sobremesa con GPU de 8 GB: cargando el fichero IQ4_XS (4,05 GB) con `-ngl 99` y `-fa auto` se obtiene un modelo de 7B en VRAM sin desbordar a sistemáticamente a CPU, lo que permite experimentar con generación de texto de forma aislada y sin coste de API.
- Servidor de generación en red interna con API compatible con OpenAI: `llama-server` con `--port 8080` y `-c 32768` expone el modelo como endpoint HTTP, utilizable por aplicaciones internas que ya hablan el protocolo de OpenAI sin reescritura de cliente.
- Integración en LM Studio, Jan u Open WebUI para pruebas de asistente: los tres clientes detectan el repositorio por nombre y aplican descarga completa de capas en GPU, adecuado para evaluar calidad de un modelo base antes de decidir si se sustituye por una variante ajustada.
- Ajuste fino y destilado (distillation) sobre tarea concreta: al ser una versión base del linaje Mistral, sirve como punto de partida o como profesor de menor coste que el modelo sin cuantizar, con la ventaja de que la cuantización no altera el vocabulario ni el formato de tokens.
- Análisis y procesamiento de documentos en inglés de hasta 32K tokens: la ventana completa permite resumir, extraer entidades o clasificar textos extensos en un solo paso, sin trocear en ventanas pequeñas y sin perder correlación entre secciones.
- Generación de borradores de código y revisión estática en pipelines de desarrollo: el componente de código de la calibración favorece la completitud de fragmentos Python en tareas de autocompletado o generación de tests unitarios, siempre que el resultado pase por compilación y test automáticos.
- Línea base de referencia en estudios de cuantización: al publicar tres niveles de precisión (IQ4_NL, IQ4_XS, IQ3_M) con metodología declarada, el repositorio permite medir la pérdida de calidad al bajar de 4,5 a 3,66 bpw sobre un modelo fijo, sin necesidad de recuperar los pesos sin cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion proporcionada. El repositorio incluye la etiqueta `eval-results`, pero la model card no presenta tablas, puntuaciones ni comparativas numéricas (MMLU, HumanEval, GSM8K u otros). Las afirmaciones cualitativas del autor ("outperforms Q4_K_S at similar size", "outperforms Q3_K_M via importance calibration") no van acompañadas de datos, por lo que no se reproducen como resultados.

## Requisitos de hardware

- VRAM o RAM estimada para inferencia: IQ3_M 3,40 GB de fichero (≈4,1 GB mínimos indicados por el autor), IQ4_XS 4,05 GB (≈5,0 GB mínimos), IQ4_NL 4,25 GB (≈5,2 GB mínimos). Son requisitos mínimos para carga; con contexto a 32.768 tokens hay que sumar la caché KV y el overhead del runtime.
- Caben en GPU de consumo desde 8 GB de VRAM con los tres niveles, siempre que se ofrezcan todas las capas a GPU (`-ngl 99`) y se active Flash Attention; en GPU de 6 GB es recomendable reducir la longitud de contexto o descargar parte de las capas.
- GPU recomendadas para servidor: cualquier tarjeta con 16 GB o más permite cargar el modelo con margen amplio y contextos largos; en el rango profesional, A100, H100 y GPUs de 24 GB (RTX 3090/4090) son sobredimensionadas para 7B cuantizado y se usan solo para maximizar throughput o atender peticiones concurrentes.
- Despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama serve`), Ollama (`ollama run hf.co/ggufvault/...:IQ4_XS`), LM Studio, Jan, KoboldCpp y Open WebUI; para servidores de alto rendimiento en GPU, vLLM y TGI no consumen GGUF directamente y requerirían el modelo base en safetensors.
- Latencia y throughput: no hay datos numéricos publicados en la información disponible; el autor no reporta tokens por segundo ni tiempos de primera token.
- Descarga: vía CLI de Hugging Face (`hf download ggufvault/Mistral-7B-v0.1-i1-GGUF --include "Mistral-7B-v0.1.i1-IQ4_XS.gguf"`); si algún fichero se divide en shards `00001-of-0000N.gguf`, se debe copiar el conjunto completo y pasar solo el shard 00001 al runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Rendimiento de benchmarks | Disponibilidad |
|---|---|---|---|---|---|---|
| ggufvault/Mistral-7B-v0.1-i1-GGUF (este) | 7,24B | 32.768 | GGUF IQ4_NL, IQ4_XS, IQ3_M (iMatrix) | Apache 2.0 | No publicado en la ficha | Hub, 1.267 descargas |
| ggufvault/Mistral-7B-v0.1-GGUF | 7,24B | 32.768 | GGUF K-Quants estaticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Apache 2.0 | No disponible | Hub, referenciado en la ficha |
| mistralai/Mistral-7B-v0.1 (base) | 7,24B | 32.768 | PyTorch / safetensors, sin cuantizar | Apache 2.0 | No disponible en la informacion | Hub oficial |
| mistralai/Mistral-7B-Instruct-v0.1 | 7,24B | 32.768 | safetensors; GGUF de terceros | Apache 2.0 | No disponible en la informacion | Hub oficial |

Todos los modelos comparables comparten tamaño y ventana de contexto al pertenecer al mismo linaje. La diferencia relevante frente al repositorio de K-Quants es el método de calibración (importancia por tensor con protección Q8_0 en lugar de cuantización estática) y el rango de precisiones ofrecido. Frente al modelo base sin cuantizar, el ahorro de memoria es sustancial a costa de una pérdida de precisión no cuantificada en la ficha. No se dispone de datos de benchmarks propios ni de terceros en la información proporcionada para cuantificar la brecha.

## Limitaciones y advertencias

- Modelo de inglés únicamente (`language: en`); no hay garantía de calidad en castellano ni en otros idiomas, a pesar de que Mistral-7B-v0.1 incorpora un vocabulario multilingüe en su tokenizador.
- Es una versión pretrained: no está ajustado por instrucciones ni por preferencias (sin RLHF/DPO documentado), por lo que puede devolver continuaciones de formato en lugar de respuestas a la instrucción si se le interroga sin plantilla y ejemplos. El formato `[INST]` y los tokens de parada deben añadirse manualmente.
- Riesgo de alucinación y de inventar hechos o citas propio de un modelo de 7B de 2023, agravado por la cuantización a 4 y 3 bits; el autor no publica tasas de error comparadas con los K-Quants.
- IQ3_M (3,66 bpw) y en menor medida IQ4_XS introducen pérdida de precisión perceptible en tareas de razonamiento y código frente al modelo sin cuantizar; la afirmación de que superan a Q3_K_M y Q4_K_S no viene respaldada con datos en la ficha.
- El repositorio pesa 11,7 GB si se descarga completo; hay que seleccionar explícitamente el fichero concreto con `--include` para evitar bajar los tres niveles.
- La calibración con corpus que incluye datos de步骤如下 no disponibles: la ficha declara `bartowski_v6`, `OpenHermes-2.5`, `gsm8k` y `python_code_instructions_18k_alpaca`, pero no detalla licencias ni distribución de esos corpus ni el impacto de su dominio en el comportamiento del modelo original.
- Licencia Apache 2.0 en el modelo base y en el repositorio de cuantización: permite uso comercial, modificación y redistribución, con obligación de conservar el aviso de copyright y licencia. Conviene revisar aparte los términos de los corpus de calibración empleados.
- Los likes y el historial de descargas (0 likes, 1.267 descargas) son bajos y el repositorio tiene menos de un mes de antigüedad en la fecha de actualización; no existe auditoría externa de la cuantización.
- La diferencia entre las cuantizaciones i1-GGUF y las K-Quants del otro repositorio del mismo autor no está validada con benchmark reproducible en la información disponible.
- En despliegues de servidor, GGUF impide usar vLLM o TGI con kernels optimizados; para throughput alto con contexto largo conviene reconsiderar el formato safetensors.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Mistral-7B-v0.1-i1-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.1
- Repositorio de K-Quants del mismo autor: https://huggingface.co/ggufvault/Mistral-7B-v0.1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Ficheros GGUF (descarga directa): https://huggingface.co/ggufvault/Mistral-7B-v0.1-i1-GGUF/resolve/main/Mistral-7B-v0.1.i1-IQ4_XS.gguf , https://huggingface.co/ggufvault/Mistral-7B-v0.1-i1-GGUF/resolve/main/Mistral-7B-v0.1.i1-IQ4_NL.gguf , https://huggingface.co/ggufvault/Mistral-7B-v0.1-i1-GGUF/resolve/main/Mistral-7B-v0.1.i1-IQ3_M.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Paper de Mistral-7B: no disponible en la información
- Blog o demo: no disponible en la información
