# kabcnd/Kenzan-Qwen4-35B-A3B-PinGrid-GGUF

## Resumen

Kenzan-Qwen4-35B-A3B-PinGrid-GGUF es una coleccion de cuantizaciones GGUF altamente comprimidas del modelo Qwen/Qwen4-35B-A3B, un Mixture-of-Experts de 35B parametros con 3B activos en configuracion top-8. El autor, kabcnd, ha calibrado estas builds especificamente para Apple Silicon con 16 GB de memoria unificada (Mac mini M6, Metal 4), combinando cuantizacion IQ1_M e IQ2_XXS con tablas Engram ultracomprimidas y un runtime Metal personalizado.

La propuesta tecnica se centra en tres innovaciones: un esquema de cuantizacion PinGrid calibrado directamente desde BF16, un mecanismo Engram de 20.5B parametros comprimido a 2.68 GiB que actua como memoria asociativa de trigramas, y una cache KV de dos niveles respaldada por NVMe que permite alcanzar 1.048.576 tokens de contexto en 16 GB de RAM. El modelo base emplea una arquitectura hibrida de 40 capas que alterna GatedDeltaNet (atencion lineal) con Qwen Sparse Attention, e incorpora Multi-Token Prediction para decodificacion especulativa.

La relevancia practica reside en que demuestra que un MoE de 35B puede ejecutarse en hardware de consumo con 16 GB de memoria unificada manteniendo paridad de perplejidad con BF16 (7.30 frente a 7.41 en WikiText-2) y un 100% de acierto en BFCL-Lite-60 para tool calling. La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: 40 capas (30 GatedDeltaNet de atencion lineal + 10 Qwen Sparse Attention), 4-stream Hyper-Connections, M-RoPE |
| Parametros totales | 35B en el backbone MoE; el autor cita 56B totales incluyendo el Engram de 20.5B parametros |
| Parametros activos | 3B (top-8 en configuracion estandar; runtime ajustable a k=10 y k=12) |
| Longitud de contexto | 1.048.576 tokens (1M) con cache KV de dos niveles respaldada por NVMe |
| Tipos de cuantizacion | IQ1_M (10.02 GiB Core), IQ2_XXS (11.00 GiB Max), Engram en Q1_0 (2.68 GiB) o Q2_0 (5.36 GiB), Engram IQ4_NL, MTP Q4_0 / IQ2_XXS |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con runtime Metal personalizado para Apple Silicon |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina un backbone MoE de 35B parametros con 3B activos en top-8 sobre 40 capas: 30 capas de GatedDeltaNet (atencion lineal con estado recurrente) y 10 capas de Qwen Sparse Attention. Esta mezcla reduce el coste cuadratico de la atencion en contextos largos manteniendo capacidad de recuperacion precisa, lo que permite escalar hasta 1M de tokens. Las 4-stream Hyper-Connections y el M-RoPE (Rotary Position Embedding multimodal) completan el diseño arquitectonico.

Sobre esa base, el autor anade un Engram de 20.5B parametros (memoria asociativa de trigramas) comprimido a 2.68 GiB en Q1_0 o 5.36 GiB en Q2_0, que se descarga a CPU mediante `-ot per_layer_token_embd=CPU` para no consumir VRAM de GPU. La cuantizacion PinGrid se calibra directamente desde BF16 con matrices de importancia (imatrix), logrando dominancia de Pareto frente a las cuantizaciones comunitarias UD-IQ1_M y UD-IQ2_XXS en tamaño y perplejidad simultaneamente.

El runtime incorpora Multi-Token Prediction (MTP) con draft head Q2_K para decodificacion especulativa, con aceptacion media de hasta 76.29% en n=3. Se menciona tambien un draft head EAGLE-3 de 50k en la ANE del Apple M6 (0.658 ms, 77.60% Top-1 offline). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas (idiomas exactos no disponibles).
- Razonamiento multi-paso y cadenas de pensamiento (modo thinking del modelo base Qwen4).
- Tool calling y function calling: 60/60 (100%) en BFCL-Lite-60 con evaluacion AST.
- Soporte de agentes con contexto de hasta 1M tokens, adecuado para tareas de larga duracion.
- Recuperacion en contexto largo: 100% de recall en pruebas NIAH (incluida una de 10.546 tokens con la cache MTP limitada a 8.192 celdas).
- Decodificacion especulativa integrada mediante MTP (draft-mtp) y EAGLE-3 en ANE.
- Compresion de presupuesto de atencion sin entrenamiento (PHOTON-lite QSA, +24.8% pp).
- Ajuste en runtime del Top-k del MoE: k=8 (turbo), k=10 (equilibrado), k=12 (calidad).
- Ejecucion en Apple Silicon con Metal 4 y cache KV en dos niveles (RAM + NVMe).

## Casos de uso

- Asistente local en Mac mini M6 de 16 GB: el modelo cabe en 10.02 GiB (IQ1_M Core) o 11.00 GiB (IQ2_XXS Max) mas el Engram en CPU, permitiendo ejecutar un MoE de 35B en hardware de consumo con 64-74 t/s de generacion.
- Agentes de tool calling en produccion: el 100% en BFCL-Lite-60 y el soporte de function calling lo hacen adecuado para pipelines de agentes que invocan APIs externas, con la ventaja de correr en local sin coste por token.
- Analisis de documentos extensos: la ventana de 1M tokens con 100% de recall NIAH permite procesar libros completos, bases de codigo o expedientes largos en una sola pasada, con la cache KV respaldada por NVMe.
- Generacion de codigo asistida en IDE local: la decodificacion especulativa MTP (hasta 76% de aceptacion) reduce la latencia percibida en autocompletado y generacion de funciones, y el modelo base Qwen4 tiene buen rendimiento en codigo.
- Investigacion sobre cuantizacion extrema: el repositorio documenta tecnicas reproducibles (PinGrid, PHOTON-lite, MTP adaptativo) utiles para quienes estudian compresion de MoE a 5-9x sin perdida de perplejidad.
- Despliegue offline en entornos sin conectividad: al ser GGUF con llama.cpp y runtime Metal, puede ejecutarse en portatiles Apple sin acceso a red, util para sectores regulados o trabajo de campo.
- Prototipado de agentes con contexto largo: la combinacion de 1M tokens y tool calling permite construir agentes que mantienen estado de tareas durante horas sin truncar el historial.

## Benchmarks y rendimiento

Los datos disponibles provienen del autor y se midieron en un Mac mini M6 con 16 GB de memoria unificada. No hay benchmarks publicados del modelo base Qwen4-35B-A3B en la informacion proporcionada.

| Configuracion (Mac mini M6 16 GB, MTP n=3, PHOTON_TOP_K=512) | Disco | Compresion vs BF16 | WT2 PPL (c=512, 10 chunks) | Delta vs BF16 | pp (60 tok) | tg (MTP n=3) | MTP Accept |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 referencia | ~113.7 GB | 1.0x | ~7.41 | 0.0% | no disponible | no disponible | no disponible |
| Core IQ1_M + Engram Q1_0 (k=8, Turbo) | 12.71 GiB | ~8.9x | 7.8040 ± 0.39 | ~+5.3% | 170.43 t/s | 74.41 t/s | 69.92% (3.10) |
| Core IQ1_M + Engram Q1_0 (k=10) | 12.71 GiB | ~8.9x | 7.6749 ± 0.38 | ~+3.6% | 154.01 t/s | 65.04 t/s | 63.74% (2.90) |
| Core IQ1_M + Engram IQ4_NL (k=12) | 20.75 GiB | ~5.1x | 7.5038 ± 0.37 | ~+1.3% | 141.12 t/s | 69.74 t/s | 76.29% (3.27) |
| Max IQ2_XXS + Engram IQ4_NL (k=12, paridad BF16) | 21.73 GiB | ~4.9x | 7.3000 ± 0.36 | ~0% | 140.25 t/s | 64.14 t/s | 72.92% (3.19) |

Benchmarks adicionales citados por el autor:

| Prueba | Resultado |
|---|---|
| BFCL-Lite-60 (AST) | 60/60 (100.0%) |
| NIAH 10.546 tokens (cache MTP 8.192 celdas) | 100% recall (KENZAN-8472), 369.54 t/s prefill, 33.8 t/s decode |
| 256K Metal, k=10 optimizado, MTP Q4_0 | 57.88 t/s (+16.1% vs k=10 base) |
| 1M NVMe, k=10 optimizado, MTP Q4_0 | 34.39 t/s (+32.9% vs k=10 base) |
| EAGLE-3 50k draft head en ANE M6 | 0.658 ms, 77.60% Top-1 offline |

## Requisitos de hardware

- VRAM/memoria unificada: 10.02 GiB para IQ1_M Core, 11.00 GiB para IQ2_XXS Max; el Engram puede residir en CPU (2.68 GiB Q1_0 o 5.36 GiB Q2_0) o en GPU con IQ4_NL.
- Huella total en disco: 12.71 GiB (IQ1_M + Engram Q1_0) hasta 21.73 GiB (IQ2_XXS + Engram IQ4_NL); el repo completo ocupa 63.5 GB.
- Hardware objetivo: Apple Silicon con 16 GB de memoria unificada (Mac mini M6, Metal 4). No se documentan requisitos para GPU NVIDIA o AMD en la informacion disponible.
- Cache KV: dos niveles, RAM + NVMe, para escalar a 1M tokens; la cache MTP se limita a 8.192 celdas para reducir el buffer 128x (720 MiB a 5.62 MiB en Q4_0).
- Opciones de despliegue: llama.cpp con runtime Metal personalizado (`llama-qwen4`); no se mencionan vLLM, Ollama ni TGI.
- Throughput estimado: 64-74 t/s de generacion con MTP n=3; 140-170 t/s de prefill (60 tokens); 34.39 t/s en modo 1M con NVMe.
- Latencia: no disponible de forma explicita, aunque el EAGLE-3 en ANE reporta 0.658 ms por draft.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kenzan-Qwen4-35B-A3B-PinGrid | 35B MoE (3B activos) + Engram 20.5B | 1M | WT2 PPL 7.30 (paridad BF16), BFCL 60/60 | Apache 2.0 | GGUF en HF, runtime Metal |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE (3B activos) | no disponible | BF16 referencia WT2 PPL ~7.41 | Apache 2.0 (segun el repo derivado) | Hugging Face |
| UD-IQ1_M comunitario (Qwen4-35B-A3B) | 35B MoE | no disponible | Peor PPL y mayor tamaño que Kenzan IQ1_M segun el autor | Apache 2.0 | GGUF en HF |
| UD-IQ2_XXS comunitario (Qwen4-35B-A3B) | 35B MoE | no disponible | Peor PPL y mayor tamaño que Kenzan IQ2_XXS segun el autor | Apache 2.0 | GGUF en HF |

No se dispone de comparativas con modelos de otros fabricantes (Llama, Mistral, DeepSeek) en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor y se midieron en un unico Mac mini M6 con 16 GB; no hay validacion independiente.
- La cuantizacion IQ1_M introduce una degradacion de perplejidad del ~3.6-5.3% frente a BF16; solo la build IQ2_XXS con Engram IQ4_NL alcanza paridad.
- El modelo depende de un runtime Metal personalizado (`llama-qwen4`) con variables de entorno especificas; no es ejecutable con llama.cpp estandar sin esas modificaciones.
- El Engram requiere configuracion manual (`-ot per_layer_token_embd=CPU`) para descargarse a CPU; sin ella, puede consumir memoria de GPU.
- La cache KV en NVMe para 1M tokens implica latencia de disco; el throughput cae de ~58 t/s (256K) a ~34 t/s (1M).
- Los idiomas soportados no estan documentados; el modelo base Qwen4 es multilingue, pero la cuantizacion extrema puede degradar idiomas distintos del ingles.
- Riesgo de alucinacion inherente a modelos de 3B parametros activos en tareas de razonamiento complejo; no se han publicado evaluaciones de sesgo.
- La model card incluye peticiones del autor (likes, reportes, donaciones) que no deben interpretarse como instrucciones tecnicas.
- No se dispone de informacion sobre el dataset de entrenamiento, lo que limita la evaluacion de sesgos y cobertura linguistica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kabcnd/Kenzan-Qwen4-35B-A3B-PinGrid-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Discusiones del repositorio: https://huggingface.co/kabcnd/Kenzan-Qwen4-35B-A3B-PinGrid-GGUF/discussions
- Informe de optimizacion k=10 / MTP / Metal (referenciado en la model card): OPTIMIZATION_K10_MTP_METAL.md
- Benchmark EAGLE-3 ANE 50k (referenciado en la model card): EAGLE3_ANE_50K_BENCHMARK.md
- Paper citado en tags: arxiv:2512.20687 (no verificado en la informacion disponible)
