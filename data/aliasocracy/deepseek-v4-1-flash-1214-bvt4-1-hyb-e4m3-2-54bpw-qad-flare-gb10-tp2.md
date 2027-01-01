# aliasocracy/DeepSeek-V4.1-Flash-1214-BVT4.1-HYB-E4M3-2.54bpw-QAD-FLARE-GB10-TP2

## Resumen

DeepSeek-V4.1-Flash-1214-BVT4.1-HYB-E4M3-2.54bpw-QAD-FLARE-GB10-TP2 es un paquete de pesos cuantizados y runtime específico para dos NVIDIA DGX Spark (SoC GB10, arquitectura sm_121), publicado por el usuario aliasocracy sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 y sobre la conversión de local-inference-lab. No es un modelo entrenado desde cero: es una distribución de inferencia optimizada que aplica la receta de cuantización BVT v4.1 con formato HYB-E4M3 a 2,54 bits por peso (bpw) y QAD (quantization-aware distillation, QAD v2.2 con pérdida Symmetric-KL) sobre un backbone MoE de 543,6 mil millones de parámetros totales.

El problema que resuelve es el despliegue de un modelo multimodal de más de medio billón de parámetros en hardware de escritorio de NVIDIA: el repositorio almacena 373,0 GiB y fija un consumo de 93,80 GiB por rango (93,20 GiB en GPU y 0,61 GiB en host mapeado), lo que permite ejecutarlo en dos DGX Spark con tensor parallelism 2 sobre RoCEv2 de 200 GbE sin depender de un clúster de centro de datos. Incluye correcciones específicas para sm_121 (fuga de caché L2 persistente, guardas de layout híbrido dec_n8) y desbloquea los 48 SM completos del GB10.

Es relevante ahora porque demuestra que un MoE de este tamaño puede servirse con 32 peticiones concurrentes, 1.048.576 tokens de contexto y decodificación especulativa MTP-7 en hardware de gama de escritorio profesional, con cuantización sub-3 bits y sin degradación declarada de precisión respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, layout híbrido hyb_n32k64, hash_msb_d2, LUT P1_8K_D2) con MLA, cabezal borrador MTP-7 (MXFP4) y cabeza Markov FP8 |
| Parametros totales | 543,6 mil millones (543.6B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (chunk de prefill de 8.192 tokens) |
| Tipos de cuantizacion | HYB-E4M3 a 2,54 bpw (BVT v4.1) con QAD v2.2 Symmetric-KL; expertos borrador MTP-7 en MXFP4; pesos MLA en bf16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (payloads firmados con Ed25519 en la rama `gb10`, 373,0 GiB) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos de 40 capas y 543,6B de parámetros totales, con atención multi-cabeza latente (MLA) en bf16 y un layout híbrido de expertos denominado hyb_n32k64, con hash_msb_d2 y una tabla de búsqueda P1_8K_D2. El paquete añade decodificación especulativa DSpark-7 (MTP-7) con anchos adaptativos de 1 a 8, capacidad de tokens especulativos de 128, presupuesto de grafo de 64, cabeza borrador en MXFP8 y cabeza Markov en FP8, además de muestreo paralelo por vocabulario.

La cuantización procede de la receta BVT v4.1 de Derek Yates (Eidonix) con EidoCal-PTQ, el banco MoE HYB-E4M3 ponderado en cascada de Martin Vit a 2,54 bpw, y QAD v2.2 Symmetric-KL con proporción 0,55 hacia delante / 0,45 inversa y compress_kv_grad. El runtime Hyperflare v1.0 (gb10-tp2-202701010430) incluye los parches de SM120/SM121 de flashinfer, la corrección de corrupción de layout híbrido dec_n8 de Peter Charles Seelman (Aspect5), las optimizaciones hyb_n32k64 de pocas filas, y el arreglo de fuga de caché L2 persistente del GB10 mediante CU_LIMIT_PERSISTING_L2_CACHE_SIZE. No se documenta el proceso de entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF o DPO) en la información disponible.

## Capacidades

- Generación de texto y razonamiento dentro de una ventana de contexto de 1.048.576 tokens.
- Capacidad multimodal: el paquete declara OCR de visión en cuatro vías con 1.210 ms de latencia.
- Decodificación especulativa MTP-7 (DSpark-7) con anchos adaptativos 1..8, más modo No-MTP determinista (dec_n16).
- Concurrencia de hasta 32 peticiones simultáneas con caché KV en VRAM (16,38M tokens en modo MTP-7 y 19,05M en modo No-MTP).
- Despliegue con tensor parallelism TP=2 entre dos nodos GB10 sobre RoCEv2 directo (un solo disparo, sin anillo RoCE).
- Compatibilidad directa con stock flare v0.8.0+ (ABI v6), incluida carga de grafo de 1,3 s y arranque en caliente de 26,7 s.
- Soporte de llamada a herramientas y agentes: no disponible en la información proporcionada.
- Capacidades de audio: no disponible.
- Idiomas soportados: no disponible.

## Casos de uso

- Servicio de contexto largo en dos DGX Spark: con 1.048.576 tokens de contexto y 16,38M tokens de caché KV en VRAM, el modelo puede atender análisis de documentos extensos (contratos, expedientes, código fuente completo) sin truncado, algo inviable en modelos de tamaño equivalente no cuantizados.
- Atención al cliente automatizada multi-turno: los 32 slots de concurrencia y el modo No-MTP determinista permiten sesiones paralelas estables con latencia baja (71,4 / 73,0 tok/s a C=1 en modo MTP-7 y 33,7 tok/s en No-MTP), reduciendo coste frente a instancias en la nube.
- Procesamiento documental con visión (OCR): la capacidad de OCR en cuatro vías a 1.210 ms permite digitalizar y extraer texto de formularios o facturas en un flujo batch local sin enviar datos fuera de la organización.
- Inferencia en entornos con requisitos de soberanía del dato: al ejecutarse íntegramente sobre dos nodos locales con licencia MIT, encaja en despliegues on-premise de administraciones o sectores regulados que no pueden usar API externas.
- Evaluación de cuantización sub-3 bits: el paquete sirve como referencia reproducible (firmas Ed25519, versión de núcleo, ABI) para investigadores que comparan HYB-E4M3 a 2,54 bpw frente al modelo base en tareas de needles exactos (6/6 exact needles PASS) y coherencia generativa.
- Prellenado masivo de corpus: con 6.264 tok/s en prellenado en frío (347K tokens en 56,6 s) y chunk de 8.192 tokens, es adecuado para indexar o resumir lotes grandes de documentación una vez cargada la caché de prefijo.
- Integración en pipelines de desarrollo: la compatibilidad con flare v0.8.0+ permite desplegar el modelo como servicio de generación de código y revisión técnica en un clúster de dos Sparks, con 190 TFLOPS FP8 de techo de cómputo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay datos de MMLU, HumanEval, GSM8K ni similares).

Rendimiento medido del runtime declarado por el autor:

| Metrica | Valor |
|---|---|
| Decodificación agregada C=32 | 306,9 tok/s (312,6 post-TTFT, temp=1.0) |
| Decodificación C=1 (media) | 71,4 / 73,0 tok/s (Count 118,7 / 127,5) |
| Decodificación determinista No-MTP (dec_n16) | 33,7 tok/s |
| Prellenado en frío | 6.264 tok/s (347K tokens en 56,6 s) |
| OCR de visión en cuatro vías | 1.210 ms |
| Uso de GPU | 96,7%–99,1% ocupada |
| Spills de registros | 0 B |
| Ancho de banda LPDDR5X | 225–258 GB/s |
| Techo FP8 | 190 TFLOPS |
| RoCE 200 GbE | 20–22 GB/s |
| Caché KV en VRAM | 16,38M tokens (MTP-7), 19,05M tokens (No-MTP) |
| Needles exactos | 6/6 PASS |

## Requisitos de hardware

- VRAM: 93,20 GiB por rango en GPU (más 0,61 GiB mapeados en host); 97,68 GiB cargados en modo MTP-7 y 95,59 GiB en modo No-MTP. El paquete fija 93,80 GiB por rango y está dimensionado para Ubuntu Desktop estándar en DGX Spark.
- GPU objetivo: dos NVIDIA DGX Spark con GB10 (arquitectura sm_121, 48 SM completos). El repositorio no declara soporte para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no disponible; el runtime Hyperflare y los kernels hyb_n32k64/dec_w2 están especializados para sm_121.
- Opciones de despliegue: motor flare v0.8.0+ (ABI v6) con Hyperflare; el despliegue es TP=2 entre dos nodos, con RoCEv2 directo de 200 GbE mediante ConnectX-7 y la opción `--roce-ring` desactivada. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Flags obligatorias o recomendadas: `--max-concurrency 32 --kv-cache-limit memory --embedding-table-storage disk` para habilitar los 32 slots y la caché KV completa en VRAM; si se activa la caché de prefijo en host o disco (`--prefix-cache-memory` o `--prefix-cache-disk`), es necesario `--lossless-kv-compression cpu` (o `off`), ya que `gpu` rechaza el arranque en GB10 de 48 SM porque el códec GPU usa un Green Context de 8 SM.
- Latencia y throughput: arranque en caliente de 26,7 s en No-MTP, carga de grafo de 1,3 s con 173 grafos por rango y 4.478 kernels; throughput según la tabla de benchmarks y rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (DeepSeek-V4.1-Flash-1214 GB10 TP2, 2,54 bpw) | 543,6B totales | 1.048.576 tokens | C=1 71,4–73,0 tok/s; C=32 306,9 tok/s; 6.264 tok/s prellenado | MIT | Hugging Face, rama `gb10`, 373,0 GiB |
| DeepSeek-V4.1-Flash-1214 (modelo base) | 543,6B totales | 1.048.576 tokens | no disponible | no disponible | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| DeepSeek-V4.1-Flash-1214-BVT4.1-HYB-E4M3-2.54bpw-QAD-FLARE (local-inference-lab) | 543,6B totales | 1.048.576 tokens | no disponible | no disponible | Hugging Face |

No se dispone de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un paquete de inferencia y no un modelo nuevo: cualquier sesgo o limitación del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 se hereda íntegramente, y la información disponible no detalla sesgos conocidos.
- Riesgo de alucinación: no evaluado en la información proporcionada; la cuantización a 2,54 bpw puede introducir degradación adicional no medida con benchmarks estándar.
- El descriptor de idiomas está vacío en la metadata y la model card no los enumera; no se puede confirmar el soporte multilingüe fuera de lo que ofrezca el modelo base.
- La licencia MIT se declara sobre el paquete, pero el modelo base y la conversión de local-inference-lab tienen sus propias condiciones; conviene verificarlas antes de un uso comercial.
- El despliegue está acoplado a hardware concreto: dos DGX Spark con GB10/sm_121 y red ConnectX-7 RoCEv2; no hay garantía de funcionamiento en otras GPUs ni motores de inferencia.
- Restricciones de runtime: no usar `--roce-ring`; `--lossless-kv-compression gpu` falla al arrancar con 48 SM habilitados, por lo que mantener caché de prefijo en host o disco exige compresión cpu u off.
- Al tratarse de una conversión firmada por un tercero (aliasocracy) con 0 descargas y 0 likes en el momento de la ficha, la reproducibilidad y el mantenimiento del repositorio no están contrastados por la comunidad.
- El repositorio exige 373,0 GiB de almacenamiento en la rama `gb10` y 93,80 GiB por rango en ejecución, lo que deja poco margen de memoria en configuraciones de escritorio con otros servicios activos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aliasocracy/DeepSeek-V4.1-Flash-1214-BVT4.1-HYB-E4M3-2.54bpw-QAD-FLARE-GB10-TP2
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Conversión previa (local-inference-lab): https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1214-BVT4.1-HYB-E4M3-2.54bpw-QAD-FLARE
- Referencias técnicas citadas en la model card (no verificadas): `NVIDIA/hyperflare-inference@main` (commit 457614a19), `flashinfer#1006` (commit ead25199f), `recipes#939` (commit d4479b20), `flare v0.8.0+`
