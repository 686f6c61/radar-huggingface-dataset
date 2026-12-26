# ggufvault/granite-4.2-8b-i1-GGUF

## Resumen

`ggufvault/granite-4.2-8b-i1-GGUF` es una coleccion de cuantizaciones GGUF del modelo `ibm-granite/granite-4.2-8b` de IBM, publicada por el usuario ggufvault el 20 de diciembre de 2026. El modelo base es un transformer causal de 8,79 mil millones de parametros (arquitectura `GraniteForCausalLM`) con una ventana de contexto de 131.072 tokens y licencia Apache 2.0, orientado a generacion de texto conversacional, razonamiento con modo thinking y tool calling.

La particularidad de este repositorio es el metodo de cuantizacion: usa cuantizaciones no lineales `IQ4_NL` e `IQ4_XS` generadas con llama.cpp sobre una matriz de importancia (imatrix) calibrada con el corpus `bartowski_v6`, que mezcla chat multi-turno, tool calling, razonamiento matematico (GSM8K) y codigo Python. Ademas, protege las cabezas de salida y los tensores de embedding en `Q8_0`, lo que reduce la degradacion tipica de las cuantizaciones de 4 bits en modelos de 8B.

Es relevante para desarrolladores porque permite ejecutar un modelo de 8,79B con contexto de 128K y soporte de tool calling en hardware de consumo mediante Ollama, llama.cpp, LM Studio, Jan u Open WebUI, sin depender de APIs externas y con una licencia permisiva sin restricciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (`GraniteForCausalLM`) |
| Parametros totales | 8.791.592.960 (8,79B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | `IQ4_NL`, `IQ4_XS` (iMatrix); los K-quants estaticos (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) se distribuyen en otro repo |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo base tambien en safetensors via transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de 8,79B con arquitectura `GraniteForCausalLM` y contexto maximo de 131.072 tokens. La ficha del repositorio cuantizado no detalla el numero de tokens de preentrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; en cambio, si documenta la linea evolutiva del modelo: `granite-4.2-8b` deriva de `granite-4.1-8b-base`.

El proceso de cuantizacion si esta documentado. ggufvault emplea una imatrix calibrada con el corpus `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El perfil de proteccion de tensores (`sota_protect`) mantiene en `Q8_0` las capas de salida y embedding para preservar precision en la generacion final. La plantilla de chat es ChatML (estilo Qwen, compatible con modo thinking) con etiquetas think y soporte de `reasoning_effort` (`low`/alto) y `enable_thinking`; los tokens de parada declarados son `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Generacion de texto conversacional multi-turno en ocho idiomas (ingles, aleman, espanol, frances, japones, portugues, arabe y checo).
- Razonamiento con modo thinking configurable: etiquetas think activables o desactivables y parametro `reasoning_effort` con valores `low` y alto.
- Tool calling / function calling con plantilla especifica: bloque `# Tools` con JSON de herramientas y respuestas en formato `<tool_call>`.
- Razonamiento en varios pasos y uso como agente, con truncado opcional del historial de razonamiento (`truncate_history_thinking`).
- Generacion de codigo, apoyada en la calibracion con instrucciones Python del corpus de cuantizacion.
- Aritmetica y problemas matematicos de tipo GSM8K en la calibracion del modelo cuantizado.
- Contexto largo de 131.072 tokens para documentos extensos y conversaciones largas.
- Despliegue local: los ficheros GGUF funcionan en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Agentes locales con tool calling: el modelo emite llamadas en formato `<tool_call>` con argumentos JSON y dispone de 131K tokens de contexto, suficiente para mantener el historial completo de herramientas de una sesion de agente sin truncar.
- Asistente de codigo en local: integrable en llama.cpp u Ollama para autocompletado, revision de parches y generacion de scripts Python, con la ventaja de no enviar codigo propietario a servicios externos.
- Atencion al cliente multilingue: cubre espanol, aleman, frances, portugues, arabe, japones y checo en un unico modelo, por lo que un solo despliegue puede atender consultas en los ocho idiomas declarados.
- Analisis de documentos largos: con 131.072 tokens de ventana se pueden cargar manuales tecnicos, contratos o expedientes completos en una sola pasada para resumen y extraccion de datos.
- Razonamiento matematico y financiero con thinking desactivado en produccion: `enable_thinking=False` o `reasoning_effort="low"` reduce tokens de salida y latencia cuando no hace falta una cadena de razonamiento larga.
- Backend de IDE o chat privado en LM Studio o Jan: los GGUF `IQ4_NL`/`IQ4_XS` permiten cargar el modelo en portatiles con GPU de 8-12 GB para uso de desarrollo sin conexion.
- Generacion de codigo en pipelines de integracion continua: al soportar ChatML y tool calling de forma determinista en llama.cpp, se puede invocar desde scripts para generar tests o resumenes de cambios en cada pull request.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha del repositorio cuantizado solo documenta el corpus de calibracion (`bartowski_v6`), no evaluaciones comparativas de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- Los pesos completos del modelo base rondan los 17,6 GB en BF16; el repositorio GGUF ocupa 10,7 GB e incluye las variantes `IQ4_NL` e `IQ4_XS`, por lo que cada fichero de 4 bits pesa aproximadamente entre 4,5 y 5 GB.
- Inferencia con `IQ4_XS` o `IQ4_NL`: se estima un pico de VRAM de 5-6 GB con contexto moderado (8K-16K); con los 131.072 tokens completos la cache KV obliga a mucho mas espacio, no disponible como cifra exacta.
- Cabe en GPU de consumo: RTX 4070, RTX 4080 y RTX 4090 (12-24 GB) con margen para contexto amplio; en GPUs de 8 GB se puede usar la cuantizacion `IQ4_XS` con contexto reducido.
- GPU de centro de datos recomendadas para cargas concurrentes: A100, H100 y GPUs de 40-80 GB, aunque para un unico usuario no son necesarias.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; los tags del repo incluyen `endpoints_compatible`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad en GGUF | Notas |
|---|---|---|---|---|---|
| ggufvault/granite-4.2-8b-i1-GGUF | 8,79B | 131.072 | Apache 2.0 | Si (IQ4_NL, IQ4_XS) | Cuantizacion iMatrix con proteccion Q8_0 en emb/out |
| ibm-granite/granite-4.1-8b-base | 8B (linea anterior) | no disponible | Apache 2.0 | via terceros | Modelo base del que desciende la version 4.2 |
| ggufvault/granite-4.2-8b-GGUF | 8,79B | 131.072 | Apache 2.0 | Si (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Variante K-quant estatica del mismo modelo base |

La comparacion frente a modelos de otras familias (Llama 3.1 8B, Qwen 3 8B) no se ha incluido porque no se dispone de datos de rendimiento de este modelo en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de precision frente al modelo en BF16, especialmente en tareas de razonamiento largo; no hay benchmarks que cuantifiquen esa degradacion.
- Riesgo de alucinacion comun en modelos de 8B, acentuado en tool calling cuando los argumentos JSON exceden lo razonable para el conocimento del modelo.
- El modo thinking consume muchos tokens de salida; en produccion conviene usar `reasoning_effort="low"` o desactivarlo para controlar latencia y coste.
- Aunque la ventana sea de 131.072 tokens, el rendimiento en el extremo superior no esta documentado y la calidad suele degradarse por debajo de los primeros miles de tokens.
- La model card de este repo no detalla sesgos ni datos de entrenamiento del modelo base, por lo que no se puede evaluar el sesgo inherente a partir de esta fuente.
- La licencia Apache 2.0 es permisiva y permite uso comercial sin restricciones adicionales, pero se recomienda revisar la licencia de la ficha del modelo base `ibm-granite/granite-4.2-8b` por si IBM anade condiciones especificas de uso aceptable.
- El repo tiene 1657 descargas y 0 likes en el momento de la consulta; es una cuantizacion de terceros, no oficial de IBM, y por tanto su mantenimiento no esta garantizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/granite-4.2-8b-i1-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Linea ascendente del base: https://huggingface.co/ibm-granite/granite-4.1-8b-base
- Cuantizaciones K-quant del mismo modelo: https://huggingface.co/ggufvault/granite-4.2-8b-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
