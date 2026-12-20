# LuminaryAnalytics/Kimi-K3.1-Pro-E8G2-GGUF

## Resumen

Kimi-K3.1-Pro-E8G2-GGUF es una cuantizacion extrema de 2 bits del modelo Moonshot AI Kimi-K3.1-Pro, un transformer Mixture-of-Experts (MoE) de 2,78 billones de parametros totales con 104,4B de parametros activos por token, 93 capas y 896 expertos enrutados por capa. El autor de la cuantizacion es LuminaryAnalytics, que aplica su propio formato E8G2 (GGML_TYPE_E8G2, 2,0625 bits por peso mediante un codebook esferico de 4 KB en FP16 y transformada RHT-256 en registros warp) para reducir el peso de 5,45 TB en BF16 a 727,3 GB repartidos en 16 ficheros GGUF de hasta 47,3 GB.

El objetivo declarado es hacer viable la inferencia de un modelo de 2,8T en una unica GPU consumer de 32 GB (RTX 5090) manteniendo el backbone de 93 capas residente en VRAM (25,33 GB) y descargando los expertos enrutados a RAM/NVMe. La arquitectura subyacente combina 69 capas de atencion lineal Kimi Delta Attention (KDA) y 24 capas de Gated DeepSeek Sparse Attention (Gated DSA), con residuales de atencion entre capas y expertos con compuerta SiTU. Es relevante ahora porque demuestra que la cuantizacion hibrida selectiva (precision alta en routers, proyecciones de atencion y estados recurrentes; 2 bits solo en expertos) permite ejecutar modelos frontier en hardware de escritorio, aunque con latencias de segundos por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 69 capas KDA (atencion lineal) + 24 capas Gated DSA (atencion dispersa completa), 93 capas totales, 896 expertos enrutados por capa |
| Parametros totales | 2.779.661.661.792 (2,78T; 2,8T incluyendo MoonViT) |
| Parametros activos | 104,4B por token (k=16) o 80,0B con k=8 adaptativo |
| Longitud de contexto | no disponible (la model card menciona KV de 4K en las pruebas, pero no la ventana maxima oficial) |
| Tipos de cuantizacion | E8G2 (GGML_TYPE_E8G2, 2,0625 bpw) en expertos enrutados; layout hibrido `5090-hq` con Q8_0, F16, F32 y Q4_0 en backbone |
| Idiomas soportados | en, zh |
| Licencia | modified-mit (licencia del modelo base: other / modified-mit) |
| Formato de pesos | GGUF (16 splits, <= 47,3 GB cada uno) |

## Arquitectura y entrenamiento

El modelo base Kimi-K3.1-Pro es un MoE de 93 capas con dos mecanismos de atencion distintos: 69 capas usan Kimi Delta Attention (KDA), una atencion lineal recurrente con proyecciones de decaimiento y beta, y 24 capas usan Gated DeepSeek Sparse Attention (Gated DSA), atencion completa con indexado disperso top-2048 y proyecciones MLA. Los expertos usan activacion SiTU con compuerta y hay residuales de atencion fusionados entre capas. En cada token se activan k=16 de los 896 expertos enrutados por capa (o k=8 en modo adaptativo).

La cuantizacion E8G2 de LuminaryAnalytics es un cuantizador vectorial de ancho fijo a 2,0625 bpw que usa un codebook esferico universal de 8 dimensiones en FP16 (4 KB) mas una transformada RHT-256 en registros warp. El layout `5090-hq` mantiene en alta precision todo lo critico para el enrutamiento y la recurrencia: `lm_head` en Q8_0, routers, conv1d de KDA, `indexer_proj` de DSA, RMSNorms, sesgos y residuales en F32, proyecciones MLA de DSA en Q8_0/F16, proyecciones de decaimiento de KDA en F16, y embeddings, FFN denso de la capa 0, `routed_up`/`routed_down` latentes y `shared_experts` en Q4_0. Solo los 2,723T de parametros de expertos enrutados (92 x 896 x 3 proyecciones) se comprimen a E8G2. La model card no proporciona detalles sobre los datos de entrenamiento, el numero de tokens vistos ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento matematico multi-paso (la model card muestra un ejemplo verificado resolviendo una ecuacion lineal y evaluando un polinomio).
- Generacion de codigo Python, incluyendo algoritmos con complejidad optima (ejemplo verificado: `merge_intervals` en O(n log n)).
- Q&A factual y de geografia.
- Soporte de modo de razonamiento adaptativo: el numero de expertos activos por token puede reducirse de k=16 a k=8 para acelerar la inferencia a costa de capacidad.
- Capacidad multimodal en el modelo base (torre de vision MoonViT-V2 y `mm_projector`), pero esta cuantizacion GGUF de texto omite esos shards; habria que exportarlos aparte como `mmproj`.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible explicitamente; la arquitectura KDA/DSA y el modo de razonamiento adaptativo lo hacen plausible, pero no hay confirmacion en la model card.

## Casos de uso

- Inferencia local de un modelo frontier en una unica RTX 5090: el layout `5090-hq` mantiene el backbone en 25,33 GB de VRAM y descarga los expertos a RAM/NVMe, permitiendo ejecutar un 2,8T en un equipo de escritorio con 32 GB de VRAM y 96 GiB de RAM. Adecuado para investigacion y prototipado sin acceso a clusters.
- Evaluacion de tecnicas de cuantizacion extrema: el repo incluye scripts de transcodificacion (34 s de computo GPU para 2,723T de expertos, paridad FP32 del 100%) y permite comparar k=16 frente a k=8 en tareas reales, util para investigacion en compresion de modelos.
- Generacion de codigo asistida en entornos air-gapped: con el `llama-server` compatible con OpenAI que exponen el script de build y el Dockerfile, se puede desplegar un asistente de programacion local sin salida a internet, aunque con latencias de ~7-14 s por token en RTX 5090.
- Razonamiento matematico y algebraico de varios pasos: el modelo resuelve cadenas de pasos (ecuaciones, evaluacion de polinomios) con salida verificada; util como asistente de estudio o para generar problemas resueltos.
- Experimentos de atencion hibrida (KDA + DSA): al preservar en alta precision las proyecciones de atencion y los estados recurrentes, el GGUF sirve para estudiar el comportamiento de atencion lineal y dispersa en modelos de gran escala.
- Servidor compatible con OpenAI para integracion en pipelines: el `llama-server` expuesto permite sustituir endpoints de API en pruebas de integracion y evaluacion de prompts sin coste de nube.
- Benchmarking de almacenamiento y memoria: el modelo ejerce presion intensa de ancho de banda (12,53 GB/token de I/O en k=16, 6,26 GB/token en k=8), por lo que es un caso de prueba realista para medir NVMe, `io_uring` y jerarquias de cache (GeoTier).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta evaluaciones cualitativas en vivo y metricas de rendimiento de inferencia:

| Metrica | RTX 5090 (32 GB) | RTX PRO 6000 (96 GB) |
|---|---|---|
| VRAM usada | 27,54-27,81 GiB / 32,61 GiB | no disponible |
| Decode pico | 9,811 tok/s (8,253 warm, 7,774 agg 6 turnos) | 19,714 tok/s pico (19,450 warm) |
| Decode balanceado | no disponible | 14,451 tok/s |
| I/O NVMe por token | no disponible | 1,056 GiB/tok |
| Prefill (tarea geografia) | 29,20 s/tok | no disponible |
| Decode (tarea geografia) | 12,36 s/tok | no disponible |
| Decode Python k=8 adaptativo | 7,03 s/tok (prefill 11,06 s/tok) | no disponible |

Nota: las cifras de la RTX 5090 se midieron sobre MooseFS en la nube; la model card indica que el almacenamiento local NVMe alcanza 9,811 tok/s. Las cifras de 687 tok/s (OLMoE-1B-7B) y 173,7 tok/s (Qwen3-30B-A3B) que aparecen en la model card corresponden a otros modelos, no a Kimi.

## Requisitos de hardware

- VRAM: 27,54-27,81 GiB para el backbone de 93 capas mas KV de 4K, estado recurrente KDA y CUDA graphs; ~5 GiB libres en una GPU de 32 GB.
- RAM: 96 GiB recomendados para los expertos descargados (701,96 GB en disco).
- Almacenamiento: 727,3 GB (678 GiB) en 16 ficheros GGUF; se recomienda NVMe local (la model card reporta 9,811 tok/s peak sobre NVMe frente a cifras menores sobre MooseFS).
- GPU recomendadas: RTX 5090 (32 GB, verificada en vivo), RTX PRO 6000 Blackwell (96 GB, verificada en vivo). No hay datos para A100/H100.
- Cabe en GPU consumer: si, en RTX 5090 con `-ngl 99 -ot "\.ffn_.*_exps\.=CPU"`.
- Despliegue: `llama.cpp` con soporte E8G2 (script `build_llama_cpp_e8g2.sh` o `Dockerfile` incluidos, que exponen `llama-server` compatible con OpenAI). Hasta que el tipo 44 se fusione upstream, no hay soporte nativo en Ollama, LM Studio, Jan ni KoboldCpp.
- Latencia y throughput: 7-14 s/token en RTX 5090 segun tarea y k activo; 14-20 tok/s en RTX PRO 6000.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kimi-K3.1-Pro-E8G2 (esta ficha) | 2,78T / 104,4B (k=16) o 80B (k=8) | no disponible | modified-mit | GGUF en HF, 727,3 GB |
| Kimi-K3.1-Pro (BF16) | 2,78T / 104,4B | no disponible | modified-mit | pesos completos, 5,45 TB |
| Kimi-K3.1-Pro (MXFP4) | 2,78T / 104,4B | no disponible | modified-mit | 1,56 TB |

No se dispone de datos de rendimiento de estos modelos en la informacion proporcionada para comparar calidad; la unica comparativa cuantitativa disponible es de tamano (7,49x de compresion frente a BF16, 2,15x frente a MXFP4) y de rendimiento de inferencia en las GPUs verificadas.

## Limitaciones y advertencias

- Requiere un fork o build especifico de `llama.cpp` con `GGML_TYPE_E8G2` (tipo 44); no funciona en versiones estandar hasta que se fusione upstream.
- La cuantizacion a 2 bits en expertos puede degradar la calidad frente al modelo base; la model card no aporta evaluaciones de calidad estandar (MMLU, HumanEval, GSM8K) que lo cuantifiquen.
- La torre de vision MoonViT-V2 y el `mm_projector` no estan incluidos en este GGUF de texto; las capacidades multimodales del modelo base no estan disponibles directamente.
- Idiomas limitados a ingles y chino; no hay soporte declarado de castellano.
- Latencia muy alta por token (segundos) en RTX 5090; no apta para aplicaciones interactivas en tiempo real en hardware consumer.
- Requiere ~727 GB de disco y 96 GiB de RAM, ademas de una GPU de 32 GB o mas.
- Licencia modified-mit con restricciones heredadas del modelo base; revisar el LICENSE de `moonshotai/Kimi-K3.1-Pro` antes de uso comercial.
- Riesgo de alucinacion no cuantificado en la informacion disponible; la model card solo muestra ejemplos verificados puntuales.
- Sesgos conocidos: no disponibles.
- Las cifras de rendimiento de la RTX 5090 provienen de pruebas sobre MooseFS en la nube; el rendimiento en NVMe local puede diferir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LuminaryAnalytics/Kimi-K3.1-Pro-E8G2-GGUF
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Licencia del modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/LICENSE
- Codigo y kernels GeoTier-E8G2: https://github.com/Luminary-Analytics/GeoTier-E8G2
