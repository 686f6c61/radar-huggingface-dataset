# 1bit-MONSTER/Nemotron-Labs-Cascade-3-30B-A3B-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-GGUF (Q8_0-mix) es una cuantización en formato GGUF del modelo nvidia/Nemotron-Labs-Cascade-3-30B-A3B, un modelo de lenguaje de 30.000 millones de parámetros totales con arquitectura híbrida Mamba2/atención y mezcla de expertos (MoE) de 3.000 millones de parámetros activos (variante A3B). El modelo base ha sido desarrollado por NVIDIA y está optimizado para razonamiento, programación agéntica y uso de herramientas. Esta versión GGUF, publicada por el usuario 1bit-MONSTER el 22 de diciembre de 2026, está preparada para ejecutarse en llama.cpp y en runtimes compatibles.

La cuantización es relevante porque aplica una receta de precisión mixta bautizada como Q8_0-mix (9,55 bits por peso de media) en lugar de un Q8_0 estándar, ya que esta arquitectura pierde precisión con cuantizaciones genéricas. Los expertos MoE se cuantizan a Q8_0, mientras que las proyecciones Mamba2 y de atención se mantienen en F32, y los expertos compartidos, embeddings y salida en BF16. Según el autor, el archivo publicado alcanza un 96,12 % de coincidencia top-1 frente al modelo de referencia BF16, superando el umbral del 95 % que las cuantizaciones Q8_0, Q6_K, Q5_K_M y Q4_K_M no consiguen.

El modelo soporta una longitud de contexto nativa de 1.048.576 tokens, lo que lo hace adecuado para tareas de contexto muy largo, aunque con un coste de memoria proporcionalmente elevado. Es un modelo solo de texto, sin proyector multimodal, y el repositorio contiene un único archivo de 35,11 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Mamba2 + atención, con mezcla de expertos (MoE) — arquitectura `nemotron_h_moe`; 128 expertos enrutados con top-6, 52 capas, dimensión oculta 2688, vocabulario de 131.072 tokens |
| Parametros totales | 31.577.940.288 (~30B) |
| Parametros activos | ~3B (variante A3B) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | Q8_0-mix (receta de precisión mixta de 9,55 bits/peso de media: expertos MoE en Q8_0, proyecciones Mamba2 y atención en F32, expertos compartidos en BF16, embeddings/salida en BF16). El repo solo distribuye esta cuantización. |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW License Agreement 1.1 (OpenMDW-1.1) |
| Formato de pesos | GGUF (archivo único `Nemotron-Labs-Cascade-3-30B-A3B-Q8_0-mix.gguf`, 37.703.909.280 bytes / 35,11 GiB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Nemotron-H, un híbrido que combina capas de espacio de estado Mamba2 con capas de atención clásica, junto con un bloque MoE de 128 expertos enrutados (top-6) y 52 capas, con dimensión oculta 2688 y vocabulario de 131.072 tokens. El modelo base fue post-entrenado por NVIDIA a partir de `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16`. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO en la información proporcionada.

La innovación destacada de este repositorio no está en el modelo base, sino en la receta de cuantización. El autor identificó que las proyecciones Mamba2 (`ssm_in`/`ssm_out`) y las matrices de embeddings y de salida dominan la pérdida de las cuantizaciones de 8 bits, mientras que los expertos MoE se cuantizan casi sin pérdida a Q8_0. Por ello, el archivo final pesa 4,12 GB más que un Q8_0 plano (33,59 GB). El checkpoint no incluye cabecera MTP ni modelo draft DFlash2, por lo que no hay decodificación especulativa disponible para esta arquitectura.

## Capacidades

- Generación de texto conversacional, con plantilla de chat incluida en el GGUF.
- Razonamiento: la plantilla soporta un bloque de pensamiento (etiquetas think) que se puede activar o desactivar mediante `enable_thinking`.
- Programación agéntica y uso de herramientas (tool calling / function calling).
- Razonamiento multi-paso y flujos de agentes.
- Contexto de hasta 1.048.576 tokens para tareas que requieren ventanas muy largas.
- Solo texto: no dispone de proyector multimodal ni capacidades de visión o audio.
- Capacidades multilingües: no disponibles en la documentación proporcionada.

## Casos de uso

- Generación de código en producción: el modelo soporta tool calling y razonamiento multi-paso, por lo que puede integrarse en pipelines de CI/CD como asistente de revisión de código o generador de parches con llamadas a herramientas.
- Agentes autónomos de desarrollo: la combinación de tool use y bloque de pensamiento permite ejecutar tareas encadenadas de edición de código con verificación intermedia.
- Análisis de repositorios completos: con 1.048.576 tokens de contexto, puede procesar bases de código extensas o largas secuencias de archivos en una sola ventana.
- Atención al cliente con historial extenso: el contexto nativo permite mantener conversaciones multi-turno muy largas sin truncar, aunque exige un servidor con memoria proporcional.
- Procesamiento de documentos largos: resúmenes, extracción estructurada o preguntas y respuestas sobre informes, transcripciones o expedientes que no caben en ventanas estándar.
- Ejecución local en estaciones de trabajo con Strix Halo: el autor proporciona guías y mediciones para ejecutar el GGUF en el Ryzen AI MAX+ 395 (Radeon 8060S y NPU XDNA 2), lo que permite despliegues locales sin GPU de centro de datos.
- Evaluación de cuantizaciones: útil como referencia práctica para equipos que quieran comparar precisión real de cuantizaciones de precisión mixta frente a Q8_0 estándar en sus propios entornos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento publicado es una medición de perplejidad y acuerdo top-1 sobre el corpus wikitext-2 (test-raw) con `llama-perplexity` en CPU y contexto 512, frente a una referencia del mismo peso BF16 con activaciones F32 (PPL 8,7877 ± 0,23701):

| Modelo o receta | Tokens evaluados | Same top-1 (± 1 SE) | KLD medio | Estado |
|---|---:|---:|---:|---|
| **Q8_0-mix (archivo publicado)** | 10.200 | **96,118 ± 0,191 %** | **0,008967 ± 0,000231** | publicado |
| BF16 pesos, activaciones BF16 (control) | 2.040 | 96,667 ± 0,398 % | 0,007735 ± 0,000488 | control |
| Q8_0 plano | 2.040 | 91,422 ± 0,620 % | 0,035640 ± 0,002096 | no publicado |
| Q6_K plano | 2.040 | 88,627 ± 0,703 % | 0,075314 ± 0,003291 | no publicado |
| Q5_K_M plano | 2.040 | 86,127 ± 0,765 % | 0,114866 ± 0,004985 | no publicado |
| Q4_K_M plano | 2.040 | 82,500 ± 0,841 % | 0,158081 ± 0,005620 | no publicado |

El intervalo de confianza del 95 % bilateral para la receta publicada sobre 10.200 tokens es 95,74–96,49 %. La ratio de perplejidad frente a la referencia con activaciones F32 es 0,9978 ± 0,0015 y la mediana de KLD es 0,003405. El autor indica que estas cifras miden acuerdo a nivel de token y no constituyen una suite de evaluación de tareas.

## Requisitos de hardware

- El archivo GGUF ocupa 35,11 GiB en disco; el proceso necesita al menos 35,64 GiB en el arranque en CPU con contexto de 4096 tokens, y 40,19 GiB con el límite de contexto por defecto en la ruta GPU con colocación estricta.
- Un contexto de 1.048.576 tokens exige mucha más memoria, proporcional a la caché KV/Mamba2; no se proporcionan cifras exactas para contextos largos.
- En la información disponible no se indican GPU concretas recomendadas (A100, H100, RTX 4090, etc.). Por el tamaño del archivo, no cabe en GPU de consumo con 16 GB o 24 GB de VRAM en esta única cuantización Q8_0-mix.
- El autor ha medido y documentado su ejecución en AMD Ryzen AI MAX+ 395 (Radeon 8060S y NPU XDNA 2), lo que constituye la única plataforma local verificada en la documentación.
- Opciones de despliegue: llama.cpp y runtimes compatibles que implementen la arquitectura `nemotron_h_moe`; el autor propone `1bit serve -m Nemotron-Labs-Cascade-3-30B-A3B-Q8_0-mix.gguf`, utilizando su motor propio (Apache-2.0). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. Todo lo más, el autor confirma una respuesta de dos tokens (`Paris`) a una pregunta conocida en una prueba de carga en CPU y en GPU.
- No hay decodificación especulativa disponible (sin cabecera MTP ni modelo draft DFlash2), por lo que no puede acelerarse por esa vía en esta arquitectura.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión o rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **Nemotron-Labs-Cascade-3-30B-A3B (Q8_0-mix GGUF, este repo)** | ~31,6B totales / ~3B activos | 1.048.576 | 96,118 % same top-1 en wikitext-2 frente a BF16 F32 | OpenMDW-1.1 | GGUF en llama.cpp |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (fuente BF16) | ~31,6B totales / ~3B activos | 1.048.576 | Referencia; control BF16 alcanza 96,667 % same top-1 | OpenMDW-1.1 | Safetensors BF16 |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 (base) | ~31,6B totales / ~3B activos | no disponible | Modelo base pre-entrenamiento; sin cifras de tareas | No especificada en la información | Safetensors BF16 |
| Q8_0 plano, Q6_K, Q5_K_M y Q4_K_M del mismo modelo | ~31,6B totales / ~3B activos | 1.048.576 | 91,422 % / 88,627 % / 86,127 % / 82,500 % same top-1; no publicados por debajo del 95 % | OpenMDW-1.1 | No distribuidos en este repo |

No se han proporcionado cifras de tareas ni de comparación con otros modelos MoE de tamaño similar (por ejemplo, alternativas de ~30B con 3B activos), por lo que la comparativa queda limitada a las variantes del propio modelo.

## Limitaciones y advertencias

- Solo texto; no incluye proyector multimodal ni visión o audio.
- Sin decodificación especulativa: no hay cabecera MTP ni draft DFlash2 para esta arquitectura.
- La métrica de precisión publicada es un acuerdo top-1 a nivel de token sobre wikitext-2 frente a una referencia BF16 con activaciones F32, no una suite de benchmarks de tareas; no implica el mismo rendimiento en razonamiento, código o tool calling.
- El contexto nativo de 1.048.576 tokens implica un consumo de memoria muy elevado en ventanas largas, con 40,19 GiB solo al límite por defecto en la ruta GPU verificada.
- Al ser un modelo base post-entrenado a partir de Nemotron-3-Nano, existen riesgos habituales de alucinación y sesgos no cuantificados en la documentación disponible.
- No se han documentado los idiomas soportados ni la calidad en castellano.
- La licencia OpenMDW-1.1 debe consultarse antes de uso comercial; no se han detallado restricciones concretas en la model card más allá del enlace a la licencia.
- Repositorio con muy poca tracción (45 descargas, 0 likes en el momento de la consulta); conviene verificar el sha256 publicado (665a6a2abf4a250c775d40ffd1e1e7b8b69ecf17e075b955813bc016020b2c20) antes de su despliegue.
- La única plataforma local verificada por el autor es AMD Strix Halo (Ryzen AI MAX+ 395); no hay mediciones publicadas de latencia o throughput para GPU de centro de datos.

## Enlaces

- [Repositorio Hugging Face del GGUF](https://huggingface.co/1bit-MONSTER/Nemotron-Labs-Cascade-3-30B-A3B-GGUF)
- [Modelo fuente nvidia/Nemotron-Labs-Cascade-3-30B-A3B](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B)
- [Modelo base nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16)
- [Licencia OpenMDW 1.1](https://openmdw.ai/license/1-1/)
- [Guía de Strix Halo](https://1bit.gg/strix-halo.html)
- [Modelos medidos](https://1bit.gg/models.html)
- [Metodología de medición](https://1bit.gg/bench.html)
- [Notas semanales en Hugging Face Spaces](https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones)
- [Motor en GitHub (Apache-2.0)](https://github.com/1bit-MONSTER/engine)
