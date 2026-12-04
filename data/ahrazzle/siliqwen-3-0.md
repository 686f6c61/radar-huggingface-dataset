# ahrazzle/SiliQwen-3.0

## Resumen

SiliQwen-3.0 es una release de investigación publicada por el usuario ahrazzle sobre el modelo base Qwen2.5-1.5B-Instruct de Alibaba. No se trata de un modelo entrenado desde cero ni de un fine-tune, sino de una reempaquetación del checkpoint original en un contenedor de pesos de muy bajo bit (`.slqw v2`) que combina cuantización ternaria U-1 (4.5 bpw) y MXFP8 (8.25 bpw), alcanzando un promedio de 4.7304 bpw sobre los 197 tensores lineales del transformer.

El objetivo del proyecto es demostrar que es posible comprimir agresivamente tanto los pesos como la caché KV manteniendo la calidad de recuperación en contexto largo. Para ello introduce dos innovaciones: una separación exacta del sesgo `k_proj` a 0 bits (aprovechando la linealidad de RoPE sobre el bias) y una compresión de KV con rotación Hadamard `H_8 x Had.16.3` y centroides Lloyd-Max, que baja a 3.0625 bpw de media (5,22x frente a BF16) sin calibración.

El modelo se distribuye con un motor CUDA propio para arquitectura `sm_86` (RTX 30xx), sin asignación dinámica de memoria, y con un conjunto de métricas verificadas sobre una RTX 3080 Laptop de 8 GiB. Es relevante para quienes investigan cuantización extrema, compresión de caché KV y despliegue de LLMs en GPUs de consumo con ventanas de contexto de hasta 128K tokens. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), pesos reempaquetados en contenedor `.slqw v2` |
| Parametros totales | 1.500 millones (heredados de Qwen2.5-1.5B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (`max_position_embeddings`); verificado hasta 128K con `B=1` en el motor CUDA |
| Tipos de cuantizacion | Pesos: U-1 ternario 4.5 bpw (183 tensores) + MXFP8 8.25 bpw (14 tensores); media 4.7304 bpw. KV: `h8_had163_3b3b` (3.0625 bpw), `h8_had163_3b2b` (2.5625 bpw), `v720_64b` (4.0 bpw) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario `.slqw v2` (`siliqwen_2.0_u1_mxfp8.slqw`, 912.714.688 bytes); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo reutiliza íntegramente la arquitectura Qwen2 del checkpoint base `Qwen/Qwen2.5-1.5B-Instruct` (revisión `989aa7980e4cf806f80c7fef2b1adb7bc71aa306`), preservando los 19 campos arquitectónicos del `config.json` original: `rope_theta: 1000000.0`, `max_position_embeddings: 32768`, `bos_token_id: 151643`, `eos_token_id: 151645` y `tie_word_embeddings: true`. No hay reentrenamiento ni fine-tune adicional: el trabajo se centra en la representación de pesos y en el motor de inferencia.

La contribución técnica principal es la separación exacta del sesgo `k_bias` a 0 bpw. Como RoPE es lineal sobre la clave, `RoPE(k + b_k) = RoPE(k) + RoPE(b_k)`, el autor rota y cuantiza únicamente `W_k * h` (excluyendo `b_k` de la caché KV) y evalúa `q_rot^T RoPE(b_k)` en el lado de la query. Esto preserva la recuperación en contexto largo sin coste adicional de bits en KV. Los pesos se protegen con código Hamming (72,64) SECDED sobre 255.950.400 palabras y digests de integridad IRIS FMIX32. La compresión KV combina rotación Hadamard `H_8 x Had.16.3` con centroides Lloyd-Max N(0,1) y escala E4M3FN (o E5M2 en el perfil `3b2b`), sin calibración. El motor CUDA está compilado para `sm_86` con 62 kernels, sin stack, sin spill y sin asignación dinámica de memoria (0 B de delta sobre 1.000 pasos).

## Capacidades

- Generación de texto en inglés con la calidad heredada de Qwen2.5-1.5B-Instruct.
- Razonamiento básico y resolución de problemas aritméticos de una etapa (evaluado en GSM8K).
- Comprensión lectora y respuesta a preguntas de conocimiento general (evaluado en ARC-Easy).
- Recuperación en contexto largo verificada con pruebas tipo NIAH Passkey hasta 2K tokens en evaluación, y hasta 128K en verificación de posiciones del motor.
- Inferencia con ventana efectiva de hasta 128K tokens en `B=1` sobre 8 GiB de VRAM (perfil `3b3b`).
- Soporte de batching hasta `B=16` con contexto de 32K tokens.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Investigación en cuantización extrema: sirve como banco de pruebas reproducible para medir el impacto de pesos ternarios y MXFP8 en la perplejidad y en tareas de razonamiento, con ablaciones causales ya publicadas (por ejemplo, la caída a PPL 26464 cuando se desactiva la separación de `k_bias`).
- Despliegue en GPUs de consumo con contexto largo: con 1686,44 MiB de arena estática para `B=1 @ 128K`, cabe en tarjetas de 8 GiB como la RTX 3080 Laptop, permitiendo procesar documentos extensos o historiales de conversación largos sin offloading.
- Compresión de caché KV en producción: los perfiles `h8_had163_3b3b` y `3b2b` reducen el coste de memoria de KV entre 5,22x y 6,24x frente a BF16, útil en servidores con muchas sesiones concurrentes que necesiten contexto medio.
- Evaluación de motores CUDA bare-metal: el repositorio incluye telemetría SASS, auditoría de registros y verificación de paridad CUDA-vs-Python, lo que lo hace adecuado para estudiar técnicas de zero dynamic allocation en inferencia.
- Prototipado de asistentes conversacionales en inglés con presupuesto de VRAM reducido: el modelo base es un instruct de 1.5B con instrucciones, adecuado para tareas de resumen, reescritura y Q&A simple.
- Reproducibilidad de investigación: los artefactos `PREREGISTRATION`, `verification_receipt.json` y `SHA256SUMS` permiten replicar las métricas declaradas y auditar las puertas de calidad, algo poco habitual en releases de cuantización.

## Benchmarks y rendimiento

Resultados medidos por el autor en RTX 3080 Laptop GPU (8192 MiB), con particiones de evaluación disjuntas (WT2 16x2048, GSM8K 64x<=256, ARC-Easy 300 ítems, Passkey NIAH 40 ítems en longitudes 1024 y 2048):

| Modelo / configuracion KV | KV bpw | WT2 PPL (L=2048) | GSM8K NLL | Passkey (N=40) | ARC-Easy (N=300) |
|---|---:|---:|---:|---:|---:|
| Qwen2.5-1.5B-Instruct BF16 (KV bf16) | 16.0000 | 9.708 | 1.3236 | 40/40 (100%) | 77.00% |
| `.slqw v2` + KV bf16 | 16.0000 | 10.140 | 1.3303 | 40/40 (100%) | 75.33% |
| SiliQwen-3.0 `h8_had163_3b3b` | 3.0625 | 10.847 | 1.3135 | 40/40 (100%) | 75.00% |
| SiliQwen-3.0 `h8_had163_3b2b` | 2.5625 | 12.041 | no disponible | 40/40 (100%) | 70.67% |
| SiliQwen-3.0 `v720_64b` | 4.0000 | 10.779 | no disponible | 40/40 (100%) | 75.33% |
| Ablación causal (`k_bias_mode="none"`) | 3.0625 | 26464.503 | no disponible | 0/40 (0%) | no disponible |
| Ablación causal (`wrong k_bias`) | 3.0625 | 64368.240 | no disponible | 0/40 (0%) | no disponible |

Telemetría de rendimiento:

- Throughput `B=1, t=128`: 187,90 tok/s (`3b3b`), 187,61 tok/s (`3b2b`), 158,07 tok/s (`v720`), frente a 203,01 tok/s en BF16.
- Throughput `B=16, t=128`: 1263,09 tok/s (`3b3b`), 1288,77 tok/s (`3b2b`), 1273,53 tok/s (`v720`), frente a 1434,90 tok/s en BF16.
- Throughput `B=1, t=16384`: 45,28 tok/s (`3b3b`), 47,29 tok/s (`3b2b`), frente a 80,75 tok/s en BF16.
- Paridad CUDA-vs-Python `.slqw` (`3b3b`): `|dNLL| = 0,032682` en held-out 16x64; `min_cos = 0,905509` en `B=1` (54/64 top-1) y `min_cos = 0,953302` en `B=16` (768/1024 top-1).

## Requisitos de hardware

- VRAM de pesos: el contenedor `.slqw v2` ocupa 912.714.688 bytes (aproximadamente 870 MiB), muy por debajo de los ~3 GiB de una versión BF16 del mismo modelo.
- VRAM total en `B=1 @ 128K` con perfil `3b3b`: 1686,44 MiB de arena estática y 2076,06 MiB de VRAM viva.
- VRAM total en `B=16 @ 32K` con perfil `3b3b`: 3744,44 MiB de arena estática y 4134,06 MiB de VRAM viva.
- GPU soportadas: arquitectura `sm_86` (RTX 30xx, incluida la RTX 3080 Laptop de 8 GiB usada en la verificación). No se documenta soporte para `sm_80`, `sm_89` ni `sm_90` (A100, RTX 40xx, H100).
- Cabe en GPU de consumo de 8 GiB con contexto de 128K en `B=1`; el caso `B=16 @ 128K` se rechaza limpiamente antes de la asignación.
- Opciones de despliegue: motor CUDA propio incluido en el repositorio (`run_siliqwen3_inference.py`); se menciona un fallback explícito en CPU con `--device cpu` que requiere `torch` y `transformers`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver sección de benchmarks; el throughput en `t=16384` cae a 45,28 tok/s (`3b3b`), aproximadamente el 56% del BF16 equivalente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| SiliQwen-3.0 | 1.5B | 32K (128K verificado en `B=1`) | Apache 2.0 | `.slqw v2` + motor CUDA `sm_86` | Cuantización 4,73 bpw de pesos y 3,06 bpw de KV; PPL 10,847 en WT2 |
| Qwen2.5-1.5B-Instruct (BF16) | 1.5B | 32K | Apache 2.0 | safetensors, transformers, vLLM, llama.cpp | Referencia de calidad; PPL 9,708 en WT2, ARC-Easy 77,00% |
| Qwen2.5-1.5B-Instruct (GGUF Q4_K_M) | 1.5B | 32K | Apache 2.0 | GGUF, llama.cpp, Ollama | Cuantización estándar de pesos sin compresión KV; datos de benchmarks no disponibles en esta ficha |
| Modelos de 1-2B con cuantización ternaria (p. ej. BitNet b1.58) | ~1-3B | variable | variable | formatos propietarios | No se dispone de comparación directa verificada en la información proporcionada |

La comparación con alternativas de cuantización ternaria tipo BitNet no puede establecerse con rigor porque la información disponible no incluye resultados cruzados; se indica como no disponible.

## Limitaciones y advertencias

- Modelo solo en inglés; no se declara soporte multilingüe aunque el base Qwen2.5 sí lo tenga.
- El formato `.slqw v2` es propietario y requiere el motor CUDA incluido; no es compatible con el ecosistema estándar (transformers, vLLM, llama.cpp, Ollama, TGI) sin conversión, que no se documenta.
- El motor CUDA está compilado exclusivamente para `sm_86`; no funcionará en A100, H100 ni GPUs RTX 40xx/50xx sin recompilación.
- La cuantización introduce degradación medible: la PPL en WT2 sube de 9,708 (BF16) a 10,847 (`3b3b`), y el perfil `3b2b` empeora hasta 12,041 y baja ARC-Easy a 70,67%.
- El throughput en contextos largos cae significativamente frente a BF16 (45,28 vs 80,75 tok/s en `t=16384`).
- El autor declara explícitamente una puerta `HONEST_PARTIAL_KILL_GATE_DISCLOSURE` para calidad, needle y ARC-Easy, lo que indica que algunas verificaciones no se superaron en su totalidad; conviene leer el disclosure completo antes de usar el modelo en producción.
- Riesgo de alucinación inherente al modelo base de 1.5B, agravado por la cuantización de pesos y de KV.
- El repositorio tiene 22 descargas y 0 likes en el momento de la consulta; es un artefacto de investigación sin validación comunitaria independiente.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y el autor incluye `NOTICE_UPSTREAM_LICENSE.txt`; conviene revisar las condiciones de Qwen2.5-1.5B-Instruct.
- No se documentan sesgos específicos más allá de los del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/SiliQwen-3.0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Licencia upstream: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct/blob/main/LICENSE
- Repositorio del autor: no disponible
- Paper o blog técnico: no disponible
- Demo: no disponible
