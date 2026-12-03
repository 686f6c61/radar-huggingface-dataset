# jabbatheduck/GLM-5.3-Flash-NVFP4-Basalt

## Resumen

GLM-5.3-Flash-NVFP4-Basalt es un empaquetado en formato Basalt v2 del modelo GLM-5.3-Flash, publicado por el usuario jabbatheduck. Se trata de una conversión a cuantización NVFP4 (formato de coma flotante de 4 bits de NVIDIA) de los expertos enrutados del modelo original, combinada con proyecciones densas, normalizaciones y un drafter MTP (multi-token prediction) derivados de BF16 en Q8_0 y F32. El empaquetado está pensado para su uso con la librería Basalt, no con los runners habituales de Hugging Face.

El modelo base, zai-org/GLM-5.3-Flash, pertenece a la familia GLM de Zhipu AI y emplea la arquitectura interna denominada glm5next, presumiblemente una variante de tipo mezcla de expertos (MoE) dado que el empaquetado distingue explícitamente entre "expertos enrutados" y "proyecciones densas". La relevancia de este artefacto reside en que permite ejecutar un modelo de gran tamaño en hardware de consumo mediante cuantización agresiva a 4 bits, manteniendo las capas sensibles en mayor precisión.

El repositorio ocupa 182,6 GB, de los cuales el archivo .basalt principal pesa 170,1 GiB, y 159,5 GiB corresponden a los expertos enrutados en NVFP4. La licencia declarada es MIT. No se dispone de información sobre el número de parámetros, la longitud de contexto nativa ni los idiomas soportados en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | glm5next (MoE, segun la distincion entre expertos enrutados y proyecciones densas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el benchmark se ejecuta con prompt de 16.384 tokens) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), Q8_0 y F32 (proyecciones densas, normas y drafter MTP) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Basalt v2 (.basalt), 170,1 GiB; repo total de 182,6 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es glm5next, la denominación interna que el empaquetado atribuye al modelo base zai-org/GLM-5.3-Flash. La distinción explícita entre "expertos enrutados" cuantizados a NVFP4 y "proyecciones densas, normas y drafter MTP" mantenidas en Q8_0/F32 confirma una estructura de mezcla de expertos con componentes densos sensibles a la precisión. El drafter MTP sugiere decodificación especulativa mediante predicción multi-token, aunque la model card no detalla su funcionamiento.

El proceso de conversión utiliza expertos NVFP4 calibrados con NVIDIA ModelOpt, tomados del checkpoint nvidia/GLM-5.3-Flash-NVFP4, y proyecciones densas derivadas de BF16. No se proporcionan datos sobre el entrenamiento original: ni número de tokens, ni composición del dataset, ni si hubo RLHF o DPO. La model card únicamente documenta el proceso de cuantización y su validación de calidad mediante una puerta KLD sobre wikitext-2.

## Capacidades

- Generación de texto autoregresiva, heredada del modelo base GLM-5.3-Flash.
- Decodificación especulativa mediante drafter MTP incluido en el paquete.
- Procesamiento de prompts largos: el benchmark oficial ejecuta un prefill de 15.055 tokens con ventana de 16.384.
- Generación estructurada: el benchmark incluye una prueba específica (`tg struct`) de 8.192 tokens, lo que indica soporte para salidas estructuradas.
- Generación de prosa y conversación multi-turno (pruebas `tg prose` y `tg conv`).
- Capacidades de razonamiento, código, matemáticas, tool calling, agentes o multimodalidad: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local de un modelo de gran tamaño en GPU de consumo: el paquete está dimensionado y validado para una RTX 5090 de 32 GB, lo que permite ejecutar un modelo que en BF16 no cabría en ese hardware. Adecuado para experimentación e investigación en estación de trabajo.
- Evaluación de cuantización NVFP4: sirve como referencia para medir la degradación de calidad (KLD, perplejidad, top-1) frente al modelo BF16 en tareas de generación libre.
- Generación de texto largo con contexto amplio: con prompts de hasta 16.384 tokens y velocidades de generación de 13-15 tok/s, es viable para resúmenes y reescritura de documentos extensos en local.
- Salidas estructuradas en pipelines: la prueba `tg struct` de 8.192 tokens sugiere uso en extracción de datos y generación de JSON u otros formatos, siempre con validación posterior.
- Prototipado de aplicaciones conversacionales offline: la prueba `tg conv` confirma generación multi-turno, útil para asistentes locales sin conexión.
- Investigación sobre decodificación especulativa: el drafter MTP incluido permite estudiar el equilibrio entre velocidad y calidad en entornos con VRAM limitada.

## Benchmarks y rendimiento

Calidad (puerta KLD sobre 20 fragmentos de wikitext-2 frente a BF16 `glm5-bf16-base.kld`, `--diag-tier-vram 8`):

| Pack | PPL (base 2,2714) | KLD medio | KLD mediana | KLD p99 | Top-1 |
|---|---:|---:|---:|---:|---:|
| GLM-5.3-Flash-NVFP4.basalt | 2,4069 ± 0,0618 | 0,10742 | 0,01206 | 1,4997 | 91,49% |

Rendimiento (`basalt-bench`, RTX 5090 32 GB a 475 W, `-p 16384 -t conv,struct,prose -r 1 --seed 7`):

| Prueba | t/s | ms / ventana | pasadas / s |
|---|---:|---:|---:|
| `pp16384` (15.055 tok) | 23 | — | — |
| `tg conv` (1.200 tok) | 13,5 | 74,1 | 13,5 |
| `tg struct` (8.192 tok) | 13,5 | 74,1 | 13,5 |
| `tg prose` (1.200 tok) | 15,4 | 64,9 | 15,4 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el paquete completo ocupa 170,1 GiB en disco; en VRAM debe caber íntegramente o con offloading parcial. La referencia oficial lo ejecuta en una RTX 5090 de 32 GB, lo que implica offloading a memoria del sistema o a disco.
- GPU validadas: RTX 5090 32 GB a 475 W es la única configuración con datos publicados.
- GPU de consumo: sí cabe en una RTX 5090 con offloading; no hay datos para otras GPU de consumo.
- Despliegue: requiere la librería Basalt (formato .basalt); no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin conversión.
- Rendimiento medido: prefill de 23 tok/s con 15.055 tokens de prompt; generación de 13,5-15,4 tok/s. La latencia por ventana de generación es de 64,9-74,1 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-NVFP4-Basalt | no disponible | no disponible | NVFP4 + Q8_0/F32 | MIT | Basalt |
| nvidia/GLM-5.3-Flash-NVFP4 | no disponible | no disponible | NVFP4 | no disponible | Hugging Face |
| zai-org/GLM-5.3-Flash | no disponible | no disponible | BF16 | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Degradación de calidad medible: la perplejidad sube de 2,2714 (BF16) a 2,4069 y el KLD medio es 0,10742, con una cola p99 de 1,4997; el top-1 cae al 91,49%. No es equivalente al modelo original en precisión.
- Dependencia de la librería Basalt: el formato .basalt no es estándar y no se carga con los runners habituales, lo que limita la portabilidad y la integración en producción.
- Rendimiento bajo en generación (13-15 tok/s) y prefill lento (23 tok/s), insuficiente para aplicaciones interactivas de baja latencia.
- Requiere offloading en GPU de 32 GB, con el coste de ancho de banda que ello implica.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Idiomas soportados: no disponibles; no se puede garantizar un comportamiento multilingüe correcto.
- Licencia MIT declarada por el autor del empaquetado, pero la licencia del modelo base zai-org/GLM-5.3-Flash no se especifica en la información disponible; conviene verificarla antes de uso comercial.
- Repositorio con 0 likes y creado y actualizado el mismo día (28 de noviembre de 2026): madurez y mantenimiento no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/jabbatheduck/GLM-5.3-Flash-NVFP4-Basalt
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Checkpoint NVFP4 de referencia: https://huggingface.co/nvidia/GLM-5.3-Flash-NVFP4
- Paper, blog, repositorio o demo: no disponibles en la información proporcionada.
