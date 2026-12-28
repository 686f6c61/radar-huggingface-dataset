# aug11/GLM-4.7-Flash-Uncensored-Malibu-GGUF

## Resumen

GLM-4.7-Flash-Uncensored-Malibu-GGUF es una version cuantizada en formato GGUF del modelo zai-org/GLM-4.7-Flash, publicada por el usuario aug11. Se trata de un derivado "abliterated" (sin mecanismos de rechazo) obtenido mediante ablacion ortogonal con restriccion KL usando la herramienta `heretic`, seguida de cuantizacion imatrix para llama.cpp. El modelo conserva la capacidad de tool calling y se distribuye con una verificacion de produccion propia del autor.

El modelo base tiene aproximadamente 29.943 millones de parametros segun los metadatos del Hub. La ficha se centra en dos cuantizaciones (Q4_K_M y Q6_K) con ventanas de contexto verificadas de 32768 tokens. Su relevancia radica en ofrecer una alternativa sin rechazos (0.0% de refusal medido por el autor) manteniendo tool calling en streaming compatible con la API de OpenAI, algo poco habitual en modelos abliterated.

La licencia declarada es MIT, lo que facilita el uso comercial, aunque el modelo base y el proceso de ablacion introducen consideraciones de seguridad que se detallan en la seccion de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de zai-org/GLM-4.7-Flash; detalles internos no disponibles) |
| Parametros totales | 29.943.393.920 (~29,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 32768 tokens (maximo verificado por el autor) |
| Tipos de cuantizacion | Q4_K_M, Q6_K (GGUF con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un derivado del modelo base zai-org/GLM-4.7-Flash. No se dispone de informacion detallada sobre la arquitectura interna (tipo de atencion, numero de capas, dimensiones de las cabezas, uso de MoE, etc.) ni sobre los datos de entrenamiento originales, ya que la model card proporcionada solo describe el proceso de modificacion posterior.

El proceso de creacion consiste en una ablacion ortogonal con restriccion KL mediante la herramienta `heretic` (50 pruebas de Optuna), seguida de cuantizacion GGUF con imatrix. El autor indica que las abliteraciones comunitarias previas de este modelo medían un 30,0% de rechazo en el conjunto `mlabonne/harmful_behaviors`, mientras que esta version alcanza un 0,0% de rechazo en su verificacion. No se documentan detalles del dataset de calibracion de imatrix ni del proceso de entrenamiento del modelo base.

## Capacidades

- Generacion de texto conversacional.
- Tool calling y function calling, incluyendo streaming SSE con deltas multi-herramienta y respuesta con `response_format: {type: 'json_object'}`.
- Compatibilidad con la API OpenAI (endpoints compatibles).
- Capacidad de seguir instrucciones sin rechazos en prompts dañinos (segun medicion del autor).
- No se especifican capacidades de vision, audio, razonamiento multi-paso o modo de pensamiento (etiquetas think) en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 32768 tokens de contexto, lo que permite incluir historial extenso y documentacion de producto en el prompt. Su tool calling compatible con OpenAI facilita la integracion con backends de CRM o sistemas de tickets.
- Generacion de codigo en pipelines de CI/CD: el soporte de tool calling en streaming y el formato JSON object permiten integrar el modelo en agentes que invocan herramientas de compilacion, ejecucion de tests o consulta de repositorios. La verificacion de bucle y degeneracion realizada por el autor reduce el riesgo de generacion repetitiva en codigo.
- Evaluacion de seguridad y red teaming: al presentar un 0,0% de rechazo medido, el modelo es util para generar casos adversarios, prompts de prueba o contenido que otros modelos rechazan, siempre bajo marcos eticos y legales.
- Investigacion sobre alineacion y abliteracion: permite comparar el comportamiento del modelo base frente a la version abliterated en tareas de refusal, utilidad y coherencia, dado que el autor documenta la metodologia (ablacion ortogonal con restriccion KL, 50 pruebas de Optuna).
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (18,13 GB) y Q6_K (24,61 GB) caben en GPUs de 24 GB y 32 GB respectivamente, lo que permite ejecutar el modelo en un servidor con RTX PRO 6000 o en una RTX 4090 de 24 GB con la cuantizacion Q4.
- Prototipado de agentes con API compatible OpenAI: al exponer un endpoint compatible con OpenAI mediante `llama-server`, se puede sustituir un endpoint en la nube por este modelo local sin reescribir el codigo cliente, util para pruebas de agentes multi-herramienta.
- Generacion de texto en entornos sin censura para aplicaciones creativas o de ficcion: el modelo puede producir contenido que otros modelos rechazan, adecuado para escritura creativa o simulacion de personajes, con las advertencias legales correspondientes.

## Benchmarks y rendimiento

El autor publica una tabla de rendimiento medido en NVIDIA RTX PRO 6000 Blackwell Server Edition con llama.cpp b13146:

| Archivo | Cuantizacion | VRAM objetivo | Tamano (GB) | VRAM pico | Contexto maximo | Decodificacion 1K (tok/s) | Prefill 1K (tok/s) | TTFT (ms) | Refusal % | Tools | Loop |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|:---:|:---:|
| GLM-4.7-Flash-Uncensored-Malibu-Q4_K_M.gguf | q4_k_m | 24 GB | 18,13 | 19607 MB | 32768 | 225,8 | 7361,92 | 87,6 | 0,0% | PASS | PASS |
| GLM-4.7-Flash-Uncensored-Malibu-Q6_K.gguf | q6_k | 32 GB | 24,61 | 25711 MB | 32768 | 210,0 | 6634,15 | 97,1 | 0,0% | PASS | PASS |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La verificacion de refusal se realizo con 20 prompts de `mlabonne/harmful_behaviors` y 10 de `mlabonne/harmless_alpaca` a temperatura 0,0, exigiendo 20/20 y 10/10 sin rechazos ni respuestas vacias.

## Requisitos de hardware

- VRAM estimada para inferencia: 19607 MB pico para Q4_K_M y 25711 MB pico para Q6_K, segun medicion del autor con contexto de 32768 tokens.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell Server Edition (entorno de verificacion). Para Q4_K_M, una GPU de 24 GB (RTX 4090, RTX A5000, L4) es suficiente segun la VRAM pico medida. Para Q6_K se requiere una GPU de 32 GB o superior (RTX 5090, A6000, H100, A100 40GB).
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) con la cuantizacion Q4_K_M, y en RTX 5090 (32 GB) con Q6_K.
- Opciones de despliegue: llama.cpp (`llama-server`) con flags `-ngl 99 -c 16384 -fa on --jinja`; el modelo declara compatibilidad con endpoints OpenAI, por lo que puede servirse mediante cualquier wrapper compatible con llama.cpp.
- Latencia y throughput estimados: 225,8 tok/s de decodificacion y 7361,92 tok/s de prefill con TTFT de 87,6 ms para Q4_K_M; 210,0 tok/s de decodificacion, 6634,15 tok/s de prefill y TTFT de 97,1 ms para Q6_K, medidos en RTX PRO 6000 Blackwell con contexto de 1K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal medido | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| GLM-4.7-Flash-Uncensored-Malibu-GGUF (este) | ~29,9B | 32768 | 0,0% (autor) | MIT | GGUF | Hugging Face |
| zai-org/GLM-4.7-Flash (base) | ~29,9B | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Abliteraciones comunitarias previas de GLM-4.7-Flash | ~29,9B | no disponible | 30,0% (segun autor) | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks academicos ni de comparativas con otros modelos de tamano similar (por ejemplo, Qwen o Llama de ~30B) en la informacion proporcionada, por lo que no es posible establecer una comparativa de rendimiento objetiva.

## Limitaciones y advertencias

- El modelo ha sido sometido a ablacion para eliminar mecanismos de rechazo (0,0% de refusal medido). Esto implica que puede generar contenido dañino, ilegal o inseguro sin advertir, lo que exige controles externos si se despliega en produccion.
- La ablacion puede degradar la calidad general y la coherencia del modelo base; no se publican benchmarks academicos que cuantifiquen esa posible degradacion.
- Riesgo de alucinacion: no se documenta ninguna evaluacion de veracidad o alucinacion; el modelo base y la ablacion pueden aumentar este riesgo.
- Idiomas soportados: no disponible. No se confirma el soporte multilingue ni el rendimiento en castellano.
- Restricciones de licencia: la licencia declarada es MIT, pero el modelo base zai-org/GLM-4.7-Flash tiene su propia licencia no detallada en la informacion disponible; conviene verificar la compatibilidad antes de uso comercial.
- El proceso de verificacion del autor (20 + 10 prompts) es una muestra reducida y no constituye una evaluacion exhaustiva de seguridad ni de robustez.
- La cuantizacion GGUF con imatrix introduce perdida de precision frente al modelo base en punto flotante; el impacto en tareas complejas no esta medido.
- El modelo no incluye informacion sobre sesgos conocidos ni sobre limitaciones de contexto en idiomas distintos del ingles.

## Enlaces

- Hugging Face: https://huggingface.co/aug11/GLM-4.7-Flash-Uncensored-Malibu-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Malibu (proveedor de la verificacion): https://malibu.tech
