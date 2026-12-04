# MistVVK/Qwen4-35B-A3B-Twindex

## Resumen

Qwen4-35B-A3B-Twindex no es un modelo de lenguaje, sino un artefacto de calibración offline en formato `.twx` (TWX1 v1) para el modelo Qwen/Qwen4-35B-A3B y sus cuantizaciones que comparten los mismos pesos del indexador QSA (incluida unsloth/Qwen4-35B-A3B-GGUF). Lo publica el usuario MistVVK y su función es servir de caché de índice comprimida en VRAM para el motor de inferencia XeStrata, que realiza selección gruesa-a-fina de bloques en atención dispersa (QSA) sobre contextos largos.

El fichero contiene, para cada una de las 10 capas QSA de atención completa (capas físicas 3, 7, 11, 15, 19, 23, 27, 31, 35 y 39), un vector medio y dos matrices de proyección de 64 x 128 ajustadas mediante PCA sobre la métrica de queries con equilibrado de Hadamard (D = 128 -> 64, regularización 1e-6). Todo ello va indexado por el SHA-256 de los pesos canónicos del indexador, de modo que el artefacto solo es válido para modelos cuya huella coincida.

Es relevante ahora porque acompaña a un método de serving (Twindex, arXiv:2611.25078) orientado a reducir el coste de memoria de la atención dispersa en contextos de 64K, 128K y 262K tokens, con verificaciones empíricas publicadas sobre un motor real (XeStrata) en hardware Intel Arc Pro B70. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su tamaño es de 0,0 GB (el único fichero ocupa 660.544 bytes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Artefacto de calibración (no es un modelo); asociado a Qwen4-35B-A3B con atención dispersa QSA |
| Parametros totales | No aplica al artefacto; el modelo base es Qwen4-35B-A3B (35B en el nombre, desglose no disponible) |
| Parametros activos | No aplica al artefacto; el modelo base es MoE según el sufijo A3B (3B activos, dato no confirmado en la información) |
| Longitud de contexto | Calibrado para 64K, 128K y 262K tokens (splits de 128K en el ajuste) |
| Tipos de cuantizacion | El artefacto es agnóstico: verificado con fp32, bf16, fp16, int8 y nvfp4 en el modelo base |
| Idiomas soportados | Calibración construida con documentos en inglés y japonés, código Python y F#; idiomas del modelo base no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | `.twx` (formato TWX1 v1); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo: ajusta una proyección PCA sobre la métrica de queries para cada una de las 10 capas QSA de atención completa del modelo base. El ajuste se realizó con 262.144 tokens repartidos en dos splits simétricos de calibración de 128K, construidos con documentos disjuntos en inglés y japonés, código Python y fuentes F#. En total se procesaron 65.534 bloques agrupados y 16.128 queries de cabeza por capa en las 10 capas QSA, con D = 128 -> 64, equilibrado de Hadamard y regularización 1e-6. La energía compartida media resultó del 42,6% (rango 35,5%–47,8%) y la varianza explicada media por la PCA de la métrica de queries del 94,51% (rango 92,16%–97,64%).

La innovación técnica es el esquema de selección gruesa-a-fina: XeStrata mantiene una caché de índice comprimida en VRAM junto a una caché dinámica en caliente en GPU, de modo que puede descartar bloques de clave irrelevantes antes de la atención completa. El artefacto está ligado criptográficamente a los pesos del indexador mediante SHA-256 (`cc95fffa5e744a42facd7840b12149e859c4ddd427a447c2281d5d92cab802fc`), lo que garantiza que solo se aplica sobre indexadores compatibles. El fichero se generó dos veces con hilos BLAS fijados a 1 y se comparó byte a byte con `cmp`; los hashes se verificaron contra los metadatos LFS del Hub y contra una descarga de vuelta del repositorio.

## Capacidades

- Proporciona selección de bloques de atención de gruesa a fina para contextos largos en el motor XeStrata.
- Mantiene una caché de índice comprimida en VRAM (vector medio más dos matrices 64 x 128 por capa) junto a una caché en caliente dinámica en GPU.
- Soporta modo `Auto`, que activa o desactiva la compresión según el presupuesto de VRAM disponible, y modo `ForceOn` con umbral M configurable (1.280, 1.536, 2.048 bloques).
- Compatible con múltiples precisiones del modelo base: fp32, bf16, fp16, int8 y nvfp4.
- Verificado sobre cuantización GGUF Q4_K_XL (Qwen4-35B-A3B-UD-Q4_K_XL) en un motor real.
- Autoverificación de puntuaciones offline frente a `sel_blocks` en GPU con coincidencia del 100,0000% sobre 1.180 + 1.280 queries.
- No aporta capacidades de generación, razonamiento, código, visión ni tool calling por sí mismo: estas dependen del modelo base Qwen4-35B-A3B.

## Casos de uso

- Serving de contexto largo en 128K tokens con VRAM limitada: el artefacto permite que XeStrata mantenga la caché de índice comprimida (33,6 MiB frente a 160,0 MiB nativos en modo `ForceOn` con M = 1.280), liberando 126,5 MiB de VRAM con un coste de perplejidad del +2,749%.
- Despliegue en 262K tokens donde la compresión se activa automáticamente: en la prueba publicada el modo `Auto` ahorró 275,0 MiB de VRAM (45,1 frente a 320,0 MiB nativos) y mejoró la decodificación de 75,24 a 76,78 tok/s (+2,0%).
- Inferencia en hardware consumer o de gama profesional con VRAM ajustada: al reducir la caché de índice, permite sostener contextos de 64K–128K en GPUs donde la caché nativa no cabría.
- Evaluación de calidad de atención dispersa: los datos de recall@M y attention-mass@M permiten medir la degradación introducida por la selección de bloques antes de adoptar el método en producción.
- Reproducibilidad de serving: el SHA-256 del indexador y los hashes del fichero permiten auditar que la calibración corresponde exactamente a los pesos desplegados.
- Integración en pipelines con llama.cpp/GGUF: el artefacto está pensado para cuantizaciones que comparten el indexador QSA, como unsloth/Qwen4-35B-A3B-GGUF, y se usa junto al motor XeStrata con `--kv int8 --kv-resident auto`.

## Benchmarks y rendimiento

Datos publicados en la model card (no son benchmarks de conocimiento del modelo base, sino métricas de fidelidad y rendimiento del método Twindex):

| Prueba | Metrica | Resultado |
|---|---|---|
| Ajuste de calibración | Energía compartida media | 42,6% (35,5%–47,8%) |
| Ajuste de calibración | Varianza PCA explicada media | 94,51% (92,16%–97,64%) |
| Held-out 64K (16.383 bloques) | recall@1280 | 99,31% (fp32/bf16/fp16/int8); 99,20% (nvfp4) |
| Held-out 64K | attention-mass@1280 | 99,86% (fp32/bf16/fp16/int8); 99,84% (nvfp4) |
| Held-out 128K (32.119 bloques), M = 1.280 | recall / attention-mass | 96,60% (fp16/int8), 96,11% (nvfp4) / 98,83% (fp32/fp16), 98,82% (bf16/int8), 98,65% (nvfp4) |
| Held-out 128K, M = 1.536 | recall / attention-mass | 97,86% (fp32/bf16/fp16), 97,53% (nvfp4) / 99,26% (fp32/bf16/fp16/int8), 99,14% (nvfp4) |
| Held-out 128K, M = 2.048 | recall / attention-mass | 99,01% (fp16/bf16), 98,85% (nvfp4) / 99,66% (fp32/bf16/fp16/int8), 99,61% (nvfp4) |
| Motor real 64K, Auto | VRAM / PPL / KL | Inactivo, PPL 1,4136, mean_KL 0,000000, +0,000% |
| Motor real 64K, ForceOn M = 1.280 | VRAM / PPL / KL | 27,8 vs 80,6 MiB, PPL 1,4136 -> 1,4499 (+2,568%), mean_KL 0,014498 |
| Motor real 128K, Auto | VRAM / PPL / tok/s | Inactivo, PPL 2,2085, 3.407,1 tok/s prefill / 79,60 tok/s decode |
| Motor real 128K, ForceOn M = 1.280 | VRAM / PPL / KL | 33,6 vs 160,0 MiB, PPL 2,2085 -> 2,2693 (+2,749%), mean_KL 0,004429 |
| Motor real 262K, Auto | VRAM / PPL / tok/s | 45,1 vs 320,0 MiB, PPL 2,2896 -> 2,1815 (-4,724%), 2.899,4 vs 3.001,4 tok/s prefill, 76,78 vs 75,24 tok/s decode |

Entorno de las pruebas de motor real: Intel Arc Pro B70, `build/contrib-llvm`, Qwen4-35B-A3B-UD-Q4_K_XL, `--kv int8 --kv-resident auto`, NVFP4, hot = 4.096, `--spec-follow` de 64 filas frente a QSA nativa.

## Requisitos de hardware

- El artefacto en sí ocupa 660.544 bytes en disco; en VRAM la caché comprimida resultante ocupa entre 27,8 y 45,1 MiB según el contexto (64K–262K), frente a 80,6–320,0 MiB de la caché nativa.
- GPU verificada: Intel Arc Pro B70 con backend `build/contrib-llvm`. Otras GPU no están documentadas en la información disponible.
- El modelo base Qwen4-35B-A3B requiere hardware para 35B parámetros totales; el desglose de VRAM por cuantización no está disponible en la información proporcionada.
- Opciones de despliegue: motor XeStrata (LGPL-3.0-or-later), con GGUF del modelo base (por ejemplo, Qwen4-35B-A3B-UD-Q4_K_XL) y variables `XESTRATA_TWINDEX` / `XESTRATA_TWINDEX_DIR`. No se documenta compatibilidad con vLLM, llama.cpp directo, Ollama o TGI.
- Throughput medido en el entorno de prueba: prefill de 2.899,4–3.515,0 tok/s y decodificación de 75,24–80,49 tok/s según contexto y modo.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada artefactos de calibración comparables (mismo propósito, formato `.twx` o equivalente) para Qwen4-35B-A3B ni para otros modelos con atención dispersa QSA. La comparación con el propio Qwen4-35B-A3B sin Twindex sí aparece en los benchmarks anteriores (modo Auto bit a bit idéntico, PPL sin cambios).

## Limitaciones y advertencias

- No es un modelo utilizable de forma autónoma: sin el motor XeStrata y el modelo base Qwen4-35B-A3B (o una cuantización con el mismo indexador) no aporta ninguna funcionalidad.
- Vinculado por SHA-256 a un indexador concreto: cualquier cambio en los pesos del indexador invalida el artefacto.
- La compresión introduce degradación medible: en modo `ForceOn` a 128K la perplejidad sube un +2,749% y el top-1 baja al 96,88% (62/64); a 262K el mean_KL alcanza 0,060905 con top-1 del 95,31% (61/64).
- El modo `Auto` no comprime si el presupuesto de VRAM lo permite: a 64K y 128K permaneció inactivo en las pruebas, por lo que el ahorro solo se materializa en configuraciones con presión de memoria o forzando `ForceOn`.
- La calibración usa solo inglés, japonés, Python y F#; el comportamiento en otros idiomas o dominios no está verificado (el 4-gram overlap de las evaluaciones held-out es del 0,600% en 128K y 0,667% en 64K).
- Solo hay verificación publicada sobre una GPU Intel Arc Pro B70; el comportamiento en NVIDIA, AMD u otras arquitecturas no está documentado.
- El repositorio presenta 0 descargas y 0 likes, y el pipeline no está definido: no hay evidencia de adopción por terceros.
- La licencia Apache-2.0 cubre el artefacto y el modelo base, pero el motor XeStrata es LGPL-3.0-or-later y el script de calibración es 0BSD; conviene revisar cada componente por separado para uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MistVVK/Qwen4-35B-A3B-Twindex
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización GGUF compatible: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Paper Twindex: arXiv:2611.25078 ("Twindex: Index Cache Offloading with Coarse-to-Fine Selection for Long-Context Sparse-Attention Serving")
- Motor XeStrata: https://github.com/MistVVK/XeStrata
- Script de calibración: https://github.com/MistVVK/llm-weight-tools (`twindex_fit.py`, 0BSD)
