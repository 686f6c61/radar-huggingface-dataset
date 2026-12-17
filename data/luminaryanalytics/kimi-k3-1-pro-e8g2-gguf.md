# LuminaryAnalytics/Kimi-K3.1-Pro-E8G2-GGUF

## Resumen
Kimi-K3.1-Pro-E8G2-GGUF es una cuantizacion agresiva a 2 bits del modelo Moonshot Kimi-K3.1-Pro (2,78 billones de parametros totales, 104,4B activos por token, arquitectura MoE con 93 capas y 896 expertos enrutados por capa), publicada por LuminaryAnalytics. El objetivo es hacer viable la inferencia de un modelo de escala trillonaria en una unica GPU de consumo: los pesos comprimidos ocupan 727,3 GB (678 GiB) repartidos en 16 ficheros GGUF, con el backbone de 93 capas residente en unos 27,5 GiB de los 32,6 GiB de una RTX 5090 y los expertos enrutados descargados a disco o RAM.

La relevancia tecnica esta en el formato E8G2 (`GGML_TYPE_E8G2`, 2,0625 bits por peso), un cuantizador vectorial de ancho fijo con codebook esferico 8D FP16 de 4 KB y transformada RHT-256 en registros warp, junto con un layout hibrido de precision que preserva en F32/F16/Q8_0 los tensores criticos de enrutamiento, las proyecciones de atencion dispersa Gated DSA y las recurrencias de Kimi Delta Attention (KDA). El modelo solo soporta ingles y chino, y su licencia es "modified-mit" heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 93 capas, 69 de Kimi Delta Attention (KDA, atencion lineal) y 24 de Gated DeepSeek Sparse Attention (Gated DSA, atencion completa), mas expertos con compuerta SiTU y residuales de atencion entre capas |
| Parametros totales | 2,78T en texto (2,8T con MoonViT multimodal) |
| Parametros activos | 104,4B por token con k=16; 80,0B con k=8 adaptativo |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card menciona KV cache de 4K en las mediciones de VRAM) |
| Tipos de cuantizacion | E8G2 (2,0625 bpw, formato propio GGML_TYPE_E8G2, type=44) para expertos enrutados y proyecciones grandes; Q8_0, Q4_0, F16 y F32 en el backbone segun criticidad |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Modified MIT (heredada de moonshotai/Kimi-K3.1-Pro) |
| Formato de pesos | GGUF, 16 ficheros divididos de <= 47,3 GB (727,3 GB totales) |

## Arquitectura y entrenamiento
El modelo base Kimi-K3.1-Pro combina dos mecanismos de atencion en un backbone de 93 capas: 69 capas KDA de atencion lineal recurrente y 24 capas Gated DSA de atencion completa con indexado disperso top-2048. La capa MoE usa 896 expertos enrutados por capa con activacion top-k (k=16 por defecto, k=8 en modo adaptativo) y expertos compartidos siempre activos. El cuantizador E8G2 aplica un codebook esferico 8D FP16 unico de 4 KB con transformada RHT-256, logrando 2,0625 bits por peso con paridad FP32 verificada al 100% en la transcodificacion de los 2,723T de parametros de expertos (34 segundos de computo GPU, 0,37 s/capa).

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni si se emplearon tecnicas de RLHF o DPO en el modelo base. La cuantizacion E8G2 se aplica de forma selectiva: los routers MoE, convoluciones KDA, proyecciones del indexador DSA, RMSNorms, sesgos y residuales de atencion se mantienen en F32; las proyecciones MLA de Gated DSA en Q8_0/F16; las recurrencias decay/beta de KDA en F16; embeddings y FFN denso de capa 0 en Q4_0; y solo las proyecciones grandes KDA/DSA y los expertos enrutados usan E8G2.

## Capacidades
- Generacion de texto autoregresiva con razonamiento multi-paso (se muestra una evaluacion de algebra encadenada con acierto del resultado).
- Generacion de codigo: en las evaluaciones en vivo produce una implementacion Python `O(n log n)` correcta de `merge_intervals`, con version adaptativa k=8 completa y sin errores.
- Razonamiento matematico de varios pasos (ejemplo verificado: resolver `3x+7=28` y evaluar `x^2-5x+1`).
- Conocimiento factual multilingue limitado a en y zh (ejemplo verificado de geografia).
- Enrutamiento MoE adaptativo: el numero de expertos activos por token puede reducirse de k=16 a k=8, con un multiplicador de velocidad de 2,49x en prefill y 2,08x en decode.
- Capacidad multimodal MoonViT-V2 presente en el modelo base, pero omitida en este GGUF de texto (puede exportarse aparte como mmproj).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no documentado explicitamente en la model card.

## Casos de uso
- Inferencia local de un modelo de escala trillonaria en una unica RTX 5090: con el backbone de 93 capas residente en 27,5 GiB de VRAM y los expertos enrutados en NVMe, se puede ejecutar el modelo completo en un equipo de escritorio sin cluster, a cambio de throughput bajo (estimado en 1,0-2,2 tok/s sin cache en NVMe Gen5).
- Generacion asistida de codigo en entornos con requisitos de privacidad: el modelo produce soluciones Python correctas y verificadas en las pruebas en vivo, lo que permite usarlo como asistente de programacion en estaciones de trabajo aisladas sin conexion a la nube.
- Razonamiento matematico y resolucion de problemas paso a paso: las evaluaciones muestran cadenas de razonamiento algebraico correctas, util en tutoria automatizada o generacion de explicaciones tecnicas.
- Servidor compatible con OpenAI en infraestructura propia: el repositorio incluye un script de compilacion de llama.cpp y un Dockerfile que exponen `llama-server` con API compatible con OpenAI, lo que permite integrarlo en pipelines existentes sin adaptar clientes.
- Evaluacion e investigacion de cuantizacion extrema: el layout hibrido de precision (F32 en routers y recurrencias, E8G2 solo en expertos) sirve como referencia reproducible para estudiar el impacto de la cuantizacion 2-bit en modelos MoE con atencion hibrida.
- Procesamiento por lotes de documentos en ingles y chino: con 104,4B parametros activos por token y contexto largo (no especificado), es adecuado para tareas de resumen y extraccion en entornos con almacenamiento de alta velocidad y RAM abundante (512-768 GB DDR5 recomendados).
- Despliegue en estaciones de trabajo con 512-768 GB DDR5 y una RTX 5090: en este escenario el cuello de botella pasa a ser el ancho de banda de memoria DDR5, permitiendo varios tokens por segundo con streaming AVX2/AMX.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye evaluaciones en vivo en una RTX 5090 de 32 GB con almacenamiento en red MooseFS (~0,85 GB/s):

| Tarea en vivo (2,8T) | k activo | I/O de expertos activos | VRAM 5090 | Prefill | Decode |
|---|---|---|---|---|---|
| Q&A geografia factual | 16/896 | 12,53 GB/tok | 27,54 GiB | 29,20 s/tok | 12,36 s/tok |
| Python `merge_intervals` | 16/896 | 12,53 GB/tok | 27,54 GiB | 27,54 s/tok | 14,62 s/tok |
| Python `merge_intervals` (k=8 adaptativo) | 8/896 | 6,26 GB/tok | 27,54 GiB | 11,06 s/tok | 7,03 s/tok |
| Algebra multi-paso | 16/896 | 12,53 GB/tok | 27,54 GiB | 18,36 s/tok | 12,46 s/tok |

El propio autor advierte que estas latencias estan dominadas por el ancho de banda del almacenamiento en red (10,5 GB / 0,85 GB/s = 12,35 s/tok frente a 12,36 s/tok medidos) y que el computo GPU/AVX2 supone menos del 1% del tiempo por paso. En hardware local con NVMe PCIe Gen5 (10-14 GB/s) y 128 GB de RAM se estiman 1,0-2,2 tok/s sin cache.

## Requisitos de hardware
- VRAM: 27,54-27,81 GiB de 32,61 GiB en una RTX 5090 para el backbone de 93 capas, KV cache de 4K, estado recurrente KDA y CUDA graphs, con unos 5 GiB libres.
- Almacenamiento: 727,3 GB (678 GiB) en 16 ficheros GGUF de hasta 47,3 GB; se recomienda NVMe PCIe Gen5 para los expertos descargados.
- RAM: 128 GB para el escenario minimo con NVMe Gen5; 512-768 GB DDR5 para el escenario de estacion de trabajo con streaming completo por RAM.
- GPU recomendadas: NVIDIA RTX 5090 (32 GB) verificada en vivo; no hay datos de otras GPU. El modelo no cabe en GPU de consumo de 24 GB o menos.
- Opciones de despliegue: llama.cpp con el parche E8G2 (script `build_llama_cpp_e8g2.sh` o `Dockerfile` incluidos en el repositorio), exponiendo `llama-server` con API compatible con OpenAI. La integracion upstream en ggml-org/llama.cpp esta pendiente; hasta entonces no hay soporte nativo en Ollama, LM Studio, Jan ni KoboldCpp.
- Flags de referencia verificadas: `-ngl 99 -ot "\.ffn_.*_exps\.=CPU" -t 14 --temp 0`.
- Latencia y throughput: 12,36 s/tok en decode con almacenamiento en red; 1,0-2,2 tok/s estimados en NVMe local sin cache; se espera un multiplicador de 3-5x al integrar el drafter especulativo Kimi-K3.1-Pro-DSpark (4,96 GB, 7 tokens), todavia no integrado en llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato y disponibilidad |
|---|---|---|---|---|
| Kimi-K3.1-Pro-E8G2-GGUF (este) | 2,78T / 104,4B (k=16) o 80,0B (k=8) | No disponible | Modified MIT | GGUF E8G2, 727,3 GB, 16 splits; requiere llama.cpp parcheado |
| Kimi-K3.1-Pro nativo BF16 | 2,78T / 104,4B | No disponible | Modified MIT | BF16, 5,45 TB; inferencia en cluster multi-GPU |
| Kimi-K3.1-Pro nativo MXFP4 | 2,78T / 104,4B | No disponible | Modified MIT | MXFP4, 1,56 TB; 3,49x de compresion frente a BF16 |
| Kimi-K3.1-Pro-E8G2 (variante k=8 adaptativa) | 2,78T / 80,0B | No disponible | Modified MIT | Mismo repositorio; 6,26 GB/tok de I/O de expertos y 2,08-2,49x mas rapido |

La ventaja de esta cuantizacion es la huella en disco (7,49x de compresion frente a BF16 y 2,15x frente a MXFP4) y la posibilidad de ejecucion en una sola GPU de 32 GB, a costa de un throughput muy inferior al de las versiones nativas y de requerir un build especifico de llama.cpp.

## Limitaciones y advertencias
- El tipo `GGML_TYPE_E8G2` (type=44) no esta integrado upstream en llama.cpp; sin el script de compilacion o el Dockerfile incluidos, el modelo no carga en las herramientas habituales (Ollama, LM Studio, Jan, KoboldCpp).
- El throughput en el escenario verificado es de ~12 s/tok en decode, dominado por el ancho de banda de almacenamiento; no es apto para aplicaciones interactivas en tiempo real salvo con NVMe Gen5 o RAM abundante.
- La cuantizacion a 2,0625 bpw en los expertos enrutados puede degradar la calidad frente a BF16 o MXFP4; no se han publicado benchmarks que cuantifiquen esa perdida.
- Solo soporta ingles y chino; no hay datos de rendimiento en castellano.
- La longitud de contexto no esta especificada en la informacion disponible; las mediciones usan KV cache de 4K.
- La licencia "modified-mit" puede incluir restricciones adicionales de uso comercial; debe revisarse el fichero LICENSE del modelo base antes de desplegarlo en produccion.
- El modelo es de texto: la torre de vision MoonViT-V2 y el mm_projector (0,80 GB) se omiten en este GGUF y deben exportarse por separado como mmproj.
- Riesgo de alucinacion y sesgos: no hay informacion publicada en la model card; al tratarse de un modelo base sin datos de alineacion documentados, deben aplicarse las precauciones habituales en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no existe validacion de la comunidad ni soporte garantizado por parte del autor.
- El modelo base es de diciembre de 2026 segun los metadatos; la informacion sobre su entrenamiento y evaluaciones es escasa.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/LuminaryAnalytics/Kimi-K3.1-Pro-E8G2-GGUF
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Licencia del modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/LICENSE
- llama.cpp (upstream, pendiente de soporte E8G2): https://github.com/ggml-org/llama.cpp
