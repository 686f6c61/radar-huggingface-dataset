# asf0/flint-1.1-IQ8R-DFlash2-rad

## Resumen

Flint 1.1 IQ8R + DFlash2 es una conversión no oficial del modelo RecursiveSI/flint-v1.1 a un contenedor `.rad` para el motor de inferencia radiance, orientado a GPUs AMD RDNA4 con ROCm. Incluye el modelo base cuantizado a int8 (esquema IQ8R) junto con el borrador especulativo incoai/Flint-DFlash2 integrado en el mismo archivo, lo que permite decodificación especulativa por bloques de difusión en un único contenedor de 38,69 GiB.

El modelo base es una mezcla de expertos (MoE) de 39,8B parámetros totales y unos 2,5B activos, diseñada por Recursive para agentes de código con razonamiento y llamadas a herramientas. Esta variante está pensada exclusivamente para el motor radiance sobre AMD RDNA4 (Radeon AI PRO R9700, gfx1201) y no ha sido avalada por los autores originales. Es relevante porque demuestra cómo combinar cuantización W8A8 con un draft head especulativo para acelerar la decodificación en hardware AMD, con mejoras medidas de hasta el 81 % en throughput agregado en configuraciones tp=2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con borrador DFlash2 de difusión por bloques acoplado |
| Parametros totales | 39,8B (modelo base); drafter DFlash2 de 5 capas Qwen3-shaped |
| Parametros activos | ~2,5B |
| Longitud de contexto | 262.144 tokens (configuración probada) |
| Tipos de cuantizacion | Trunk IQ8R (int8 con reglas propias); drafter con lineales rotados int8 `i8a8h` (grupo 128, escala bf16) y `dflash.draft_head.weight` en `w8a8` (grupo 128, escala f16); router, norms, attention sinks, embedding y convoluciones/selector del drafter en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor `.rad` (motor radiance); base en safetensors bf16 antes de la conversión |

## Arquitectura y entrenamiento

El modelo es un MoE de 39,8B parámetros totales con ~2,5B activos, orientado a tareas de agente y programación. El contenedor `.rad` integra el trunk cuantizado a IQ8R junto con un drafter DFlash2 de 5 capas con forma de Qwen3, que opera sobre una ventana de 2048 tokens y fue entrenado con `block_size=8` (profundidad 7). La verificación de los tokens propuestos la realiza el trunk, de modo que el drafter acelera la generación sin alterar el modelo objetivo.

La cuantización se aplica sin datos de calibración: el trunk sigue las reglas de `flint-iq8r.recipe` y el drafter usa una receta adicional `flint-iq8r-df2.recipe` definida en el propio repositorio. Los detalles de entrenamiento del modelo base (datos, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada; el autor remite a la model card original de RecursiveSI/flint-v1.1.

## Capacidades

- Generación de texto conversacional con modo de razonamiento (reasoning) y etiquetas think gestionadas por el chat template.
- Programación y edición de ficheros (`code`, `file_edit`), generación de JSON estructurado y matemáticas.
- Llamadas a herramientas (tool calling) y flujos de agente multiturno.
- Contexto largo de hasta 262.144 tokens con caché KV cuantizada a int8.
- Decodificación especulativa con DFlash2 (profundidades válidas 0, 1, 3 y 7; se recomienda 3).
- Parámetros de muestreo recomendados por Recursive: temperature 1.0, top-p 0.95, top-k 20, al menos 32.768 tokens de salida en problemas difíciles, conservando `reasoning_content` en el historial.

## Casos de uso

- Agente de programación autónomo: con 262.144 tokens de contexto y soporte de tool calling, puede mantener el estado de un repositorio, editar ficheros y ejecutar comandos en ciclos multi-paso.
- Asistente de revisión de código en CI: genera parches y resúmenes de cambios en formato JSON estructurado, integrándose en pipelines automatizados con el chat template proporcionado.
- Generación de código en producción: la decodificación especulativa con DFlash2 (profundidad 3) eleva el throughput de ~132 a ~240 tok/s por stream en dual R9700, lo que resulta viable para cargas interactivas de código.
- Razonamiento matemático y resolución de problemas largos: el modo de razonamiento y la ventana de salida recomendada de 32.768+ tokens permiten cadenas de pensamiento extensas.
- Servicio de chat concurrente: con `max-num-seqs: 8` y concurrencia c=8 alcanza ~619 tok/s agregados en tp=2, adecuado para equipos pequeños o entornos de desarrollo internos.
- Procesamiento de documentos largos y resumen: la ventana de 64K+ tokens y el perfil de prefill (~9.500 tok/s a 32K) permiten resumir ficheros extensos por debajo de segundos de TTFT.

## Benchmarks y rendimiento

Benchmarks del autor de la conversión (no del modelo base) medidos con BetterBench 26.12.2.2 en dos AMD Radeon AI PRO R9700 (`gfx1201`), `tp: 2`, `kv-cache-dtype: i8`, `max-model-len: 262144`, `max-num-seqs: 8`, radiance 2.10.1 (`flint-dflash2`), `temp=0.7`, `top_p=0.95`, `top_k=20`:

| Categoría | Sin DF2 (tok/s) | DF2 prof. 3 (tok/s) | Delta |
|---|---:|---:|---:|
| chat | 142,9 | 218,4 | +59,0 % |
| code | 128,9 | 240,5 | +85,9 % |
| file_edit | 129,0 | 256,1 | +97,2 % |
| json | 140,6 | 274,6 | +99,6 % |
| math | 130,3 | 261,0 | +99,6 % |
| prose | 130,2 | 203,6 | +57,0 % |
| reasoning | 128,8 | 209,5 | +67,0 % |
| summarization | 142,6 | 283,5 | +107,0 % |
| Combinado ponderado | 132,2 | 239,7 | +81,3 % (1,81x) |

| Concurrencia | Sin DF2 (agg / med por req) | DF2 prof. 3 (agg / med por req) | Mejora agregada |
|--:|---:|---:|---:|
| c=1 | 128,6 / 131,8 tok/s | 228,0 / 250,1 tok/s | +77,3 % |
| c=2 | 226,4 / 115,0 tok/s | 346,1 / 193,2 tok/s | +52,9 % |
| c=4 | 365,2 / 96,4 tok/s | 499,3 / 144,7 tok/s | +36,7 % |
| c=8 | 487,1 / 68,3 tok/s | 618,9 / 92,7 tok/s | +27,1 % |

| Profundidad de prompt | Sin DF2 PP (TTFT) | DF2 prof. 3 PP (TTFT) | Delta |
|---|---:|---:|---:|
| 2K (~1.483 tok) | 9.807 tok/s (151,2 ms) | 9.639 tok/s (153,9 ms) | -1,7 % |
| 8K (~5.846 tok) | 10.818 tok/s (540,9 ms) | 10.743 tok/s (542,9 ms) | -0,7 % |
| 32K (~23.330 tok) | 9.514 tok/s (2.451,5 ms) | 9.528 tok/s (2.446,0 ms) | +0,1 % |
| 64K (~46.526 tok) | 8.042 tok/s (5.777,1 ms) | 8.072 tok/s (5.764,2 ms) | +0,4 % |

No se han publicado benchmarks de calidad del modelo base (MMLU, HumanEval, GSM8K, etc.) en la información disponible; el autor remite a la model card de RecursiveSI/flint-v1.1.

## Requisitos de hardware

- El contenedor pesa 38,69 GiB (+0,76 GiB sobre la versión sin drafter). En configuración `tp: 2` ocupa 21,59 GiB por tarjeta con contexto de 262.144 tokens.
- Probado en dos AMD Radeon AI PRO R9700 (`gfx1201`) con ROCm; no hay soporte documentado para NVIDIA ni consumer GPUs (GeForce, Radeon RX) en esta información.
- Despliegue exclusivo con el motor radiance (rama `flint-dflash2` sobre v2.10.1 o superior), mediante el fichero YAML mostrado en la model card. No hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia medida: gap de actualización de 10,3–10,6 ms mediana (11,0 ms p99); prefill a 8K en ~543 ms de TTFT.
- Profundidad 7 empeora frente a decodificación no especulativa (verificación de 8 filas repartida sobre 256 expertos); profundidad 3 es la recomendada. Profundidad 0 desactiva la especulación y coincide con el contenedor trunk-only.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Motor/Hardware |
|---|---|---|---|---|---|
| asf0/flint-1.1-IQ8R-DFlash2-rad | 39,8B MoE (~2,5B activos) + drafter DFlash2 | 262.144 | IQ8R + i8a8h/w8a8 | Apache-2.0 | radiance, AMD RDNA4 (ROCm) |
| asf0/flint-1.1-IQ8R-rad | 39,8B MoE (~2,5B activos) | 262.144 | IQ8R | Apache-2.0 | radiance, AMD RDNA4 (ROCm) |
| RecursiveSI/flint-1.1 | 39,8B MoE (~2,5B activos) | no disponible | bf16 (original) | no disponible | no disponible |
| incoai/Flint-DFlash2 | 5 capas Qwen3-shaped (drafter) | 2.048 (ventana del drafter) | bf16 (original) | no disponible | no disponible |

La versión con DFlash2 añade 0,76 GiB y multiplica por ~1,8 el throughput de un solo stream frente a la versión trunk-only, con el mismo modelo objetivo y la misma licencia. La versión en bf16 original es la referencia de calidad, pero Requiere más memoria y hardware distinto; esta conversión es la única cuantizada documentada.

## Limitaciones y advertencias

- Conversión no oficial: no ha sido realizada ni avalada por Recursive ni por incoai.
- Exclusiva para AMD RDNA4 con ROCm y el motor radiance; inutilizable en NVIDIA, Apple u otros entornos sin conversión adicional.
- La profundidad especulativa 7 es contraproducente; la 3 es la recomendada. Otros valores (2, 4-6) no son válidos para un drafter block-8.
- No se han publicado resultados de calidad (benchmarks de razonamiento, código o matemáticas) en esta información; los benchmarks disponibles miden solo rendimiento del motor.
- Riesgo de alucinación y sesgos del modelo base no caracterizados en esta ficha; deben consultarse en la model card original.
- Idiomas soportados no documentados.
- Licencia Apache-2.0, permisiva para uso comercial, pero aplicada a una conversión no oficial de un modelo base cuya licencia original no se ha verificado en esta información.
- Las métricas de rendimiento provienen del autor de la conversión y de una única configuración de hardware (dos R9700); no se han replicado de forma independiente.
- Requiere conservar `reasoning_content` en el historial y usar el chat template incluido para resultados fiables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asf0/flint-1.1-IQ8R-DFlash2-rad
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Drafter: https://huggingface.co/incoai/Flint-DFlash2
- Variante sin drafter: https://huggingface.co/asf0/flint-1.1-IQ8R-rad
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
