# exit-the-moat/Muse-Glimmer-1.5-30B-Lightning-Indexer

## Resumen

Muse-Glimmer-1.5-30B-Lightning-Indexer es un conjunto de pesos de indexador disperso (Lightning Indexer) por capa para las 13 capas Global NoPE del modelo base Meta Muse-Glimmer-1.5-30B. Lo publica el usuario exit-the-moat y su funcion es seleccionar que bloques de contexto atender en ventanas de hasta 1.048.576 tokens, sustituyendo la atencion densa cuadratica por una seleccion top-k sobre paginas de 64 tokens. Las otras 39 capas del modelo base ya operan con atencion local SWA-2048 en tiempo constante.

El paquete pesa 111,4 millones de parametros adicionales (8,57 millones por capa global) y se distribuye en tres formatos: NVFP4 (W4A16, 120 MiB), BF16 (426 MiB) y BF8 para Tenstorrent (231 MiB). Se entreno mediante destilacion de atencion por divergencia KL con Fake-QAT en NVFP4 sobre unos 97,7 millones de tokens repartidos en 591 contextos de hasta 1M tokens, en hardware Tenstorrent Blackhole.

Su relevancia actual es que demuestra una via practica para contexto de 1M tokens en silicio no NVIDIA (Blackhole) y NVIDIA Blackwell, con un coste de keystore de 55,25 MiB a 1M tokens en bfloat8_b, frente a los 208,0 MiB de la alternativa sin entrenamiento QUEST16, y con mejoras de recall de 1,9x a 3,4x.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion dispersa aprendida (Lightning Indexer) sobre capas Global NoPE; 13 capas globales (3, 7, 11, 15, 19, 23, 27, 31, 35, 39, 43, 47, 51) y 39 capas SWA-2048 |
| Parametros totales | 111,4 M en el indexador (8,57 M por capa global); el modelo base tiene 30B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) |
| Tipos de cuantizacion | NVFP4 (W4A16, group_size=16), BF16, BF8 (bfloat8_b, 32x32 tiled), BSFP4 (empaquetado bit-exacto para Blackhole, 60,96 MiB por tarjeta) |
| Idiomas soportados | No disponible |
| Licencia | MITNC-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (NVFP4 y BF16), npz (BF8 Tenstorrent), manifest.json |

## Arquitectura y entrenamiento

El indexador anade, por cada capa global, cuatro proyecciones desde el tamano oculto H = 6.656: q_proj (6.656 a 1.024, 8 cabezas de consulta de 128 dimensiones con RMSNorm), k_proj (6.656 a 256, 2 cabezas KV de 128 dimensiones con RMSNorm y mean pooling de pagina de 64 tokens), w_proj (6.656 a 8, puertas de importancia por cabeza con softplus) y qkwi_proj fusionada (6.656 a 1.288) para puntuar en un unico GEMM. La puntuacion por pagina p se calcula como suma sobre las 8 cabezas de softplus(w_h) multiplicado por softplus del producto escalar normalizado entre consulta y clave agrupada.

El entrenamiento se realizo por destilacion de atencion con divergencia KL y Fake-QAT en NVFP4, sobre 14 dominios de contexto largo (unos 97,7 millones de tokens en 591 contextos de hasta 1.048.576 tokens), ejecutado localmente en Tenstorrent Blackhole. Los datasets declarados incluyen pg19, fineweb-edu, SEC-EDGAR, riskroll-sec-10k-10q-sections, open-web-math, Wikipedia, oasst_top1, codeparrot-clean, codeparrot-java y the-stack-smol-xl. La innovacion clave es que las paginas de 64 tokens permiten un keystore de 55,25 MiB a 1M tokens en bfloat8_b, y que los bloques posteriores a 64k atienden a 512 bloques compactados (32k: 4 sink, 380 top-k y 128 locales), mientras el ultimo bloque del prompt ejecuta siempre SDPA global densa exacta.

## Capacidades

- Indexado disperso de contexto largo hasta 1M tokens con seleccion top-k por paginas de 64 tokens.
- Puntuacion por cabeza con puertas de importancia aprendidas (softplus).
- Compatible con decodificacion multi-stream con prefijo compartido (batch variable por contexto).
- Exportacion multiplataforma: NVIDIA Blackwell (NVFP4), PyTorch/vLLM/SGLang/Triton (BF16) y Tenstorrent ttnn (bfloat8_b y BSFP4).
- Integracion mediante plugin de runtime Moatgate.
- No es un modelo generativo autonomo: es un componente de indexado que requiere el modelo base Muse-Glimmer-1.5-30B.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de documentos legales o financieros de gran extension: el indexador permite procesar expedientes SEC de cientos de miles de tokens seleccionando solo los bloques relevantes, con un keystore de 55,25 MiB a 1M tokens.
- Razonamiento sobre repositorios de codigo completos: con contexto de 1M tokens y seleccion top-k, se pueden cargar varios ficheros y mantener coherencia entre ellos en tareas de refactorizacion o auditoria.
- Despliegue en hardware Tenstorrent Blackhole: el formato BSFP4 bit-exacto (60,96 MiB por tarjeta) permite servir contexto largo sin GPUs NVIDIA.
- Servicio de inferencia multi-usuario con prefijo compartido: la decodificacion multi-stream con batch 16 y contexto de 512k alcanza 338 tok/s agregados frente a 135,1 tok/s en denso (2,50x).
- Prefill de prompts muy largos en pipelines de resumen: el prefill disperso mantiene 4.066,8 tok/s a 1M tokens frente a 1.560,6 tok/s en denso (2,61x), reduciendo el tiempo de pared de 671,9 s a 257,8 s.
- Investigacion en atencion dispersa: sirve como referencia reproducible para comparar politicas de seleccion top-k frente a QUEST16 en tareas de recuperacion de contexto.
- Evaluacion de cuantizacion NVFP4 en atencion: los pesos NVFP4 con PCC minimo 0,9951 permiten medir el impacto de la cuantizacion en recall y NDCG por capa.

## Benchmarks y rendimiento

Prefill en frio (2x Tenstorrent Blackhole p150a, BSFP4 + bf4 global / bf8 SWA KV + BF8 DFlash-2):

| Contexto | Prefill denso (tok/s) | Prefill disperso (tok/s) | Tiempo de pared (denso a disperso) | Aceleracion |
|---|---:|---:|---|---:|
| 128k (131.072) | 3.876,4 | 4.213,5 | 33,8 s a 31,1 s | 1,09x |
| 256k (262.144) | 3.221,0 | 4.151,0 | 81,4 s a 63,2 s | 1,29x |
| 512k (524.288) | 2.377,8 | 4.100,2 | 220,5 s a 127,9 s | 1,72x |
| 1M (1.048.576) | 1.560,6 | 4.066,8 | 671,9 s a 257,8 s | 2,61x |

Decodificacion multi-stream (agregado y por stream):

| Contexto | Batch | Decode denso (total / por stream) | Disperso k=128 (total / por stream) | Disperso k=256 (total / por stream) | Aceleracion (k=128 / k=256) |
|---|:---:|---:|---:|---:|:---:|
| 128k | B=8 | 204,7 (25,6/s) | 305,1 (38,1/s) | - | 1,49x / - |
| 128k | B=16 | 272,3 (17,0/s) | 348,6 (21,8/s) | - | 1,28x / - |
| 256k | B=8 | 191,2 (23,9/s) | 279,9 (35,0/s) | - | 1,46x / - |
| 256k | B=16 | 220,3 (13,8/s) | 390,9 (24,4/s) | - | 1,77x / - |
| 512k | B=4 | 107,1 (26,8/s) | 224,4 (56,1/s) | - | 2,10x / - |
| 512k | B=8 | 112,8 (14,1/s) | 269,5 (33,7/s) | 210,7 (26,3/s) | 2,39x / 1,87x |
| 512k | B=16 | 135,1 (8,4/s) | 338,0 (21,1/s) | 297,0 (18,6/s) | 2,50x / 2,20x |
| 1M | B=4 | 94,6 (23,7/s) | 220,2 (55,1/s) | - | 2,33x / - |
| 1M | B=8 | 68,6 (8,6/s) | 247,0 (30,9/s) | 252,5 (31,... | - |

Calidad frente a BF16: PCC minimo de 0,9951 en NVFP4 y 0,99997 en BF8 Tenstorrent. El recall@64 es de 1,9x a 3,4x superior a QUEST16 segun capa. La caida de throughput entre 128k y 1M es solo del 3,5%.

## Requisitos de hardware

- VRAM para el indexador: 120 MiB en NVFP4, 426 MiB en BF16, 231 MiB en BF8 Tenstorrent; 60,96 MiB por tarjeta en BSFP4.
- Keystore a 1M tokens: 55,25 MiB en bfloat8_b (frente a 208,0 MiB de QUEST16).
- GPU recomendadas: NVIDIA Blackwell para NVFP4; PyTorch/vLLM/SGLang/Triton con BF16 en cualquier GPU con suficiente memoria para el modelo base de 30B.
- Hardware alternativo: 2x Tenstorrent Blackhole p150a, configuracion usada en los benchmarks.
- Cabe en GPU consumer: no disponible (el modelo base de 30B requiere cuantizacion adicional).
- Opciones de despliegue: vLLM, SGLang, Triton, plugin Moatgate, runtime ttnn para Tenstorrent.
- Latencia y throughput: ver tablas de benchmarks; prefill de 4.066,8 tok/s a 1M y decode agregado de 252,5 tok/s con B=8 a 1M.

## Comparativa con modelos similares

| Modelo | Parametros indexador | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Lightning-Indexer | 111,4 M | 1M | Indexador aprendido por destilacion KL + Fake-QAT NVFP4 | MITNC-1.0 | Hugging Face (0 descargas) |
| QUEST16 (sin entrenamiento) | 0 | 1M | Seleccion top-k sin aprendizaje | No disponible | Referencia en la model card |
| Muse-Glimmer-1.5-30B sin indexador | 0 | Limitado a SWA-2048 + global denso | Atencion densa | No disponible | Modelo base referenciado |

Frente a QUEST16, el indexador reduce el keystore de 208,0 MiB a 55,25 MiB (3,76x menor) y mejora el recall@64 entre 1,9x y 3,4x. Frente al modelo base sin indexador, habilita contexto de 1M con coste sublineal en prefill y decode.

## Limitaciones y advertencias

- Es un componente de indexado, no un modelo autonomo: requiere el modelo base Muse-Glimmer-1.5-30B y su runtime.
- Los datos de idiomas no estan disponibles; no se puede confirmar cobertura multilingue.
- La licencia MITNC-1.0 es "other" y no estandar; hay que revisar el fichero LICENSE antes de uso comercial.
- El repo tiene 0 descargas y 0 likes, lo que indica ausencia de validacion comunitaria.
- Los benchmarks se han medido en 2x Tenstorrent Blackhole p150a; el rendimiento en otras plataformas no esta documentado.
- La seleccion top-k introduce riesgo de perder informacion relevante en contextos muy largos; el recall@64 no es perfecto.
- La cuantizacion NVFP4 reduce la calidad (PCC minimo 0,9951), aunque el impacto en tareas finales no se detalla.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.
- El ultimo bloque del prompt siempre ejecuta SDPA global densa, por lo que el coste no es completamente constante.

## Enlaces

- Hugging Face: https://huggingface.co/exit-the-moat/Muse-Glimmer-1.5-30B-Lightning-Indexer
- Plugin Moatgate: https://github.com/exit-the-moat/moatgate-plugin-muse-glimmer-15-30b
- Moatgate: https://github.com/exit-the-moat/moatgate
- Sitio Moatgate: https://moatgate.app
- Video de entrenamiento y benchmarks: https://youtu.be/AK9V6_5bN6E
- Canal de YouTube: https://www.youtube.com/@ExitTheMoat
- Repositorio Tenstorrent: https://github.com/exit-the-moat/tenstorrent
- Licencia MITNC-1.0: https://github.com/the-shop/mitnc/blob/main/LICENSE
