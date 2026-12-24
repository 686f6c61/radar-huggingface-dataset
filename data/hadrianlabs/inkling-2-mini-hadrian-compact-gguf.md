# HadrianLabs/Inkling-2-Mini-Hadrian-Compact-GGUF

## Resumen
Hadrian-Inkling-2-Mini-Compact-GGUF es una cuantización GGUF en un único fichero del modelo base thinkingmachines/Inkling-2-Mini, publicada por Hadrian Labs. El modelo original es un transformer de tipo MoE con arquitectura denominada `inkling2_loop` (looped-MoE), con 26.070.390.272 parámetros totales en sus pesos completos y una ventana de contexto de 1.048.576 tokens. El problema que resuelve esta versión es de despliegue: los pesos originales en Q8 GGUF ocupan unos 21,30 GiB y los Q4_K_M estándar superan los 16,2 GiB, lo que obliga a descargar capas a CPU en GPUs de 16 GB.

Esta build reduce el modelo a 11,97 GiB (12,85 GB) manteniendo la ventana de contexto completa de 1.048.576 tokens, la plantilla de chat nativa y los controles de `reasoning_effort`. En una RTX 5060 Ti de 16 GB cabe íntegramente en VRAM con 2,5–3,5 GiB de margen, lo que eleva el decode de 35 tok/s a 64 tok/s y el prefill de 90 tok/s a 1.505 tok/s a 32K de contexto.

Es relevante porque demuestra que una cuantización agresiva (11,97 GiB frente a 21,30 GiB de referencia) puede mantener la calidad con una pérdida de perplejidad de solo +0,1223 en WikiText-2, menos de la mitad que una build MXFP4 de 4 bits de 13,27 GiB (+0,2558). La licencia es Apache 2.0 y el idioma declarado es únicamente inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con arquitectura `inkling2_loop` (looped-MoE) |
| Parámetros totales | 26.070.390.272 |
| Parámetros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantización | GGUF cuantizado (build Hadrian Compact de 11,97 GiB / 12,85 GB), generada con imatrix |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero único) |

## Arquitectura y entrenamiento
El modelo base Inkling-2-Mini de Thinking Machines emplea una arquitectura MoE con bucle (`inkling2_loop`), según los tags de la model card. Esta build es una cuantización GGUF realizada por Hadrian Labs sobre esos pesos, no un reentrenamiento: el autor indica explícitamente que es una conversión cuantizada (`base_model_relation: quantized`) con `imatrix`, orientada a reducir el tamaño sin sacrificar la ventana de contexto ni la plantilla de chat.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas internas más allá de la propia arquitectura de bucle. La model card sí menciona que el modelo conserva controles de `reasoning_effort` y etiquetas think nativas del modelo original.

## Capacidades
- Generación de texto conversacional en inglés con plantilla de chat nativa.
- Razonamiento con control de esfuerzo mediante el parámetro `reasoning_effort` (valores como `none`).
- Generación de código: la build reporta 68,0% pass@1 (34/50) en un subconjunto de HumanEval.
- Memoria de contexto largo: 1.048.576 tokens, con pruebas de recuperación de valores actualizados a ~4K y ~16K tokens de distancia (97,1% en el test de ~4K).
- Capacidades de agente y razonamiento multi-paso heredadas del modelo base, que reporta SWE-bench Verified 79,2%, Terminal Bench v2.1 71,6% y LongBench v2 66,9% en precisión completa.
- Compatibilidad con `llama.cpp`, Ollama y LM Studio mediante soporte de `inkling2_loop`.
- Idiomas: únicamente inglés según el campo `language`.

## Casos de uso
- Asistentes conversacionales en local en GPUs de 16 GB: el modelo cabe completo en VRAM, evitando el offloading a CPU que degrada la latencia en los pesos de 21,3 GiB.
- Generación de código en pipelines de desarrollo: con 68,0% pass@1 en HumanEval (subconjunto de 50) y 64 tok/s de decode, es viable para autocompletado y revisión de código en entornos sin GPU de datacenter.
- Procesamiento de documentos largos: la ventana de 1.048.576 tokens permite cargar manuales, contratos o repositorios completos sin troceado, con la salvedad de la caída de precisión observada en MRCR v2 8-needle a 256K–512K (46,4% en precisión completa).
- Razonamiento de agente en terminal: el modelo base reporta 71,6% en Terminal Bench v2.1, útil para tareas de automatización con `llama.cpp` u Ollama.
- Evaluación e investigación de cuantizaciones: la model card publica KL divergence frente a UD-Q8_K_XL (0,0273 a ctx=512 y 0,0221 a ctx=8192), lo que facilita estudiar el impacto de la cuantización en distribución de tokens.
- Despliegue en estaciones de trabajo con LM Studio u Ollama: la compatibilidad declarada permite usar el fichero directamente sin infraestructura adicional.
- Prototipado de aplicaciones con requisitos de privacidad: al ejecutarse en un solo fichero GGUF en hardware consumer, se evita el envío de datos a APIs externas.

## Benchmarks y rendimiento
Resultados declarados por el autor en la model card (medidos en RTX 5060 Ti 16 GB, `llama.cpp`, `temperature=0`, `seed=42`, `reasoning_effort="none"`):

| Build | Tamaño | Cabe en 16 GB VRAM | Prefill (t/s) | Decode (t/s) | WikiText-2 PPL (ctx=512) | HumanEval pass@1 (n=50) |
|---|---:|---|---:|---:|---:|---:|
| Hadrian Compact (este fichero) | 11,97 GiB | 100% VRAM (12,4–13,5 GiB) | 1.505,5 | 64,2 | 7,2925 ± 0,1431 | 68,0% (34/50) |
| Build MXFP4 4-bit estándar | 13,27 GiB | 100% VRAM (13,7 GiB) | 986,0 | 64,7 | 7,4260 ± 0,1414 | no disponible |
| Build Q4_K_M estándar | 16,21 GiB | descarga a CPU | no disponible | no disponible | no disponible | no disponible |
| Referencia UD-Q8_K_XL | 21,30 GiB | descarga a CPU (4 capas) | 89,5 | 35,0 | 7,1702 ± 0,1389 | 62,0% (31/50) |

Divergencia KL frente a UD-Q8_K_XL (menor es más fiel):

| Fichero | Tamaño (GB) | KL media vs UD-Q8_K_XL | Mismo top token |
|---|---:|---:|---:|
| Unsloth UD-Q2_K_XL | 9,14 | 0,0595 | 91,6% |
| Unsloth UD-IQ3_XXS | 11,66 | 0,0269 | 94,7% |
| Hadrian Compact (este fichero) | 12,85 | 0,0273 (ctx=512) / 0,0221 (ctx=8192) | 92,7% / 93,9% |
| Unsloth UD-Q3_K_XL | 13,63 | 0,0174 | 96,3% |
| Unsloth UD-IQ4_XS | 15,73 | 0,0109 | 97,7% |
| Unsloth UD-Q4_K_M | 16,61 | 0,0108 | 97,9% |
| Unsloth UD-Q4_K_XL | 17,63 | 0,0107 | 98,0% |

Contexto del modelo en precisión completa (publicado por Thinking Machines, no medido sobre este fichero):

| Benchmark | Inkling-2-Mini precisión completa |
|---|---:|
| SWE-bench Verified (bash only) | 79,2% |
| SWE-bench Multilingual (bash only) | 73,7% |
| Terminal Bench v2.1 (en pi v0.83.0) | 71,6% |
| LongBench v2 | 66,9% |
| GraphWalks BFS 256K | 69,7% |
| MRCR v2 8-needle, 256K–512K | 46,4% |
| ARC-AGI v1 / v2 | 84,5% / 49,3% |
| MMMU Pro (Standard 10) | 74,9% |

Test de memoria de contexto largo sobre este fichero: 97,1% (233/240) en "newest value ~4K tokens back" frente a 97,9% (235/240) de la referencia UD-Q8_K_XL. No se han publicado más resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: 12,4–13,5 GiB en uso real para el fichero de 11,97 GiB (12,85 GB).
- GPU de referencia del autor: NVIDIA RTX 5060 Ti 16 GB (PCIe Gen 5), donde caben los 11,97 GiB con 2,5–3,5 GiB libres.
- En GPUs de 16 GB no sonviables los pesos Q4_K_M de 16,21 GiB ni UD-Q8_K_XL de 21,30 GiB sin descargar capas a CPU.
- Opciones de despliegue: llama.cpp (versión posterior a finales de noviembre de 2026, con soporte `inkling2_loop`), Ollama y LM Studio. El autor advierte que builds antiguas devuelven `unknown model architecture`.
- Throughput medido: 64,2 tok/s decode y 1.505,5 tok/s prefill a 32K de contexto; la referencia UD-Q8_K_XL con offloading ofrece 35,0 tok/s decode y 89,5 tok/s prefill.
- Latencia por token inferida del throughput: aproximadamente 15,6 ms por token en decode en la RTX 5060 Ti.
- Hardware de datacenter (A100, H100) no aparece en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Perplejidad WikiText-2 / KL | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Hadrian Compact (este fichero) | 26.070.390.272 | 1.048.576 | PPL 7,2925 / KL 0,0273 | Apache 2.0 | GGUF en Hub |
| Unsloth UD-Q3_K_XL | no disponible | no disponible | KL 0,0174 | no disponible | GGUF en unsloth/Inkling-2-Mini-GGUF |
| Unsloth UD-Q2_K_XL | no disponible | no disponible | KL 0,0595 | no disponible | GGUF en unsloth/Inkling-2-Mini-GGUF |
| Referencia UD-Q8_K_XL | 26.070.390.272 | 1.048.576 | PPL 7,1702 | Apache 2.0 (heredada) | GGUF, 21,30 GiB |

Nota: Unsloth no publica la longitud de contexto ni el hardware usado en sus mediciones de KL, por lo que la comparativa no es estrictamente homogénea. No se dispone de comparativas frente a modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias
- Idioma: solo inglés según el campo `language`; no hay soporte multilingüe declarado, lo que limita su uso en castellano sin validación previa.
- RIESGO DE ALUCINACIÓN: no se documentan tasas específicas de alucinación en la información disponible; como todo modelo generativo, requiere validación en producción.
- Calidad de cuantización: aunque la KL media (0,0273 a ctx=512) es mejores que UD-Q2_K_XL y similar a UD-IQ3_XXS, es peor que cualquier build de 4 bits de Unsloth (0,0107–0,0109), con un aumento de perplejidad de +0,1223 frente a la referencia de 8 bits.
- Descenso notorio en memoria de contexto largo: el modelo en precisión completa obtiene solo 46,4% en MRCR v2 8-needle a 256K–512K, por lo que la ventana de 1M no debe asumirse como recuperación fiable de extremo a extremo.
- La comparación de HumanEval (68,0% frente a 62,0%) tiene una diferencia de 6 puntos porcentuales que el propio autor considera ruido de muestra (McNemar p = 0,581, n=50).
- Compatibilidad obligatoria: requiere `llama.cpp` posterior a finales de noviembre de 2026, Ollama o LM Studio con soporte `inkling2_loop`; versiones antiguas fallan.
- Derechos de reimagen: la tag `endpoints_compatible` está presente, pero no se detallan condiciones de API alojada.
- Licencia Apache 2.0 permite uso comercial sin restricciones documentadas, pero no se indica nada sobre patentes o marcas de Thinking Machines o Hadrian Labs.

## Enlaces
- Hugging Face: https://huggingface.co/HadrianLabs/Inkling-2-Mini-Hadrian-Compact-GGUF
- Repositorio de Hadrian Labs: https://github.com/hadrian-labs
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizaciones de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
