# comander16/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Tuned

## Resumen

Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Tuned es un paquete de investigación comunitaria publicado por el usuario comander16 que redistribuye los pesos GGUF cuantizados en IQ3_XXS (3,25 bits por peso) del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token. Los pesos son idénticos bit a bit al build IQ3_XXS de ISTA-DASLab, que a su vez cuantiza el modelo original Qwen/Qwen4-35B-A3B mediante el método GSQ-RCO.

El valor diferencial del repositorio no está en los pesos, sino en el material que los acompaña: una configuración de ejecución validada para llama.cpp con decodificación especulativa MTP, caché KV en Q8 y ventana de 256K tokens; una auditoría del router MoE que verifica que no hay expertos muertos; y una replicación independiente de benchmarks como AIME 2025 (29/30 con esfuerzo de razonamiento xhigh) y LiveCodeBench. Está orientado a desarrolladores que quieran ejecutar un modelo de razonamiento y código de clase 35B en hardware local con cuantización agresiva de 3 bits.

La relevancia actual reside en que demuestra que una cuantización de 3,25 bpw puede mantener calidad de referencia BF16 (los autores de la cuantización reportan una recuperación del 100,2 % en la media de tareas) y alcanzar velocidades de 185-245 tokens por segundo en una GPU L40S, lo que abre la puerta a despliegues locales de modelos MoE grandes en entornos con VRAM limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas híbridas de atención lineal y atención completa |
| Parametros totales | 35B (metadatos del Hub: 20.480.458.752 pesos en el GGUF cuantizado) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 256K (262.144 tokens) con caché KV en Q8_0 |
| Tipos de cuantizacion | IQ3_XXS (3,25 bpw); tabla n-gram/PLE en Q8_0 (alternativa BF16 en el repo upstream) |
| Idiomas soportados | Inglés (etiqueta `language: en`); no se declaran otros |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dos shards más tabla n-gram separada |
| Pipeline | image-text-to-text (según metadatos del Hub) |
| Tamaño del repo | 37,3 GB |
| Librería | gguf |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token. La model card menciona capas híbridas de atención lineal que mantienen un estado fijo, lo que explica que el consumo de VRAM crezca poco con el contexto: 15,2 GB a 16K, 17,7 GB a 131K y 20,7 GB a 262K con caché KV cuantizada en Q8_0. El router MoE tiene 10.240 filas y la auditoría del autor confirma que no hay expertos colapsados ni desajustes de asignación en las 911 decenas de tensores revisadas.

El proceso de cuantización es GSQ-RCO, aplicado por ISTA-DASLab, que produce el build IQ3_XXS de 3,25 bpw. Los autores de la cuantización reportan que este build recupera el 100,2 % de la media de tareas del modelo BF16 con esfuerzo xhigh. El repositorio añade una tabla n-gram/PLE en Q8_0 (21,76 GB) que actúa como segundo archivo del build y habilita decodificación especulativa de tipo draft-mtp. No se proporciona información sobre el dataset de entrenamiento original, el número de tokens vistos ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento de varios pasos con niveles de esfuerzo configurables: `off`, `low`, `high` y `xhigh` (este último es el máximo real; `max` devuelve HTTP 400).
- Generación de código y resolución de problemas de programación, con replicación local de LiveCodeBench v6 en subconjuntos.
- Razonamiento matemático y científico, con resultados locales en AIME 2025 (29/30 a xhigh, 27/30 a high).
- Soporte de tool calling y function calling, verificado con una tarea real de uso de herramientas en OpenCode.
- Capacidades agénticas y de razonamiento multi-paso, con prompt de sistema anti-bucle incluido en el repositorio.
- Decodificación especulativa MTP con aceptación del 51-81 %, que acelera la inferencia.
- Capacidad multimodal de entrada (etiqueta `image-text-to-text` en el Hub), aunque la model card no detalla el alcance de visión.
- Compatibilidad con API compatible con OpenAI a través de llama-server.
- Capacidad multilingüe limitada: solo se declara inglés.

## Casos de uso

- Asistente de programación local en OpenCode: el repositorio incluye una configuración de proveedor V2 (`qwen4-local`) y un prompt de sistema para tareas de código; el modelo se conecta a llama-server con API compatible con OpenAI y ejecuta tareas de tool use verificadas.
- Razonamiento matemático de competición en local: con esfuerzo xhigh y presupuesto de razonamiento de 8.192 tokens, el modelo alcanza 29/30 en AIME 2025, adecuado para validación de soluciones y generación de explicaciones paso a paso sin depender de la nube.
- Generación y revisión de código en pipelines de CI/CD: el soporte de tool calling y la ventana de 256K permiten analizar repositorios completos y sugerir parches en un solo contexto.
- Agentes autónomos de varios pasos: la combinación de razonamiento xhigh, tool calling y decodificación especulativa MTP permite ejecutar bucles de agente con latencia reducida (185-245 tok/s en L40S).
- Despliegue en hardware con VRAM limitada: con 20,7 GB a 262K de contexto y cuantización IQ3_XXS, cabe en GPUs de 24 GB como la RTX 4090 para contextos moderados, y en L40S o A100 para contexto completo.
- Evaluación y replicación de benchmarks: el repositorio incluye scripts (`aa_bench.py`, graders y logs) para reproducir AIME y LiveCodeBench, útil para equipos que necesitan auditar afirmaciones de rendimiento de modelos cuantizados.
- Servidor de inferencia compatible con OpenAI para aplicaciones internas: llama-server expone la API y el modelo puede sustituir a endpoints comerciales en prototipos con requisitos de privacidad.

## Benchmarks y rendimiento

| Benchmark | Resultado local (este repo) | Referencia |
|---|---|---|
| AIME 2025 @ xhigh (n=1) | 29/30 = 96,7 % | BF16 ref: 95,33 (media de 10) |
| AIME 2025 @ high (n=1) | 27/30 = 90,0 % | — |
| LiveCodeBench v6 subconjunto @ xhigh | 8/12 (easy 4/4, med 3/4, hard 1/4) | Set completo DASLab quant: 71,24 |
| Recuperación de calidad GSQ-RCO IQ3_XXS | 100,2 % de la media BF16 (autores DASLab, xhigh) | — |
| Velocidad en L40S | 185-245 tok/s con MTP tuning | ~135 tok/s stock local |
| Auditoría de router MoE | 10.240 filas sanas, 0 colapsadas, 0/911 desajustes | — |

Los resultados locales son de una sola ejecución (n=1) y deben interpretarse con cautela; la comparación con BF16 y con las mediciones de DASLab está documentada en `research/COMPARISON.md`.

## Requisitos de hardware

- VRAM medida en L40S (46 GB): 15,2 GB a 16K de contexto, 17,7 GB a 131K y 20,7 GB a 262K con caché KV en Q8_0.
- GPU recomendadas: L40S (referencia del autor), A100 40/80 GB, H100 para mayor throughput; RTX 4090 (24 GB) puede ejecutar el modelo con contexto reducido (hasta ~16K-32K según la curva de VRAM).
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con contexto moderado; el modelo cuantizado ocupa 15,54 GB más la tabla n-gram Q8_0 de 21,76 GB, por lo que el despliegue completo de ambos archivos supera los 24 GB y requiere offload o la alternativa BF16 en el repo upstream.
- Opciones de despliegue: llama.cpp (llama-server, soporte Qwen4 desde PR #33626 / b12969) con `--ple` para la tabla n-gram, `-fa on`, `-ctk q8_0`, `-ctv q8_0` y `--spec-type draft-mtp --spec-draft-n-max 3`; integración con OpenCode V2 mediante configuración de proveedor.
- Latencia y throughput: 185-245 tok/s con tuning MTP (aceptación 51-81 %) frente a ~135 tok/s en configuración stock local, medido en L40S.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Tuned (este repo) | 35B totales / 3B activos | 256K | AIME 2025 29/30 @xhigh; LCB subset 8/12 | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16 original) | 35B totales / 3B activos | 256K (según plantilla) | AIME 2025 95,33 media de 10 | Apache 2.0 | Pesos BF16 en Hugging Face |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | 256K | Recuperación 100,2 % BF16; LCB full 71,24 | Apache 2.0 | GGUF en Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo comparado más directo es el build upstream de ISTA-DASLab, del que este repositorio es una copia bit a bit de los pesos con configuración y auditoría añadidas. Frente al BF16 original, la cuantización IQ3_XXS reduce el peso de 15,54 GB (más tabla n-gram) frente a decenas de GB en BF16, con una pérdida de calidad que los autores de la cuantización reportan como nula en la media de tareas.

## Limitaciones y advertencias

- Los benchmarks locales son de una sola ejecución (n=1) y no constituyen una evaluación estadísticamente robusta; los resultados de AIME y LiveCodeBench deben tomarse como indicativos.
- El repositorio es una investigación comunitaria no afiliada a Qwen, ISTA-DASLab ni Artificial Analysis; las puntuaciones oficiales citadas pertenecen a sus respectivos propietarios.
- El modelo solo declara inglés como idioma; no hay garantías de rendimiento en castellano u otros idiomas.
- La plantilla de razonamiento solo admite `low`, `high`, `xhigh` y `off`; solicitar `max` devuelve HTTP 400, lo que puede romper integraciones que asuman ese valor.
- La cuantización de 3,25 bpw, aunque reportada como lossless-class, puede degradar tareas fuera de las evaluadas (razonamiento abierto, visión, tool calling complejo).
- El despliegue completo requiere dos archivos GGUF (pesos + tabla n-gram) que suman más de 37 GB en disco; la tabla n-gram Q8_0 de 21,76 GB es imprescindible para la decodificación especulativa MTP.
- Riesgo de alucinación inherente a modelos de razonamiento con esfuerzo alto; el repositorio incluye un prompt de sistema anti-bucle para mitigar derivas en tareas agénticas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la cuantización upstream deben verificarse por separado en caso de redistribución.
- No se dispone de información sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/comander16/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Tuned
- Modelo base cuantizado (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo original (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset LiveCodeBench (code_generation_lite): https://huggingface.co/datasets/livecodebench/code_generation_lite
- Referencias arXiv citadas en los tags: arxiv:2604.18556 y arxiv:2605.00649 (no se proporcionan URLs directas en la información disponible)
