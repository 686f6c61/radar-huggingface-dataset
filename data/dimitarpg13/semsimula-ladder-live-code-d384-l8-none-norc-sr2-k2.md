# dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2

## Resumen

`semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2` (abreviado K2-L8-CODE) es un modelo de lenguaje experimental de tipo "conservative language model" desarrollado por el usuario de Hugging Face dimitarpg13 dentro de la familia SemSimula. No es un transformer: propone un modelo de lenguaje sin atención (attention-free) en el que cada capa avanza los estados de los tokens mediante un paso Δt de un flujo amortiguado de segundo orden en un potencial escalar aprendido, con una formulación de mecánica lagrangiana y geometría riemanniana (métrica de Jacobi, integrador BAOAB). El modelo tiene 50.164.435 parámetros, 8 capas y 2 "pozos" (wells) en el banco de potenciales V_θ.

Su relevancia es fundamentalmente de investigación: forma parte de un estudio en escalera (ladder study) pre-registrado que compara, con presupuesto de tokens idéntico, cómo escala la profundidad y el número de pozos del potencial en código Python. La pregunta concreta de esta variante es si, a 8 capas, los seis pozos adicionales del modelo L8-CODE aportan más que duplicar la profundidad. La respuesta declarada por el autor es que sí: K2-L8-CODE obtiene una perplejidad de validación de 5,67 frente a 5,35 de L8-CODE (+5,8%) y 5,48 de L4-CODE (+3,3%), con 26,4 millones de parámetros menos que L8-CODE.

Se trata de un artefacto de investigación con licencia CC-BY-4.0, entrenado exclusivamente en inglés sobre Python de CodeParrot, sin benchmarks de tareas downstream publicados más allá de la perplejidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, attention-free; modelo conservativo basado en potencial escalar con flujo amortiguado de segundo orden (mecánica lagrangiana, métrica de Jacobi, integrador BAOAB), 8 capas, 2 pozos en V_θ |
| Parametros totales | 50.164.435 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch; tamaño del repo 0,2 GB) |

## Arquitectura y entrenamiento

El modelo sustituye el bloque transformer por una dinámica física: cada capa aplica un paso de integración Δt sobre los estados de los tokens bajo un potencial escalar aprendido V_θ, con integración de segundo orden amortiguada (esquema BAOAB) y una formulación completamente conservativa. La colección mantiene fijo el tiempo total de integración T = L · Δt = 8 y lo reparte en más pasos más cortos (8 capas con Δt = 1). El modelo usa una "Fock space" y un potencial gaussiano anisotrópico, y declara inferencia con memoria constante (constant-memory-inference) al no requerir atención sobre toda la secuencia. Esta variante K2 reduce el banco de potenciales de 8 pozos a 2, eliminando 26.567.430 parámetros respecto a L8-CODE.

El entrenamiento se realizó sobre exactamente 315.392.000 tokens (19.250 pasos × 32 × 512) del dataset `codeparrot/codeparrot-clean-train` (Python), con el mismo schedule WSD de la escalera (16.250 pasos + 3.000 pasos al learning rate mínimo), semilla 0 y los mismos lotes que SO-CODE, L4-CODE y L8-CODE, de modo que las evaluaciones son emparejadas paso a paso. La ejecución duró 19,0 horas en una sesión, con 35,0 GB de pico de memoria en entrenamiento y 51,6 GB en evaluación, sin normas de gradiente no finitas y con el monitor de fugas SCAF limpio en las 4 auditorías. No se registró pre-registro formal (el brazo se configuró el 2026-11-02 y se lanzó antes de escribir las llamadas).

## Capacidades

- Generación de texto autoregresiva en inglés, orientada a código Python.
- Modelado de lenguaje con perplejidad de validación de 5,67 en bloques de 512 tokens sobre CodeParrot clean.
- Inferencia con memoria constante (sin mecanismo de atención), lo que en principio permite secuencias largas sin crecimiento cuadrático de memoria.
- No se declara soporte de tool calling ni de function calling.
- No se declara soporte de agentes ni de razonamiento multi-paso.
- No se declara modo de pensamiento (thinking), visión ni audio.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como punto de comparación controlado (mismo presupuesto de tokens, misma semilla, mismos lotes) frente a GPT-2 emparejado y frente a las variantes de 2, 4 y 8 capas de la escalera, para estudiar cómo la profundidad y el número de pozos afectan a la perplejidad.
- Estudio de ablación de mecanismos: al reducir el banco de potenciales de 8 a 2 pozos con todo lo demás constante, permite aislar la contribución de los pozos al rendimiento (+5,8% de perplejidad a 8 capas).
- Experimentos de modelos de lenguaje basados en energía y física informada: utilizable como base para probar formulaciones lagrangianas, integradores BAOAB y métricas riemannianas en tareas de modelado de código.
- Prototipado de autocompletado de Python en entornos de investigación: con perplejidad 5,67 sobre código Python, puede emplearse para generar continuaciones de fragmentos en experimentos internos, siempre que no se requiera calidad de producción.
- Evaluación de inferencia con memoria constante: útil para medir latencia y consumo de memoria en secuencias largas sin atención, comparándolo con transformers de tamaño similar.
- Reproducción de resultados de la escalera: los pesos permiten recalcular las evaluaciones emparejadas por paso y verificar las diferencias en nats reportadas (por ejemplo, +0,056 nats frente a L8-CODE en los pasos 16.000–19.000).

## Benchmarks y rendimiento

| Modelo | Capas | Pozos | Parámetros | Perplejidad (settled) | Diferencia frente a L8-CODE |
|---|---:|---:|---:|---:|---:|
| SO-CODE | 2 | 8 | 76.572.109 | 6,00 | +12,0% |
| L4-CODE | 4 | 8 | 76.625.361 | 5,48 | +2,4% |
| L8-CODE | 8 | 8 | 76.731.865 | 5,35 | — |
| K2-L8-CODE (este modelo) | 8 | 2 | 50.164.435 | 5,67 | +5,8% |
| GPT-2 emparejado (no en el Hub) | 8 | — | — | 4,96 | −7,4% |

La métrica es la perplejidad de validación en bloque de 512 tokens sobre los primeros 2M de tokens de los ficheros de validación de CodeParrot (split a nivel de fichero). El valor "settled" de este modelo es 5,67 (media de las perplejidades logarítmicas de las evaluaciones en los pasos 18.000, 18.500 y 19.000: 5,56, 5,68 y 5,76); el mejor valor es 5,56 en el paso 18.000. Todos los resultados son declarados por el autor y no están verificados (`verified: false`).

Diferencias emparejadas por paso (nats, K2-L8-CODE menos el otro modelo, con desviación estándar de las diferencias por evaluación):

| Pasos | Frente a L8-CODE | Frente a L4-CODE | Frente a SO-CODE |
|---|---:|---:|---:|
| 2.000–4.000 (5 evals) | −0,340 (SD 0,074) | +0,021 (SD 0,013) | −0,272 (SD 0,064) |
| 8.000–13.000 (11 evals) | +0,028 (SD 0,014) | +0,029 (SD 0,004) | −0,070 (SD 0,009) |
| 16.000–19.000 (7 evals) | +0,056 (SD 0,002) | +0,032 (SD 0,002) | −0,056 (SD 0,003) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo pesa 0,2 GB y el modelo tiene 50,16M de parámetros, por lo que en fp32 ocuparía aproximadamente 0,2 GB de pesos y en fp16/bf16 unos 0,1 GB, más el estado de activaciones (no publicado).
- GPU recomendadas: no disponible. El entrenamiento usó 35,0 GB de pico y la evaluación 51,6 GB, lo que implica GPUs de clase A100/H100 de 40–80 GB para reproducir el entrenamiento; para inferencia pura, un modelo de 50M de parámetros cabe holgadamente en cualquier GPU consumer.
- Cabe en GPU consumer: sí, por tamaño de pesos (RTX 4090, RTX 3090, RTX 3060 o incluso GPUs de 4–8 GB), siempre que se implemente el flujo de integración en PyTorch.
- Opciones de despliegue: no se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI; la librería es PyTorch pura y la arquitectura no es transformer, por lo que estos motores estándar no la soportan sin adaptación.
- Latencia y throughput: no disponibles. Como referencia de entrenamiento, 3,5 s por paso con 32 × 512 tokens y checkpoint de fuerza V_φ.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Perplejidad (CodeParrot valid) | Licencia |
|---|---|---:|---|---:|---|
| K2-L8-CODE (este) | Conservativa, 8 capas, 2 pozos | 50,16M | No disponible (eval. 512) | 5,67 | CC-BY-4.0 |
| L8-CODE | Conservativa, 8 capas, 8 pozos | 76,73M | No disponible (eval. 512) | 5,35 | CC-BY-4.0 |
| L4-CODE | Conservativa, 4 capas, 8 pozos | 76,63M | No disponible (eval. 512) | 5,48 | CC-BY-4.0 |
| GPT-2 emparejado | Transformer | No disponible (14,2M fuera de embeddings) | No disponible | 4,96 | No disponible (no en el Hub) |

La comparativa se limita a la propia escalera del autor y al GPT-2 emparejado citado en la model card; no se dispone de datos de otros modelos de código comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigación: no hay benchmarks downstream (HumanEval, MBPP, MMLU, GSM8K) publicados, solo perplejidad.
- La perplejidad declarada no está verificada (`verified: false`) y procede del propio autor.
- El modelo queda un 7,4% por detrás del GPT-2 emparejado en perplejidad (5,67 frente a 4,96), por lo que no es competitivo en calidad frente a transformers estándar del mismo presupuesto.
- Solo soporta inglés y está entrenado exclusivamente en Python de CodeParrot; el rendimiento en otros lenguajes o dominios no está caracterizado.
- No se declara soporte de tool calling, agentes ni modo de pensamiento; no es apto para pipelines de agentes sin trabajo adicional.
- La arquitectura no es transformer, por lo que no es directamente compatible con motores de inferencia habituales (vLLM, TGI, llama.cpp, Ollama) y requiere código PyTorch específico.
- Riesgo de alucinación: no evaluado; al ser un modelo de 50M de parámetros entrenado en 315M de tokens, la generación libre de código será limitada.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no está pensado ni validado para producción.
- La longitud de contexto efectiva no está documentada; las evaluaciones se hicieron en bloques de 512 tokens.
- No hay pre-registro formal del experimento, aunque el autor indica que el brazo se configuró y lanzó antes de escribir las llamadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2
- Colección "depth-on-code" (Gen 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-depth-on-code-6ae76925374cab20b1cb7d5e
- SO-CODE (2 capas, 8 pozos): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- L4-CODE (4 capas, 8 pozos): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l4-none-norc-sr2
- L8-CODE (8 capas, 8 pozos): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validación: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
