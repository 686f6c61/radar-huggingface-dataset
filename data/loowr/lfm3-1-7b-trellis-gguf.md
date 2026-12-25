# loowr/LFM3-1.7B-TRELLIS-GGUF

## Resumen

LFM3-1.7B-TRELLIS-GGUF es una coleccion de cuantizaciones GGUF de tipo Trellis (cuantizacion 2D "Zero-LUT") sobre el modelo base LiquidAI/LFM3-1.7B, publicada por el usuario loowr el 22 de diciembre de 2026. No es un modelo nuevo, sino una reempaquetacion en formatos GGUF propietarios (`TRELLIS2`, `TRELLIS35`, `TRELLIS35_256`) que emplean tipos de tensor no reconocidos por llama.cpp estandar y requieren un parche especifico del repositorio trellis-llm.

El objetivo declarado es la inferencia local de batch unico (`batch = 1`) en CPUs con memoria DDR4/DDR5 de ancho de banda limitado y en iGPUs UMA, como la Radeon 780M. Los archivos TRELLIS35 (841 MiB y 830 MiB) ocupan menos que un `Q4_0` (993 MiB) y obtienen mejor perplejidad que este, aunque quedan por detras de `Q4_K_M` en calidad. El modelo base tiene unos 1.728 millones de parametros. La licencia, los idiomas y el pipeline no estan disponibles en los metadatos.

La relevancia actual es que propone una alternativa de compresion concretada en archivos utilizables, orientada a hardware de consumo con cuello de botella de memoria, con benchmarks publicados de perplejidad y tok/s. El coste es alto: salir del ecosistema oficial de llama.cpp y renunciar a los formatos estandar que aceptan vLLM, Ollama o TGI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base LiquidAI/LFM3-1.7B; cuantizacion Trellis GGUF) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | TRELLIS35 (QK 128, 3.625 bits/peso), TRELLIS35_256 (QK 256, 3.5625 bits/peso), TRELLIS2 (QK 128, 2.125 bits/peso) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (sujeta a la licencia upstream de Liquid AI) |
| Formato de pesos | GGUF con tipos propietarios: GGML_TYPE_TRELLIS2 = 46, GGML_TYPE_TRELLIS35 = 47, GGML_TYPE_TRELLIS35_256 = 50 |

Archivos disponibles:

| Archivo | Tipo (QK) | Bits/peso | Tamano | WikiText-2 PPL (24.576 tok) | Veredicto |
|---|---|---:|---:|---:|---|
| `LFM3-1.7B-TRELLIS35-128-GPTQ118.gguf` | TRELLIS35 (128) | 3.625 | 841 MiB | 18,34 ± 0,51 | Recomendado (mejor calidad) |
| `LFM3-1.7B-TRELLIS35-256-GPTQ118.gguf` | TRELLIS35_256 (256) | 3.5625 | 830 MiB | 18,64 ± 0,52 | Recomendado (mas rapido en AVX-512 y Radeon 780M) |
| `LFM3-1.7B-TRELLIS35.gguf` | TRELLIS35 (128) | 3.625 | 841 MiB | 18,81 ± 0,53 | Version v1 heredada, sustituida por TRELLIS35-128-GPTQ118 |
| `LFM3-1.7B-TRELLIS2.gguf` | TRELLIS2 (128) | 2.125 | 579 MiB | 38,18 ± 1,19 | Solo artefacto de benchmark; inutilizable |

## Arquitectura y entrenamiento

El modelo base LiquidAI/LFM3-1.7B no documenta su arquitectura en la informacion proporcionada, por lo que su estructura interna no esta disponible. Lo que si se detalla es el proceso de cuantizacion: las tereas se generan a partir de los pesos en F16 mediante un proceso de GPTQ con Hessian de rango completo sobre 65.536 tokens, seguido de codificacion Viterbi sobre una retícula Trellis 2D de "Zero-LUT". En la variante GPTQ118 se aplica un factor de carga de 1,18x, que mejora la perplejidad frente a la version v1 de 1,0x.

La idea se inspira en QTIP (Tseng et al., NeurIPS 2024). El ajuste de pesos se hace por bloques con QK 128 o 256, lo que reduce la memoria a 3,5-3,6 bits por peso manteniendo el modelo en un unico archivo. No hay informacion sobre datos de entrenamiento del modelo base, ni sobre RLHF, DPO o etapas de post-entrenamiento.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` del repositorio.
- Soporte de inferencia en CPUs x86 con AVX2 y AVX-512 VNNI, y en GPUs/iGPUs mediante Vulkan.
- Uso con llama.cpp parcheado (llama-bench, llama-completion, llama-perplexity).
- Compatibilidad con endpoints declarada en los metadatos (`endpoints_compatible`).
- Soporte de cuantizacion de memoria muy agresiva (2,1 bits/peso con TRELLIS2), aunque sin calidad util.
- No hay informacion sobre tool calling, agentes, vision, audio, thinking mode ni capacidades multilingues.

## Casos de uso

- Asistente conversacional local en CPU: el archivo TRELLIS35-256 ocupa 830 MiB y alcanza 34,37 tok/s de decodificacion en un i7-9700KF con DDR4 y 50,77 tok/s en un Ryzen 7 8845HS con DDR5; es adecuado para chatbot de escritorio con batch = 1.
- Aplicaciones de escritorio en portatiles sin GPU dedicada: el modelo cabe en memoria compartida de una Radeon 780M con Vulkan y ofrece 70,67 tok/s de decodificacion.
- Pruebas de cuantizacion e investigacion: los archivos permiten reproducir los benchmarks de perplejidad y ancho de banda del autor con llama-bench y llama-perplexity.
- Evaluacion de formatos no estandar: util para quien quiera medir el impacto de tipos Trellis frente a `Q4_0` o `Q4_K_M` en el mismo corpus WikiText-2.
- Comparativas de calidad/espacio en entornos de memoria muy limitada: TRELLIS35-128 pesa 841 MiB y obtiene 18,34 de perplejidad frente a 19,81 de `Q4_0` (993 MiB); sirve para decidir que cuantizacion usar en equipos con poca RAM.
- Desarrollo de kernels personalizados: el caso de uso natural para contribuir o probar el parche de trellis-llm en CPU y Vulkan.
- No es adecuado para atencion al cliente multi-turno de alta concurrencia ni para servidores GPU de alta ocupacion: el autor indica que en batching multi-request y en GDDR6 discreta Trellis es mas lento que `Q4_0` y `Q4_K_M`.

## Benchmarks y rendimiento

Intel Core i7-9700KF (8 hilos, DDR4 AVX2, 37,5 GB/s):

| Modelo | Tamano | WikiText-2 PPL (24k tok) | pp128 (tok/s) | tg128 (tok/s) |
|---|---:|---:|---:|---:|
| F16 | 3,22 GiB | 17,18 ± 0,47 | 211,55 | 10,40 |
| Q4_K_M | 1,02 GiB | 17,62 ± 0,49 | 267,83 | 30,33 |
| TRELLIS35-128-GPTQ118 | 841 MiB | 18,34 ± 0,51 | 259,81 | 33,71 |
| TRELLIS35-256-GPTQ118 | 830 MiB | 18,64 ± 0,52 | 262,28 | 34,37 |
| Q4_0 | 993 MiB | 19,81 ± 0,56 | 237,35 | 31,49 |
| TRELLIS2 | 579 MiB | 38,18 ± 1,19 | 265,10 | 40,82 |

AMD Ryzen 7 8845HS (DDR5 AVX-512 VNNI) y Radeon 780M (Vulkan, `-ngl 99`):

| Dispositivo / modelo | Tamano | PPL | pp128 (tok/s) | tg128 (tok/s) |
|---|---:|---:|---:|---:|
| Zen 4 CPU - Q4_K_M | 1,02 GiB | 17,62 ± 0,49 | 333,29 | 43,49 |
| Zen 4 CPU - Q4_0 | 993 MiB | 19,81 ± 0,56 | 348,35 | 43,53 |
| Zen 4 CPU - TRELLIS35-128-GPTQ118 | 841 MiB | 18,34 ± 0,51 | 397,22 | 47,39 |
| Zen 4 CPU - TRELLIS35-256-GPTQ118 | 830 MiB | 18,64 ± 0,52 | 403,64 | 50,77 |
| Radeon 780M - Q4_K_M | 1,02 GiB | 17,62 ± 0,49 | 1.104,7 | 63,62 |
| Radeon 780M - Q4_0 | 993 MiB | 19,81 ± 0,56 | 1.317,3 | 66,22 |
| Radeon 780M - TRELLIS35-128-GPTQ118 | 841 MiB | 18,34 ± 0,51 | 751,9 | 67,44 |
| Radeon 780M - TRELLIS35-256-GPTQ118 | 830 MiB | 18,64 ± 0,52 | 754,9 | 70,67 |

Mediciones con `wikitext2_test.txt`, `--chunks 48`, 24.576 tokens y `-fa 1`; el rendimiento se obtiene con `llama-bench -fa 1 -p 128 -n 128 -r 3`. No hay resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU con VRAM equivalente: entre 579 MiB (TRELLIS2) y 841 MiB (TRELLIS35-128); con F16 serian 3,22 GiB.
- GPU recomendadas: no hay recomendaciones de GPU dedicadas; el objetivo son iGPUs UMA como la Radeon 780M y CPUs con DDR4/DDR5. En GDDR6 discreta el autor indica que Trellis es mas lento que `Q4_0` y `Q4_K_M`.
- Portatiles y equipos de consumo: cabe sin problemas en cualquier equipo con 2-4 GB de RAM libre; en un i7-9700KF se mide 10,40 tok/s con F16 frente a 34,37 tok/s con TRELLIS35-256.
- Despliegue: llama.cpp parcheado (commit 372dc5c con el parche `llama-trellis.patch`), con `-DGGML_VULKAN=ON` para iGPU/GPU; llama-bench, llama-completion y llama-perplexity. No es compatible con vLLM, Ollama ni TGI en su estado actual.
- Latencia y throughput: ver tablas de benchmarks; en Radeon 780M el `pp128` con TRELLIS35-256 (754,9 tok/s) es mas bajo que `Q4_0` (1.317,3 tok/s), aunque la decodificacion es mejor (70,67 frente a 66,22 tok/s).

## Comparativa con modelos similares

| Criterio | TRELLIS35-256-GPTQ118 | Q4_0 (llama.cpp) | Q4_K_M (llama.cpp) |
|---|---|---|---|
| Parametros | 1.728.801.600 | 1.728.801.600 | 1.728.801.600 |
| Tamano | 830 MiB | 993 MiB | 1,02 GiB |
| Bits/peso | 3,5625 | ~4 | ~4,8 |
| PPL WikiText-2 | 18,64 ± 0,52 | 19,81 ± 0,56 | 17,62 ± 0,49 |
| tg128 (i7-9700KF) | 34,37 tok/s | 31,49 tok/s | 30,33 tok/s |
| Formatos compatibles | Solo llama.cpp parcheado | llama.cpp, Ollama, TGI | llama.cpp, Ollama, TGI |
| Licencia | No disponible (upstream Liquid AI) | Sujeta a la del modelo base | Sujeta a la del modelo base |

Frente a alternativas como `Q4_K_M`, el TRELLIS35-256 gana en tamano (830 MiB frente a 1,02 GiB) y en velocidad de decodificacion en CPU, pero pierde 1,02 puntos de perplejidad y exige un fork de llama.cpp. No hay informacion sobre otros modelos comparables de 1,7 B.

## Limitaciones y advertencias

- Requiere un fork parcheado de llama.cpp (tipos `GGML_TYPE_TRELLIS2 = 46`, `GGML_TYPE_TRELLIS35 = 47`, `GGML_TYPE_TRELLIS35_256 = 50`); el llama.cpp oficial no los reconoce.
- El autor desaconseja su uso con batching multi-request y en GPUs GDDR6 discretas de alto ancho de banda, donde es mas lento que `Q4_0` y `Q4_K_M`.
- El archivo TRELLIS2 (579 MiB, 2,125 bits/peso) tiene 38,18 de perplejidad y el autor lo declara inutilizable por alucinaciones y bucles; solo sirve como artefacto de benchmark.
- La version `LFM3-1.7B-TRELLIS35.gguf` esta sustituida por `TRELLIS35-128-GPTQ118.gguf`; usar la antigua empeora la perplejidad de 18,34 a 18,81.
- En la Radeon 780M el `pp128` de TRELLIS35 es aproximadamente un 43% inferior al de `Q4_0` y un 32% inferior al de `Q4_K_M`; el compromiso afecta sobre todo a prompts largos.
- La licencia no consta en el repositorio; se remite a la licencia upstream de Liquid AI, que debe verificarse antes de cualquier uso comercial.
- No hay datos de idiomas, sesgos, alucinacion ni capacidades multilingues del modelo base en la informacion disponible.
- El rendimiento medido es de batch = 1 con `-fa 1`; los resultados no son extrapolables a servidores concurrentes.

## Enlaces

- Hugging Face: https://huggingface.co/loowr/LFM3-1.7B-TRELLIS-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio de kernels y parche: https://github.com/loowr/trellis-llm
- llama.cpp (commit de referencia 372dc5c): https://github.com/ggml-org/llama.cpp
- Referencia QTIP (Tseng et al., NeurIPS 2024): no se proporciona enlace en la informacion disponible.
