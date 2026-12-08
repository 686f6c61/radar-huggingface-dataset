# MidhatN/Qwen3.8-27B-V100-Diamond-v3

## Resumen

Qwen3.8-27B-V100-Diamond-v3 es una cuantizacion hibrida de tipo "splice" sin entrenamiento adicional, publicada por el usuario MidhatN, que empaqueta el backbone Qwen3.8-27B (27B nominales, 12.266.852.864 parametros reales en safetensors) en un formato de 3 bits mixto disenado especificamente para caber en una unica Tesla V100 de 16 GB. Parte del checkpoint 3-bit GSQ de ISTA-DASLab y promueve 128 tensores sensibles mas el `lm_head` desde la variante FP6 "Diamond v2" del mismo autor, todo ello empaquetado con la herramienta `pack_diamond_v3_gsq.py` del proyecto voltasm.

El modelo resuelve un problema muy concreto de ingenieria: ejecutar un transformer de ~12.000 millones de parametros en hardware Volta (SM70) sin NVLink, sin CUDA y sin compilador C, mediante un runtime en NASM x86-64 con SASS estatico nativo. El payload de pesos ocupa 13,85 GB (13,89 GB con tokenizer y sidecars), con un pico de VRAM de 12,7 GiB a contexto corto y 13,6 GiB a 32K, alcanzando 51,23 tok/s en FP16 KV y 49,41 tok/s con 32K de contexto.

Es relevante ahora porque demuestra una via alternativa de despliegue de modelos grandes en GPUs de datacenter antiguas y abundantes (V100), con decodificacion especulativa empaquetada (dflash2) y codecs de cuantizacion por grupos con tiles de tensor cores de 32x256. La licencia es Apache-2.0 y el modelo es solo texto; la vision requiere un `mmproj` externo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.8 (tag `qwen3_5`), con atencion lineal y atencion completa; cuantizacion hibrida por grupos |
| Parametros totales | 12.266.852.864 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K verificado (49,41 tok/s, 13.955 MiB); soporte de 512K via `--kv-fp4-nope` y 128K con `--attn-dlsa` |
| Tipos de cuantizacion | `QT_I3G128_RD32` (3,125 bits/peso, grupo 128), `QT_VFP6_RD32` (6,250 bits/peso, grupo 64, E2M3 distance-8), `QT_I8G64_RD32` (8,250 bits/peso, grupo 64), `QT_I4G64_RD32` (4,250 bits/peso, grupo 64) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (4 shards de texto, 13,89 GB con sidecars) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento sin entrenamiento adicional: un "zero-training hybrid splice" que combina el backbone 3-bit GSQ de ISTA-DASLab con 128 tensores sensibles promovidos a mayor precision y un `lm_head` sin perdida procedente de Diamond v2. La asignacion de codecs es selectiva por capa: las capas L0-L47 usan `QT_I3G128_RD32` para `attn_qkv`, `attn_gate`, `ffn_gate`, `ffn_up` y `ffn_down`; las capas L48-L63 promueven `q_proj`, `k_proj`, `v_proj` y `ffn_down` a `QT_VFP6_RD32`; las proyecciones de salida (`linear_attn.out_proj`, `self_attn.o_proj`, `lm_head`) usan `QT_I8G64_RD32`; y el embedding (`token_embd`) usa `QT_I4G64_RD32` (675,4 MB frente a 1.311,1 MB en I8G64).

Todos los codecs comparten el tile universal `[32 x 256]` `RD32` para tensor cores, con cero memoria compartida de pesos en decodificacion, cero operaciones `I2F`/`F2F` en la unidad XU, cero LUTs `LDS` y `HMUL2` no-FTZ que preserva todos los subnormales IEEE-754 FP16. Incluye tres sidecars: `kv_v_center.safetensors` (65,9 KB) con vectores medios de V por cabeza para `--kv-k8v4` (-23,5% KV, KL=0,000105) y `--kv-fp4-nope` (-41,2% KV, contexto 512K); `dlsa_router.safetensors` (11,1 MB) con un router de atencion dispersa latente destilado, opcional por encima de 20K de contexto y con -96% de ancho de banda de lectura KV a 128K; y `dflash2/` (1,54 GB) con un drafter especulativo de 5 capas en FP6 V100 para decodificacion especulativa en modo dual-GPU.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento en modo "no-think" y modo "think" (evaluado con y sin etiquetas think en el conjunto de 102 preguntas del autor).
- Generacion de codigo y matematicas: el autor reporta 446,7 tok/s en dominio de codigo y 419,3 tok/s en matematicas en modo `--serve` con TP=2.
- Capacidades multilingues: el autor reporta +20,44% en rendimiento no ingles frente a Diamond v2 en el benchmark de 9 dominios.
- Decodificacion especulativa mediante el drafter `dflash2` empaquetado (opcional en una sola V100, pensado para TP=2).
- Atencion dispersa latente (`--attn-dlsa`) para contextos largos, activable por encima de 20K.
- Soporte de contexto extendido hasta 512K con KV en FP4 (`--kv-fp4-nope`), con penalizacion de calidad no cuantificada en la informacion disponible.
- Solo texto: no incluye tensores visuales; la vision requiere un `mmproj-F16.gguf` externo de Qwen3.8-27B pasado con `--mmproj`.
- No se documenta soporte de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Inferencia en GPUs V100 de 16 GB heredadas: el modelo cabe en una sola tarjeta sin NVLink con 12,7 GiB de pico y 51,23 tok/s, lo que permite reutilizar flotas de V100 en laboratorios y clusters con presupuesto limitado.
- Servicio de chat multi-turno con contexto de 32K: a 49,41 tok/s y 13.955 MiB, es adecuado para asistentes conversacionales con historiales largos en una unica GPU, sin necesidad de paralelismo tensorial.
- Despliegue sin CUDA en entornos restringidos: el runtime voltasm es un ELF estatico x86-64 con SASS SM70 nativo, cero libc y cero CUDA, util para sistemas auditados o con drivers antiguos donde no se puede instalar el stack de NVIDIA.
- Generacion de codigo en pipelines de CI: el autor reporta 446,7 tok/s en el dominio de codigo con TP=2 y `--serve`, apropiado para tareas de autocompletado o generacion por lotes en un servidor con dos V100.
- Procesamiento por lotes de alto rendimiento: 888,8-893,1 tok/s con `B=16` en 2x V100-16GB NVLink, adecuado para clasificacion, extraccion o sintesis masiva de texto donde el throughput prima sobre la latencia individual.
- Analisis de documentos largos: con `--attn-dlsa` a 128K (-96% de ancho de banda de lectura KV) y `--kv-fp4-nope` a 512K, permite resumir o consultar corpus extensos en hardware Volta.
- Evaluacion comparativa de cuantizaciones: al ser un splice reproducible con script MIT y checksums SHA256, sirve como referencia para estudiar el impacto de promover tensores sensibles de 3 a 6 y 8 bits en calidad y velocidad.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente):

| Metrica | Diamond v3 (este modelo) | Diamond v2 (referencia) |
|---|---|---|
| Aciertos no-think | 85/102 | 89/102 |
| Aciertos think (raw) | 31/40 | 33/40 |
| Aciertos think (ajustado) | 32/40 | 32/40 |
| DFlash2 tau | 4,33 | 4,54 |
| Throughput B=1, 1x V100-16GB | 51,23 tok/s (FP16 KV) | no cabe en 16 GB |
| Throughput B=1, 2x V100-16GB NVLink | 97,10 tok/s | 77,7 tok/s |
| Media `--serve` 9 dominios, TP=2 | 259,39 tok/s | 222,34 tok/s |
| Codigo, TP=2 | 446,7 tok/s | no disponible |
| Matematicas, TP=2 | 419,3 tok/s | no disponible |
| Batch B=16, TP=2 | 888,8-893,1 tok/s | no disponible |
| VRAM por GPU en TP=2 (DF2) | 8.466 MiB | 12.748 MiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12,7 GiB de pico en una V100-16GB a contexto corto; 13,6 GiB con contexto de 32K; 13.640 MiB con KV en FP16 y 12.994 MiB con Q8 + `--embed-host`.
- GPU recomendadas: 1x Tesla V100-16GB (SM70) como objetivo principal; 2x V100-16GB con NVLink para TP=2; 1x V100-32GB para la variante Diamond v2. Los tags incluyen SM70, SM75, SM80 y SM86, pero el rendimiento solo se documenta en V100.
- GPU de consumo: no se documenta soporte en RTX 4090 u otras consumer; el runtime es especifico de SASS Volta y el modelo no se presenta como compatible con llama.cpp u Ollama.
- Opciones de despliegue: exclusivamente el runtime `midhatn/voltasm` (MIT) con flags `--single-card`, `--serve`, `--kv-k8v4`, `--kv-fp4-nope`, `--attn-dlsa`, `--mmproj` y `--embed-host`. No se menciona vLLM, TGI ni llama.cpp.
- Rendimiento: 51,23 tok/s en 1x V100-16GB (FP16 KV), 97,10 tok/s en TP=2 B=1, 259,39 tok/s de media en 9 dominios y 888,8-893,1 tok/s con B=16. El autor afirma que el modo `--single-card` a 32K es bit-exacto (0 ULP) respecto a TP=2.
- Almacenamiento: 13,89 GB de pesos mas 1,54 GB opcionales del drafter `dflash2/`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Throughput B=1 | VRAM pico | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-V100-Diamond-v3 | 12.266.852.864 | 32K (hasta 512K con KV FP4) | 51,23 tok/s (1x V100-16GB) | 12,7 GiB | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen3.8-27B-V100-FP6-Diamond (v2) | no disponible | no disponible | 77,7 tok/s (2x V100-16GB) | ~23-25 GiB (1x V100-32GB) | Apache-2.0 | Hugging Face |
| ISTA-DASLab/Qwen3.8-27B-3Bit-GSQ | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Qwen/Qwen3.8-27B | 27B nominales | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |

La comparativa se limita a la familia del propio autor y a sus modelos base, ya que la informacion proporcionada no incluye alternativas de otros desarrolladores.

## Limitaciones y advertencias

- Precision degradada: el autor reconoce menor exactitud que Diamond v2 (85/102 frente a 89/102 en no-think), por lo que este checkpoint prioriza encaje en memoria sobre calidad.
- Solo texto: no incluye tensores visuales; la vision exige un `mmproj` externo y no esta cubierta por los benchmarks del autor.
- Dependencia total del runtime voltasm: no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad y el ecosistema de herramientas.
- Hardware restringido: el rendimiento solo esta verificado en Tesla V100 (SM70); los tags SM75/SM80/SM86 no van acompanados de cifras publicadas.
- Riesgo de alucinacion: no se documenta ninguna evaluacion de veracidad ni de sesgos; el conjunto de 102 preguntas del autor no es un benchmark estandar de seguridad.
- Idiomas: la model card no declara lista de idiomas soportados; solo un dato agregado de +20,44% en no ingles frente a v2.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de los resultados.
- Integridad: el autor publica `SHA256SUMS`, pero la verificacion corre a cargo del usuario; los pesos proceden de un splice de dos repositorios de terceros.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones de los modelos base (Qwen y GSQ) antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MidhatN/Qwen3.8-27B-V100-Diamond-v3
- Variante Diamond v2 (FP6): https://huggingface.co/MidhatN/Qwen3.8-27B-V100-FP6-Diamond
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo base 3-bit GSQ: https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-3Bit-GSQ
- Runtime voltasm: https://github.com/midhatn/voltasm
- Manual de co-diseno v1 a v3: https://github.com/midhatn/voltasm/blob/main/docs/DIAMOND_V1_TO_V3_MANUAL.md
- Revision de Diamond v1: `f7586d085ddd66a41e104b210c99efe1cb7ad2de`
- Revision de Diamond v2 usada en el splice: `dac20b8`
- Checksums: SHA256SUMS en el repositorio del modelo
