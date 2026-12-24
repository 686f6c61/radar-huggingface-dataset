# ArifiLabs/Qwen4-35B-A3B-PLE-DF11

## Resumen

Qwen4-35B-A3B-PLE-DF11 es un sidecar (artefacto auxiliar) de pesos comprimidos sin pérdida para la tabla de embeddings por capa (per-layer token embedding, PLE) del modelo Qwen4-35B-A3B, publicado por ArifiLabs. No es un modelo generativo independiente: es un fichero `.df11` que sustituye al shard BF16 de la tabla `per_layer_token_embd.weight` (`[160003584, 128]`, 38,15 GiB en bruto) cuando se ejecuta con el fork `ArifiLabs/llama.cpp` y la bandera `--ple-df11`.

El problema que resuelve es el coste en disco y en tráfico de lectura NVMe de mantener una tabla PLE grande en BF16 sin cuantizar. Aplicar cuantización agresiva (por ejemplo `IQ3_XXS`) reduce el tamaño pero introduce deriva medible en el embedding (`+0,0158` de KLD); mantener BF16 crudo preserva la precisión exacta pero ocupa 38,15 GiB. DF11 comprime el exponente redundante de cada BF16 mediante Huffman canónico de cuatro flujos y reduce el fichero a 27,32 GiB (-28,38 %, -10,83 GiB) con reconstrucción bit a bit idéntica sobre los 20.480.458.752 pesos.

La relevancia en el momento actual se debe a que permite combinar un núcleo Qwen4-35B-A3B cuantizado a 3 bits con una tabla PLE en precisión BF16 completa, con 0 MiB de VRAM GPU adicional (la tabla se lee de forma perezosa desde RAM del host vía `mmap`/NVMe) y un coste de decodificación de aproximadamente 0,63 µs por fila en caché caliente. El repo no registra descargas ni likes en el momento de la consulta y fue creado el 2026-12-15.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: artefacto de compresión de pesos (sidecar PLE) para un transformer MoE; DFloat11 con Huffman canónico de 4 flujos (L_max = 11, LUT L1 de 4 KiB) sobre exponentes BF16 |
| Parametros totales | No disponible para el modelo base en la información proporcionada; el sidecar cubre 20.480.458.752 pesos (160.003.584 filas x 128 columnas) |
| Parametros activos | No disponible (el nombre "A3B" sugiere un MoE con ~3B activos, pero no se confirma en los datos) |
| Longitud de contexto | No disponible en la información del modelo; el ejemplo de lanzamiento usa `-c 131072` |
| Tipos de cuantizacion | No aplica al sidecar (es sin pérdida, 0 bits de error); el núcleo Qwen4-35B-A3B se distribuye en GGUF como `Q3_K_S`, `UD-IQ3_S`, `IQ3_XXS`, entre otros. Alternativas PLE: `Q8_0` (20,27 GiB) e `IQ3_XXS` (~10,7 GiB) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (pesos del modelo base); el motor y los conversores de Arifi Labs se rigen por MITNC-1.0 |
| Formato de pesos | DF11 (`ARIFIDF1` v1, `u8_slens=1`), fichero `Qwen4-35B-A3B-PLE-BF16.df11` de 27,32 GiB; el modelo base en GGUF |

## Arquitectura y entrenamiento

El objeto empaquetado es la tabla `per_layer_token_embd.weight` de Qwen4-35B-A3B, con forma `[160003584, 128]` en BF16, que el motor lee de forma perezosa fila a fila desde la RAM del host o NVMe sin ocupar VRAM. DFloat11 adapta la compresión de exponentes descrita en el artículo arXiv:2504.11651 a un acceso aleatorio por filas: el exponente redundante de 8 bits de cada valor BF16 (2,55 bits/parámetro de entropía de Shannon según la documentación) se codifica con un código Huffman canónico de longitud limitada en cuatro flujos, mientras que el bit de signo y la mantisa de 7 bits se conservan literalmente. Cada fila se decodifica de forma independiente en tiempo O(1) desde `mmap`/NVMe.

No se trata de un proceso de entrenamiento ni de fine-tuning: el sidecar se genera de forma determinista a partir del shard BF16 original (`unsloth/Qwen4-35B-A3B-GGUF`, `Qwen4-35B-A3B-BF16-00003-of-00003.gguf`). El proceso de codificación con 24 hilos tarda 71,01 s y la verificación bit a bit 35,32 s, con un uso de RAM acotado en streaming de aproximadamente 60 MiB. No se dispone de información sobre la arquitectura interna del modelo base, la composición del dataset de entrenamiento ni el uso de RLHF o DPO, porque la información proporcionada solo documenta el sidecar.

Métricas verificadas del artefacto:

| Métrica | BF16 PLE en bruto | Sidecar DF11 |
|---|---|---|
| Tamaño en disco | 39.063,38 MiB (38,15 GiB) | 27.977,61 MiB (27,32 GiB), -28,38 % |
| Error de reconstrucción | 0 bits (referencia) | 0 bits discrepantes en 20.480.458.752 pesos (0,0000 KLD) |
| VRAM GPU extra | 0 MiB | 0 MiB |
| Coste de decodificación CPU | memcpy directo | ~0,63 µs/fila en caché caliente (3,26 GB/s, 1 núcleo F32) |
| Tiempo de codificación / verificación (24 hilos) | - | 71,01 s / 35,32 s |

## Capacidades

- Sustitución sin pérdida de la tabla PLE BF16 del modelo Qwen4-35B-A3B dentro de una pila GGUF cuantizada a 3 bits, preservando la precisión exacta de los embeddings (0 bits de error, 0,0000 KLD).
- Acceso aleatorio perezoso por filas (`O(1)`) desde `mmap`/NVMe, sin asignar VRAM GPU a la tabla.
- Compatibilidad con cualquier GGUF base de Qwen4-35B-A3B (por ejemplo `dondon-Q3_K_S` o `UD-IQ3_S`) y con cualquier drafter (`DFlash2`, `D-MTP` o `Plain`) para decodificación especulativa.
- Codificación y decodificación deterministas y reproducibles bit a bit: la herramienta `llama-df11` permite inspeccionar la entropía de exponentes, codificar, verificar y hacer bench; se incluye un codec Python de referencia (`df11_ple_codec.py`).
- Verificación de integridad mediante `SHA256SUMS.txt`.
- No es un modelo autónomo: no genera texto por sí mismo; requiere `ArifiLabs/llama.cpp` `v1.2.8-dev+` (versión recomendada `v1.3.0-b13203`) con soporte portable Vulkan/CPU.
- Capacidades de generación, razonamiento, código, visión o tool calling dependen exclusivamente del modelo base Qwen4-35B-A3B; no se detallan en la información disponible.

Ejemplo de lanzamiento documentado:

```bash
llama-server \
  -m Qwen4-35B-A3B-dondon-Q3_K_S.gguf \
  --ple-df11 Qwen4-35B-A3B-PLE-BF16.df11 \
  -md dflash2-Qwen4-35B-A3B-Q8_0.gguf \
  -ngl 999 -fa on -c 131072 --kv-tail 256
```

## Casos de uso

- Despliegue de Qwen4-35B-A3B cuantizado a 3 bits en equipos con almacenamiento NVMe limitado: el sidecar ahorra 10,83 GiB frente al shard PLE BF16 en bruto, manteniendo la tabla PLE en precisión completa para no degradar la calidad de las representaciones de token.
- Inferencia en estaciones de trabajo con GPU de consumo: como la tabla PLE se lee de forma perezosa desde RAM del host con 0 MiB de VRAM GPU, el presupuesto de memoria gráfica se dedica íntegramente al núcleo cuantizado y a la caché KV (`-c 131072 --kv-tail 256`).
- Evaluación de la deriva de cuantización en tablas de embeddings: siendo un artefacto sin pérdida (0 bits de error, 0,0000 KLD), sirve de referencia para medir el efecto de sustituir PLE por `Q8_0` (20,27 GiB) o `IQ3_XXS` (~10,7 GiB).
- Decodificación especulativa con contexto largo: el sidecar se combina con drafters `DFlash2`, `D-MTP` o `Plain`, y la lectura perezosa de filas permite operar con ventanas muy amplias sin penalizar la VRAM con la tabla de embeddings.
- Reproducción y auditoría de artefactos de compresión: el repo incluye codec Python y sumas SHA-256, lo que permite verificar de forma independiente que cada peso reconstruido coincide bit a bit con el shard BF16 de origen.
- Servidor local multiusuario con Vulkan o CPU: el motor `llama.cpp` de Arifi Labs es portable en Vulkan/CPU, y el coste de decodificación por fila (~0,63 µs en caché caliente, ~1 % de sobrecarga de CPU por token según la documentación) queda oculto tras el cómputo en GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo en la información disponible (MMLU, HumanEval, GSM8K, etc.). Las únicas métricas documentadas son las de compresión y verificación del sidecar:

| Métrica | Valor |
|---|---|
| Error de reconstrucción | 0 bits discrepantes en 20.480.458.752 pesos (0,0000 KLD) |
| Reducción de tamaño | -28,38 % (-10,83 GiB) frente a BF16 PLE en bruto |
| VRAM GPU adicional | 0 MiB |
| Decodificación de fila en caché caliente | ~0,63 µs/fila (3,26 GB/s, 1 núcleo, F32) |
| Codificación (24 hilos) | 71,01 s |
| Verificación bit a bit (24 hilos) | 35,32 s |
| RAM requerida en streaming | ~60 MiB |
| Deriva de cuantización de referencia | `+0,0158` KLD con PLE `IQ3_XXS` (valor que DF11 evita) |

## Requisitos de hardware

- VRAM GPU añadida por el sidecar: 0 MiB (la tabla PLE se lee de la RAM del host o NVMe mediante `mmap` perezoso).
- Almacenamiento: 27,32 GiB para el fichero `.df11`, más el GGUF base cuantizado a 3 bits y el drafter si se usa decodificación especulativa. Frente al shard BF16 en bruto se ahorran 10,83 GiB; frente a `Q8_0` PLE (20,27 GiB) ocupa 7,05 GiB más, y frente a `IQ3_XXS` (~10,7 GiB) ocupa 16,62 GiB más.
- RAM del host: streaming con aproximadamente 60 MiB durante la codificación y verificación; en inferencia depende del tamaño de las filas mapeadas y de la caché del sistema operativo (el coste de decodificación medido, 0,63 µs/fila, corresponde a caché caliente).
- GPU no especificadas por el autor: la documentación solo indica que el motor tiene backend portable Vulkan/CPU y recomienda `-ngl 999`. No se citan modelos concretos (A100, H100, RTX 4090) ni estimaciones de VRAM total para el modelo base.
- Despliegue: `ArifiLabs/llama.cpp` `v1.3.0-b13203` o superior (`v1.2.8+`), con `llama-server` y la bandera `--ple-df11`. No se documenta compatibilidad con vLLM, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de tokens por segundo; el único dato de coste es el de decodificación de fila PLE (~0,63 µs/fila; ~1 % de sobrecarga de CPU por token, oculta tras el cómputo en GPU).
- Compatibilidad de banderas: hay que pasar `--ple-df11` o un fichero `--shard` PLE, nunca ambos.

## Comparativa con modelos similares

No se dispone de datos del modelo base ni de alternativas comparables en la información proporcionada. La única comparación documentada es entre variantes del propio shard PLE de Qwen4-35B-A3B:

| Variante PLE | Tamaño en disco | Precisión | Nota |
|---|---:|---|---|
| BF16 en bruto | 38,15 GiB | Exacta (referencia) | Máximo tamaño y tráfico NVMe |
| DF11 BF16 (este repo) | 27,32 GiB | Sin pérdida (0 bits de error, 0,0000 KLD) | -10,83 GiB, 0 MiB VRAM GPU |
| `Q8_0` PLE (`--shard`) | 20,27 GiB | Prácticamente sin pérdida (-0,0158 KLD recuperados frente a PLE de 3 bits) | Menor huella en disco |
| `IQ3_XXS` PLE (`--shard`) | ~10,7 GiB | Con pérdida (+0,0158 KLD) | Huella mínima para portátiles con poco almacenamiento |

Frente a modelos completos de categoría similar (mismo tamaño o tarea): no disponible.

## Limitaciones y advertencias

- Solo es apto con `ArifiLabs/llama.cpp` `v1.2.8+` (recomendado `v1.3.0-b13203`); no funciona con `llama.cpp` upstream, vLLM, Ollama ni TGI según la documentación.
- Incompatibilidad de bandera: no se puede combinar `--ple-df11` con un fichero `--shard` PLE.
- Ocupa 7,05 GiB más que el shard PLE `Q8_0` y 16,62 GiB más que `IQ3_XXS`; en discos muy ajustados la variante `IQ3_XXS` puede ser preferible asumiendo una deriva medible de calidad (`+0,0158` KLD).
- Depende de lectura aleatoria de filas desde RAM o NVMe: en almacenamiento lento o con caché fría, la latencia de decodificación puede degradarse respecto al valor medido en caché caliente (~0,63 µs/fila).
- Licencia dual: los pesos heredan Apache-2.0 del modelo base Qwen4-35B-A3B; el motor, conversores, benchmarks y documentación de Arifi Labs se rigen por MITNC-1.0, cuyos términos concretos (restricciones de uso comercial) no se detallan en la información disponible y conviene revisar antes de un despliegue en producción.
- No hay resultados de benchmarks de calidad del modelo base en la información suministrada, ni datos sobre idiomas soportados, sesgos o riesgo de alucinación; estas limitaciones deben evaluarse sobre Qwen4-35B-A3B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria pública del artefacto más allá de las verificaciones bit a bit y los checksums SHA-256 incluidos por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArifiLabs/Qwen4-35B-A3B-PLE-DF11
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Shard BF16 de origen: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Artículo DFloat11: https://arxiv.org/abs/2504.11651
- Motor llama.cpp de Arifi Labs: https://github.com/ArifiLabs/llama.cpp
- Release del motor: https://github.com/ArifiLabs/llama.cpp/releases/tag/v1.3.0-b13203
- Benchmarks interactivos: https://arifilabs.com/llama-cpp/
