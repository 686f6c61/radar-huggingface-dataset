# ggufvault/Relic-Y2K-20B-Chat-i1-GGUF

## Resumen

Relic-Y2K-20B-Chat-i1-GGUF es la version cuantizada con quantizacion ponderada por matriz de importancia (imatrix) del modelo GeneralReasoning/Relic-Y2K-20B-Chat, publicada por ggufvault. Se trata de un modelo de lenguaje de 20.356 millones de parametros orientado a generacion de texto conversacional, con especializacion declarada en dominios historicos "point-in-time" y pronostico (forecasting) sobre el contexto del ano 2000 (Y2K). El problema que resuelve es el despliegue local de un modelo de 20B en hardware de consumo: los ficheros GGUF permiten ejecutarlo con llama.cpp, Ollama, LM Studio, Jan y Open WebUI sin necesidad de GPU de datacenter.

La arquitectura es Y2kSwaForCausalLM, una variante de la familia Qwen3, con una ventana de contexto maxima de 131.072 tokens (128K). El modelo usa una plantilla de chat ChatML "thinking-ready", es decir, admite razonamiento explicito con etiquetas think, y soporta llamadas a herramientas (tool calling) mediante una plantilla Jinja2 con seccion XML de herramientas al estilo de Qwen3-Coder.

Es relevante ahora porque la cuantizacion i1-GGUF emplea calibracion estratificada en dominios (chat multi-turno, tool calling, matematicas con cadena de pensamiento y codigo) en lugar de una calibracion generica, lo que reduce la degradacion de calidad en cuantizaciones agresivas IQ4_NL, IQ4_XS e IQ3_M. El repositorio tiene 3.989 descargas y se publico el 21 de diciembre de 2026, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Y2kSwaForCausalLM (familia Qwen3) |
| Parametros totales | 20.356.438.400 (20,36B) |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (imatrix i1-GGUF); Q8_0, Q6_K, Q5_K_M, Q4_K_M en repositorio separado |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base en safetensors segun el Hub |

## Arquitectura y entrenamiento

La arquitectura declarada es Y2kSwaForCausalLM, etiquetada en las tags del Hub como qwen3. Corresponde a un transformer causal con ventana de contexto extendida hasta 131.072 tokens; el sufijo "Swa" sugiere atencion por ventana deslizante (sliding window attention), aunque la model card no detalla el patron de capas ni la configuracion exacta. El modelo tiene 20,36B parametros y una plantilla de chat ChatML de 9.666 caracteres, compatible con `--jinja` en llama.cpp, con tokens de parada `<|im_end|>` y `<|im_start|>`.

El proceso de cuantizacion es el diferenciador tecnico de este repositorio: ggufvault aplica cuantizacion ponderada por matriz de importancia (imatrix) con corpus de calibracion bartowski_v6, descrito como un mix hibrido de chat, herramientas, codigo y cadena de pensamiento. La composicion exacta incluye Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. El fichero `imatrix.dat` se incluye en el repositorio y la ponderacion es "tensor-locked kaggle_27b_q8". La model card no detalla el corpus de preentrenamiento del modelo base, el numero de tokens de entrenamiento ni si hubo RLHF o DPO, por lo que esos datos se consideran no disponibles.

La plantilla de chat es especialmente relevante desde el punto de vista tecnico: implementa el formato "chaty2k" (Lightcone-2000) usado en el midtraining y el refuerzo del modelo, con seccion XML de herramientas en el system prompt al estilo de Qwen3-Coder, tool calls en XML (`<tool_call>`, `<function=...>`, `<parameter=...>`) y bloques `<tool_response>` para los resultados. El modelo abre su propio bloque de razonamiento con etiquetas think y la plantilla recomienda servirlo con un parser de razonamiento que no fuerce el pensamiento.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML y plantilla de razonamiento de las etiquetas think.
- Tool calling y function calling mediante formato XML en la plantilla Jinja2 embebida en el GGUF.
- Uso en agentes: la model card define formato de tool calls y de tool responses, lo que habilita flujos de varios pasos respaldados por herramientas.
- Razonamiento explicito: el modelo puede abrir su bloque de razonamiento en la generacion cuando la plantilla y el parser lo permiten.
- Codigo y matematicas: el corpus de calibracion incluye gsm8k y python_code_instructions, lo que indica exposicion a ambos dominios, aunque no hay datos de evaluacion.
- Dominio especializado declarado en tags: "relic", "point-in-time", "historical", "y2k" y "forecasting".
- Multilingue: no; el Hub y la model card indican solo ingles (en).
- Capacidades de vision y audio: no disponibles.

## Casos de uso

- Asistente conversacional local de 20B en un portatil o estacion de trabajo: con IQ4_NL o IQ4_XS el modelo se puede ejecutar en Ollama o LM Studio; la ventana de 128K permite mantener historicos de conversacion muy largos sin truncar.
- Analisis retrospectivo con corte temporal ("point-in-time"): la especializacion Y2K y de forecasting permite usarlo para generar hipotesis o sintesis sobre datos con fecha de corte, evitando la mezcla de informacion posterior.
- Agentes con herramientas: el formato XML de tool calling serve para integrarlo en flujos de recuperacion y automatizacion con llama.cpp o servidores compatibles con OpenAI, encadenando llamadas y devolviendo `<tool_response>`.
- Generacion asistida de codigo en local: la calibracion incluye python_code_instructions_18k_alpaca; util como asistente de escritura de codigo sin enviar codigo a un servicio en la nube.
- Razonamiento matematico con cadena de pensamiento: la calibracion basada en gsm8k y el bloque de razonamiento permiten resolver problemas paso a paso, con control del parser que separa el pensamiento de la respuesta.
- Prototipado de pipelines con vLLM o TGI: el modelo base permite servir en GPU y este GGUF en CPU, lo que facilita validar el comportamiento antes de pasar a produccion.
- Evaluacion como modelo "descalibrado" sobre hipotesis sin contaminacion futura: relevante en tareas de forecasting y simulacion retrospectiva donde el conocimiento posterior al ano 2000 debe quedar fuera.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta el corpus de calibracion de la cuantizacion; no incluye MMLU, HumanEval, GSM8K ni comparativas numericas con el modelo base sin cuantizar ni con otras cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 11-12 GB en IQ4_NL/IQ4_XS y 8-9 GB en IQ3_M para los pesos; sumar 1-3 GB de KV cache segun la longitud de contexto. Con 128K tokens de contexto el KV cache puede crecer de forma sustancial y exige hardware con mayor memoria.
- GPU recomendadas: RTX 4090 (24 GB) para IQ4_NL o IQ4_XS con contexto largo; RTX 4080/3090 (16-24 GB) en cuantizaciones IQ4_XS; A100 40/80 GB o H100 para servir el modelo base en precision completa con vLLM o TGI.
- Cabe en GPU de consumo: si, en GPUs de 12 GB o mas con cuantizaciones IQ4_XS o IQ3_M; en CPUs de gama alta y Apple Silicon tambien es viable via llama.cpp con IQ4_NL o IQ3_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (los cinco mencionados en la model card) y servidores de la familia vLLM para el modelo base.
- Latencia y throughput: no disponible; no se publican medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Idiomas |
|---|---|---|---|---|---|
| Relic-Y2K-20B-Chat-i1-GGUF | 20,36B | 131.072 | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | en |
| GeneralReasoning/Relic-Y2K-20B-Chat | 20,36B | 131.072 | Apache 2.0 | safetensors | en |
| ggufvault/Relic-Y2K-20B-Chat-GGUF | 20,36B | 131.072 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | en |
| Otros modelos de 20B de la familia Qwen3 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han facilitado datos numericos de comparativa entre estas variantes. La diferencia principal entre esta edicion y el repositorio de k-quants estandar es el esquema i1-GGUF con imatrix y el conjunto de cuantizaciones agresivas IQ4_NL, IQ4_XS e IQ3_M.

## Limitaciones y advertencias

- Solo ingle: el modelo no esta etiquetado para otros idiomas; su uso en castellano no esta soportado oficialmente.
- Especializacion "Y2K"/point-in-time: el modelo esta disenado para un corte temporal concreto; puede tener un conocimiento general desactualizado o sesgado hacia datos de ese periodo, por lo que no es adecuado como asistente general de conocimiento actual.
- Riesgo de alucinacion no cuantificado: no hay evaluacion publica de fidelidad, y los modelos de 20B cuantizados agresivamente (IQ3_M) suelen degradar tareas de razonamiento y codigo.
- La cuantizacion IQ3_M es agresiva: se recomienda validar la calidad frente al modelo base antes de usarla en produccion.
- Razonamiento con etiquetas think: si se sirve el modelo con un parser generico, el contenido de razonamiento puede filtrarse en la respuesta; usar un parser compatible (p. ej. qwen3) que no fuerce el bloque de razonamiento.
- Contraza de tool calling: el formato de herramientas es XML y no JSON estandar; los clientes que esperan JSON de OpenAI no funcionaran directamente.
- Contexto de 128K: el coste de memoria del KV cache crece de forma lineal; en GPUs de 12 GB hay que limitar la ventana real.
- Licencia Apache 2.0: permite uso comercial sin restricciones de marca, pero conviene revisar las obligaciones de atribucion y de cambio de ficheros.
- Repositorio con 0 likes y escasa validacion comunitaria: no hay evidencia de uso en produccion ni revision independiente de calidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Relic-Y2K-20B-Chat-i1-GGUF
- Modelo base: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat
- Repositorio de K-quants estandar: https://huggingface.co/ggufvault/Relic-Y2K-20B-Chat-GGUF
- Calibracion imatrix: https://huggingface.co/ggufvault/Relic-Y2K-20B-Chat-i1-GGUF/resolve/main/imatrix.dat
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
