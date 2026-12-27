# ciruai/M5-Ultra-256-CVQ-DeepSeek-V4.1-Flash

## Resumen

M5-Ultra-256-CVQ-DeepSeek-V4.1-Flash es una cuantizacion propietaria del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek, publicada por ciruai bajo licencia MIT. El checkpoint aplica CVQ-v2.3 (Ciru Vector Quantization), un formato de cuantizacion vectorial basado en trellis con transformada de Hadamard (Slab-128, H=1024) que comprime la mezcla de expertos a 2,58 bits por peso (bpw) reales, con lm_head sin perdida en W8, atencion densa e indexador nativos en FP8 y MTP de tres capas en MXFP4 nativo.

El objetivo declarado es ejecutar DeepSeek-V4.1-Flash-1214 en un unico Apple M5 Ultra de 256 GiB de memoria unificada (TP=1) con contextos de entre 512K y 1M tokens, o escalar a dos Mac de 256 GiB mediante Thunderbolt 5 RDMA (TP=2) sin reempaquetado de pesos. Los pesos reducen el espacio ocupado frente a la version nativa MXFP4 en 113,6 GiB (-39,8%), pasando de 285,83 GiB a 172,2 GiB en pesos cableados.

La relevancia es acotada pero significativa: el modelo solo carga en el motor Ciru RCS sobre Apple Silicon M5/M6 con Metal 4.1, y no es compatible con Transformers, MLX ni llama.cpp. Para desarrolladores con acceso a ese hardware y motor, permite inferencia a velocidades comparables a la version nativa (58,56 tok/s en decode M=1, ~134 tok/s en media hibrida) con una huella de memoria notablemente menor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE, 40 capas MoE) con 3-layer MTP, SwaWinPool, Engram y Vision shard; cuantizacion CVQ-v2.3 trellis con transformada de Hadamard |
| Parametros totales | no disponible (el recuento de parametros no esta verificado en la ficha) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 512K-1M tokens (256K/512K verificados en 1x256 GiB; 1M via SwaWinPool) |
| Tipos de cuantizacion | CVQ-v2.3 Slab-128 H=1024 trellis (2,58 bpw expertos, tasa mixta R ∈ {4,5,6,7,8}), W8 lm_head sin perdida, FP8 denso/atencion/indexer, MXFP4 en MTP |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato propietario ciru_cvq_v23, 48 shards, 4.208 tensores) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214 (commit 8108c1f4), un MoE multimodal con 40 capas de expertos, atencion indexer, MTP de tres capas y un modulo Engram. El checkpoint de ciruai mantiene la arquitectura intacta y sustituye unicamente los pesos de los expertos por su representacion CVQ-v2.3: cuantizacion vectorial en slab-128 con transformada de Hadamard H=1024 y trellis, usando una LUT empirica int8 de 256 bytes (max_sigma=3,222) y tasa mixta por slab entre 4 y 8 bits con piso de 6 bits en los bordes. La capa lm_head se conserva en W8 sin perdida; atencion densa, indexer y FP8 nativo se mantienen, igual que el MTP en MXFP4 y el shard de vision en FP8. El modulo Engram (189,13 GiB) permanece mmap-eado en SSD con 0 GiB de RAM cableada.

No hay informacion sobre datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) en la ficha proporcionada, ya que el trabajo de ciruai es una cuantizacion del modelo base, no un reentrenamiento. Las innovaciones destacables son la cuantizacion CVQ con transformada de Hadamard y trellis sobre expertos, el uso de SwaWinPool para alcanzar 1M de contexto en 256 GiB, la vision perezosa nativa en Metal 4.1, la cache de prefijos persistente en NVMe y el escalado TP=2 por Thunderbolt 5 RDMA sin reempaquetado de pesos.

## Capacidades

- Generacion de texto conversacional y base, con calidad verificada frente a la version nativa: 93,45% Top-1 y 99,80% Top-10 en 65.472 tokens reservados, KL media 0,0662.
- Razonamiento y matematicas: -3,27% de PPL en Math respecto a la referencia, 14/16 tareas ejecutables.
- Codigo y edicion de codigo: -3,08% de PPL en Code; la tarea de edicion alcanza ~219,7 tok/s en modo hibrido.
- Tool calling en paralelo: 7/7 casos verificados en formato DSML sin fugas.
- Recuperacion en contexto largo: 12/12 en RULER multi-needle (16K, 64K, 128K, 250K) con rep16=0,0000.
- Capacidades multimodales (vision) mediante shard FP8 nativo con carga perezosa en Metal 4.1.
- Soporte de agentes y razonamiento multi-paso a traves del dialogo con herramientas y contexto extendido.
- Idiomas soportados: no disponible.
- No dispone de modo thinking documentado en la ficha ni de capacidades de audio.

## Casos de uso

- Atencion al cliente con contexto largo: el modelo sostiene conversaciones multi-turno con hasta 512K-1M tokens, lo que permite incluir hojas de vida de cliente, historial y base de conocimiento en el prompt sin troceado; los 12/12 en RULER a 250K son una garantia razonable para tareas de recuperacion en el hilo.
- Asistente de programacion en estudio individual: con 130-134 tok/s en modo hibrido y 219,7 tok/s en edicion, se puede usar como copiloto interactivo en un Mac M5 Ultra sin GPU dedicada, cargando el modelo en 8-15 s frente a 80-154 s del MXFP4 nativo.
- Pipelines de tool calling agentico: los 7/7 de tool calling DSML y 144 tok/s en tool JSON encajan con agentes que generan llamadas estructuradas; con 168 GiB de espacio libre a 256K se puede mantener el contexto de herramienta en memoria y evitar cuantizacion adicional.
- Procesado por lotes en servidor de un solo nodo: con 805 tok/s a B=128 en TP=1 y 2.749 tok/s a B=768 en TP=2, resulta adecuado para resumen y clasificacion de lotes medianos en entornos Mac.
- Analisis de documentos con vision: el shard de vision FP8 permite escanear capturas o imagenes de documentos junto con el texto, sin costo de carga adicional hasta que se invoca.
- Razonamiento matematico en off-line: -3,27% de PPL en Math frente a la referencia y 158,6 tok/s en TP=2 lo hacen viable para generar y verificar soluciones en entornos aislados sin conexion a la nube.
- Prototipado de agentes multi-paso con recuperacion en contexto: contexto de 250K+ permite incluir historial largo de acciones y observaciones, y el MTP nativo acelera la generacion especulativa.

## Benchmarks y rendimiento

Los resultados comparan el checkpoint con la version nativa MXFP4 1214 en M5 Ultra.

| Metrica | MXFP4 nativo | CVQ-v2.3 (2,58 bpw) | Delta |
|---|---:|---:|---:|
| Pesos cableados (texto/MoE/MTP) | 285,83 GiB | 172,2 GiB | -39,8% |
| Huella en 1x256 GiB (256K / 512K ctx) | OOM (490,7 GiB RSS a 512K) | 196,6 / 198,2 GiB RSS | Cabe en stock |
| Tiempo de carga (warm / cold) | 80,5 s / 153,7 s | 8,1 s / 15,3 s | 5,2-9,8x mas rapido |
| Decode M=1 (temp=0) | 58,38 tok/s | 58,56 tok/s | +0,3% |
| Media hibrida M=1 (temp=0 / temp=1) | 134,21 / 129,37 tok/s | 134,51 / 130,58 tok/s | +0,2% / +0,9% |
| Batch B=128 hibrido (TP=1) | 740,2 tok/s | 753,2-805,0 tok/s | +5,3% |
| Prefill frio 16K / 64K / 128K | 6.059 / 6.187 / 6.186 tok/s | 5.964 / 6.105 / 6.083 tok/s | 98,5% |
| TP=2 prefill 16K | - | 9.672 tok/s (1,60x vs TP=1) | TTFT 1,69 s |
| Fidelidad funcional (PPL global) | 0 | -0,62% | Code -3,08%, Math -3,27%, Chat/Tool -1,00%, Prose +5,08% |
| KL media | - | 0,0662 (0,0371 en M=1 decode) | - |
| Top-1 / Top-10 (65.472 tokens) | - | 93,45% / 99,80% | - |
| RULER multi-needle | - | 12/12 | rep16=0,0000 |
| Tool calling DSML paralelo | - | 7/7 | 0 fugas |
| Tareas ejecutables | - | 14/16 | - |

No se han publicado resultados de benchmarks academicos adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada en inferencia: 172,2 GiB de pesos cableados; 183,49 GiB fijados (196,64 GiB RSS) a 256K de contexto; 198,24 GiB RSS a 512K; 1M via SwaWinPool. El Engram (189,13 GiB) queda mmap en SSD sin consumir RAM cableada.
- GPU recomendadas: Apple M5 Ultra de 256 GiB (obligatoria para TP=1); o dos Macs con 128-256 GiB (M5 Ultra o similar) sobre Thunderbolt 5 con macOS 27.2+ para TP=2, con 97,33/92,52 GiB fijados por rank.
- Compatibilidad consumer GPU: no aplica a GPU NVIDIA/AMD; las arquitecturas soportadas son Apple M5/M6 con Metal 4.1, y el modelo no carga en Transformers, MLX ni llama.cpp.
- Opciones de despliegue: exclusivamente el motor Ciru RCS. No hay soporte para vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput: 58,56 tok/s decode M=1; 134,51 tok/s media hibrida a temp=0 (130,9-132,8 tok/s en coding, 142,4-144,0 en tool JSON, 219,7 en edicion); 805,0 tok/s a B=128 en TP=1; 9.672 tok/s prefill frio a 16K en TP=2 con TTFT de 1,69 s; 1.269 tok/s a B=128 y 2.749 tok/s a B=768 en TP=2.
- Requisito adicional: NVMe con al menos ~369,35 GiB libres para la descarga completa y acceso SSD para mmap del Engram.

## Comparativa con modelos similares

| Modelo | Formato | Peso en memoria | Contexto | Hardware | Licencia |
|---|---|---|---|---|---|
| CVQ-v2.3 DeepSeek-V4.1-Flash (este) | ciru_cvq_v23 | 172,2 GiB | 512K-1M | 1x M5 Ultra 256 GiB o 2x 256 GiB | MIT |
| DeepSeek-V4.1-Flash-1214 MXFP4 nativo | MXFP4 | 285,83 GiB | ~512K (OOM en 256 GiB) | 2x 256 GiB | MIT |
| M5 Ultra 512 CVQ Amazon Ergo 1.1T | CVQ-v2.3 | no disponible | no disponible | 512 GiB M5 Ultra | no disponible |
| M5 Ultra 256 CVQ Inkling-2-Small | CVQ-v2.3 | no disponible | no disponible | 256 GiB M5 Ultra | no disponible |
| M5 Ultra 256 CVQ GLM-5.3-Flash | CVQ-v2.3 | no disponible | no disponible | 256 GiB M5 Ultra | no disponible |

## Limitaciones y advertencias

- El formato es propietario y solo funciona en Apple M5/M6 con Metal 4.1 y el motor Ciru RCS. No hay interoperabilidad con Transformers, MLX, llama.cpp ni ecosistema estandar; la portabilidad a otros backends no existe.
- Licencia MIT declarada, pero el software Ciru RCS que ejecuta los pesos tiene sus propios terminos que no se detallan en la ficha; verificar antes de uso comercial.
- Degradacion de calidad medible: -0,62% de PPL global, con +5,08% en Prose (es decir, peor en prosa) y -3,08% en Code. Aceptable, pero conviene validar tareas y prompts representativos antes de produccion.
- La cuantizacion se aplica solo a expertos; capas densas, atencion, indexer, lm_head y MTP conservan su precision, por lo que la huella no baja de lo que implicaria el bpw global.
- El modulo Engram (189,13 GiB) depende de acceso SSD con mmap; un NVMe lento incrementaria la latencia en tareas que lo invocan.
- No hay informacion de sesgos, idiomas soportados ni alucinacion en la ficha proporcionada; asumir el comportamiento del base DeepSeek-V4.1-Flash-1214 como referencia.
- Requisito de 1x M5 Ultra con 256 GiB o superior es infranqueable para probar el modelo; no se puede evaluar en RTX 4090 ni RTX 5090.
- Las raids de hardware/documentacion mencionan macOS 27.2+ y Thunderbolt 5 para TP=2; versiones anteriores rompen el camino multi-nodo.
- El recuento de parametros no esta verificado; no derivar tamano ni VRAM a partir de el.

## Enlaces

- [Hugging Face: ciruai/M5-Ultra-256-CVQ-DeepSeek-V4.1-Flash](https://huggingface.co/ciruai/M5-Ultra-256-CVQ-DeepSeek-V4.1-Flash)
- [Pagina de lanzamiento de CVQ](https://downloads.ciru.ai/cvq)
- [Guia de instalacion y descargas de Ciru RCS](https://downloads.ciru.ai/share/c562af68d9434b33e3139f2950ce0dc0/guide.html)
- [Checkpoint hermano: M5 Ultra 512 - CVQ - Amazon Ergo 1.1T](https://huggingface.co/ciruai/M5-Ultra-512-CVQ-Amazon-Ergo-1.1T)
- [Checkpoint hermano: M5 Ultra 256 - CVQ - Inkling-2-Small](https://huggingface.co/ciruai/M5-Ultra-256-CVQ-Inkling-2-Small)
- [Checkpoint hermano: M5 Ultra 256 - CVQ - GLM-5.3-Flash](https://huggingface.co/ciruai/M5-Ultra-256-CVQ-GLM-5.3-Flash)
- [Checkpoint hermano: M5 Ultra 256 - CVQ - Inkling 2 Mini](https://huggingface.co/ciruai/M5-Ultra-256-CVQ-Inkling-2-Mini)
- Modelo base: `deepseek-ai/DeepSeek-V4.1-Flash-1214` (commit 8108c1f4)
