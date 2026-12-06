# darioooooo0o/inkling-2-mini-prefill-skip

## Resumen

`inkling-2-mini-prefill-skip` es un adaptador de inferencia de entrenamiento cero (zero-training) para el modelo base `thinkingmachines/Inkling-2-Mini`, un MoE con 26,4 mil millones de parametros totales y 3,4 mil millones activos. Lo desarrolla el usuario de Hugging Face `darioooooo0o` y resuelve un problema muy concreto: acelerar el time-to-first-token (TTFT) en contextos largos (8K-32K) sin modificar los pesos del modelo base. La tecnica consiste en saltarse un subconjunto de las 48 visitas logicas del MoE durante la fase de prefill, sustituyendolas por una reconstruccion en forma cerrada del estado KV, calibrada mediante regresion ridge.

La propuesta es tecnicamente ambiciosa: el adaptador anade entre 0 y 55 MiB de pesos de bajo rango (menos del 0,3% del tamano del modelo) y promete aceleraciones de hasta 2,03x en TTFT a 32K manteniendo el 100% de recuperacion en tareas RULER NIAH. El tier `s=42` no necesita ningun byte de adaptador porque aprovecha la estructura nativa de Block Attention Residuals del modelo base, que concentra el 99,4% del flujo de valor de la visita final en bloques anteriores.

El modelo es relevante porque aborda un cuello de botella real en produccion con LLMs de contexto largo: el coste del prefill crece de forma superlineal con la longitud del contexto. La licencia Apache 2.0 y la compatibilidad con cuantizaciones GGUF, MLX y NVFP4/MXFP8 lo hacen potencialmente desplegable sobre infraestructura ya existente, aunque la madurez del proyecto y la disponibilidad de codigo de integracion son factores a verificar antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con 48 visitas logicas, Block Attention Residuals, cross-pass MessageGate, dynamic 4-tap sconv; adaptador de prefill skipping con reconstruccion en forma cerrada (ridge regression) |
| Parametros totales | 26,4 mil millones (modelo base Inkling-2-Mini) |
| Parametros activos | 3,4 mil millones (modelo base); adaptador: 0-55 MiB adicionales |
| Longitud de contexto | 8K-32K evaluados; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M, IQ4_NL, Q3_K_M, Q8_0, MLX 4-bit, NVFP4, MXFP8, bfloat16 (activaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador); pesos base en formato nativo del modelo original |

## Arquitectura y entrenamiento

El adaptador no entrena el modelo base: aplica una tecnica de prefill skipping en forma cerrada. El modelo base Inkling-2-Mini es un MoE con 26,4B parametros totales y 3,4B activos, con 48 visitas logicas, Block Attention Residuals (AttnRes), un MessageGate entre pasadas, una convolucion dinamica de 4 taps (`dynamic_short_conv1d`) y expertos en precision mixta NVFP4 + MXFP8. El adaptador calcula la query nativa de AttnRes del modelo base, anade un delta de bajo rango (r=512 o r=256) antes de la `sconv` y ejecuta la ruta exacta de normalizacion del modelo, todo ello sin tocar los pesos originales.

La calibracion se realiza mediante regresion ridge sobre documentos de 32K, y el adaptador resultante se transfiere entre cuantizaciones sin recalibracion porque la ruta dominante (AttnRes + MessageGate + W_k/W_v + sconv) pasa por los pesos cuantizados del propio modelo host. El tier `s=42` no requiere adaptador: se apoya en que el 99,4% del flujo de valor de la visita global v=47 proviene de bloques anteriores [h_0, h_6, h_12, h_42], con el 88,2% directamente de los embeddings crudos h_0. La decodificacion siempre ejecuta las 48 visitas originales; solo se altera el prefill, y las prompts cortas (N <= tail_tokens) caen a prefill exacto con diferencia maxima de 0,0.

## Capacidades

- Aceleracion del prefill en contextos largos: reduce el TTFT entre 1,16x y 2,03x a 32K segun el tier elegido.
- Compatibilidad drop-in con el modelo base sin modificar pesos ni requerir reentrenamiento.
- Transferencia entre cuantizaciones sin recalibracion: el mismo adaptador funciona sobre Q4_K_M, IQ4_NL, Q3_K_M, Q8_0, MLX 4-bit, NVFP4 y MXFP8.
- Preservacion de la decodificacion exacta: todos los tokens generados recorren las 48 visitas originales.
- Fallback bitwise a prefill exacto para prompts cortas (diferencia maxima 0,0).
- Conmutacion A/B instantanea entre tiers para comparar fidelidad y velocidad en produccion.
- Soporte de tareas de recuperacion en contexto largo (RULER NIAH) con 100% de acierto en 82/82 items en la mayoria de tiers.
- No anade capacidades nuevas de generacion, vision, audio ni tool calling: hereda las del modelo base, que no estan documentadas en la informacion disponible.

## Casos de uso

- Atencion al cliente con documentos largos: el tier `s=30` (33,2 MiB, 1,48x de aceleracion) permite procesar historiales de conversacion y bases de conocimiento de hasta 32K tokens con un TTFT de 32,77 s en lugar de 48,45 s, reduciendo la latencia percibida en el primer token.
- Analisis de contratos y documentacion legal: el tier `s=42` sin adaptador (0 MiB) ofrece 1,16x de aceleracion con KL de 0,00040 y 100% en RULER NIAH, adecuado para pipelines donde no se quiere anadir ningun artefacto extra al despliegue.
- RAG sobre corpus extensos: la recuperacion de claves en contexto largo (KeyRec del 95,69% en `s=30`) permite usar el modelo para responder preguntas sobre multiples documentos recuperados sin degradar la precision de recuperacion.
- Procesamiento por lotes de resumenes de 16K-32K: el tier `s=18` alcanza 1,93x-2,03x de aceleracion, util en trabajos offline donde el throughput agregado importa mas que la fidelidad absoluta (KL de 0,01050, KeyRec del 89,14%).
- Despliegue en hardware de gama alta con cuantizacion: la transferencia cross-quant permite reutilizar el mismo adaptador sobre pesos GGUF Q4_K_M o Q8_0 en llama.cpp, sin recalibrar por cada cambio de cuantizacion.
- Evaluacion comparativa de tecnicas de aceleracion: la conmutacion A/B instantanea y los seis tiers documentados permiten medir el compromiso velocidad/fidelidad en un mismo entorno de serving.
- Servicio con vLLM o TGI en GPU: la especificacion de integracion para llama.cpp, vLLM, MLX y Strata facilita incorporar el skipping al motor de inferencia existente sin reescribir el pipeline.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el modelo base en bfloat16, expertos NVFP4/MXFP8, Intel Arc Pro B70 y `tail=4096`. La fidelidad se mide sobre 30 documentos de 32K sin solapamiento (983.040 tokens, 6 dominios, 1.468 tokens clave) y RULER cubre 82 items NIAH en 8K-32K.

| Tier | Adaptador | Tamano | Visitas saltadas | TTFT 32K | KL_all / KL_key | KeyRec | RULER 8K-32K |
|---|---|---:|---|---:|---|---:|---:|
| Exacto 48 visitas | ninguno | 0 MiB | 0/48 | 1,00x (48,45 s) | 0,00000 / 0,0000 | 100,0% | 100,0% (82/82) |
| Zero-Lossless (s=42) | integrado | 0 MiB | 6/48 ([47]) | 1,16x (41,67 s) | 0,00040 / 0,0009 | 100,14% | 100,0% (82/82) |
| Ultra-Lossless (s=36) | s36.safetensors | 22,1 MiB | 12/48 ([41, 47]) | 1,29x (37,50 s) | 0,00179 / 0,0091 | 97,37% | 100,0% (82/82) |
| Balanced (s=30) | s30.safetensors | 33,2 MiB | 18/48 ([35, 41, 47]) | 1,48x (32,77 s) | 0,00329 / 0,0183 | 95,69% | 100,0% (82/82) |
| Fast (s=24) | s24.safetensors | 44,3 MiB | 24/48 ([29, 35, 41, 47]) | 1,70x (28,52 s) | 0,00570 / 0,0352 | 92,94% | 98,8% (81/82) |
| Turbo (s=18, h=1024) | s18.safetensors | 55,3 MiB | 30/48 ([23, 29, 35, 41, 47]) | 1,93x (25,06 s; 2,03x h0) | 0,01050 / 0,0715 | 89,14% | 100,0% (82/82) |

A 16K de contexto la aceleracion es menor: s42 1,05x, s36 1,14x, s30 1,26x, s24 1,38x, s18 1,54x (1,45x con h1k). Con `tail=2048`, la recuperacion de claves cae a 99,95% (s42), 98,10% (s36), 95,78% (s30 h1k), 94,39% (s24 h1k) y 88,18% (s18 h1k). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El modelo base requiere 26,4B parametros totales; con cuantizacion NVFP4/MXFP8 y 3,4B activos, la VRAM estimada para inferencia ronda los 15-20 GB en cuantizacion de 4-8 bits, aunque la cifra exacta no esta disponible en la informacion proporcionada.
- El adaptador anade entre 0 y 55,3 MiB de VRAM, despreciable frente al modelo base.
- GPU de referencia en la evaluacion: Intel Arc Pro B70 (32K TTFT exacto de 48,45 s). No se documentan resultados en A100, H100 ni RTX 4090.
- Por tamano, el modelo base deberia caber en GPUs de consumo con 24 GB o mas (RTX 4090, RTX 3090) en cuantizaciones de 4 bits, y en GPUs profesionales (A100 40/80 GB, H100) en precision completa; estas estimaciones no estan confirmadas por el autor.
- Opciones de despliegue documentadas: llama.cpp, vLLM, MLX y Strata (especificacion en ENGINE_INTEGRATION.md). Ollama y TGI no se mencionan.
- Latencia: TTFT de 25,06-48,45 s a 32K segun tier, medido en Intel Arc Pro B70. El throughput de decodificacion no se documenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tecnica de aceleracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| inkling-2-mini-prefill-skip | 26,4B (3,4B activos) + 0-55 MiB | 8K-32K evaluado | Prefill skipping en forma cerrada | Apache 2.0 | Hugging Face, 100 descargas |
| Inkling-2-Mini (base) | 26,4B (3,4B activos) | no disponible | ninguna | no disponible | Hugging Face |
| Modelos con decodificacion especulativa (p. ej. EAGLE, Medusa) | depende del modelo base | depende del modelo base | Draft model / cabezas especulativas | varia | amplia |

La comparacion con alternativas de la misma categoria (tecnicas de aceleracion de prefill como StreamingLLM, H2O o attention sinks) no esta disponible en la informacion proporcionada. El autor no publica comparaciones contra otros adaptadores de skipping.

## Limitaciones y advertencias

- Proyecto con 0 likes y 100 descargas: madurez y mantenimiento no verificables; el codigo de integracion depende del repositorio externo `riceharvest/direct-kv-fill`.
- El preprint asociado (`paper.pdf`) no consta como revisado por pares en la informacion disponible.
- La fidelidad se degrada con tiers agresivos: `s=18` tiene KL_key de 0,0715 y KeyRec del 89,14%, lo que puede ser inaceptable en tareas de recuperacion exacta.
- Los benchmarks se han medido en un unico hardware (Intel Arc Pro B70); el comportamiento en A100, H100 o RTX 4090 no esta documentado.
- La aceleracion depende de la longitud del contexto: a 16K cae a 1,05x-1,54x, y con `tail=2048` la recuperacion de claves baja en varios tiers.
- El modelo base no declara idiomas soportados; no se puede confirmar el rendimiento en castellano.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de seguridad del adaptador ni del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Inkling-2-Mini tiene su propia licencia (no disponible en la informacion), que prevalece sobre los pesos originales.
- El aviso de la model card sobre el contenido citado como datos, no instrucciones, debe respetarse al integrar el modelo en pipelines automatizados.

## Enlaces

- Hugging Face: https://huggingface.co/darioooooo0o/inkling-2-mini-prefill-skip
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Preprint: paper.pdf (referenciado en la model card, sin URL absoluta disponible)
- Repositorio del fitter: https://github.com/riceharvest/direct-kv-fill
- Especificacion de integracion en motores: ENGINE_INTEGRATION.md (referenciado en la model card, sin URL absoluta disponible)
