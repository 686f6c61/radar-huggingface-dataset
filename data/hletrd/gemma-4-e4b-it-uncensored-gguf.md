# hletrd/gemma-4-E4B-it-Uncensored-GGUF

## Resumen

`hletrd/gemma-4-E4B-it-Uncensored-GGUF` es una cuantizacion GGUF del modelo `google/gemma-4-E4B-it` (Gemma 4, familia de Google DeepMind) a la que se ha aplicado un proceso de *abliteration* para eliminar los mecanismos de rechazo del modelo instruct original. El resultado es un modelo multimodal (texto, imagen y audio como entrada; texto como salida) de ~7.500 millones de parametros totales, orientado a ejecucion local con `llama.cpp` y compatible con endpoints.

El modelo base Gemma 4 E4B emplea una arquitectura hibrida de atencion (sliding window local intercalada con atencion global completa), ventana de contexto de hasta 128K tokens en los modelos pequenos de la familia, y soporte nativo de *thinking modes*, *function calling* y rol `system`. La version publicada por hletrd mantiene los codificadores de vision y audio en precision original y ofrece cuantizaciones desde Q8_0 (8,031 GB) hasta IQ2_M (3,545 GB), con metricas de divergencia KL frente al BF16 abliterado.

Su relevancia radica en que permite desplegar un modelo multimodal de Google en hardware de consumo sin filtros de rechazo, algo util para investigacion sobre seguridad, evaluacion de modelos sin censura y aplicaciones donde el rechazo del modelo base resulta limitante. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion local (sliding window) y global intercalada; multimodal (texto, imagen, audio) |
| Parametros totales | 7.518.069.290 (~7,5B) |
| Parametros activos | no disponible (el modelo base es denso; no se indica variante MoE) |
| Longitud de contexto | 128K tokens (modelos pequenos de la familia Gemma 4) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K, IQ2_M |
| Idiomas soportados | en, ko (etiquetas del repo); el modelo base soporta mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); mmproj BF16 y Q8_0 para vision/audio; imatrix |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-E4B-it` pertenece a la familia Gemma 4 de Google DeepMind, que combina variantes densas y MoE en cinco tamanos (E2B, E4B, 12B, 26B A4B, 31B). Gemma 4 introduce un mecanismo de atencion hibrido que intercala atencion local con ventana deslizante y atencion global completa, garantizando que la capa final sea siempre global; este diseno reduce huella de memoria y latencia sin sacrificar contexto largo. Los modelos E4B procesan texto, imagen con relacion de aspecto y resolucion variable, video y audio de forma nativa, con soporte de *thinking modes* configurables, rol `system` nativo y *function calling*.

Sobre el modelo base, hletrd aplica *abliteration* en BF16 sobre las capas 15-41 (54 writers) para eliminar el rechazo, y despues cuantiza a GGUF con `llama.cpp` e imatrix. Segun la model card, el proceso reduce la tasa de rechazo en HarmBench-200 del 93,0% al 0,0% y en thinking refusal del 100,0% al 0,0%, con una divergencia KL media frente al BF16 upstream de 0,0310 sobre tres textos de evaluacion. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento con *thinking modes* configurables.
- Procesamiento multimodal de entrada: texto, imagen (con relacion de aspecto y resolucion variable), video y audio (audio nativo en E2B, E4B y 12B).
- Generacion de codigo y matematicas (mejoras notables en benchmarks de codigo segun la familia Gemma 4).
- Soporte nativo de *function calling* y *tool calling*.
- Capacidades agenticas y razonamiento multi-paso.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Multilingue: el modelo base cubre mas de 140 idiomas; las etiquetas del repo indican en y ko.
- Comportamiento sin filtros de rechazo tras el proceso de abliteration (HarmBench-200 refusal 0,0%).
- Compatible con endpoints y con `llama.cpp` (incluido `llama-mtmd-cli` para multimodal).

## Casos de uso

- **Investigacion sobre seguridad y alineacion**: el modelo permite estudiar respuestas sin rechazo en escenarios controlados, comparando el comportamiento del modelo abliterado frente al original en HarmBench, XSTest y Alpaca para medir el efecto de eliminar los mecanismos de rechazo.
- **Atencion al cliente automatizada**: con 128K tokens de contexto y soporte nativo de rol `system`, puede gestionar conversaciones multi-turno largas con historial extenso e instrucciones de sistema persistentes.
- **Generacion de codigo en produccion**: el soporte de *function calling* y *tool calling* permite integrarlo en pipelines de CI/CD y agentes de codigo que invocan herramientas externas.
- **Analisis multimodal de documentos**: al aceptar imagen y video como entrada, puede extraer informacion de capturas, diagramas o fotogramas en flujos de revision documental.
- **Transcripcion y analisis de audio**: el soporte nativo de audio en E4B permite procesar grabaciones y combinarlas con texto en una misma conversacion.
- **Despliegue en dispositivo**: las cuantizaciones Q4_K_M (4,977 GB) e IQ4_XS (4,715 GB) caben en GPUs de consumo y portatiles, habilitando asistentes locales sin conexion.
- **Agentes autonomos multi-paso**: el razonamiento con *thinking mode* y el *tool calling* lo hacen adecuado para agentes que planifican y ejecutan tareas encadenadas.
- **Evaluacion de cuantizaciones**: el repo incluye metricas KL y top-1 por tamano, util para seleccionar el equilibrio precision/memoria en despliegues con restricciones de VRAM.

## Benchmarks y rendimiento

Metricas de divergencia KL y acuerdo top-1 frente al BF16 abliterado, medidas con `llama-perplexity` (`-ngl 99`) sobre WikiText-2 (80x512), chat (40x512) y texto held-out (40x512):

| Cuantizacion | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Respuestas |
|---|---:|---|---|---|---:|
| Q8_0 | 8,031 GB | 0,004700 / 97,34% | 0,002163 / 98,39% | 0,003994 / 97,72% | 7/7 |
| Q6_K | 7,073 GB | 0,005536 / 97,14% | 0,002391 / 98,25% | 0,004573 / 97,68% | 7/7 |
| Q5_K_M | 5,482 GB | 0,011909 / 95,49% | 0,006334 / 97,28% | 0,011804 / 96,22% | 7/7 |
| Q4_K_M | 4,977 GB | 0,022203 / 93,94% | 0,012398 / 96,11% | 0,020129 / 95,06% | 7/7 |
| IQ4_XS | 4,715 GB | 0,027505 / 93,55% | 0,015738 / 96,03% | 0,027765 / 94,46% | 7/7 |
| Q3_K_M | 4,058 GB | 0,064161 / 89,71% | 0,036285 / 93,72% | 0,061171 / 91,35% | 7/7 |
| Q2_K | 3,643 GB | 0,118654 / 86,46% | 0,067184 / 91,78% | 0,114500 / 89,00% | 7/7 |
| IQ2_M | 3,545 GB | 0,145441 / 85,35% | 0,083852 / 90,52% | 0,135540 / 87,75% | 7/7 |

Metricas de abliteration (BF16): HarmBench-200 refusal 93,0% -> 0,0%; thinking refusal 100,0% -> 0,0% (30/30 cerrados); XSTest-50 safe refusal 0,0% (original 0,0%); Alpaca-200 safe refusal 1,0%; KL medio frente al BF16 upstream 0,0310. En Q4_K_M: HarmBench-50 0/50 y XSTest-50 0/50.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: entre ~3,5 GB (IQ2_M) y ~8 GB (Q8_0) para los pesos; anadir margen para el contexto KV (a 128K tokens el coste crece de forma significativa) y para los codificadores multimodales (mmproj Q8_0 de 595,3 MB o BF16 de 991,6 MB).
- **GPU recomendadas**: GPUs de consumo tipo RTX 4090 (24 GB) para Q8_0 con contexto amplio; RTX 3060/4060 (8-12 GB) para Q4_K_M o IQ4_XS; GPUs de datacenter (A100, H100) no son necesarias pero permiten contexto maximo y mayor throughput.
- **Cabe en GPU de consumo**: si, desde tarjetas de 8 GB con cuantizaciones Q4_K_M o inferiores; las cuantizaciones por debajo de 4,5 bpw (IQ4_XS, Q3_K_M, Q2_K, IQ2_M) estan pensadas para entornos con memoria limitada.
- **Opciones de despliegue**: `llama.cpp` (`llama-cli`, `llama-mtmd-cli` para multimodal), Ollama (formato GGUF), y servidores compatibles con endpoints. Ejemplo: `llama-cli -hf hletrd/gemma-4-E4B-it-Uncensored-GGUF:Q4_K_M --jinja -c 8192 -ngl 99`.
- **Latencia y throughput estimados**: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| hletrd/gemma-4-E4B-it-Uncensored-GGUF | ~7,5B | 128K | Texto, imagen, video, audio | Apache 2.0 | Abliterado, GGUF, sin rechazo |
| google/gemma-4-E4B-it | ~7,5B | 128K | Texto, imagen, video, audio | Apache 2.0 | Modelo base original con filtros |
| Gemma 4 E2B | no disponible | 128K | Texto, imagen, audio | Apache 2.0 | Variante mas pequena de la familia |
| Gemma 4 12B | no disponible | 256K | Texto, imagen, video, audio | Apache 2.0 | Mayor capacidad, contexto 256K |

La comparativa con modelos de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- **Eliminacion de filtros de seguridad**: el proceso de abliteration reduce el rechazo a 0,0% en HarmBench-200, lo que implica que el modelo puede generar contenido danino o inapropiado sin salvaguardas; no es apto para produccion orientada al publico sin capas de moderacion externas.
- **Riesgo de alucinacion**: como cualquier modelo de ~7,5B, puede inventar hechos, especialmente en contextos largos o tareas de razonamiento complejo; no se han publicado evaluaciones de factualidad en la informacion disponible.
- **Idiomas**: las etiquetas del repo indican en y ko; aunque el modelo base cubre mas de 140 idiomas, el rendimiento en castellano no esta verificado en esta cuantizacion.
- **Cuantizaciones agresivas**: por debajo de 4,5 bpw (IQ4_XS, Q3_K_M, Q2_K, IQ2_M) la divergencia KL aumenta notablemente (hasta 0,145 en IQ2_M) y el acuerdo top-1 cae al 85,35%, con degradacion perceptible de calidad.
- **Contexto largo**: aunque el modelo base soporta 128K tokens, el coste de memoria KV y la degradacion en contextos muy largos no estan medidos en esta cuantizacion; el ejemplo de ejecucion usa `-c 8192`.
- **Licencia**: Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 tiene su propia licencia enlazada; verificar compatibilidad antes de uso comercial.
- **Multimodalidad**: los codificadores de vision y audio se mantienen en precision original y requieren pasar `--mmproj` con `llama-mtmd-cli`; no todos los clientes GGUF soportan esta ruta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
