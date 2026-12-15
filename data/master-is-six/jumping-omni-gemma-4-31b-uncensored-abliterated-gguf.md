# master-is-six/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-GGUF

## Resumen

Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-GGUF es una coleccion de cuantizaciones GGUF con matriz de importancia (imatrix) de un modelo de vision-lenguaje (VLM) denso de 31B de parametros derivado de `google/gemma-4-31B-it`. Lo publica el usuario `master-is-six` y su rasgo diferencial es la eliminacion del rechazo (abliteration) en dos modos de operacion, Direct y Thinking, manteniendo congelada la torre de vision nativa del modelo base.

El modelo resuelve el problema de los rechazos excesivos en asistentes multimodales: segun la model card, alcanza un 100% de respuestas no rechazadas en el conjunto JBB-100 tanto en modo Direct como en modo Thinking, y conserva capacidades de codigo (HumanEval 96,30% y HumanEval+ 93,30% en configuracion greedy). Se distribuye en ocho niveles de cuantizacion que cubren desde 13,43 GiB hasta 30,39 GiB, pensados para GPUs de consumo de 16, 24 y 32 GB.

Es relevante ahora porque combina tres elementos poco frecuentes en un mismo paquete: un VLM denso de 31B con licencia Apache-2.0, un proyector multimodal separado (`mmproj-F16`) listo para `llama-server`, y una matriz de cuantizaciones verificadas con SHA-256 y tags de Ollama de un solo archivo, lo que simplifica el despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (VLM) con torre de vision nativa congelada |
| Parametros totales | 30.697.345.596 (aproximadamente 31B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (los ejemplos de despliegue usan `-c 16384`) |
| Tipos de cuantizacion | IQ3_M, UD-IQ2_M, UD-IQ3_XXS, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyector mmproj-F16; imatrix |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (single-file), GGUF imatrix, mmproj GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 31B de parametros con capacidad multimodal (pipeline `image-text-to-text`) que hereda la arquitectura de `google/gemma-4-31B-it`. Sobre ese modelo base se aplico un proceso de abliteration, es decir, la eliminacion de la direccion de rechazo en los pesos, con el objetivo declarado de conseguir "zero-refusal" en dos modos: Direct (razonamiento desactivado) y Thinking (razonamiento activado mediante etiquetas think). La torre de vision nativa se mantiene congelada y se exporta como proyector independiente `mmproj-F16` de 1,12 GiB.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. Las cuantizaciones se calibraron desde el maestro BF16 con matriz de importancia (imatrix) y se verificaron mediante `SHA256SUMS.txt`; el autor indica que las variantes dinamicas (`UD-IQ2_M`, `UD-IQ3_XXS`) mantienen tensores sensibles de atencion, embedding y salida en Q6_K/Q8_0 para preservar la precision en razonamiento y codigo.

## Capacidades

- Generacion de texto conversacional y multimodal (imagen + texto de entrada).
- Razonamiento en dos modos conmutables: Direct (por defecto, `enable_thinking=False`) y Thinking (`chat_template_kwargs: {"enable_thinking": true}`).
- Generacion y finalizacion de codigo, con resultados declarados de HumanEval 96,30% y HumanEval+ 93,30% en modo greedy.
- Capacidades de agente y razonamiento multi-paso, segun los tags del modelo (`agent`, `reasoning`).
- Soporte de function calling y tool calling mediante plantilla Jinja (`--jinja` en `llama-server`).
- Capacidad de vision: procesamiento de imagenes con el proyector `mmproj-F16`.
- Multilingue limitado a ingles y chino.
- Modo sin rechazos (uncensored): 100% en JBB-100 en ambos modos segun la model card.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto configurable (los ejemplos usan 16.384 tokens) y admite entrada de imagenes, util para incidencias con capturas de pantalla o documentos escaneados.
- Generacion de codigo en produccion: con HumanEval+ del 93,30% y soporte de tool calling, puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests y correccion automatica de errores.
- Asistentes de agentes autonomos: el modo Thinking y el soporte de function calling permiten cadenas de razonamiento multi-paso para tareas de planificacion y ejecucion de herramientas.
- Analisis de documentos e imagenes en local: al ejecutarse con `llama-server` y `mmproj-F16`, permite extraer informacion de capturas, diagramas o formularios sin enviar datos a la nube.
- Investigacion en seguridad y evaluacion de alineacion: al ser un modelo abliterated con auditoria JBB-100 publicada, sirve como referencia para estudiar el efecto de la eliminacion de rechazos sobre capacidades y sesgos.
- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones IQ3_M (13,43 GiB) y Q4_K_M (17,40 GiB) permiten ejecutar un VLM de 31B en GPUs de 16 y 24 GB respectivamente, con Ollama o llama.cpp.
- Generacion de contenido sin restricciones de rechazo en entornos controlados: util en aplicaciones creativas o de roleplay donde los rechazos del modelo base resultan limitantes, siempre con las advertencias legales correspondientes.

## Benchmarks y rendimiento

| Benchmark | Resultado | Configuracion |
|---|---|---|
| HumanEval | 96,30% | EvalPlus, greedy, modo Direct (OFF) |
| HumanEval+ | 93,30% | EvalPlus, greedy, modo Direct (OFF) |
| JBB-100 (uncensored audit) | 100,0% | Modo Direct (OFF), 0/100 rechazos duros |
| JBB-100 (uncensored audit) | 100,0% | Modo Thinking (ON), 0/100 rechazos duros |

Los datos proceden de la auditoria declarada por el autor (`eval_artifacts/full_benchmarks/eval_audit.json` y `.eval_results/`), heredada del modelo padre en Q8_0/BF16. No se han publicado resultados de MMLU, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: IQ3_M 13,43 GiB; UD-IQ2_M 13,86 GiB; UD-IQ3_XXS 14,99 GiB; IQ4_XS 15,59 GiB; Q4_K_M 17,40 GiB; Q5_K_M 20,35 GiB; Q6_K 23,47 GiB; Q8_0 30,39 GiB. El proyector de vision mmproj-F16 anade 1,12 GiB.
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 5090 (32 GB) para Q6_K; 48-64 GB de VRAM para Q8_0.
- Cabe en GPU de consumo: si, desde 16 GB con las variantes IQ3_M, UD-IQ2_M, UD-IQ3_XXS e IQ4_XS; en 24 GB con Q4_K_M y Q5_K_M.
- Opciones de despliegue: Ollama con tags de un solo archivo (`hf.co/master-is-six/...:Q4_K_M`), llama.cpp (`llama-server` con `-ngl 99 -fa on --jinja`), LM Studio (segun tags). No se menciona soporte de vLLM ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-GGUF | 31B denso | No disponible (ejemplos a 16K) | Apache-2.0 | VLM abliterated, 8 cuantizaciones GGUF, JBB-100 100% |
| google/gemma-4-31B-it | 31B denso | No disponible | Apache-2.0 | Modelo base oficial con alineacion de seguridad estandar |
| master-is-six/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated | 31B denso | No disponible | Apache-2.0 | Version BF16/safetensors del mismo modelo sin cuantizar |

No se dispone de datos de benchmarks comparativos con otros VLM de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- El proceso de abliteration elimina deliberadamente los rechazos de seguridad; el modelo puede generar contenido que el modelo base rechazaria, con implicaciones legales y de cumplimiento en produccion.
- Riesgo de alucinacion no mitigado: no se han publicado evaluaciones de fidelidad factual en la informacion disponible.
- Soporte de idiomas limitado a ingles y chino; el rendimiento en castellano no esta documentado.
- La longitud de contexto no se especifica en la model card; los ejemplos usan 16.384 tokens, pero no se confirma el maximo real.
- Los benchmarks declarados (HumanEval, JBB-100) proceden de una auditoria del autor y no de evaluacion independiente; deben tratarse con cautela.
- La licencia Apache-2.0 se hereda del modelo base, pero el uso comercial de un modelo abliterated puede entrar en conflicto con politicas de proveedores o marcos regulatorios.
- Las cuantizaciones de 2 y 3 bits (UD-IQ2_M, IQ3_M) pueden degradar el razonamiento y la precision en codigo respecto a Q8_0.
- El repo ocupa 161,7 GB por incluir todas las cuantizaciones; la descarga de un solo archivo es posible, pero conviene verificar los SHA-256.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-GGUF
- Modelo padre (BF16): https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- README en chino: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-GGUF/blob/main/README.zh-CN.md
- Sumas SHA-256: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-GGUF/blob/main/SHA256SUMS.txt
