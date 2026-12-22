# AtomicChat/Qwen4-35B-A3B-Uncensored-Unlooped-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Unlooped-GGUF es una cuantizacion en formato GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por AtomicChat. El modelo base emplea una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros nominales y aproximadamente 3.000 millones activos por token, segun indica el propio nombre del modelo; el repositorio de pesos completos en el Hub declara 56.376.690.560 parametros. La cuantizacion esta orientada a ejecucion local con llama.cpp y se distribuye en ocho tamanos GGUF que van de 23,14 GB a 59,99 GB.

La variante "Uncensored Unlooped" aplica un ajuste orientado a eliminar restricciones de rechazo del modelo original y anade un LoRA opcional de 4 MB llamado Boost, que puede aplicarse sobre la misma cuantizacion. El pipeline declarado es image-text-to-text, lo que implica soporte multimodal de entrada de imagen y texto, aunque la model card no detalla la arquitectura de vision. La licencia Apache 2.0 y la disponibilidad de pesos GGUF con imatrix lo hacen relevante para desarrolladores que necesitan desplegar un modelo MoE de gran tamano en infraestructura propia sin depender de APIs cerradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, segun etiqueta mixture-of-experts; detalles internos no disponibles |
| Parametros totales | 56.376.690.560 (metadatos del Hub); nombre comercial 35B-A3B |
| Parametros activos | Aproximadamente 3.000 millones (segun nomenclatura A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ocho tamanos GGUF entre 23,14 GB y 59,99 GB; incluye AD-IQ4_XS; cuantizacion con imatrix |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); LoRA Boost opcional de 4 MB |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 267,3 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parametros totales y unos 3.000 millones activos por token, lo que reduce el coste computacional por inferencia frente a un modelo denso de tamano equivalente. La model card de esta cuantizacion no documenta la composicion del dataset de entrenamiento, el numero de tokens, ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. Tampoco detalla la arquitectura del componente de vision pese a declarar el pipeline image-text-to-text.

AtomicChat ha realizado la cuantizacion con imatrix y ofrece un LoRA opcional de 4 MB denominado Boost que se aplica sobre los pesos cuantizados. Segun la model card, la combinacion Unlooped + Boost reduce en un 46,3 % las respuestas que alcanzan el limite de 2.048 tokens frente a la version Uncensored 1.8. La evaluacion se realizo con llama.cpp (commit 279ba5e9), plantilla de chat embebida, razonamiento xhigh, Flash Attention y caches K/V en Q8_0. No se dispone de informacion sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat embebida y soporte de razonamiento extendido (xhigh).
- Razonamiento matemático y cientifico avanzado, evidenciado por resultados en GPQA-Diamond, MATH-500 y AIME 2026.
- Generacion de codigo en Python, con evaluacion en LiveCodeBench v6 mediante ejecucion aislada de tests.
- Entrada multimodal image-text-to-text segun el pipeline declarado, aunque sin detalles de resolucion o tareas de vision.
- Capacidades multilingues parcialmente evidenciadas por C-Eval (chino) y MMLU-Pro (ingles); el resto de idiomas no esta documentado.
- Modo de razonamiento con presupuesto de tokens configurable (hasta 32.768 tokens de salida en las evaluaciones).
- Ajuste "uncensored" que reduce rechazos en dominios sensibles, con evaluaciones especificas en CTI-Bench y SecEval.
- Soporte de LoRA externo (Boost) aplicable sobre las cuantizaciones GGUF.
- No se documenta soporte explicito de tool calling, function calling ni uso agente en la informacion disponible.

## Casos de uso

- Evaluacion de seguridad y ciberseguridad: la model card incluye resultados en CTI-Bench MCQ (85,6-87,8 %) y SecEval (76,7-77,8 %), lo que indica utilidad para tareas de analisis de amenazas y preguntas tecnicas de seguridad en entornos controlados.
- Razonamiento cientifico de alto nivel: con un 90,9 % en GPQA-Diamond (60/66) sobre subconjunto, el modelo es adecuado para asistencia en preguntas de posgrado en fisica, quimica y biologia donde se requiere cadena de razonamiento larga.
- Generacion y revision de codigo Python: los resultados de LiveCodeBench v6 (70,8-77,1 % pass@1) permiten integrarlo en pipelines de asistencia a programacion y generacion de tests, ejecutando el modelo localmente con llama.cpp.
- Resolucion de problemas matematicos competitivos: MATH-500 con 92-94 % y AIME 2026 con 76,7 % lo hacen util para tutoria matematica avanzada y generacion de problemas con solucion verificable.
- Despliegue local en estaciones de trabajo con GPU consumer: las cuantizaciones de 23,14 GB caben en GPUs de 24 GB de VRAM (RTX 3090, RTX 4090) y permiten inferencia privada sin conexion a APIs externas.
- Investigacion sobre alineacion y censura: la variante Uncensored permite estudiar el comportamiento de modelos sin filtros de rechazo, comparando respuestas frente al modelo base en dominios sensibles.
- Asistencia conversacional multimodal: el pipeline image-text-to-text permite procesar imagenes junto con texto en aplicaciones de analisis documental o descripcion, siempre que la integracion con llama.cpp soporte el componente de vision.

## Benchmarks y rendimiento

Resultados publicados en la model card para la cuantizacion AD-IQ4_XS, con y sin el LoRA Boost. La mayoria de pruebas usan subconjuntos del dataset.

| Benchmark | Unlooped | Unlooped + Boost |
|---|---:|---:|
| GPQA-Diamond | 60/66 (90,9 %) | 59/66 (89,4 %) |
| MMLU-Pro | 194/224 (86,6 %) | 188/224 (83,9 %) |
| C-Eval | 192/208 (92,3 %) | 190/208 (91,3 %) |
| LiveCodeBench v6 | 34/48 (70,8 %) | 37/48 (77,1 %) |
| AIME 2026 | 23/30 (76,7 %) | 19/30 (63,3 %) |
| IFBench strict | 18/60 (30,0 %) | 19/60 (31,7 %) |
| CTI-Bench MCQ | 154/180 (85,6 %) | 158/180 (87,8 %) |
| SecEval | 138/180 (76,7 %) | 140/180 (77,8 %) |
| BIG-Bench Hard | 59/60 (98,3 %) | 58/60 (96,7 %) |
| MATH-500 | 92/100 (92,0 %) | 94/100 (94,0 %) |

Media de tokens de salida por respuesta (incluye razonamiento y respuesta final): GPQA-Diamond 2.367/2.597; MMLU-Pro 500/541; C-Eval 644/630; LiveCodeBench v6 3.683/3.774; AIME 2026 8.645/9.820; IFBench strict 7.090/7.099; CTI-Bench MCQ 639/605; SecEval 1.078/857; BIG-Bench Hard 254/240; MATH-500 556/521.

Condiciones: llama.cpp 279ba5e9, razonamiento xhigh, seed 0, temperatura 1,0, top-p 0,95, top-k 20, min-p 0, sin penalizacion de repeticion, MTP desactivado, embeddings por capa en CPU, Flash Attention con caches K/V Q8_0. Las seis primeras filas se ejecutaron en una H100 con 24 slots paralelos; los runs con Boost usaron A100 con una peticion a la vez, por lo que la comparacion no aísla el efecto del LoRA. En AIME 2026, el limite de 32.768 tokens de salida corto respuestas (cuatro sin Boost, seis con Boost), contabilizadas como incorrectas.

## Requisitos de hardware

- VRAM estimada: entre aproximadamente 23 GB y 60 GB segun la cuantizacion elegida (ocho tamanos GGUF de 23,14 a 59,99 GB).
- GPU recomendadas: H100 para evaluacion con multiples slots paralelos; A100 para ejecucion de una peticion; RTX 4090 o RTX 3090 (24 GB) para las cuantizaciones menores (AD-IQ4_XS y similares).
- Cabe en GPU consumer: si, en las cuantizaciones de menor tamano dentro de 24 GB de VRAM; las cuantizaciones mayores requieren GPUs profesionales o configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp (libreria declarada), con plantilla de chat embebida; endpoints compatibles segun tag endpoints_compatible. No se menciona soporte de vLLM, TGI ni Ollama.
- Rendimiento: la evaluacion uso 24 slots paralelos en H100; no se publican metricas de throughput o latencia por token. Los embeddings por capa pueden mantenerse en CPU para ahorrar VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Unlooped (este) | 56,4B totales / ~3B activos | No disponible | Apache 2.0 | GGUF | Cuantizacion comunitaria con ajuste uncensored y LoRA Boost |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales / ~3B activos | No disponible | Apache 2.0 | Safetensors (presumible) | Modelo original sin ajuste uncensored; referencia de comparacion |
| AtomicChat Uncensored 1.8 (mencionado en card) | No disponible | No disponible | No disponible | GGUF | Version previa; segun la card, Unlooped + Boost reduce un 46,3 % las respuestas que alcanzan el limite de 2.048 tokens |

No se dispone de datos de benchmarks del modelo base ni de la version Uncensored 1.8 en la informacion proporcionada, por lo que no es posible comparar rendimiento numerico entre variantes.

## Limitaciones y advertencias

- El ajuste "uncensored" elimina filtros de rechazo, lo que incrementa el riesgo de generar contenido danino, sesgado o ilegal; no es adecuado para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion no cuantificado en la model card; los benchmarks publicados usan subconjuntos reducidos (por ejemplo, 66 de 198 tareas en GPQA-Diamond), por lo que las cifras pueden no generalizar al dataset completo.
- IFBench strict con 30,0-31,7 % indica un cumplimiento debil de instrucciones complejas, relevante para despliegues en produccion con prompts estrictos.
- Las comparaciones con y sin Boost no aislan el efecto del LoRA porque se ejecutaron en hardware distinto (H100 vs A100) y con distinto paralelismo.
- En AIME 2026, el limite de 32.768 tokens de salida trunco respuestas, lo que sugiere que el modelo puede agotar presupuestos de salida en tareas de razonamiento largo.
- No se documentan idiomas soportados ni longitud de contexto; la evaluacion multilingue se limita a C-Eval (chino) y MMLU-Pro (ingles).
- El soporte de tool calling y uso agente no esta documentado; no debe asumirse en integraciones que lo requieran.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y las obligaciones de atribucion deben verificarse en el repositorio original Qwen/Qwen4-35B-A3B.
- El repositorio ocupa 267,3 GB por contener ocho cuantizaciones; la descarga debe limitarse al tamano deseado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Unlooped-GGUF
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Coleccion Qwen4 de AtomicChat: https://huggingface.co/collections/AtomicChat/qwen-4-35b-a3b-6b1266868eebb7a64cd95391
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- Cuenta de X: https://x.com/atomic_chat_hq
- API Uncensored: https://aimlapi.com/uncensored-ai-api
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Metricas CSV (benchmark-scores): ./metrics/benchmark-scores.csv (relativo al repositorio)
- Metricas CSV (single-turn): ./metrics/single-turn.csv (relativo al repositorio)
