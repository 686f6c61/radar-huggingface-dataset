# Gavin-chen/LFM2.5-230M-Q3_8-Q2_8-GGUF

## Resumen

Repositorio de cuantizaciones GGUF de muestra del modelo LFM2.5-230M, publicado por Gavin-chen (usuario asociado al fork `Gavin0725/llama.cpp-q3_8`). Los ficheros ilustran una familia propietaria de cuantizacion asimetrica de codigo-libro espejo con cuatro niveles (`Q3_8`, `Q3_16`, `Q2_8` y `Q2_16`), implementada sobre `ggml` con bloques micro de 256 pesos (`QK = 256`) y alineacion de 2 bytes.

El modelo base tiene 229.693.184 parametros (unos 230M) y la cuantizacion permite reducir el peso de los ficheros desde 440,49 MiB en `F16` hasta 93,48 MiB en `Q2_16`, con la mayor parte de la masa en el rango de 2,3 a 3,6 bits por peso. El interes practico esta en que, segun los datos publicados por el autor, estos formatos de 2 y 3 bits mantienen un KLD y una perplejidad competitivos frente a `Q3_K`, `IQ3_*`, `IQ2_*` y variantes dinamicas de Unsloth, sin requerir kernels de la familia IQ.

Conviene tratar este repositorio como material experimental: las cuantizaciones requieren un fork especifico de `llama.cpp` que registra nuevos `ggml_type` (identificadores 44 a 47), por lo que no se cargan en compilaciones estandar de `llama.cpp`, `Ollama` ni `vLLM`. La licencia no se declara en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base LFM2.5-230M (familia LFM2.5); la informacion disponible no detalla la arquitectura interna del transformer, unicamente los metadatos del GGUF |
| Parametros totales | 229.693.184 (~230M) |
| Parametros activos | No aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `Q3_8` (3,5625 bpw), `Q3_16` (3,3125 bpw), `Q2_8` (2,5625 bpw), `Q2_16` (2,3125 bpw) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | GGUF (`ggml_type` 44, 45, 46 y 47; `llama_ftype` 43, 44, 45 y 46) |
| Tamanos de fichero | 124,95 MiB (`Q3_8`), 119,42 MiB (`Q3_16`), 97,89 MiB (`Q2_8`), 93,48 MiB (`Q2_16`) |
| Metodo de cuantizacion | `llama-quantize --imatrix`, precision mixta por defecto; opcion `--target-size` del PR #15550 |
| Tamano del repositorio | 0,9 GB |
| Fecha de creacion | 2026-12-24 |

## Arquitectura y entrenamiento

No hay informacion sobre el entrenamiento del modelo base LFM2.5-230M en el material disponible: no se indican tokens de entrenamiento, composicion del dataset ni procesos de RLHF o DPO.

La contribucion tecnica del repositorio es la cuantizacion: una familia de codigo-libro espejo asimetrico sin sesgo, con micro-bloques de 256 pesos codificados en estructura SoA (structure of arrays) y alineacion de 2 bytes. Los formatos se distinguen por el tamano del micro-bloque (`_8` para 8 pesos, `_16` para 16 pesos) y por el nivel de precision (3 o 2 bits):

| Formato | bpw | Bytes / 256 pesos | Tamano del micro-bloque |
|---|---:|---:|---|
| `Q3_8` | 3,5625 | 114 B | 8 pesos |
| `Q3_16` | 3,3125 | 106 B | 16 pesos |
| `Q2_8` | 2,5625 | 82 B | 8 pesos |
| `Q2_16` | 2,3125 | 74 B | 16 pesos |

Los formatos estan pensados para integrarse en el bucle de cuantizacion adaptativa por tamano objetivo (`--target-size`), donde `llama-quantize` elige entre ellos junto a formatos `IQ` para construir mezclas de precision. El repo apunta a un benchmark completo en el fork `Gavin0725/llama.cpp-q3_8` para los modelos de 230M, 1,8B y 9B, junto a una implementacion de GEMM por bloques (tiled) para CPU.

## Capacidades

- Generacion de texto conversacional (el tag del repo es `conversational`): el modelo se anuncia para inferencia con `llama-cli` en modo conversacion.
- Inferencia compatible con endpoints de `llama.cpp` (`endpoints_compatible` en los tags).
- Cuantizacion con `imatrix` (matrices de importancia) y precision mixta adaptativa con `--target-size`.
- Ejecucion en CPU pura (AVX2, con GEMM tiled del fork) y en GPU CUDA (`sm_89` verificado).
- No se documentan tool calling, uso de agentes, vision, audio, razonamiento multi-paso ni capacidades multilingues especificas.
- La model card no menciona modo de pensamiento ni etiquetas think.

## Casos de uso

- Evaluacion de formatos de cuantizacion de 2 y 3 bits: usar los cuatro GGUF como banco de pruebas para medir KLD y perplejidad frente a `F16` y frente a formatos `Q3_K`, `IQ3` e `IQ2`, comparando con los resultados publicados por el autor.
- Pruebas de integracion de nuevos `ggml_type` en `llama.cpp`: validar la carga, el tokenizador y la generacion con `llama-bench` y `llama-cli` antes de portar los kernels a una rama upstream.
- Cuantizacion adaptativa por presupuesto de tamano: comprobar el comportamiento de `--target-size` combinando `Q3_8`, `Q3_16`, `Q2_8`, `Q2_16` e `IQ4_XS`, util para fijar el tamano exacto en despliegues con almacenamiento o ancho de banda limitados.
- Despliegue en equipos de muy bajos recursos: con 93-125 MiB de pesos, el modelo cabe en CPU o en GPU integradas para tareas de generacion de texto corto y prototipado de interfaces conversacionales.
- Benchmarking de rendimiento CPU frente a GPU: los datos publicados comparan `pp512` y `tg128` en CPU AVX2 con 8 hilos y en una RTX 4060 Laptop (CUDA 12.4), utiles para dimensionar hardware de bajo coste.
- Validacion de pipelines de cuantizacion con `imatrix`: servir como caso de muestra pequeño para comprobar que las matrices de importancia y la mezcla de precision producen los KLD esperados antes de aplicarlo a modelos de 1,8B o 9B.
- Estudio de perdida de calidad en modelos pequenos: el modelo de 230M, con poca redundancia en sus pesos, es un caso extremo para caracterizar cuanto degrada cada formato en 2 bits frente a 3 bits.

## Benchmarks y rendimiento

Datos publicados en la model card. `PPL` medida sobre el 100% de `wikitext2_test.txt`; `KLD` media sobre 100 fragmentos (51.200 tokens) frente a `F16` nativo; `CPU TPS` con GEMM tiled AVX2 puro (`-dev none -ngl 0 -t 8`); `CUDA TPS` en una RTX 4060 Laptop (`sm_89`, CUDA 12.4).

| Formato | Tamano | WikiText-2 PPL | KLD media vs F16 | KLD 99% | Same Top-1 | CPU pp512 / tg128 (t/s) | CUDA pp512 / tg128 (t/s) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `F16` (nativo) | 440,49 MiB | 37,13 ± 0,30 | 0,0000 | 0,000 | 100,00% | 529,4 / 72,7 | 33.067 / 318,3 |
| `Q4_0` | 142,33 MiB | 39,70 ± 0,32 | 0,1235 | 0,557 | 79,60% | 1.144,6 / 210,4 | 50.169 / 773,8 |
| `Q3_K_M` | 127,56 MiB | 40,42 ± 0,32 | 0,2166 | 1,015 | 73,65% | 1.287,7 / 190,9 | 47.431 / 726,0 |
| `Q3_8` (este repo) | 124,95 MiB | 37,75 ± 0,30 | 0,2249 | 1,062 | 72,80% | 897,8 / 94,2 | 49.322 / 772,2 |
| `IQ3_S` | 121,59 MiB | 42,55 ± 0,34 | 0,2690 | 1,165 | 71,38% | 1.157,4 / 107,3 | 43.120 / 648,1 |
| `Q3_K_S` | 121,59 MiB | 46,07 ± 0,36 | 0,3621 | 1,534 | 67,21% | 1.177,4 / 192,5 | 48.585 / 763,6 |
| `Q3_16` (este repo) | 119,42 MiB | 45,47 ± 0,37 | 0,2925 | 1,348 | 68,75% | 859,6 / 100,3 | 49.914 / 779,5 |
| `IQ3_XXS` | 105,54 MiB | 70,12 ± 0,57 | 0,5275 | 2,351 | 61,20% | — | — |
| `IQ2_M` | 97,40 MiB | 81,72 ± 0,66 | 0,8228 | 3,283 | 52,30% | 1.106,3 / 154,0 | 50.347 / 727,2 |
| `Q2_8` (este repo) | 97,89 MiB | 81,07 ± 0,68 | 0,8416 | 3,511 | 51,94% | 955,5 / 130,3 | 51.352 / 859,7 |
| `IQ2_S` | 92,91 MiB | 149,88 ± 1,22 | 1,3182 | 4,846 | 41,73% | 1.158,1 / 152,5 | 48.934 / 748,7 |
| `IQ2_XS` | 91,51 MiB | 134,44 ± 1,07 | 1,3832 | 4,917 | 40,96% | 1.075,1 / 153,5 | 46.239 / 764,1 |
| `Q2_16` (este repo) | 93,48 MiB | 109,88 ± 0,89 | 1,1663 | 4,327 | 45,20% | 950,6 / 138,3 | 51.192 / 911,0 |

Las tasas de generacion en GPU de los formatos del repo se situan entre 772 y 911 t/s en `tg128`, sin penalizacion frente a `Q4_0` (773,8 t/s) y por encima de `IQ3_S` (648,1 t/s). En CPU pura, la generacion cae a 94-138 t/s, sensiblemente por debajo de `Q4_0` (210,4 t/s) y `Q3_K_M` (190,9 t/s), lo que el autor atribuye al estado del kernel tiled en el fork.

Resultados adicionales citados:

| Configuracion | Tamano | PPL | KLD media | Same Top-1 |
|---|---:|---:|---:|---:|
| Mezcla `--target-size 100.5mib` (35x Q3_16 + 34x Q3_8 + 14x IQ4_XS) | 100,49 MiB | 43,75 | 0,2801 | 69,16% |
| Unsloth `UD-IQ2_M` (referencia) | 100,57 MiB | 73,07 | 0,7153 | 55,36% |
| `Q3_8` bajo proteccion `UD-Q3_K_XL` | 134,64 MiB | 38,66 | 0,1231 | No disponible |
| `Q3_K_XL` sin proteccion nueva (comparativa) | 134,64 MiB | 40,76 | 0,1607 | No disponible |
| `Q2_16` bajo proteccion `UD-IQ2_M` | 97,43 MiB | No disponible | No disponible | No disponible |
| Unsloth `UD-IQ2_XS` (referencia) | 97,43 MiB | No disponible | No disponible | No disponible |

El autor reporta que la mezcla adaptativa reduce el KLD medio en un 60,8% y la PPL en 29,32 puntos frente a `UD-IQ2_M`, y que `Q3_8` aislado reduce el KLD en un 23,4% respecto a `UD-Q3_K_XL`. Para `Qwen3.5-9B` se citan cifras de referencia: KLD medio 0,0689 para `Q3_8`, 0,0890 para `Q3_16` y 0,3236 para `Q2_8`, frente a 0,1250 de `Q3_K` y 0,3834 de `IQ2_S`/`IQ2_XS`.

## Requisitos de hardware

- VRAM para pesos en `F16`: 440,49 MiB.
- VRAM para pesos cuantizados: entre 93,48 MiB (`Q2_16`) y 124,95 MiB (`Q3_8`), mas el estado KV y los buffers de inferencia; con ventanas de contexto grandes, estos dominan el consumo.
- Cabe en practicamente cualquier GPU consumer (por ejemplo, RTX 4060 Laptop con `sm_89` validada por el autor, o integradas con CUDA/ROCm/SYCL) y en CPU sin GPU.
- Rendimiento medido en RTX 4060 Laptop (CUDA 12.4): `pp512` entre 49.322 t/s (`Q3_8`) y 51.352 t/s (`Q2_8`), `tg128` entre 772,2 t/s y 911,0 t/s (`Q2_16`).
- Rendimiento medido en CPU AVX2 con 8 hilos (GEMM tiled del fork): `pp512` entre 859,6 y 955,5 t/s, `tg128` entre 94,2 y 138,3 t/s.
- Despliegue: unicamente mediante el fork `Gavin0725/llama.cpp-q3_8` con `llama-cli`, `llama-bench` y `llama-quantize`; la compilacion permite `-DGGML_CUDA=ON` y `-DGGML_NATIVE=ON`.
- No hay soporte declarado en `llama.cpp` upstream, `vLLM`, `TGI`, `Ollama` ni servidores que solo acepten `ggml_type` estandar, porque los nuevos identificadores no existen fuera del fork.
- Latencia y throughput estimados para GPU de gama alta (A100, H100): no disponibles.

## Comparativa con modelos similares

Comparacion dentro del propio universo de cuantizaciones del mismo modelo base (misma tarea y mismo tamano de modelo, no modelos distintos):

| Cuantizacion | Tamano | PPL (WikiText-2) | KLD medio | Same Top-1 | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| `F16` nativo | 440,49 MiB | 37,13 | 0,0000 | 100,00% | No disponible | `llama.cpp` estandar |
| `Q4_0` | 142,33 MiB | 39,70 | 0,1235 | 79,60% | No disponible | `llama.cpp` estandar |
| `Q3_K_M` | 127,56 MiB | 40,42 | 0,2166 | 73,65% | No disponible | `llama.cpp` estandar |
| `Q3_8` | 124,95 MiB | 37,75 | 0,2249 | 72,80% | No disponible | Solo fork `Gavin0725` |
| `Q3_16` | 119,42 MiB | 45,47 | 0,2925 | 68,75% | No disponible | Solo fork `Gavin0725` |
| `IQ2_M` | 97,40 MiB | 81,72 | 0,8228 | 52,30% | No disponible | `llama.cpp` estandar |
| `Q2_8` | 97,89 MiB | 81,07 | 0,8416 | 51,94% | No disponible | Solo fork `Gavin0725` |
| `Q2_16` | 93,48 MiB | 109,88 | 1,1663 | 45,20% | No disponible | Solo fork `Gavin0725` |
| `IQ2_S` | 92,91 MiB | 149,88 | 1,3182 | 41,73% | No disponible | `llama.cpp` estandar |
| `IQ2_XS` | 91,51 MiB | 134,44 | 1,3832 | 40,96% | No disponible | `llama.cpp` estandar |

Punto de comparacion dinamico: mezcla `--target-size 100.5mib` (100,49 MiB, PPL 43,75, KLD 0,2801) frente a Unsloth `UD-IQ2_M` (100,57 MiB, PPL 73,07, KLD 0,7153); la primera requiere el fork, la segunda funciona con `llama.cpp` estandar.

No se dispone de comparativas publicadas de este modelo frente a otros modelos de ~230M parametros en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere compilacion desde el fork `Gavin0725/llama.cpp-q3_8`; los GGUF no cargan en versiones estandar de `llama.cpp`, lo que impide usar `Ollama`, `vLLM`, `TGI` o interfaces web habituales.
- No hay licencia declarada en el repositorio ni en los metadatos del Hub: el estado legal para uso comercial es indeterminado y conviene consultarlo antes de cualquier integracion.
- Modelo de 230M parametros: el propio autor advierte que tiene una redundancia minima en los pesos, de modo que los formatos de 2 bits degradan notablemente la calidad (PPL de 81 a 110 frente a 37,13 en `F16`, y Same Top-1 por debajo del 52%).
- Riesgo alto de alucinacion y de perdida de coherencia, particularly en `Q2_8` y `Q2_16`; no deberian usarse en produccion para tareas que requieran exactitud factual.
- La ventana de contexto no esta documentada por el autor del repositorio; los consumos de memoria reales con contextos largos no son verificables con la informacion disponible.
- Idiomas soportados no declarados; no hay evaluacion multilingue publicada.
- Las tasas de generacion en CPU del fork son inferiores a las de formatos estandar (`Q4_0`, `Q3_K_M`) segun los propios numeros del autor.
- Las capacitaciones de tool calling, agentes o razonamiento no estan declaradas; no debe asumirse su disponibilidad.
- Algunos valores de la tabla de comparativas con Unsloth se dan sin PPL ni KLD en la model card (por ejemplo, `Q2_16` frente a `UD-IQ2_XS`), lo que impide reproducir las cifras citadas a partir de la informacion disponible.
- El repositorio se etiqueta como "sample quantized GGUF models": su finalidad principal es demostrativa de la nueva familia de cuantizacion, no un artefacto pensado para despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Gavin-chen/LFM2.5-230M-Q3_8-Q2_8-GGUF
- Fork de llama.cpp: https://github.com/Gavin0725/llama.cpp-q3_8
- Informe de benchmarks: https://github.com/Gavin0725/llama.cpp-q3_8/blob/master/BENCHMARK_REPORT.md
- Licencia del modelo base LFM2.5-230M: no disponible en la informacion proporcionada
- Paper o blog oficial de LFM2.5: no disponible en la informacion proporcionada
