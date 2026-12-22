# ahrazzle/SmolLM2-360M-Siliquant-A16-BlockH4-QuadSnake-DownZeroCost-4.5bpw

## Resumen

SmolLM2-360M-Siliquant-A16-BlockH4-QuadSnake-DownZeroCost-4.5bpw es una copia cuantizada del modelo SmolLM2-360M de HuggingFaceTB, publicada por el usuario ahrazzle bajo la coleccion Moissanite Labs / Foundation-0. Aplica un esquema de cuantizacion propio denominado `A16-HF-v1` que combina una retícula entera de 16 dimensiones (A_16), rotacion Hadamard por bloques de 4 pesos (Block-H4), ordenacion serpentina de columnas (QuadSnake), codificacion con codigo corrector Extended Hamming [16,11,4] y un plegado offline de la permutacion de entrada de `down_proj` en las matrices vecinas.

El resultado es un checkpoint de 294,5 MiB (308.775.161 bytes) con un ancho de bits efectivo de 5,4448 bpw sobre 224 capas lineales, lo que supone una compresion de 2,9386x en pesos cuantizados y 2,3436x total respecto al modelo base en BF16. La motivacion principal es reducir el coste de memoria y almacenamiento de un modelo pequeno de generacion de texto en ingles sin introducir sobrecoste de runtime por permutaciones (0,00 % de gather overhead, con `perm_in=None` en las 224 capas).

El modelo esta pensado para evaluacion en investigacion e inferencia cuantizada mediante `transformers`, no para serving en produccion, y no anade capacidades mas alla de las de su modelo base. La licencia es Apache 2.0 heredada de SmolLM2-360M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo LLaMA (`llama`, `tie_word_embeddings=True`), base SmolLM2-360M |
| Parametros totales | 247.237.974 (metadatos del Hub); checkpoint cuantizado de 308.775.161 bytes |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | `A16-HF-v1`: retícula A_16, Block-H4, QuadSnake, Extended Hamming [16,11,4] (`qham11`, 0,6875 bpw), cocientes `qquot` con `k_bits` en {2, 3, 4} (todas las capas a `k_bits=4`), overflow CSR disperso, escalas en bits exactos IEEE-754 (`scales_fp16_bits`, `colscale_fp32_bits`); embeddings, `lm_head`, RMSNorm y biases en `bfloat16` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (heredada de SmolLM2-360M) |
| Formato de pesos | `safetensors` con `custom_code` (requiere `trust_remote_code`), libreria `transformers` |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-360M, un transformer decoder-only de la familia LLaMA con embeddings atados (`tie_word_embeddings=True`). Sobre esa base, la receta `A16-HF-v1` cuantiza 224 capas lineales: cada grupo de 16 pesos se proyecta sobre la retícula A_16 = 2Z^16 + C_[16,11,4], de modo que solo se almacenan 11 bits por grupo y las 5 coordenadas de paridad se reconstruyen mediante el codigo Extended Hamming [16,11,4] (`qham11`, 0,6875 bpw). Antes del redondeo, cada bloque de 4 pesos se mezcla con una transformada Hadamard pequena (Block-H4) para repartir pesos grandes entre coordenadas. El tamano de grupo es g=32, mas fino que el habitual 128, a cambio de mas metadatos de escala.

La innovacion principal es el plegado offline de `down_proj`: la permutacion de filas que `down_proj` necesitaria en inferencia se empuja a las filas de salida de `gate_proj` y `up_proj` durante la construccion del checkpoint, de forma que todas las capas cargan con `perm_in=None` y el sobrecoste de runtime por gathers es 0,00 %. La ordenacion QuadSnake asigna columnas a sub-bloques en serpentina para que columnas pesadas contiguas no caigan en el mismo sub-bloque. La calibracion empleo 6.144 tokens disjuntos de validacion de WikiText-2 con g=32. El checkpoint se verifico con 19.660.800 bloques A_16 y 0 errores de sindrome (SECDED). No se documenta en la informacion disponible un proceso de RLHF, DPO ni datos de preentrenamiento propios: el modelo hereda el entrenamiento de SmolLM2-360M.

## Capacidades

- Generacion de texto en ingles, heredada de SmolLM2-360M.
- Razonamiento basico y respuesta a instrucciones en la medida en que lo permite un modelo de 360M de parametros.
- Generacion de codigo limitada, evaluada por el autor sobre CPython (PPL 5,124338 frente a 5,044993 en BF16).
- Capacidades multilingues: solo ingles declarado; no hay soporte documentado de otros idiomas.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el autor indica explicitamente que no tiene capacidades mas alla del modelo base.
- Modo thinking, vision o audio: no disponible.
- Inferencia en CPU o CUDA con `from_pretrained` estandar, sin compilacion CUDA personalizada; los kernels PTX y AVX-512 incluidos son implementaciones de referencia.

## Casos de uso

- Evaluacion de investigacion en cuantizacion: el checkpoint sirve para reproducir y comparar la receta `A16-HF-v1` frente a BF16 y a otras recetas (Block-H2) midiendo PPL y KL en WikiText-2 y CPython, con los numeros de referencia ya publicados por el autor.
- Inferencia en entornos con memoria muy limitada: con 294,5 MiB de checkpoint cabe en CPU, Raspberry Pi o GPUs de gama baja, permitiendo ejecutar un modelo de 360M en dispositivos donde BF16 no seria viable.
- Prototipado de pipelines de generacion de texto en ingles: util para pruebas locales de `transformers` con `trust_remote_code` antes de decidir si se escala a un modelo mayor.
- Validacion de formatos de cuantizacion: los ficheros `qham11`, `qquot`, `qov_rowptr`, `qov_col`, `qov_val` y `scales_fp16_bits` permiten probar herramientas de desempaquetado y verificacion SECDED del repositorio Moissanite-Labs/quant.
- Educacion y docencia sobre cuantizacion con retículas y codigos correctores: el modelo ilustra de forma concreta A_16, Hadamard por bloques y Extended Hamming aplicados a pesos reales.
- Baseline de comparacion en articulos sobre compresion de modelos pequenos: al tener PPL y KL publicados frente a BF16 y Block-H2, sirve como punto de referencia reproducible.
- No es adecuado para serving en produccion ni para tareas que requieran contexto largo, multilingue o tool calling, segun las propias advertencias del autor.

## Benchmarks y rendimiento

| Metrica | Cuantizado (A16-HF-v1) | BF16 (base) | Block-H2 (referencia del autor) |
|---|---|---|---|
| WikiText-2 PPL | 16,926345 | 16,394834 | no disponible |
| WikiText-2 top-1 agreement | 90,4110 % | 100 % (referencia) | no disponible |
| WikiText-2 KL | 0,027934 | 0 (referencia) | 0,035651 (-21,65 %) |
| CPython PPL | 5,124338 | 5,044993 | no disponible |
| CPython top-1 agreement | 92,2945 % | 100 % (referencia) | no disponible |
| CPython KL | 0,025417 | 0 (referencia) | 0,032959 (-22,88 %) |
| Compresion pesos cuantizados | 2,9386x | 1x | no disponible |
| Compresion total | 2,3436x | 1x | no disponible |
| Ancho de bits efectivo | 5,4448 bpw | 16 bpw | no disponible |
| Sobrecoste de gather en runtime | 0,00 % | no aplica | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las unicas metricas son perplejidad, KL y acuerdo top-1 sobre WikiText-2 y CPython.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 294,5 MiB; con activaciones y overhead de `transformers` se puede ejecutar en menos de 1 GB de memoria, tanto en CPU como en GPU.
- GPU recomendadas: cualquier GPU CUDA con al menos 1 GB de VRAM; el modelo no requiere A100 ni H100. En consumer GPU cabe en GTX 1050, RTX 2060, RTX 3050, RTX 4090, etc.
- Cabe en consumer GPU y tambien en CPU; el autor menciona kernels de referencia PTX y AVX-512, lo que sugiere soporte optimizado en CPU x86 modernas.
- Opciones de despliegue: `transformers` con `from_pretrained` y `trust_remote_code=True` (formato safetensors con `custom_code`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible; al no haber GGUF publicado, llama.cpp y Ollama no son opciones directas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-360M-Siliquant-A16-BlockH4-QuadSnake-DownZeroCost-4.5bpw | 247.237.974 | no disponible | safetensors, A16-HF-v1 a 5,4448 bpw | Apache 2.0 | Hugging Face, 800 descargas |
| HuggingFaceTB/SmolLM2-360M (base) | ~360M | no disponible en la informacion | safetensors BF16 | Apache 2.0 | Hugging Face |
| SmolLM2-360M-A16-BlockH4-QuadSnake-DownZeroCost-4.5bpw-mlabs (variante del mismo autor) | ~360M | no disponible | safetensors, misma receta | Apache 2.0 | Hugging Face |
| Block-H2 (referencia interna del autor) | ~360M | no disponible | cuantizacion A16 con Block-H2 | no disponible | no disponible |

Frente al modelo base, la version cuantizada reduce el checkpoint de ~720 MB en BF16 a 294,5 MiB con una perdida de PPL de 0,53 puntos en WikiText-2 y 0,08 en CPython. Frente a Block-H2, mejora el KL un 21,65 % en WikiText-2 y un 22,88 % en CPython. No se dispone de comparativas con otras familias de modelos pequenos (Qwen2-0.5B, TinyLlama, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- El autor indica explicitamente que el modelo es para evaluacion en investigacion e inferencia cuantizada con `transformers`, no para serving en produccion.
- No anade capacidades mas alla de SmolLM2-360M; cualquier limitacion del base (razonamiento, codigo, conocimiento factual) se mantiene.
- Solo ingles declarado; no hay soporte multilingue documentado.
- Riesgo de alucinacion propio de un modelo de 360M de parametros; no se han publicado evaluaciones de factualidad.
- La cuantizacion introduce una perdida medible: PPL 16,926345 frente a 16,394834 en BF16 (WikiText-2) y 90,4110 % de acuerdo top-1.
- Requiere `trust_remote_code=True` por el `custom_code` del checkpoint, lo que implica ejecutar codigo del autor; conviene auditar el repositorio antes de usarlo.
- Los kernels PTX y AVX-512 incluidos son implementaciones de referencia, no optimizadas para produccion.
- Licencia Apache 2.0 heredada: permite uso comercial, pero se recomienda revisar las condiciones del modelo base SmolLM2-360M.
- No hay GGUF ni soporte documentado en llama.cpp, Ollama, vLLM o TGI, lo que limita las opciones de despliegue.
- La longitud de contexto no se documenta en la informacion disponible; no debe asumirse la del modelo base sin verificarla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/SmolLM2-360M-Siliquant-A16-BlockH4-QuadSnake-DownZeroCost-4.5bpw
- Variante mlabs: https://huggingface.co/ahrazzle/SmolLM2-360M-A16-BlockH4-QuadSnake-DownZeroCost-4.5bpw-mlabs
- Coleccion del autor: https://huggingface.co/collections/ahrazzle/best-in-class-standard-stack-6b060e6988afd65942cd7768
- Repositorio GitHub Moissanite-Labs/quant: https://github.com/Moissanite-Labs/quant
- Modelo base SmolLM2-360M: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Licencia Apache 2.0 del base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M/blob/main/LICENSE
