# Gavin-chen/LFM2.5-230M-Q3_8-Q2_8-GGUF

## Resumen

LFM2.5-230M-Q3_8-Q2_8-GGUF es un conjunto de cuatro artefactos GGUF cuantizados de una muestra de 230 millones de parámetros derivada del modelo LFM2.5-230M, publicada por el usuario Gavin-chen (Gavin0725). No es un modelo nuevo en sentido estricto: su función es demostrar experimentalmente la familia de cuantización asimétrica de microbloques con libro de códigos espejo y sesgo cero, con QK = 256 en disposición 2× SoA y alineación de 2 bytes, implementada en un fork de llama.cpp que el autor ha propuesto como RFC y PR al proyecto upstream.

El interés radica en que la familia de cuantizaciones incluye cuatro formatos (Q3_8, Q3_16, Q2_8 y Q2_16) entre 2,3125 y 3,5625 bits por peso, con tamaños de archivo entre 93,48 y 124,95 MiB. El autor compara estos formatos con Q4_0, Q3_K_M, Q3_K_S, IQ3_S, IQ3_XXS, IQ2_M, IQ2_S e IQ2_XS usando PPL sobre WikiText-2 completo y KLD frente a la versión F16 nativa, además de rendimiento en CPU AVX2 y en una GPU RTX 4060 Laptop.

Para desarrolladores, la relevancia es doble: por un lado permite ver el rendimiento real de estos formatos a 2 y 3 bits en un modelo extremadamente pequeño, donde cualquier pérdida de cuantización resulta amplificada; por otro, sirve como caso de estudio para evaluar si merece la pena adoptar kernels nuevos en llama.cpp antes de que se integren en la rama principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el autor no detalla la del modelo base; los artefactos son GGUF para llama.cpp) |
| Parametros totales | 229.693.184 (≈230M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_8 (3,5625 bpw), Q3_16 (3,3125 bpw), Q2_8 (2,5625 bpw), Q2_16 (2,3125 bpw); microbloques de 8 y 16 pesos, QK=256, 2× SoA, libro de códigos espejo asimétrico con sesgo cero |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); `llama_ftype` 43–46 y `ggml_type` 44–47 |
| Tamaño de los artefactos | Q3_8: 124,95 MiB; Q3_16: 119,42 MiB; Q2_8: 97,89 MiB; Q2_16: 93,48 MiB (repo completo: 0,9 GB) |
| Pipeline | no disponible (etiquetado como uso conversacional) |

## Arquitectura y entrenamiento

No hay información publicada en la ficha sobre la arquitectura interna del modelo LFM2.5-230M ni sobre su proceso de entrenamiento, su dataset, ni si se aplicó RLHF o DPO. El autor no describe nada de esto y los metadatos del Hub no cubren esos campos.

Lo que sí se detalla es el esquema de cuantización. Cada formato divide los pesos en microbloques de 8 o 16 valores dentro de un bloque QK=256 con estructura SoA 2× y alineación de 2 bytes. Los coeficientes se codifican con un libro de códigos espejo asimétrico y sesgo cero, de modo que los niveles de reconstrucción se generan simétricamente alrededor de un centro compartido sin añadir un término de offset. Los cuatro formatos se obtuvieron a partir del F16 nativo con `llama-quantize --imatrix` y precisión mixta por defecto. Además, se probó una integración con `--target-size` (PR #15550) que mezcla Q3_8, Q3_16 y IQ4_XS para ajustar el presupuesto de tamaño, y se comparó frente a las versiones dinámicas de Unsloth (UD-IQ2_M, UD-Q3_K_XL, UD-IQ2_XS).

## Capacidades

- Generación de texto y uso conversacional, según el tag `conversational` del repo; no se documentan más capacidades.
- Razonamiento, código y matemáticas: no confirmado para este modelo de 230M; no hay evaluaciones de ese tipo en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Multilingüismo: no disponible; los idiomas no están declarados.
- Modo thinking, visión y audio: no disponible y previsiblemente ausentes dado el tamaño.
- Compatibilidad de endpoints: el tag `endpoints_compatible` sugiere que puede servirse en infraestructura compatible con la API de llama.cpp.

## Casos de uso

- Validación de kernels de cuantización: sirve para probar el blog de cuantización en 2 y 3 bits antes de integrarlo en modelos mayores. El modelo es lo bastante pequeño para ejecutar barridos completos de PPL y KLD en pocos minutos.
- Demostración de compresión extrema de pesos: con 93,48 MiB para Q2_16, es posible empaquetar un generador de texto en entornos con almacenamiento mínimo, útil para pruebas de despliegue embebido.
- A/B testing de precisión mixta: los datos del autor muestran que la mezcla 35×Q3_16 + 34×Q3_8 + 14×IQ4_XS alcanza 43,75 de PPL a 100,49 MiB, útil para calibrar recetas de cuantización en modelos más grandes (el mismo esquema se aplicó a Qwen3.5-9B y Gemma-4-12B).
- Pruebas de inferencia en CPU: con rendimiento reportado de 897,8 tok/s en prefill y 94,2 tok/s en generación sobre AVX2 sin GPU, es adecuado como banco de pruebas de latencia en portátiles y servidores sin acelerador.
- Reproducción de investigación: cualquiera puede repetir los números de PPL y KLD publicados sobre WikiText-2 y contrastar la afirmación de que Q3_8 supera a Q4_0 en PPL con 7,7 MiB menos en el caso protegido con UD-Q3_K_XL.
- Evaluación de endpoints: con la etiqueta `endpoints_compatible`, el modelo puede usarse como carga ligera para verificar la seriedad de un servicio de inferencia compatible con llama.cpp, con un presupuesto de memoria por debajo de 130 MiB.

## Benchmarks y rendimiento

Datos publicados por el autor. PPL sobre WikiText-2 completo; KLD sobre 100 fragmentos (51.200 tokens) frente a F16; CPU AVX2 con tiled GEMM (-dev none -ngl 0 -t 8); CUDA en una RTX 4060 Laptop (sm_89, CUDA 12.4).

| Formato | Tamaño | PPL WikiText-2 | KLD medio | KLD 99% | Top-1 igual | CPU pp512 / tg128 | RTX 4060 pp512 / tg128 |
|---|---:|---:|---:|---:|---:|---:|---:|
| F16 (nativo) | 440,49 MiB | 37,13 ± 0,30 | 0,0000 | 0,000 | 100,00% | 529,4 / 72,7 t/s | 33.067 / 318,3 t/s |
| Q4_0 | 142,33 MiB | 39,70 ± 0,32 | 0,1235 | 0,557 | 79,60% | 1.144,6 / 210,4 t/s | 50.169 / 773,8 t/s |
| Q3_K_M | 127,56 MiB | 40,42 ± 0,32 | 0,2166 | 1,015 | 73,65% | 1.287,7 / 190,9 t/s | 47.431 / 726,0 t/s |
| Q3_8 | 124,95 MiB | 37,75 ± 0,30 | 0,2249 | 1,062 | 72,80% | 897,8 / 94,2 t/s | 49.322 / 772,2 t/s |
| IQ3_S | 121,59 MiB | 42,55 ± 0,34 | 0,2690 | 1,165 | 71,38% | 1.157,4 / 107,3 t/s | 43.120 / 648,1 t/s |
| Q3_K_S | 121,59 MiB | 46,07 ± 0,36 | 0,3621 | 1,534 | 67,21% | 1.177,4 / 192,5 t/s | 48.585 / 763,6 t/s |
| Q3_16 | 119,42 MiB | 45,47 ± 0,37 | 0,2925 | 1,348 | 68,75% | 859,6 / 100,3 t/s | 49.914 / 779,5 t/s |
| IQ3_XXS | 105,54 MiB | 70,12 ± 0,57 | 0,5275 | 2,351 | 61,20% | — | — |
| IQ2_M | 97,40 MiB | 81,72 ± 0,66 | 0,8228 | 3,283 | 52,30% | 1.106,3 / 154,0 t/s | 50.347 / 727,2 t/s |
| Q2_8 | 97,89 MiB | 81,07 ± 0,68 | 0,8416 | 3,511 | 51,94% | 955,5 / 130,3 t/s | 51.352 / 859,7 t/s |
| IQ2_S | 92,91 MiB | 149,88 ± 1,22 | 1,3182 | 4,846 | 41,73% | 1.158,1 / 152,5 t/s | 48.934 / 748,7 t/s |
| IQ2_XS | 91,51 MiB | 134,44 ± 1,07 | 1,3832 | 4,917 | 40,96% | 1.075,1 / 153,5 t/s | 46.239 / 764,1 t/s |
| Q2_16 | 93,48 MiB | 109,88 ± 0,89 | 1,1663 | 4,327 | 45,20% | 950,6 / 138,3 t/s | 51.192 / 911,0 t/s |

Notas de los resultados aportados por el autor:

- A igual bpw, Q3_8 mejora a Q4_0, Q3_K_M e IQ3_S; Q3_16 reduce el KLD un 19,2% respecto a Q3_K_S siendo 2,2 MiB menor; Q2_8 empata con IQ2_M sin kernels IQ y mejora a IQ2_S en 68,8 puntos de PPL; Q2_16 supera a IQ2_XS e IQ2_S entre 24,6 y 40,0 puntos de PPL.
- Con la receta dinámica `--target-size 100.5mib` (100,49 MiB, 35×Q3_16 + 34×Q3_8 + 14×IQ4_XS) se obtiene PPL 43,75, KLD medio 0,2801 y Top-1 69,16%, lo que según el autor supone -60,8% de KLD medio y -29,32 de PPL frente a UD-IQ2_M de Unsloth (100,57 MiB, 73,07 / 0,7153 / 55,36%).
- Bajo la protección UD-Q3_K_XL (134,64 MiB), Q3_8 baja el KLD medio un 23,4% (de 0,1607 a 0,1231) y el PPL de 40,76 a 38,66.
- En modelos de 9B, el autor informa de KLD medio de 0,0689 para Q3_8, 0,0890 para Q3_16 frente a 0,1250 de Q3_K, y 0,3236 para Q2_8 frente a 0,3834 de IQ2_S/IQ2_XS.

## Requisitos de hardware

- VRAM para inferencia: entre 93 y 125 MiB para los pesos, más la caché KV y buffers según contexto. Con 0,5–2 GB de VRAM sobra para cualquiera de los cuatro formatos; el F16 de referencia ocupa 440,49 MiB.
- GPU recomendadas: cualquier tarjeta con soporte CUDA compatible con el fork, incluida una RTX 4060 Laptop (sm_89, CUDA 12.4), donde el autor obtiene 48.000–51.000 t/s en prefill y 772–911 t/s en generación.
- Cabe en cualquier GPU de consumo, incluidas integradas, y en Raspberry Pi o portátiles sin GPU dedicada; también en CPU pura.
- Despliegue: requiere compilar el fork `Gavin0725/llama.cpp-q3_8` (CMake + Ninja, con `-DGGML_CUDA=ON` para GPU o `-DGGML_NATIVE=ON` para CPU AVX2). No funcionará con el llama.cpp upstream hasta que se fusionen los PR #35964 y #15550, ni con Ollama, vLLM o TGI estándar sin soporte para los nuevos `ggml_type` 44–47.
- Latencia y throughput: en CPU AVX2 (8 hilos, sin offload) el prefill ronda 860–950 t/s y la generación 94–138 t/s; en RTX 4060, 49.000–51.000 t/s y 772–911 t/s respectivamente.

## Comparativa con modelos similares

| Modelo / formato | Parametros | Contexto | PPL WikiText-2 (230M) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| LFM2.5-230M Q3_8 (este repo) | 229,7M | no disponible | 37,75 | no disponible | Hugging Face + fork llama.cpp |
| LFM2.5-230M Q4_0 | 229,7M | no disponible | 39,70 | no disponible | llama.cpp estándar |
| LFM2.5-230M Q3_K_M | 229,7M | no disponible | 40,42 | no disponible | llama.cpp estándar |
| LFM2.5-230M IQ3_S | 229,7M | no disponible | 42,55 | no disponible | llama.cpp estándar |
| LFM2.5-230M IQ2_M | 229,7M | no disponible | 81,72 | no disponible | llama.cpp estándar |
| LFM2.5-230M Q2_16 (este repo) | 229,7M | no disponible | 109,88 | no disponible | Hugging Face + fork llama.cpp |

La comparación dentro de la propia familia de cuantizaciones del mismo modelo es la que aporta el autor; no se han publicado comparaciones con otros modelos de 230M de otros desarrolladores en la información disponible.

## Limitaciones y advertencias

- Sesgos: no se documentan; al ser una muestra cuantizada de un modelo base sin ficha de sesgos, no hay control conocido sobre ellos.
- Alucinación: un modelo de 230M tiene una capacidad de razonamiento muy limitada y una probabilidad alta de generar contenido incorrecto; los KLD de 2 bits (0,84 en Q2_8, 1,17 en Q2_16) indican una divergencia notable respecto al F16.
- La propia model card advierte de que, por el tamaño, todos los formatos de 2 bits incurren en un KLD más alto que en modelos de 9B o más; los valores de PPL de Q2_16 (109,88) reflejan degradación severa.
- No hay información sobre el contexto máximo ni sobre los idiomas soportados, lo que impide garantizar su comportamiento fuera de secuencias cortas o en castellano.
- Licencia no declarada: no puede asumirse uso comercial sin verificar la licencia del modelo base LFM2.5 y la del fork de llama.cpp.
- Compatibilidad: los GGUF usan tipos nuevos de `ggml_type` (44–47) y no cargan en versiones estándar de llama.cpp, Ollama, vLLM ni TGI; requerirá mantener el fork parcheado.
- Los benchmarks son del autor, sin revisión independiente, y se han medido con su propia implementación de kernel, por lo que conviene reproducirlos antes de tomar decisiones de producción.
- La model card está truncada en el apartado de instrucciones de compilación, por lo que puede faltar información de uso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Gavin-chen/LFM2.5-230M-Q3_8-Q2_8-GGUF
- Fork de llama.cpp: https://github.com/Gavin0725/llama.cpp-q3_8
- Informe de benchmarks completo: https://github.com/Gavin0725/llama.cpp-q3_8/blob/master/BENCHMARK_REPORT.md
- RFC upstream (discusión #35883): https://github.com/ggml-org/llama.cpp/discussions/35883
- PR CPU-first #35964: https://github.com/ggml-org/llama.cpp/pull/35964
- Showcase Qwen3.5-9B: https://huggingface.co/Gavin-chen/Qwen3.5-9B-Q3_8-Q2_8-GGUF
- Showcase Gemma-4-12B-It-QAT: https://huggingface.co/Gavin-chen/gemma-4-12B-it-qat-Q3_8-Q2_8-GGUF
