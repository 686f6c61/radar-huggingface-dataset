# EncodexLabs/Mistral-5-Nano-95B-ZeroLattice-2.18bpw

## Resumen

Mistral-5-Nano-95B-ZeroLattice-2.18bpw es una cuantizacion extrema de 2,18 bits por peso del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por EncodexLabs. Se trata de un modelo MoE hibrido de 95,2 B de parametros (A7B: aproximadamente 7 B activos) que, gracias a la cuantizacion ZeroLattice y a un runtime propio en C++20, cabe en una unica GPU de 32 GB (RTX 5090, arquitectura Blackwell sm_120a) con un 0 % de offload a host.

El problema que resuelve es el de servir un modelo de razonamiento y codigo de escala de 95 B con contexto de hasta 2 millones de tokens en hardware de consumo, sin perder de forma apreciable calidad de benchmark. Segun la model card, el modelo mantiene un 93,33 % en AIME 2025 (avg@16), un 89,33 % en LiveCodeBench v6 y un 82 % en SWE-bench Verified, con una velocidad de decodificacion de 320-333 tok/s en B=1 y un prefill de 10.069 tok/s en 2k.

Es relevante ahora porque combina tres piezas poco habituales: pesos puros en safetensors sin ficheros pickle, un mecanismo de atencion especulativa (MTP) de 0,495 GiB y un esquema de KV cache en 2 bits (ZL2, 1.424 B/token) que reduce el estado del contexto 3,71 veces respecto a FP8. La licencia es MITNC-1.0, una licencia personalizada distinta de MIT estandar, y la model card no detalla los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (tag `mistral5_nano_hybrid_moe`, familia NemoChonk/Mistral 5 Nano) |
| Parametros totales | 95,2 B segun la model card (recuento sin verificar; el repo ocupa 29,3 GB) |
| Parametros activos | A7B, aproximadamente 7 B (segun el nombre del modelo base) |
| Longitud de contexto | Hasta 2.097.152 tokens (2,0 M) con KV ZL2 en 32 GB; 131.072 tokens probado en llama.cpp |
| Tipos de cuantizacion | 2,18 bpw (ZeroLattice ZL2); KV cache 2,125/2,225 bpw; drafter MTP a 1,125 bpw (RHT-128); comparable UD-IQ2_XXS en llama.cpp; MXFP4 nativo del modelo base |
| Idiomas soportados | No disponible |
| Licencia | MITNC-1.0 (otra licencia, distinta de MIT estandar) |
| Formato de pesos | safetensors puro (7 shards base, 26,79 GiB) mas `mtp_1bit.safetensors` (0,495 GiB); el runtime ZeroLattice usa ficheros `.zlbin` derivados |

## Arquitectura y entrenamiento

El modelo base es un MoE hibrido de la familia Mistral 5 Nano con 95,2 B de parametros totales y aproximadamente 7 B activos por token (A7B), publicado como vista previa por mistralai bajo el nombre NemoChonk-Nano-95B-A7B-Preview. La model card cita un esquema hibrido con componentes de atencion y de estado recurrente (la verificacion de contexto reporta una metrica `ssm_rms` de 0,0539), ademas de un modulo de prediccion multi-token (MTP) que actua como drafter para decodificacion especulativa. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La aportacion de ZeroLattice no es el entrenamiento, sino la compresion y el motor de inferencia. Los pesos se cuantizan a 2,18 bits por peso con rotacion y empaquetado esparso, y la KV cache se empaqueta en un formato llamado ZL2 que guarda K, V y claves del indexador en 1.424 bytes por token, 3,71 veces menos que FP8. El runtime esta escrito en C++20, sin dependencias de PyTorch ni ficheros pickle, con kernels especificos para sm_120a, grafos CUDA y APIs compatibles con OpenAI, Responses y MCP 2.x. La documentacion incluye un articulo en arXiv (2612.23892) y un PDF de 13 paginas.

## Capacidades

- Generacion de texto y razonamiento complejo en modo extendido: la model card menciona etiquetas think para el bloque de razonamiento previo a la respuesta.
- Resolucion de problemas matematicos de competicion: 93,33 % en AIME 2025 con avg@16.
- Generacion y edicion de codigo: 89,33 % en LiveCodeBench v6 y 82 % en SWE-bench Verified, con un mecanismo de edicion local de prompt reportado a 1.830 tok/s.
- Razonamiento agente con llamadas a herramientas: 92,7 % en BFCL v3 sin fallos de JSON, y soporte declarado de MCP 2.x.
- Recuperacion en contexto largo: 95,0 % en OpenAI-MRCR con ventana de hasta 2 M de tokens.
- Servicio con API compatible con OpenAI (chat completions y Responses) desde el runtime ZeroLattice.
- Decodificacion especulativa mediante el drafter MTP incluido en el repo.
- Capacidades multimodales y de audio: no disponibles (pipeline `text-generation`).
- Idiomas: no disponibles.

## Casos de uso

- Edicion de codigo asistida en un IDE o en un pipeline de CI/CD: el modelo puede recibir un diff o un fichero completo y proponer parches; su 82 % en SWE-bench Verified y la edicion local de prompt a 1.830 tok/s lo hacen apto para revisiones incrementales dentro de un bucle de desarrollo.
- Agentes autonomos con herramientas: el soporte de BFCL v3, tool calling y MCP 2.x permite encadenar llamadas a APIs externas, navegacion y ejecucion de comandos en tareas multi-paso donde el estado del agente debe persistir en contexto largo.
- Analisis de repositorios completos: con 2 M de tokens de ventana caben bases de codigo medianas enteras, de modo que se pueden hacer preguntas cruzadas sobre varios modulos sin trocear el contexto y perder referencias entre ficheros.
- Despliegue on-premise en una sola GPU de consumo: una unica RTX 5090 de 32 GB sirve el modelo con 0 % de offload, lo que evita el coste y la latencia de un nodo multi-GPU y simplifica la operacion en entornos con restricciones de infraestructura.
- Atencion al cliente o asistencia tecnica con historial largo: la ventana de 2 M de tokens y la KV en 2 bits permiten conservar conversaciones extensas y documentacion de producto en memoria sin truncar, aunque no hay datos de idiomas que confirmen castellano.
- Generacion de soluciones matematicas y verificacion simbolica: el 96,3 % en MATH-500 L5 y el 93,33 % en AIME 2025 lo orientan a entornos educativos o de investigacion donde se necesita razonamiento paso a paso con traza explícita.
- Servicio concurrente de baja latencia: las mediciones de concurrencia (882 tok/s agregados en B=4 a 16k, 1.745 tok/s en B=8 idéntico) permiten atender varias peticiones simultaneas en el mismo dispositivo.

## Benchmarks y rendimiento

Los datos siguientes estan tomados de la model card del autor y son reproducibles, segun la propia ficha, a partir de `benchmarks.json` y del dataset EncodexLabs/ZeroLattice-Benchmarks. Las mediciones se hicieron en una RTX 5090 a 420,00 W de serie.

| Benchmark | Protocolo | Resultado ZeroLattice | Comparacion |
|---|---|---|---|
| AIME 2025 | avg@16 (30x16) | 93,33 % (448/480), maj@16 29/30 | No disponible |
| LiveCodeBench v6 | avg@3 oculto (19.611 tests) | 89,33 % | No disponible |
| SWE-bench Verified | post-retry | 41/50 (82,0 %) | llama.cpp: 42/50, p = 1,0000; 1,28x-1,54x mas rapido en tiempo de generacion |
| OpenAI-MRCR | contexto largo | 95,0 % | No disponible |
| BFCL v3 | tool calling | 92,7 % (0 fallos JSON) | No disponible |
| MATH-500 L5 | nivel 5 | 96,3 % | No disponible |
| WikiText-2 PPL | sin calibrar, 16.384 tokens | 6,4512 | llama.cpp: 6,1252 (8.184 tokens, arranque caliente); teacher: 5,5228 |

Rendimiento medido (RTX 5090 a 420,00 W):

| Metrica | ZeroLattice | llama.cpp (8899c49, UD-IQ2_XXS) | MXFP4 nativo (offload PCIe) |
|---|---|---|---|
| Huella de pesos | 26,79 GiB (7 shards; 27,44 GiB con MTP) | Necesita `-c 131072` (4,9 GiB libres) | 58,10 GB con offload |
| Decode B=1 FP8 | 320,43 / 332,90 tok/s (max 335,68) | 202,98 +- 5,42 tok/s | 3,28 tok/s |
| Prefill 2k / 32k | 10.069,7 / 8.669,2 tok/s | 4.952,9 / 4.525,0 tok/s | No disponible |
| Concurrente B=4 @16k / B=8 | 882,01 / 1.745,58 tok/s agregados | No disponible | No disponible |
| Enjambre 100k (B=8/16/32) | 867,58 / 943,11 / 965,66 tok/s agregados | No disponible | No disponible |
| Decode especulativo | 504,64 tok/s novel; 1.830,00 tok/s en edicion | No disponible | No disponible |
| Residencia de contexto | 2.097.152 tokens en 31.421 MiB (30,68 GiB) | `-c 131072` con KV F16 | Offload PCIe |
| Prueba de 25 minutos | 10/10 puertas, 3.382 peticiones, 0 errores, 0 MiB de deriva de VRAM | No disponible | No disponible |

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 26,79 GiB en 7 shards safetensors (27,44 GiB incluyendo el drafter MTP de 0,495 GiB). Con la KV ZL2 en 1.424 B/token, un contexto de 2,0 M de tokens se ajusta en 31.421 MiB (30,68 GiB) con 0 % de offload a host.
- GPU recomendada: una unica RTX 5090 de 32 GB (Blackwell, sm_120a) es el objetivo declarado; el runtime incluye kernels especificos para sm_120a. Para quien no necesite 2 M de contexto, el modelo cuantizado a 2 bits puede ejecutarse en tarjetas de 24 GB o menos con llama.cpp (formato GGUF, cuantizacion UD-IQ2_XXS de referencia), siempre que se reduzca la ventana.
- Cabe en GPU de consumo: si, en una RTX 5090 de 32 GB sin offload. En GPUs de 24 GB el margen es ajustado (27,44 GiB de pesos) y requerira reduccion de contexto o cuantizacion adicional.
- Opciones de despliegue: motor ZeroLattice v1.0.0 (C++20, sin PyTorch, compatible con OpenAI y MCP 2.x); llama.cpp (la model card lo usa como referencia con `UD-IQ2_XXS` y `-c 131072`); el formato safetensors permite conversiones a otros backends, aunque no se documentan en la informacion disponible.
- Latencia y throughput: 320,43 tok/s (motor) y 332,90 tok/s (grafo CUDA) en B=1; prefill de 10.069,7 tok/s en 2k; 882 tok/s agregados con B=4 a 16k y 1.745,58 tok/s en B=8 identico; 504,64 tok/s con decodificacion especulativa novel y 1.830 tok/s en edicion local de prompt.
- Consumo y temperatura: mediciones a 420,00 W de stock y pico de 65,42 C en la prueba de 25 minutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-5-Nano-95B-ZeroLattice-2.18bpw | 95,2 B MoE (A7B activos) | 2,0 M tokens | AIME 2025 93,33 %; SWE-bench Verified 82 %; 320-333 tok/s en RTX 5090 | MITNC-1.0 | Hugging Face, 95 descargas, 1 like |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (modelo base, MXFP4 nativo) | 95,2 B MoE (A7B) | No disponible | WikiText-2 PPL 5,5228 (referencia teacher); en offload PCIe 3,28 tok/s | No detallada en la informacion disponible | Hugging Face (modelo base) |
| Mismo modelo en llama.cpp UD-IQ2_XXS (8899c49) | 95,2 B MoE (A7B) | 131.072 probado | SWE-bench 42/50; AIME-2 PPL 6,1252; 202,98 tok/s decode | No detallada en la informacion disponible | Repositorio de llama.cpp |

No se dispone de datos sobre otros modelos de la misma categoria con los que comparar cifras de benchmark; la model card solo aporta la comparacion directa contra llama.cpp y el modelo base MXFP4.

## Limitaciones y advertencias

- Licencia MITNC-1.0: no es una licencia permisiva estandar; el enlace apunta al LICENSE del repositorio de ZeroLattice y sus terminos deben revisarse antes de cualquier uso comercial.
- La cuantizacion a 2,18 bpw degrada la perplejidad respecto al modelo base: 6,4512 frente a 5,5228 del teacher en WikiText-2 (aunque sin calibrar), por lo que la perdida de calidad no es nula.
- El recuento de parametros (95,2 B) no esta verificado; no conviene inferir VRAM o tamano de pesos a partir de el, sino del tamano real del repositorio (29,3 GB).
- El modelo es una vista previa del modelo base (NemoChonk-Nano-95B-A7B-Preview); la model card no documenta el numero de idiomas soportados, de modo que no hay garantia sobre calidad en castellano u otros idiomas.
- Las cifras de benchmark proceden del propio autor y de su motor; las mediciones de rendimiento dependen de kernels sm_120a y del formato `.zlbin`, por lo que no son directamente transferibles a otros backends como vLLM o TGI.
- La metrica de 2.235,13 tok/s citada en el apendice C es un techo de verificacion, no rendimiento end-to-end, y la ficha advierte explicitamente de ello.
- Riesgo de alucinacion: no evaluado de forma especifica en la informacion disponible, aunque se trata de un modelo generativo con modo de razonamiento extenso.
- La KV cache en 2 bits (1.424 B/token) es una fuente potencial de perdida de precision en contextos largos; la prueba de deriva de VRAM no equivale a una evaluacion de fidelidad semantica en 2 M de tokens.
- La ventana de 2 M de tokens solo esta documentada con el motor ZeroLattice; en llama.cpp la prueba de referencia llega a 131.072 tokens con KV F16.
- El modelo convive con el ecosistema Mistral; el tag `mistral-5-nano` sugiere alineacion con la familia comercial, pero no hay informacion sobre servicios alojados equivalentes en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/EncodexLabs/Mistral-5-Nano-95B-ZeroLattice-2.18bpw
- Motor ZeroLattice (GitHub): https://github.com/EncodexLabs/ZeroLattice
- Articulo arXiv: https://arxiv.org/abs/2612.23892
- PDF del articulo: https://github.com/EncodexLabs/ZeroLattice/blob/main/paper/ZeroLattice_Paper.pdf
- Version HTML del articulo: https://github.com/EncodexLabs/ZeroLattice/blob/main/paper/index.html
- Kernels Blackwell: https://github.com/EncodexLabs/zerolattice_test_kernels
- Dataset de benchmarks: https://huggingface.co/datasets/EncodexLabs/ZeroLattice-Benchmarks
- Licencia: https://github.com/EncodexLabs/ZeroLattice/blob/main/LICENSE
- Ficheros de la model card: `llms.txt`, `benchmarks.json`, `RELEASE_MANIFEST.json` en el repositorio de Hugging Face del modelo
