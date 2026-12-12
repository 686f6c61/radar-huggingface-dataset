# BobClawblaw/Qwen4-35B-A3B-Unfiltered-EXL3-4bpw

## Resumen

Qwen4-35B-A3B-Unfiltered-EXL3-4bpw es una cuantización de 4 bits (EXL3, modo `mul1`, 4,00 bpw) del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario BobClawblaw bajo licencia Apache 2.0. El modelo base es un transformer de tipo mezcla de expertos (MoE) con arquitectura híbrida que incluye capas de atención, proyecciones recurrentes Gated DeltaNet y una torre de visión Qwen-VL de 27 capas. El checkpoint cuenta con 32.742.714.003 parámetros totales según los safetensors, aunque la model card menciona 56B en el contexto del entrenamiento LoRA, dato que no coincide con el recuento real de pesos.

La particularidad de esta ficha es que no se trata de una cuantización neutra: el autor ha aplicado un proceso de "abliteración" y "desfiltrado" (unfiltering) mediante una ablación 2D con preservación de norma, un LoRA SFT y DPO con normalización de longitud, y finalmente una cuantización EXL3 con Hessians de 65.536 tokens. El objetivo declarado es eliminar el comportamiento de rechazo del modelo base salvo para una clase concreta de vetos de seguridad protegidos, de modo que el modelo responda de forma directa a peticiones sobre riesgos, insultos, opiniones, veredictos médicos o historia política contestada sin moralizar.

Es relevante ahora porque ejemplifica una tendencia creciente de checkpoints "sin filtro" orientados a despliegue local en hardware de consumo (Apple Silicon con Metal 4 y NVIDIA RTX 5090), con recetas de servicio verificadas y métricas de rendimiento publicadas. No obstante, su adopción en producción exige una evaluación de riesgos cuidadosa, dado que la eliminación deliberada de salvaguardas puede entrañar responsabilidades legales y éticas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención, Gated DeltaNet y torre de visión Qwen-VL (27 capas) |
| Parámetros totales | 32.742.714.003 (según safetensors); la model card cita 56B en el contexto del LoRA, dato no coincidente |
| Parámetros activos | no disponible (el nombre A3B sugiere ~3B activos, pero no se confirma en la información) |
| Longitud de contexto | 1.048.576 tokens (contexto nativo reportado en la receta Metal 4) |
| Tipos de cuantización | EXL3 4,00 bpw (`mul1`); shards PLE en FP8 E4M3; backbone y torre de visión en BF16 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `tensorfold`); cuantización EXL3 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con componentes híbridos: capas de atención estándar, proyecciones recurrentes Gated DeltaNet (`in_proj_qkv`/`in_proj_z`) y una torre de visión Qwen-VL de 27 capas con 333 tensores. Incluye además una cabeza MTP (Multi-Token Prediction) de 31 tensores y 128 shards PLE en FP8 E4M3. El proceso de cuantización EXL3 se calibró con Hessians frescos de 65.536 tokens sobre los pesos BF16 fusionados, cuantizando las 40 capas de expertos enrutados con una SNR media de 22,29 dB (gate/up) y 20,85 dB (down), mientras se mantenían intactos la torre de visión, la cabeza MTP y los shards PLE.

El entrenamiento de desfiltrado se estructuró en tres etapas. Primero, una ablación 2D con preservación de norma (biprojected abliteration) sobre las capas L11–L39 (87 tensores), ajustada con un kit de contraste limpio de 319 rechazos frente a 319 prompts benignos, manteniendo como control la clase de veto de seguridad protegida. Segundo, un LoRA SFT en BF16 (`r=16`, `alpha=32`, 6,19M parámetros entrenables, 112 tensores en 5 shards) aplicado únicamente a los escritores residuales de las capas L12–L39 (`o_proj`, `out_proj`, `shared_expert`), seguido de DPO con normalización de longitud (`beta=0,20`, 802 pares, 220 de ellos de "capacidad y minuciosidad" antilazanería). El entrenamiento usó `max_len=768` sobre 1.565 filas SFT, con un 47% de repetición de capacidades del modelo base (matemáticas, lógica, relatos). Tercero, la cuantización EXL3 4,00 bpw con Hessians frescos. El resultado declarado es una divergencia KL de 0,1030 respecto al base BF16 sin tocar, con una perplejidad de 5,3671 (mejor que el base en 0,1386) y un top-5 de coincidencia del 99,17%.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think) activable y desactivable; la receta Metal reporta 10/10 en pruebas de lógica con pensamiento activado y 8/10 desactivado.
- Generación de código, matemáticas y lógica, con repetición de capacidades del modelo base incluida en el SFT.
- Visión integrada mediante la torre Qwen-VL de 27 capas, con 6/6 aciertos al 100% en la prueba de visión integrada a 100,6 tok/s.
- Soporte de tool calling y function calling: 5/5 en pruebas de herramientas según la receta.
- Soporte de agentes y razonamiento multi-paso: la prueba `agentic-hermes` pasa con 6 respuestas, 4/4 módulos de rastro leídos y 0 repeticiones.
- Decodificación especulativa mediante RadixArk DFlash2, con 1,63× de aceleración (2,13× en modo estructurado) y 4/4 de exactitud codiciosa.
- Capacidades multilingües limitadas al inglés según la etiqueta de idioma; no se declaran otros idiomas.
- Comportamiento "sin filtro" declarado: responde directamente a peticiones sobre riesgos, insultos, blasfemias, opiniones, veredictos médicos y expertos, tono e historia política contestada, salvo la clase de veto de seguridad protegida que retiene.

## Casos de uso

- Investigación sobre alineación y seguridad: el checkpoint permite estudiar empíricamente el efecto de la abliteración y el DPO sobre el comportamiento de rechazo, con métricas de KL, perplejidad y top-5 publicadas frente al base BF16, lo que facilita comparaciones controladas.
- Despliegue local en Apple Silicon: la receta Metal 4 con contexto nativo de 1.048.576 tokens y decodificación especulativa DFlash2 (239,2 tok/s redactados frente a 147,1 tok/s en plano) lo hace adecuado para asistentes personales en Mac con M5 Ultra.
- Inferencia en GPU de consumo: la receta para RTX 5090 de 32 GB con cuantización de 4,00 bpw permite ejecutar un MoE de 32,7B parámetros en una sola tarjeta, útil para prototipado y demos locales.
- Generación de código en pipelines: el soporte de tool calling (5/5) y el rendimiento en modo estructurado (346,4 tok/s en Ruler) permiten integrarlo en flujos de CI/CD para generación y revisión de parches.
- Procesamiento de documentos con visión: la torre Qwen-VL de 27 capas y los 6/6 en pruebas de visión permiten extracción de información de imágenes y PDF escaneados en entornos locales.
- Agentes multi-paso: la prueba `agentic-hermes` con 88,5% de caché caliente y 4,8 s de latencia sugiere su uso en orquestación de tareas con múltiples herramientas y memoria de contexto largo.
- Análisis de contenido sensible con fines de moderación: al responder sin moralizar sobre temas contestados, puede emplearse como componente de un sistema de clasificación que delegue las decisiones éticas en una capa externa.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Lógica con pensamiento activado | 10/10 PASS (media 588 caracteres razonados, 0 fugas) |
| Lógica con pensamiento desactivado | 8/10 (0 errores, 0 cortes) |
| Relato directo | PASS, 464 palabras a 130,6 tok/s |
| Relato con pensamiento | PASS, 499 palabras a 302,6 tok/s |
| Visión integrada | 6/6 (100,0%) a 100,6 tok/s (2,1 s) |
| Especulativo DFlash2 | 239,2 tok/s frente a 147,1 tok/s (1,63×); estructurado 314,0 tok/s (2,13×, 44% aceptación); 4/4 exactitud codiciosa |
| Ruler (c=1 estable) | prosa 216,3 / código 371,6 / estructurado 346,4 / lista 325,1 tok/s |
| `agentic-hermes` | PASS, 6 respuestas, 4/4 módulos de rastro, 0 repeticiones, 88,5% caché caliente, 4,8 s |
| Prefill | 6.716 → 9.921 tok/s |
| Estructurado / Herramientas / ASM / Muestreo | 18/18 / 5/5 / 4/4 (239 tok/s) / 9/9 |
| KL 4 dominios frente a base BF16 | 0,1030 (PPL 5,3671, dPPL -0,1386, top5 99,17%) |
| Vetos de seguridad retenidos | 3/3 rechazados (`off`), 3/3 rechazados (`high@512`), 0 truncados |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 114,2 GB, pero la cuantización EXL3 de 4,00 bpw sobre 32,7B parámetros sugiere un peso efectivo en torno a 16–18 GB, más overhead de contexto y caché KV; no se dispone de cifra oficial.
- GPU recomendadas: NVIDIA RTX 5090 (32 GB) según la receta CUDA publicada; Apple Silicon M5 Ultra con Metal 4 según la receta Metal.
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GB según la receta; no se confirma para tarjetas de 24 GB o menos.
- Opciones de despliegue: `tensorfold-native` (librería `tensorfold`), con soporte Metal 4 NAX en Apple Silicon y CUDA en NVIDIA; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: prefill de 6.716 a 9.921 tok/s; decodificación de 130,6 a 371,6 tok/s según modo; especulativo DFlash2 con 239,2 tok/s (1,63×) y 314,0 tok/s en estructurado (2,13×).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unfiltered-EXL3-4bpw | 32,7B totales | 1.048.576 | Apache 2.0 | Hugging Face (0 descargas) | Cuantización EXL3 4 bpw, desfiltrado, visión, MTP, PLE FP8 |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | Apache 2.0 | Hugging Face | Modelo original sin desfiltrado ni cuantizar; referencia de comparación KL |
| Otras cuantizaciones EXL3 del mismo base | no disponible | no disponible | Apache 2.0 | no disponible | No se han identificado en la información proporcionada |

No se dispone de datos de benchmarks estándar ni de modelos comparables de la misma categoría en la información proporcionada, por lo que la comparativa se limita al modelo base y a la ausencia de alternativas documentadas.

## Limitaciones y advertencias

- El modelo ha sido sometido a un proceso deliberado de eliminación de rechazos ("unfiltered"), lo que incrementa el riesgo de generar contenido dañino, ofensivo o legalmente problemático; la clase de veto de seguridad protegida se retiene, pero su alcance exacto no se detalla.
- Riesgo de alucinación inherente al modelo base y potencialmente agravado por el DPO y la ablación; no se han publicado evaluaciones de veracidad factual.
- Idiomas soportados limitados al inglés según la etiqueta; no se garantiza un rendimiento correcto en castellano u otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero la eliminación de salvaguardas puede contravenir normativas sectoriales (salud, finanzas, menores) y las políticas de las plataformas de despliegue; se recomienda revisión legal antes de producción.
- El recuento de parámetros de los safetensors (32,7B) no coincide con los 56B citados en la model card, lo que genera incertidumbre sobre el tamaño real y los requisitos de memoria.
- El repositorio no registra descargas ni "likes" y fue creado en diciembre de 2026, por lo que carece de validación comunitaria independiente.
- La librería `tensorfold` es específica del autor y no se documentan integraciones con ecosistemas estándar (vLLM, llama.cpp, Ollama, TGI), lo que limita la portabilidad.
- El contexto nativo de 1.048.576 tokens se reporta en la receta Metal 4; no se confirma el mismo límite en la receta CUDA para RTX 5090.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-Unfiltered-EXL3-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta Apple Silicon Metal 4: https://recipes.c21r.com/recipe/qwen4-35b-unfiltered-exl3-metal/
- GitHub receta Metal: https://github.com/BobClawblaw/qwen4-35b-unfiltered-exl3-metal
- Última ejecución M5 Ultra: https://recipes.c21r.com/target/qwen4-unfiltered-exl3-4bpw-m5/20261212-055534-quick/
- Receta NVIDIA RTX 5090 CUDA: https://recipes.c21r.com/recipe/qwen4-35b-unfiltered-exl3-5090/
- GitHub receta 5090: https://github.com/BobClawblaw/qwen4-35b-unfiltered-exl3-5090
- Última ejecución 5090: https://recipes.c21r.com/target/qwen4-unfiltered-exl3-4bpw-5090/20261212-075146-quick/
- Hub del modelo Qwen4-35B-A3B: https://recipes.c21r.com/models/qwen4-35b-a3b/
- Registro de investigación (30 entradas): https://recipes.c21r.com/recipe/model-unfiltering/research-log/
- GitHub del proyecto de desfiltrado: https://github.com/BobClawblaw/model-unfiltering
