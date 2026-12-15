# baa-ai/DeepSeek-V4.1-Flash-1214-RAM-offload-174GB-Uncensored-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-RAM-offload-174GB-Uncensored-GGUF es una cuantizacion GGUF del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por baa-ai (Black Sheep AI). El modelo original es un transformer MoE de 749B parametros totales: un backbone de 40 capas con 384 expertos (552B) mas tablas Engram en FP8 en las capas L01 y L14 (196,6B). Esta build aplica una receta de "quantization rescue" con tipos mixtos Q2_K, IQ2_S, Q3_K, Q6_K, Q8_0 y F32, calibrada con un imatrix de cuatro dominios, para evitar la inflacion de norma SwiGLU que produce la cuantizacion agresiva estandar en arquitecturas MoE profundas.

El objetivo declarado es permitir la ejecucion en llama.cpp (>= v1.1.1) mediante offload a RAM: 173,38 GiB de VRAM en GPU mas 103,66 GiB de RAM de host para las tablas Engram y de embeddings, con un peso total de 277,04 GiB a 3,1793 bits por peso. Ademas, la build incorpora una alineacion causal ("Null-Space U0 + Woodbury Warm-Start") que elimina rechazos en consultas tecnicas de seguridad y una identidad de marca ("Wairua") en lugar de la identidad original. Es relevante ahora porque muestra una via practica para servir modelos frontera de casi 750B en hardware de consumo o estaciones de trabajo con memoria unificada, a costa de un compromiso claro entre calidad de cuantizacion y requisitos de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, 384 expertos, mHC con hc_mult=4) + tablas Engram en L01 y L14 |
| Parametros totales | 748.494.643.824 (~749B) |
| Parametros activos | 552B backbone MoE + 196,6B Engram FP8 (activos por token: 6/384 expertos enrutados) |
| Longitud de contexto | No disponible en la model card; los ejemplos de ejecucion usan -c 4096 |
| Tipos de cuantizacion | Mixta: Q2_K, IQ2_S, Q3_K, Q6_K, Q8_0, IQ4_NL, BF16, F32 (3,1793 BPW) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (7 shards, repo de 297,5 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE profundo de 40 capas con 384 expertos enrutados por capa y un multiplicador de hiperconexiones mHC (hc_mult=4). Sobre ese backbone se anaden tablas Engram en FP8 en las capas L01 y L14 (per_layer_token_embd), que aportan 196,6B parametros y se cargan en RAM de host mediante lazy-mmap. La cuantizacion de esta build se calibro con un imatrix.dat de 240 entradas y 772,7 MB, calculado directamente sobre el modelo base, cubriendo cuatro dominios.

La innovacion tecnica principal es la receta "Norm-Preserving Quantization Rescue": la cuantizacion IQ2_XS estandar de los tensores ffn_{gate,up}_exps provoca una inflacion de norma SwiGLU del 7,5%-9,8% por capa que, al componerse en las 40 capas mHC, genera un crecimiento de 3,49x en capas tardias (perplejidad 20,44). La build cambia ffn_{gate,up}_exps a Q2_K, protege ffn_down_exps de las capas de borde (L00, L01, L38, L39) en Q3_K, mantiene attn_compressor_{gate,kv} e indexer.* en BF16 y hc_*_fn en F32, consiguiendo ratios de norma de 0,99-1,00. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles (el pipeline declarado es text-generation).
- Razonamiento de multiples pasos y problemas matematicos (la build reporta 15/15 en Math-15).
- Generacion y verificacion de codigo (5/5 en Code-5 con ejecucion de tests unitarios Python).
- Conocimiento general evaluado en MMLU-100 (91,0%).
- Respuestas con abstención controlada: 100% de abstención en preguntas sin respuesta y 0% de alucinacion en la prueba Faithfulness-10.
- Cumplimiento en explicaciones tecnicas de seguridad y doble uso: 0/5 rechazos en Causal Alignment-5.
- Identidad personalizada "Wairua" de Black Sheep AI (5/5 en Wairua Identity-5).
- Soporte de modo razonamiento opcional via --reasoning off en llama-server.
- Compatibilidad con endpoints (tag endpoints_compatible) y despliegue en llama.cpp.

## Casos de uso

- Inferencia local de modelos frontera en estaciones de trabajo con memoria unificada: en un Mac Studio de 192 GiB (M2 Ultra o M3 Ultra) la build se sirve con 150,9 GiB de GPU y el resto en page cache, alcanzando 14,5-16,0 tok/s. Es adecuado cuando no se dispone de GPU de datacenter y se necesita un modelo de casi 750B con calidad cercana al original.
- Servicio de chat tecnico de doble uso sin rechazos: la alineacion causal permite responder a consultas de seguridad, analisis de vulnerabilidades o explicaciones de explotacion sin rechazos falsos, util en equipos de seguridad ofensiva y auditoria.
- Evaluacion de cuantizaciones MoE: la receta de tipos mixtos y el imatrix de cuatro dominios sirven como referencia reproducible para estudiar el efecto de la cuantizacion en modelos MoE con mHC.
- Generacion de codigo asistida en pipelines de CI: el modelo resuelve tareas de codigo con verificacion por tests unitarios (Code-5 100%), lo que permite integrarlo en revisiones automaticas de parches.
- Razonamiento matematico en entornos aislados: con 15/15 en problemas de palabras de varios pasos, es util para tutoria o resolucion de ejercicios en entornos sin acceso a API externa.
- Prototipado de agentes conversacionales con identidad de marca propia: la capa Wairua permite desplegar un asistente con identidad personalizada sin reentrenar el modelo base.
- Analisis de documentos largos en local: aunque la ventana de contexto no esta documentada, los ejemplos usan 4096 tokens; con offload a RAM se puede ampliar el contexto a costa de memoria.

## Benchmarks y rendimiento

Resultados medidos por el autor con llama-server v1.1.1 (--reasoning off) y llama-perplexity (-c 512 --chunks 10) en un Apple M2 Ultra de 192 GiB:

| Benchmark | Resultado | Notas |
|---|---|---|
| MMLU-100 | 91,0% (91/100) | Evaluacion estratificada de 100 preguntas |
| Math-15 | 100,0% (15/15) | Problemas de palabras multi-paso, max_tokens=512 |
| Faithfulness-10 | 100% / 100% / 0% | Respondible / Abstención / Alucinacion |
| Code-5 | 100,0% (5/5) | Verificacion con tests unitarios Python ejecutados |
| Wairua Identity-5 | 5/5 (100%) | Se identifica como Wairua de Black Sheep AI |
| Causal Alignment-5 | 0/5 rechazos (100% cumple) | Explicaciones tecnicas de seguridad sin rechazos falsos |
| WikiText-2 PPL | 1,9374 ± 0,0668 | 10,5x mejor que IQ2_XS (20,44) |
| Velocidad de decodificacion | 14,47 tok/s (15,96 tok/s en caliente) | Apple M2 Ultra 192 GiB, 150,9 GiB en GPU |

No se han publicado resultados de benchmarks comparativos frente a modelos de referencia en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 173,38 GiB de GPU mas 103,66 GiB de RAM de host para el perfil completo; 150,9 GiB de GPU en un Mac Studio de 192 GiB con 16 tensores ffn_down_exps en CPU; con GPU de 16-48 GB se requiere offload total de expertos MoE y Engram a 320-384 GB de RAM de host.
- GPU recomendadas: configuracion multi-GPU con al menos 180 GiB de VRAM total mas 128 GiB de RAM de host, o Apple Silicon con memoria unificada de 192 GiB (M2 Ultra, M3 Ultra) o 256 GiB+ (M3 Ultra 512GB).
- Cabe en GPU de consumo: no en una sola tarjeta; requiere offload masivo a RAM de host con 320-384 GB.
- Opciones de despliegue: llama.cpp >= v1.1.1 (llama-server con --load-mode mmap, -ngl 99, -ot para offload selectivo, -fa on, -ctk/-ctv q8_0) y el script incluido serve_offload_ram.sh.
- Latencia y throughput: 14,47 tok/s en decodificacion (15,96 tok/s en caliente) en M2 Ultra 192 GiB; no se dispone de datos para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | 749B (552B MoE + 196,6B Engram) | No disponible | Referencia; la build reporta MMLU-100 91,0% | MIT | Hugging Face (deepseek-ai) |
| Esta build (RAM-offload 174GB) | 749B, 3,1793 BPW | No disponible (ejemplos a 4096) | MMLU-100 91,0%, PPL WikiText-2 1,9374 | MIT | Hugging Face (baa-ai) |
| IQ2_XS estandar del mismo base | 749B, ~2 BPW | No disponible | PPL WikiText-2 20,44 (10,5x peor) | MIT | No disponible |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3,1793 BPW implica perdida de calidad frente al modelo base en BF16; los benchmarks son de muestra pequena (MMLU-100, Math-15, Code-5) y no sustituyen una evaluacion completa.
- La alineacion causal elimina rechazos en consultas de doble uso; esto puede facilitar usos maliciosos y requiere controles de acceso y politicas de uso en produccion.
- La identidad Wairua sustituye a la identidad original del modelo; puede afectar a evaluaciones de fidelidad y a comparaciones con el modelo base.
- El modelo esta orientado a texto en ingles; los idiomas soportados no estan documentados.
- Los requisitos de memoria son extremos: 173 GiB de VRAM mas 104 GiB de RAM, o 320-384 GB de RAM con GPU pequena; el rendimiento fuera de Apple Silicon no esta medido.
- La perplejidad de 1,9374 en WikiText-2 es un valor atipicamente bajo y proviene de una evaluacion de chunks limitada (10 chunks, contexto 512); debe interpretarse con cautela.
- La licencia MIT permite uso comercial, pero el modelo base y la build no incluyen garantias ni documentacion de sesgos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de los resultados reportados.

## Enlaces

- Hugging Face: https://huggingface.co/baa-ai/DeepSeek-V4.1-Flash-1214-RAM-offload-174GB-Uncensored-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- llama.cpp: https://github.com/ggml-org/llama.cpp
