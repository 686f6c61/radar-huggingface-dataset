# damarges/Qwen3.8-Flash-Next-Avalon-Q5_K-Hybrid-GGUF

## Resumen

Qwen3.8-Flash-Next Avalon Q5_K Hybrid es una variante de cuantización GGUF del modelo Qwen3.8-Flash-Next, publicada por el usuario damarges sobre el trabajo previo de freriadoc (Avalon). Se trata de un empaquetado híbrido que parte del layout Avalon IQ3_KS y recuantiza a `Q5_K` las proyecciones up y gate de 27 capas a partir de los tensores BF16 originales de Qwen, conservando el resto de la carga útil (incluidas las proyecciones down). El resultado son 33 shards que suman 107,19 GB (99,83 GiB), frente a los 94,85 GB (88,33 GiB) del IQ3_KS de origen.

El modelo base es una arquitectura de mezcla de expertos (MoE) con 119.462.011.776 parámetros totales según los safetensors de referencia. El objetivo declarado de esta variante es mejorar la fidelidad respecto a BF16 en las capas recuantizadas, a costa de un mayor tamaño en disco y de una velocidad de prefill algo menor en contextos de 131k tokens.

Es relevante para quienes despliegan el modelo en hardware de consumo o en GPUs AMD con ROCm, ya que el autor documenta inferencia real en una Radeon RX 7900 XTX de 24 GiB con 93,6 GiB de RAM del sistema, usando contexto de 262.144 tokens, KV en Q8_0 y decodificación especulativa MTP. La licencia es `qwen-community-1.0` (etiquetada como `other`).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; empaquetado Avalon GGUF |
| Parámetros totales | 119.462.011.776 |
| Parámetros activos | no disponible |
| Longitud de contexto | 262.144 tokens (usado en los benchmarks del autor) |
| Tipos de cuantización | `Q5_K` añadido sobre layout Avalon IQ3_KS; KV cache Q8_0 en las pruebas |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (`other`) |
| Formato de pesos | GGUF (33 shards, 107,19 GB / 99,83 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es una mezcla de expertos con 119.462 millones de parámetros totales. Esta publicación no entrena el modelo: es una recuantización. El build parte del layout Avalon IQ3_KS publicado y recuantiza a `Q5_K` las proyecciones up y gate de 27 capas desde los tensores BF16 originales de Qwen, preservando las proyecciones down correspondientes y el resto de tensores. La etiqueta `IQ5KM` del nombre de fichero es un identificador de build, no un tipo de cuantización GGML; el tipo añadido es `Q5_K`.

El empaquetado Avalon incluye soporte de decodificación especulativa MTP (multi-token prediction) con hasta dos tokens de borrador, caché de expertos con ranking upstream y caché de prompt en RAM. Las pruebas del autor usan un binario Avalon ROCm basado en el commit `dd02d7d` con un parche local de caché de imágenes. No se documentan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto conversacional y de código, con pipeline `text-generation`.
- Razonamiento de varios pasos y modo de pensamiento (thinking), desactivable; los benchmarks se ejecutaron con thinking off.
- Generación de código verificable: el autor reporta 31/32 en HumanEval+ y resultados parciales en LiveCodeBench v6.
- Recuperación de funciones en repositorios: 15/15 en RepoQA con presupuesto de salida de 32.768 tokens.
- Contexto largo: ventana de 262.144 tokens utilizada en las pruebas de velocidad y calidad.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible.
- Idiomas: no disponible.

## Casos de uso

- Asistente de código en local sobre GPU AMD: el modelo cabe en una RX 7900 XTX de 24 GiB con RAM del sistema suficiente, lo que permite un asistente de programación privado sin depender de la nube; el autor demuestra prefill superior a 1.000 tok/s en cada ejecución.
- Análisis de repositorios completos: con 262.144 tokens de contexto y 15/15 en RepoQA, se puede cargar un repositorio mediano y localizar funciones o dependencias en una sola pasada.
- Generación de tests y parches en pipelines de CI: los resultados en HumanEval+ (31/32) y LiveCodeBench v6 (13/28 en la muestra fija) permiten integrarlo como generador de candidatos que luego se validan con la suite de tests del proyecto.
- Procesamiento de documentación técnica extensa: la perplejidad medida sobre `argparse.py` de CPython (1,0788) y sobre prosa alemana (5,4220) indica un comportamiento estable en texto técnico y multilingüe, útil para resumir manuales o especificaciones largas.
- Evaluación de cuantizaciones para investigación: al publicar el autor métricas de KL, NMSE y perplejidad frente a BF16, sirve como referencia para estudiar el impacto de recuantizar capas selectivas en modelos MoE.
- Despliegue con decodificación especulativa: el soporte MTP con dos tokens de borrador y caché de expertos permite servir el modelo con latencia reducida en un único nodo con GPU de consumo y RAM amplia.
- Recuantización selectiva en producción: el enfoque de subir precisión solo en proyecciones up y gate de 27 capas reduce el error de pesos un 93,7% frente a IQ3_KS con un coste de tamaño contenido, patrón reutilizable para otros MoE.

## Benchmarks y rendimiento

Calidad frente a BF16 (medidas del autor):

| Métrica | IQ3_KS | Q5_K Hybrid | Cambio |
|---|---:|---:|---:|
| KL divergencia WikiText-2 (25.500 posiciones) | referencia | -18,0% | mejora |
| KL divergencia código (Python, Rust, SQL; 1.795 posiciones) | referencia | -1,46% | mejora |
| NMSE medio de pesos (6 capas, 5.898.240 valores BF16) | 2,114% | 0,134% | -93,7% |
| Perplejidad WikiText-2 raw | 2,0357 | 2,0110 | -1,21% |
| Perplejidad prosa alemana neutral | 5,4334 | 5,4220 | -0,21% |
| Perplejidad `argparse.py` (CPython) | 1,0800 | 1,0788 | -0,11% |

Código (presupuesto de salida 32.768 tokens, contexto 262.144, greedy, seed 42, thinking off):

| Benchmark | Tareas | IQ3_KS | Q5_K Hybrid | Solo IQ3_KS | Solo Q5_K |
|---|---:|---:|---:|---:|---:|
| HumanEval+ | 32 | 31/32 | 31/32 | 0 | 0 |
| LiveCodeBench v6 · original | 12 | 6/12 | 5/12 | 2 | 1 |
| ↳ tareas difíciles | 6 | 2/6 | 1/6 | 2 | 1 |
| LiveCodeBench v6 · nuevas | 16 | 9/16 | 8/16 | 3 | 2 |
| ↳ tareas difíciles | 8 | 4/8 | 3/8 | 3 | 2 |
| RepoQA | 15 | 15/15 | 15/15 | — | — |

Velocidad en una RX 7900 XTX (24 GiB), Ryzen 7 5700G, 93,6 GiB RAM, contexto 262.144, KV Q8_0, batch 32.768, MTP con hasta dos tokens de borrador:

| Tokens de entrada | Métrica (tok/s) | IQ3_KS | Q5_K Hybrid | Cambio |
|---:|---|---:|---:|---:|
| 131.072 | Prefill | 3.689,44 | 3.037,00 | -17,68% |
| 131.072 | Decode | 79,98 | 67,46 | -15,66% |
| 261.632 | Prefill | 3.422,50 | 3.304,49 | -3,45% |
| 261.632 | Decode | 66,95 | 73,19 | +9,32% |

El autor advierte que la ventaja de decode en la longitud larga es inconclusa por la variación entre ejecuciones (48,67 a 85,23 tok/s en IQ3_KS) y el tamaño de muestra; la carga es sintética.

## Requisitos de hardware

- Tamaño en disco: 107,19 GB (99,83 GiB) en 33 shards GGUF.
- VRAM: el autor ejecuta el modelo en 24 GiB de VRAM (RX 7900 XTX) con 93,6 GiB de RAM del sistema; el desbordamiento a RAM es necesario, no cabe íntegro en 24 GiB.
- GPU recomendadas: AMD Radeon RX 7900 XTX con ROCm (configuración validada); para GPU NVIDIA se requiere compilación propia del runtime Avalon, no documentada en la información disponible.
- GPU de consumo: viable en RX 7900 XTX con RAM abundante; en GPUs de 16 GiB o menos el offload a RAM penalizará notablemente el throughput.
- Despliegue: binario Avalon (ROCm) basado en el commit `dd02d7d`; compatible con endpoints; otros runtimes (llama.cpp, vLLM, Ollama, TGI) no están documentados para este empaquetado en la información disponible.
- Throughput medido: prefill de 3.037 a 3.304 tok/s y decode de 67,46 a 73,19 tok/s con contexto de 131k a 261k tokens, KV Q8_0 y MTP activo.
- La caché de prompt en RAM se desactiva automáticamente en este host para el híbrido de mayor tamaño.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next Avalon Q5_K Hybrid (este) | 119,46 B | 262.144 | GGUF, Q5_K híbrido, 107,19 GB | qwen-community-1.0 | Menor error de pesos, mayor tamaño |
| Qwen3.8-Flash-Next Avalon IQ3_KS | 119,46 B | 262.144 | GGUF, IQ3_KS, 94,85 GB | qwen-community-1.0 | Más rápido en prefill a 131k; peor NMSE |
| Qwen3.8-Flash-Next BF16 (original) | 119,46 B | no disponible | safetensors BF16 | qwen-community-1.0 | Referencia de calidad; no cabe en hardware de consumo |

No se dispone de datos de benchmarks de modelos alternativos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Variante de investigación: el propio autor la describe como "research variant for BF16 fidelity"; no hay validación externa de sus métricas.
- En LiveCodeBench v6 el híbrido rinde peor que IQ3_KS (13/28 frente a 15/28 en la muestra fija), y el KL subió en Python aunque bajó en Rust y SQL.
- Las métricas de perplejidad y KL se basan en corpus pequeños (8.184 tokens puntuados por corpus; 25.500 posiciones en WikiText-2); no extrapolan a todos los dominios.
- Las pruebas de velocidad son sintéticas y con una sola GPU; la variación entre ejecuciones hace inconclusa la ventaja de decode en contexto largo.
- Riesgo de alucinación y sesgos del modelo base: no documentados en la información disponible.
- Idiomas soportados no declarados; la única evidencia multilingüe es una prueba de perplejidad en prosa alemana.
- Licencia `qwen-community-1.0`: revisar el fichero LICENSE antes de uso comercial; los tags incluyen `license:other`.
- Dependencia de un runtime no estándar (Avalon con parche local) y de ROCm; la portabilidad a otros stacks no está garantizada.
- El modelo completo no cabe en 24 GiB de VRAM: requiere offload a RAM y un host con memoria del sistema amplia (93,6 GiB en la prueba).
- Fecha de creación del repositorio: 2026-12-02; 412 descargas y 0 likes en el momento de la consulta, sin adopción comunitaria significativa.

## Enlaces

- Hugging Face: https://huggingface.co/damarges/Qwen3.8-Flash-Next-Avalon-Q5_K-Hybrid-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- GGUF de origen (Avalon): https://huggingface.co/freriadoc/Qwen3.8-Flash-Next-Avalon-GGUF
- Repositorio Avalon (commit de referencia): https://github.com/freriadoc/Avalon/commit/dd02d7d97cee24cca4c263b2823eb6cd6a6d7836
- EvalPlus: https://github.com/evalplus/evalplus
- LiveCodeBench v6 (datos): https://huggingface.co/datasets/livecodebench/code_generation_lite/tree/0fe84c3912ea0c4d4a78037083943e8f0c4dd505
- Medidas KL WikiText-2: benchmarks/bf16-distribution.json (en el repositorio del modelo)
- Medidas KL código: benchmarks/bf16-code-distribution.json (en el repositorio del modelo)
- Resultados de código emparejados: benchmarks/coding-full32k.json (en el repositorio del modelo)
- Resultados RepoQA: benchmarks/repoqa-32k.json (en el repositorio del modelo)
