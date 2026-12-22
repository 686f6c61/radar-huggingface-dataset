# kingjones777/GLiDE-27B-ROCmFP4-STRIX-GGUF

## Resumen
GLiDE-27B-ROCmFP4-STRIX-GGUF es una cuantización en formato GGUF del modelo `fastino/GLiDE-27B`, publicada por el usuario `kingjones777` y optimizada específicamente para el chip AMD Strix Halo (Ryzen AI Max+ 395, gfx1151). Se trata de un quant ROCmFP4 de 4,39 bits por peso con matriz de importancia (imatrix), pensado para ejecutarse en GPUs AMD con memoria unificada de gran capacidad mediante el runtime Super Roc, ya que llama.cpp estándar rechaza los tipos de tensor ROCmFP4 (ggml tipos 100-106).

El modelo base GLiDE-27B (Fastino Community License) es un "decision model" derivado de Qwen3.8-27B: su cabeza nativa es una lectura de 255 vías que puntúa preguntas tipadas en un solo forward pass, no una `lm_head` generativa. Este GGUF contiene únicamente el backbone de texto transformer (25.624.600.064 parámetros, 850 tensores, 64 bloques, vocabulario 248.320, embeddings atados); el codificador visual y la cabeza de decisión de 255 vías no se incluyen.

Su relevancia actual es que permite ejecutar un modelo de 27B en hardware AMD de consumo/estación de trabajo con 128 GB de memoria unificada, con ruta de prefill int4 y decodificación especulativa DFlash2. El autor advierte explícitamente que, al carecer de cabeza generativa, la salida de chat no produce inglés coherente: es un servidor de next-token del backbone de texto, no la API de decisión nativa de GLiDE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5/Qwen3.8, GGUF `qwen35`), 64 bloques, embeddings atados |
| Parametros totales | 25.624.600.064 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 nativa en el GGUF; la orden de servicio de ejemplo usa 131.072 |
| Tipos de cuantizacion | Q4_0_ROCMFP4_STRIX (tipo ggml 105), 4,39 BPW; embedding en Q6_K; tensores mixtos (416 x tipo 101, 80 x tipo 100, 353 x F32, 1 x Q6_K) |
| Idiomas soportados | no disponibles |
| Licencia | fastino-community (licencia "other") |
| Formato de pesos | GGUF (más dos ficheros de ruta `.a4w` y `.a4r` para Super Roc) |

## Arquitectura y entrenamiento
El GGUF se convirtió desde los safetensors BF16 de `fastino/GLiDE-27B` a un único BF16 GGUF de 25.624.600.064 parámetros, 850 tensores, 64 bloques y vocabulario de 248.320 tokens con embeddings atados (no existe `output.weight` separado). Los tensores visuales y la lectura de 255 vías no se escribieron en el GGUF. No hay tensores nextn/MTP en el fichero; la decodificación especulativa se realiza con un drafter externo `Qwen3.8-27B-DFlash2-Q4_K_M.gguf`.

La cuantización empleó una matriz de importancia calculada sobre 531 fragmentos x 512 tokens de texto de calibración agéntico (el mismo usado para el fichero Qwen3.8-27B STRIX), computada sobre un Q8_0 de GLiDE con 496 entradas de imatrix. El comando fue `llama-quantize --imatrix ... --output-tensor-type q6_K --token-embedding-type q6_K ... Q4_0_ROCMFP4_STRIX 16`, reduciendo el modelo de 48.880,09 MiB (16,00 BPW) a 13.421,67 MiB (4,39 BPW) en 188,5 s. La ruta de prefill int4 se generó con `int4_weights` de Super Roc desde el BF16, con escalas por columna volcadas sobre el fichero STRIX (prompt de 8K tokens, contexto 4096) y escalas rotadas de `ffn_down` volcadas con `SUPERROC_INT4_DOWN_ROT=256`.

## Capacidades
- Generación de texto next-token sobre el backbone transformer (sin cabeza generativa entrenada para chat).
- Ruta de prefill int4 de 4 bits sobre `ffn_gate`, `ffn_up`, `attn_gate`, `attn_q` y `attn_qkv` mediante Super Roc.
- Atención con VW plegado (`SUPERROC_ATTN_FOLDED=1`, `SUPERROC_ATTN_VW=1`) y `ffn_down` rotado en bloques de 256.
- Decodificación especulativa con drafter DFlash2 (`--speculative dflash2`) y `--prompt-lookup`.
- Reutilización de caché de prefijo: en una segunda vuelta de un prefijo de 1.802 tokens se reutilizaron 1.802/1.802; en la vuelta siguiente 1.802/1.899.
- Contexto nativo de 262.144 tokens en el GGUF.
- No expone la API de decisión nativa de GLiDE (lectura de 255 vías) ni capacidades de visión.
- No se ha demostrado soporte de tool calling: una petición con herramienta de clima devolvió HTTP 200 con `finish_reason=length` y sin `tool_calls`.

## Casos de uso
- Evaluación de hardware AMD Strix Halo: sirve para medir rendimiento y calidad de cuantizaciones ROCmFP4 en Ryzen AI Max+ 395 con 128 GB de memoria unificada, comparando PPL frente a la referencia Q8_0.
- Investigación de cuantización con imatrix: el repositorio documenta el proceso completo (531 fragmentos x 512 tokens, 496 entradas de imatrix, tipos de tensor exactos), útil como referencia reproducible para cuantizar modelos Qwen3.5/3.8.
- Pruebas de decodificación especulativa: permite validar el drafter DFlash2 y `--prompt-lookup` en un modelo de 27B, midiendo la tasa de aceptación y la reutilización de caché de prefijo.
- Desarrollo de runtimes ROCmFP4: el fichero y sus rutas `.a4w`/`.a4r` sirven para probar la carga de tipos ggml 100-106 y la verificación de capas y anchura del motor.
- Benchmarking de calidad de cuantización: la tabla de PPL (ratio 1,0319 con ruta de cinco tensores y 1,0193 con la pila completa frente a Q8_0) permite fijar umbrales de aceptación para futuras cuantizaciones.
- Evaluación comparativa de backbones: útil para estudiar el comportamiento del backbone de GLiDE en tareas de next-token sin la cabeza de decisión, por ejemplo en análisis de perplejidad sobre corpus propios.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica únicamente perplejidad con `qwen35_ppl` de Super Roc sobre texto retenido, contexto 4096, 5 fragmentos y 10.235 tokens puntuados (sha256 del corpus `167d6b72bcaf3e0139fa407889b7b1aeee18e304ec5b5ce6135efb669b9647f8`):

| Fichero / ruta | PPL | vs Q8_0 |
|---|---:|---:|
| Q8_0 referencia (no distribuido) | 373.673 | 1,000 |
| STRIX, ruta de cinco tensores activa | 385.580 | 1,0319 |
| STRIX, ruta de cinco tensores + down rotado + atención VW plegada | 380.893 | 1,0193 |

La PPL absoluta es elevada porque la cabeza nativa de GLiDE es una lectura de decisión de 255 vías, no una `lm_head` generativa; la métrica útil es el ratio frente al Q8_0 del propio fichero.

## Requisitos de hardware
- VRAM/memoria: el fichero GGUF ocupa 14.084.639.424 bytes (13.421,67 MiB, 4,39 BPW); las rutas de prefill añaden 8.640.268.824 bytes (`.a4w`) y 2.878.866.208 bytes (`.a4r`).
- GPU objetivo: AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151) con 128 GB de memoria unificada, donde se midieron las velocidades publicadas.
- Otras GPUs AMD en vista previa: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), mediante el build AMD Preview 1 de Super Roc; no hay velocidades publicadas para estos chips.
- Si la GPU tiene menos memoria que el modelo, puede mantener algunas capas en memoria del sistema a menor velocidad.
- Despliegue: runtime Super Roc (requiere ROCm 7.2.4 y `LD_LIBRARY_PATH` apuntando a ese `lib`); llama.cpp estándar rechaza los tipos de tensor ROCmFP4.
- Latencia y throughput: no disponibles en la información proporcionada (la sección de velocidad del README está truncada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---:|---|---|---|
| GLiDE-27B-ROCmFP4-STRIX-GGUF | 25,62B | 262.144 | GGUF ROCmFP4 (4,39 BPW) | fastino-community | Cuantización para AMD Strix Halo con Super Roc |
| fastino/GLiDE-27B (base) | 25,62B | no disponible | safetensors BF16 | fastino-community | Modelo de decisión con lectura de 255 vías y codificador visual |
| Qwen3.8-27B | no disponible | no disponible | no disponible | no disponible | Familia base citada; el drafter DFlash2 se distribuye en `z-lab/Qwen3.8-27B-DFlash2-GGUF` |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias
- El GGUF no incluye la cabeza de decisión de 255 vías ni el codificador visual: no reproduce la API de decisión nativa de GLiDE.
- Las completaciones de chat devuelven HTTP 200 con `finish_reason=length` y texto que no es inglés coherente, al no existir cabeza generativa ni objetivo de entrenamiento generativo.
- No se ha observado soporte de tool calling: una petición con herramienta devolvió `tool_calls` vacío.
- Los ficheros de ruta `.a4w` y `.a4r` solo son válidos para este GGUF; usarlos con otro fichero de 27B carga pero produce respuestas incorrectas, ya que el motor solo comprueba número de capas y anchura.
- Requiere un runtime que cargue ROCmFP4 (tipos ggml 100-106); llama.cpp estándar no es compatible.
- Configuración obligatoria según el autor: thinking off y `--presence-penalty 0`.
- Licencia fastino-community: es necesario revisar el enlace de licencia del modelo base antes de cualquier uso comercial.
- Idiomas soportados no disponibles.
- No hay velocidades publicadas para GPUs AMD distintas de gfx1151.
- El uso de un drafter DFlash2 externo implica descargar un fichero adicional de otro repositorio.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/kingjones777/GLiDE-27B-ROCmFP4-STRIX-GGUF
- Modelo base: https://huggingface.co/fastino/GLiDE-27B
- Licencia del modelo base: https://huggingface.co/fastino/GLiDE-27B/blob/main/LICENSE
- Drafter DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2-GGUF
- Build AMD Preview 1 de Super Roc: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issues de Super Roc (reporte de GPUs AMD): https://github.com/kingjones30/superroc/issues/4
