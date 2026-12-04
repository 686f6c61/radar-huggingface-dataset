# Dankpaws/Qwen4-35B-A3B-DankAttn-w4g64

## Resumen

Qwen4-35B-A3B-DankAttn-w4g64 es un paquete de pesos cuantizados y repackados del modelo Qwen/Qwen4-35B-A3B (Alibaba Qwen Team), preparado por el usuario Dankpaws para su motor de inferencia DankAttn sobre Apple Silicon con Metal 4. No se trata de un modelo nuevo ni de un fine-tune: es una conversión de formato y precision (mixed-precision quantization) que permite ejecutar un MoE de 35B parametros totales en equipos con 32 GB de memoria unificada, manteniendo el trunk completo de 40 capas, el cabezal nativo de Multi-Token Prediction (MTP) y la tabla de embeddings n-gram Per-Layer Embedding (PLE) residente en SSD.

El modelo base es un transformer hibrido con 30 capas de atencion lineal Gated DeltaNet y 10 capas de Qwen Sparse Attention (`kv8`), 4-stream Hyper-Connections y una capa MoE de 256 expertos con top-8 mas experto compartido. La relevancia de este pack es practica: demuestra que un MoE de esta escala puede caber en un MacBook Pro de 32 GB con latencias de decodificacion de ~30 tok/s y, en un Mac Studio M5 Ultra de 96 GB, superar los 180 tok/s en servidor HTTP con decodificacion especulativa activada.

La licencia es Apache 2.0, heredada del modelo upstream, y el motor DankAttn es MIT. El pack no es compatible con Transformers, MLX ni llama.cpp: solo carga en el motor DankAttn, lo que limita su portabilidad pero habilita un rendimiento muy ajustado al hardware Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 40 capas (30 Gated DeltaNet linear-attention + 10 Qwen Sparse Attention `kv8`), 4-stream Hyper-Connections, MoE 256 expertos top-8 + shared expert |
| Parametros totales | 35B (modelo base); tabla PLE n-gram ~20.5B parametros adicionales |
| Parametros activos | top-8 de 256 expertos + shared expert (ratio A3B del modelo base) |
| Longitud de contexto | Hasta 131.072 tokens (`cap=131072` en benchmarks); runtime autoajustado a 64k-128k segun RAM |
| Tipos de cuantizacion | W4-g64 (expertos MoE enrutados, int4 simetrico grupo 64, RTN con clip search calibrado); W8-g128 (proyecciones densas, GDN, QSA, routers, shared experts, Hyper-Connections, `lm_head`); W4-g128 (MTP draft `lm_head`); BF16/f32 (embeddings de tokens y normas); 4-bit g32 affine (tabla PLE n-gram) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (modelo base y pack); motor DankAttn MIT |
| Formato de pesos | `pack-*.bin` (formato register-direct Metal 4 de DankAttn), `ngram.bin`, `ngram.json`, `manifest.json`, `tokenizer.json`, `chat_template.jinja` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina atencion lineal y sparse: 30 capas usan Gated DeltaNet (linear attention con estado recurrente) y 10 capas usan Qwen Sparse Attention con cache `kv8` (solo 2 KV heads de 256 dimensiones, 10,75 KB por token). El bloque MoE tiene 256 expertos con enrutamiento top-8, `moe_inter=512`, mas un experto compartido. Las Hyper-Connections de 4 streams conectan las capas. El pack incluye el cabezal nativo de MTP (1 capa full-attention) como drafter para decodificacion especulativa.

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni si hubo RLHF/DPO en el modelo base a partir de la informacion proporcionada. El autor del pack documenta el proceso de cuantizacion: calibracion con importance-weighted clip search sobre `calib-2048.pt`, con busqueda de clipping por grupo para minimizar la divergencia KL respecto a la referencia BF16. La tabla PLE n-gram (~20.5B parametros, capa 2) se almacena en SSD con mmap y una cache de filas de 128 MB en RAM, sin consumir VRAM cableada. La torre de vision se omite: el motor es solo texto.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat incluida (`chat_template.jinja`).
- Razonamiento y codigo: los benchmarks del autor incluyen cargas de codigo de 800 tokens y secuencias de codigo (`code_low`), con calidad medida contra la referencia BF16.
- Decodificacion especulativa nativa: cabezal MTP de 1 capa mas lookup de 3-gram, con coincidencia exacta 256/256 y 128/128 frente a greedy plano.
- Especulacion conjunta en 4 carriles (`jtest`): 296,1 tok/s agregados, 132/132 exactos.
- Contexto largo: hasta 131.072 tokens con cache `kv8` de 10,75 KB/token en las capas QSA.
- Servidor compatible con la API de OpenAI (`dankattn run` / `dankattn serve`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: no soportada (torre de vision omitida en el pack).
- Tool calling / function calling: no documentado en la informacion disponible.

## Casos de uso

- Asistente de codigo local en MacBook Pro de 32 GB: el pack arranca en 0,4-0,6 s y decodifica a ~30 tok/s en plano y 42,7-91,3 tok/s con especulacion, suficiente para autocompletado y revision de parches sin conexion a la nube.
- Servidor de inferencia en Mac Studio M5 Ultra: con 96 GB de memoria unificada, el servidor HTTP en `:8343` entrega 183,9-185,6 tok/s de extremo a extremo en generacion de codigo de 800 tokens, con TTFT de ~24 ms, apto para equipos que ya trabajan sobre hardware Apple.
- Procesamiento de documentos largos: la ventana de 131.072 tokens y el cache `kv8` de bajo coste permiten resumir, extraer y responder preguntas sobre contratos, informes o bases de codigo extensas en una sola pasada.
- Generacion de codigo por lotes: la prefill a 2.328 tok/s (chunk 2048) y la especulacion a 412-425 tok/s en cargas CLI hacen viable procesar colas de tareas de generacion o refactorizacion en local.
- Prototipado de agentes multi-paso: el servidor compatible con OpenAI permite conectar frameworks de agentes existentes; la decodificacion en 4 carriles (74 tok/s por carril) sirve para explorar varias trayectorias en paralelo.
- Evaluacion comparativa de cuantizacion: con KL media de 0,065 y 90,7% de acuerdo top-1 frente a BF16, el pack es util como referencia reproducible (hash `ea150c2d649a20cd` identico en dos maquinas) para estudiar el impacto de W4/W8 en un MoE de 35B.
- Despliegue de bajo consumo en portatil: 21,3 GB mapeados y ~2 GB de estado GPU a 64k-128k de contexto permiten ejecutar el modelo en un portatil de 32 GB sin ajustes de `sysctl` ni memoria cableada extra.

## Benchmarks y rendimiento

Resultados del autor sobre `pack-qwen4-35b-w4g64-cal` con DankAttn Metal 4 (`DANKATTN_MTL4=1`, `OPUS_NG_CACHE_MB=128`, `kv8`, MTP + lookup 3-gram):

| Carga | M5 Ultra Mac Studio (96 GB) | M5 MacBook Pro (32 GB) |
|---|---|---|
| Decodificacion plana `M=1` | 113,3 tok/s GPU (8,824 ms/paso) | 29,9-30,0 tok/s wall (17,73 ms/paso) |
| Decodificacion plana `M=4` | 10,67 ms/paso | 28,03 ms/paso |
| Decodificacion plana `M=8` | 11,80 ms/paso | No disponible |
| Llamada MTP draft | 0,661 ms/draft | No disponible |
| CLI especulativa `ids512` | 174,6 tok/s wall | 42,7 tok/s wall (128 tok) |
| CLI especulativa `ids_e1` | 412,0 tok/s wall | No disponible |
| CLI especulativa `code_low` | 425,0 tok/s wall | 91,3 tok/s wall (128 tok) |
| Especulacion conjunta 4 carriles | 296,1 tok/s agregados (74,0/carril) | No disponible |
| Prefill `ptest` chunk 2048 | 2.328 tok/s GPU | No disponible |
| HTTP `:8343` 800 tok codigo | 183,9-185,6 tok/s wall, TTFT ~24 ms | No disponible |
| Arranque en frio | 3 s (21,3 GB mapeados) | 0,4-0,6 s |

Calidad frente a referencia PyTorch f32/BF16 (`8a7f6cc`) sobre 5 documentos de 512 tokens mas secuencias de codigo:

| Metrica | Valor |
|---|---|
| KL media | 0,065 (0,054 / 0,075 / 0,092 / 0,041 / 0,063) |
| Peor KL | 2,3-2,9 (frente a 8,3 sin calibrar) |
| Acuerdo top-1 | 90,7% |
| `vtest` (4 y 16 filas) | 0,000e+00 de diferencia maxima de logits |
| `ptest` (chunk 16 vs 2048) | Bit-identico |
| `spec` | 256/256 identico a greedy plano |
| `jtest` 4 carriles | 132/132 exactos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) del modelo base en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: ~21,3 GB de pesos mapeados mas ~2 GB de estado GPU a 64k-128k de contexto; encaja en 32 GB.
- Almacenamiento: ~32 GB en SSD local (~20 GB de trunk + MTP + 11,9 GiB de `ngram.bin`).
- GPU: Apple Silicon con Metal 4 y `MetalPerformancePrimitives`; probado en M5 Ultra Mac Studio (96 GB) y M5 MacBook Pro (32 GB). No hay soporte para GPU NVIDIA ni AMD documentado.
- Cabe en consumer: si, en Apple Silicon de 32 GB o mas; no es ejecutable en GPU consumer tipo RTX 4090 mediante este pack.
- Despliegue: exclusivamente motor DankAttn (`dankattn pull`, `dankattn run`, `dankattn serve`); no carga en Transformers, MLX ni llama.cpp.
- Latencia y throughput: ver tabla de benchmarks; TTFT ~24 ms en M5 Ultra, arranque en frio de 0,4-3 s, decodificacion de 30 a 425 tok/s segun maquina y modo especulativo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DankAttn-w4g64 (este pack) | 35B totales, top-8 MoE | Hasta 131.072 | Apache 2.0 | `pack-*.bin` / DankAttn Metal 4 | Hugging Face, solo Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, top-8 MoE | No disponible | Apache 2.0 | safetensors / Transformers, vLLM, etc. | Hugging Face |
| Alternativas de mismo tamano (p. ej. otros MoE ~30-40B) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos frente a otros modelos en la informacion proporcionada; la comparacion con el modelo base se limita a la calidad de cuantizacion (KL 0,065, top-1 90,7%).

## Limitaciones y advertencias

- Portabilidad nula: los pesos `pack-*.bin` solo cargan en DankAttn; no son utilizables en Transformers, MLX, llama.cpp, vLLM ni TGI.
- Dependencia de hardware: requiere Apple Silicon con Metal 4; no hay soporte para GPU NVIDIA, AMD ni CPU generica.
- Precision reducida: KL media de 0,065 y 90,7% de acuerdo top-1 frente a BF16 implican divergencias en generaciones largas; el peor caso de KL baja a 2,3-2,9 pero no es cero.
- Vision omitida: la torre de vision del modelo base no esta incluida; el pack es solo texto.
- Idiomas no documentados: la model card no declara cobertura linguistica; no se puede asumir un rendimiento multilingue concreto.
- Sin datos de sesgos ni alineacion: no hay informacion sobre sesgos conocidos, RLHF/DPO ni evaluaciones de seguridad del modelo base en la informacion proporcionada.
- Riesgo de alucinacion: inherente al modelo base; no hay evaluaciones de factualidad publicadas en este pack.
- Tool calling no documentado: aunque el servidor es compatible con OpenAI, no se confirma soporte de function calling.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; el mantenimiento depende de un unico autor.
- Uso comercial: permitido por Apache 2.0, pero conviene verificar la licencia upstream del modelo base antes de desplegar en produccion.

## Enlaces

- Hugging Face del pack: https://huggingface.co/Dankpaws/Qwen4-35B-A3B-DankAttn-w4g64
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del motor DankAttn: https://github.com/Dankpaws/DankAttn
- Script de instalacion: https://raw.githubusercontent.com/Dankpaws/DankAttn/main/install.sh
