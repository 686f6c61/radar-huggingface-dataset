# ArifiLabs/Qwen4-35B-A3B-PLE-DF11

## Resumen

ArifiLabs/Qwen4-35B-A3B-PLE-DF11 es un sidecar de embeddings por capa (per-layer token embedding, PLE) para el modelo Qwen4-35B-A3B, comprimido con DFloat11 (DF11) de forma matematicamente sin perdida. No es un modelo completo, sino un fichero auxiliar de 27,32 GiB que sustituye a la tabla PLE en BF16 original (38,15 GiB) cuando se ejecuta con ArifiLabs/llama.cpp y la opcion `--ple-df11`.

El problema que resuelve es concreto: Qwen4-35B-A3B emplea una tabla PLE de 160.003.584 x 128 en BF16 que se lee de forma perezosa desde RAM/NVMe sin ocupar VRAM. Cuantizarla a 3 bits (IQ3_XXS) reduce el espacio en disco pero introduce deriva medible (+0,0158 KLD), mientras que mantenerla en BF16 cuesta 38,15 GiB de disco y trafico NVMe. DF11 comprime el exponente redundante de cada peso BF16 con un codigo Huffman canonico de 4 flujos y longitud limitada (L_max = 11), preservando signo y mantisa de forma literal, con decodificacion O(1) por fila desde mmap.

Es relevante porque permite combinar precision BF16 exacta en los embeddings con un nucleo cuantizado a 3 bits del modelo, ahorrando 10,83 GiB en SSD y 0 MiB de VRAM adicional, con un coste de CPU de aproximadamente 0,63 us por fila en cache caliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sidecar de tabla de embeddings por capa (PLE) para Qwen4-35B-A3B; no es un modelo completo |
| Parametros totales | 20.480.458.752 pesos BF16 en la tabla `per_layer_token_embd.weight` (160.003.584 x 128) |
| Parametros activos | No aplica (no es MoE; el modelo base Qwen4-35B-A3B si lo es, pero este fichero no) |
| Longitud de contexto | No disponible (depende del modelo base y del motor; el ejemplo de uso indica `-c 131072`) |
| Tipos de cuantizacion | DF11 (DFloat11) sin perdida sobre BF16; formato `ARIFIDF1` v1 con `u8_slens=1` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Fichero `.df11` (sidecar binario) compatible con llama.cpp; no es safetensors ni GGUF |

## Arquitectura y entrenamiento

Este repositorio no contiene un modelo entrenado, sino un artefacto de compresion. El objeto comprimido es la tabla `per_layer_token_embd.weight` de Qwen4-35B-A3B, de forma [160003584, 128] en BF16. DF11 adapta DFloat11 (arXiv:2504.11651) al acceso aleatorio por filas de tablas PLE cargadas de forma perezosa desde host: el exponente de 8 bits de cada peso BF16 (entropia Shannon de 2,55 bits/parametro) se codifica con un codigo Huffman canonico de 4 flujos con longitud limitada (L_max = 11) y una LUT de decodificacion L1 de 4 KiB; el bit de signo y la mantisa de 7 bits se conservan literalmente.

El resultado verificado es de 0 bits erroneos en 20.480.458.752 pesos, es decir, reconstruccion matematicamente identica al BF16 original (0,0000 KLD). La codificacion se realiza en streaming con memoria acotada (menos de 256 MiB de RAM) y la verificacion bit a bit en aproximadamente 60 MiB de RAM; con 24 hilos, la codificacion tarda 71,01 s y la verificacion 35,32 s. No hay datos de entrenamiento, RLHF ni DPO porque no es un modelo generativo.

## Capacidades

- Proporciona la tabla de embeddings por capa de Qwen4-35B-A3B en precision BF16 exacta, sin cuantizacion con perdida.
- Decodificacion por fila en tiempo O(1) directamente desde mmap o NVMe, con 0 MiB de VRAM adicional.
- Compatible con cualquier nucleo GGUF de Qwen4-35B-A3B (por ejemplo D-Q3_K_S, UD-IQ3_S) y con cualquier drafter (DFlash2, D-MTP o Plain).
- Integracion con ArifiLabs/llama.cpp (v1.2.8-dev, commit 98ce60c571 o posterior) mediante la opcion `--ple-df11`, sin variables de entorno.
- Incluye herramienta Python de referencia (`df11_ple_codec.py`) para codificar, decodificar y verificar.
- Incluye sumas de comprobacion SHA-256 (`SHA256SUMS.txt`).
- No ofrece generacion de texto, razonamiento, codigo, vision ni tool calling por si mismo: esas capacidades dependen del modelo base Qwen4-35B-A3B y del motor.

## Casos de uso

- Despliegue de Qwen4-35B-A3B con precision exacta en embeddings: usar `--ple-df11` junto a un nucleo cuantizado a 3 bits permite mantener la tabla PLE en BF16 sin perdida mientras el resto del modelo ocupa mucho menos espacio, evitando la deriva de +0,0158 KLD que introduce IQ3_XXS.
- Servidores con almacenamiento limitado: ahorra 10,83 GiB en SSD frente al shard PLE en BF16 bruto (27,32 GiB frente a 38,15 GiB), util en estaciones de trabajo con NVMe de capacidad ajustada.
- Inferencia en GPUs de consumo: el sidecar se lee de forma perezosa desde host con 0 MiB de VRAM adicional, por lo que no reduce el presupuesto de VRAM disponible para el nucleo del modelo y el contexto KV.
- Pipelines de evaluacion reproducibles: el repositorio incluye codificador, verificador y sumas SHA-256, lo que permite reconstruir bit a bit el sidecar desde el shard BF16 de unsloth y auditar la integridad en entornos de CI.
- Investigacion sobre compresion sin perdida: DF11 sirve como caso practico de compresion Huffman de exponentes BF16 aplicada a tablas de embeddings de acceso aleatorio, con metricas de coste de decodificacion (aproximadamente 0,63 us por fila, 3,26 GB/s en un nucleo en F32).
- Comparativas de calidad de cuantizacion: permite aislar el efecto de la cuantizacion del nucleo (3 bits) manteniendo los embeddings en BF16 exacto, de modo que las diferencias observadas en KLD o perplejidad se atribuyan al nucleo y no a la tabla PLE.
- Entornos sin GPU dedicada con Vulkan/CPU: el motor ArifiLabs/llama.cpp es portable Vulkan/CPU, y el coste de decodificacion Huffman (aproximadamente 1% de CPU por token) queda oculto tras el calculo en GPU cuando esta existe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo en la informacion disponible. Los datos verificados que si aparecen en la model card son de compresion y rendimiento del sidecar:

| Metrica | BF16 PLE bruto | Sidecar DF11 | Diferencia |
|---|---:|---:|---:|
| Tamano en disco | 39.063,38 MiB (38,15 GiB) | 27.977,61 MiB (27,32 GiB) | -28,38% (-10,83 GiB) |
| Error de reconstruccion | 0 bits (referencia) | 0 bits erroneos en 20.480.458.752 pesos | Sin perdida (0,0000 KLD) |
| VRAM adicional | 0 MiB | 0 MiB | +0,0 MiB |
| Coste de decodificacion CPU | memcpy bruto | ~0,63 us/fila en cache caliente (3,26 GB/s, 1 nucleo F32) | Aproximadamente 1% de CPU por token |
| Tiempo de codificacion / verificacion (24 hilos) | - | 71,01 s / 35,32 s | RAM acotada (~60 MiB) |

## Requisitos de hardware

- VRAM adicional para el sidecar: 0 MiB; la tabla se lee de forma perezosa desde RAM o NVMe mediante mmap.
- Almacenamiento: 27,32 GiB para el fichero `.df11`, mas el espacio del nucleo GGUF de Qwen4-35B-A3B y del drafter si se usa.
- RAM: la codificacion y la verificacion en streaming usan menos de 256 MiB y aproximadamente 60 MiB respectivamente; la inferencia depende del nucleo y del contexto KV.
- GPU: no se especifican modelos recomendados en la informacion disponible; el motor ArifiLabs/llama.cpp es portable Vulkan/CPU y el ejemplo de uso emplea `-ngl 999 -fa on`.
- Despliegue: ArifiLabs/llama.cpp v1.2.8-dev (commit 98ce60c571 o posterior) con `llama-server`, `--ple-df11`, `-md` para el drafter, `-c 131072` y `--kv-tail 256` en el ejemplo. No se indica compatibilidad con vLLM, Ollama o TGI.
- Throughput y latencia del modelo completo: no disponibles; solo se documenta el coste de decodificacion por fila del sidecar (aproximadamente 0,63 us en cache caliente).

## Comparativa con modelos similares

La comparativa relevante es entre variantes del shard PLE de Qwen4-35B-A3B, segun la propia model card:

| Variante PLE | Tamano en disco | Precision | Perdida | Uso recomendado |
|---|---:|---|---|---|
| BF16 bruto | 38,15 GiB | BF16 exacta | 0 KLD | Referencia sin compresion |
| DF11 (este repo) | 27,32 GiB | BF16 exacta | 0,0000 KLD | Maxima exactitud con -10,83 GiB |
| Q8_0 (`--shard`) | 20,27 GiB | 8 bits | Practicamente sin perdida | Menor huella en SSD |
| IQ3_XXS (`--shard`) | ~10,7 GiB | 3 bits | +0,0158 KLD | Portatiles con poco almacenamiento |

No se dispone de comparativa con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el nucleo GGUF de Qwen4-35B-A3B y el motor ArifiLabs/llama.cpp no genera texto ni ejecuta tareas.
- Requiere una version concreta del motor (v1.2.8-dev, commit 98ce60c571 o posterior); no se documenta compatibilidad con llama.cpp upstream, vLLM, Ollama ni TGI.
- `--ple-df11` y `--shard` son mutuamente excluyentes: no se pueden pasar ambos ficheros PLE a la vez.
- El sidecar es mas grande que las alternativas con perdida (27,32 GiB frente a 20,27 GiB en Q8_0 y aproximadamente 10,7 GiB en IQ3_XXS); la ganancia solo se justifica si se necesita exactitud BF16 en los embeddings.
- La decodificacion Huffman anade aproximadamente un 1% de coste de CPU por token, oculto tras el calculo en GPU pero perceptible en despliegues solo CPU.
- El acceso perezoso depende de RAM o NVMe: en almacenamiento lento el rendimiento puede degradarse respecto a cache caliente.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinacion propios, ya que el artefacto no genera contenido; esos aspectos dependen del modelo base Qwen4-35B-A3B.
- Licencia Apache-2.0 heredada del modelo base; no se indican restricciones adicionales para uso comercial en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ArifiLabs/Qwen4-35B-A3B-PLE-DF11
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Shard BF16 de origen (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Paper de DFloat11: https://arxiv.org/abs/2504.11651
- Motor llama.cpp de ArifiLabs: https://github.com/ArifiLabs/llama.cpp
- Benchmarks interactivos: https://arifilabs.com/llama-cpp/
