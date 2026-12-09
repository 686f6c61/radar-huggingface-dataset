# ikimyaii/OPT-125M-semi-structured-ELSA-80pct

## Resumen

OPT-125M-semi-structured-ELSA-80pct es una variante podada del modelo OPT-125M de Meta AI, publicada por el usuario ikimyaii en Hugging Face. Se trata de un artefacto de investigación que aplica el método ELSA (podado semi-estructurado mediante ADMM) para eliminar el 80% de los pesos de las capas lineales, manteniendo el mismo número de pesos no nulos en cada fila. No es un modelo entrenado desde cero ni afinado para una tarea concreta, sino un punto de referencia (baseline) para comparar técnicas de podado.

El modelo conserva la arquitectura transformer decoder-only original de OPT-125M, con 125.239.296 parámetros totales (los ceros se almacenan explícitamente en los pesos), y mantiene densas las embeddings de tokens y de posición. Su relevancia es metodológica: sirve para evaluar el impacto del podado semi-estructurado frente al podado no estructurado y frente a otras técnicas como EHWS, y para reproducir resultados de un paper reciente sobre compresión de modelos.

Al estar pensado como baseline de investigación, no dispone de licencia declarada, idiomas especificados ni pipeline asignado. Su rendimiento cae de forma notable respecto al modelo denso en perplejidad, aunque la precisión zero-shot promedio se mantiene prácticamente igual, lo que lo convierte en un objeto de estudio interesante sobre la relación entre perplejidad y capacidades downstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (OPT), con capas lineales podadas al 80% de esparsidad semi-estructurada por filas |
| Parametros totales | 125.239.296 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (heredada de OPT-125M; no se especifica en la model card) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de facebook/opt-125m, un transformer decoder-only con 12 capas, 768 dimensiones ocultas y 12 cabezas de atención. Sobre esa base se aplicó el código oficial de ELSA con proyección por filas (`--admm_comparison_group=row`), usando los hiperparámetros del paper para OPT-125M al 80% (Tabla 5): learning rate 2e-4, lambda 1e-3, 4.096 pasos ADMM con paso z cada 32 pasos, batch 8 con acumulación 1x8, precisión bf16, 32.768 secuencias de C4 de 2.048 tokens y semilla 0.

La podado es semi-estructurado a nivel de fila: cada fila de cada capa lineal podada conserva exactamente el mismo número de pesos (el top 20%), y los ceros se almacenan físicamente en el tensor. La esparsidad medida es del 79,96% y se verificó que todas las filas tienen el mismo número de no nulos en las 72 capas podadas. Las embeddings de tokens (atadas con lm_head) y las embeddings de posición permanecen densas. No se realizó un reentrenamiento posterior al podado más allá del proceso ADMM descrito.

## Capacidades

- Generación de texto autoregresiva, heredada del modelo base OPT-125M.
- Razonamiento básico y respuesta a preguntas de opción múltiple (evaluado en ARC, HellaSwag, OpenBookQA, RTE, Winogrande, BoolQ).
- Comprensión lectora y clasificación de pares de frases (BoolQ, RTE).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no especificadas; el modelo base OPT está entrenado principalmente en inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Investigación en compresión de modelos: sirve como baseline reproducible para comparar técnicas de podado semi-estructurado (ELSA, EHWS) frente a podado no estructurado, usando los scripts de evaluación del repositorio EHWS.
- Estudio de la relación perplejidad-capacidad: permite analizar cómo un aumento grande de perplejidad (de 27,61 a 75,86 en WikiText-2) apenas altera la precisión zero-shot promedio (de 0,3774 a 0,3755), un fenómeno relevante para decidir métricas de validación en pipelines de compresión.
- Reproducción de resultados académicos: facilita replicar la Tabla 5 del paper de ELSA y verificar la implementación de la proyección por filas en un modelo pequeño y asequible.
- Pruebas de infraestructura de evaluación: al ocupar 0,5 GB, se puede usar para validar harness de evaluación (lm-evaluation-harness, eval_external.py) antes de escalar a modelos mayores.
- Docencia y experimentación: modelo ligero para demostrar en cursos o talleres cómo se aplica ADMM al podado y cómo se inspecciona la esparsidad por fila en los tensores.
- Benchmarking de kernels de esparsidad: aunque los ceros se almacenan explícitamente, el patrón uniforme por fila permite probar rutinas de decodificación o aceleración que exploten la estructura, comparando latencia frente al modelo denso.

## Benchmarks y rendimiento

Perplejidad (evaluación de ELSA, fp16):

| Modelo | WikiText-2 | C4 |
|---|---|---|
| Dense (OPT-125M) | 27,61 | 26,52 |
| EHWS row-wise | 66,65 | 49,45 |
| Este modelo (ELSA row-wise) | 75,86 | 53,45 |
| ELSA unstructured (paper) | 65,30 | 47,74 |

Precisión zero-shot (lm-evaluation-harness, 0-shot):

| Tarea | Dense | Este modelo |
|---|---|---|
| arc_challenge | 0,1869 | 0,1954 |
| arc_easy | 0,4297 | 0,3641 |
| boolq | 0,5621 | 0,5960 |
| hellaswag | 0,2924 | 0,2689 |
| openbookqa | 0,1660 | 0,1460 |
| rte | 0,4910 | 0,5379 |
| winogrande | 0,5138 | 0,5201 |
| Promedio | 0,3774 | 0,3755 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 (125 M parámetros más los ceros almacenados), aproximadamente 0,5 GB en el formato distribuido.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090); también cabe en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 1-2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (carga directa con AutoModelForCausalLM), y potencialmente llama.cpp/Ollama si se convierte a GGUF, aunque no se documenta dicha conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (ELSA row-wise 80%) | 125,2 M | 2.048 | 75,86 | No disponible | Hugging Face |
| EHWS row-wise 80% | 125,2 M (aprox.) | 2.048 | 66,65 | No disponible | Hugging Face (ikimyaii) |
| OPT-125M denso | 125,2 M | 2.048 | 27,61 | OPT-175B license (Meta) | Hugging Face (facebook) |
| ELSA unstructured 80% (paper) | 125,2 M (aprox.) | 2.048 | 65,30 | No disponible | No distribuido en el repo |

## Limitaciones y advertencias

- La perplejidad se degrada de forma severa respecto al modelo denso (75,86 frente a 27,61 en WikiText-2), lo que indica una pérdida sustancial de calidad en la modelización del lenguaje.
- El podado semi-estructurado por filas rinde peor que el podado no estructurado de ELSA en perplejidad (75,86 frente a 65,30), según los datos del propio autor.
- Los ceros se almacenan explícitamente, por lo que no se obtiene ahorro de memoria ni de cómputo directo sin kernels específicos de esparsidad.
- Riesgo de alucinación y sesgos heredados del modelo base OPT-125M, agravados por la pérdida de capacidad tras el podado.
- No hay licencia declarada, lo que impide determinar si el uso comercial está permitido; se recomienda consultar la licencia del modelo base (OPT-175B license de Meta) antes de cualquier uso en producción.
- Idiomas no especificados; el modelo base está orientado principalmente al inglés.
- Es un artefacto de investigación con una única ejecución (semilla 0); no se han publicado intervalos de confianza ni evaluaciones adicionales.
- No está pensado para despliegue en producción ni para tareas sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikimyaii/OPT-125M-semi-structured-ELSA-80pct
- Modelo base: https://huggingface.co/facebook/opt-125m
- Paper de ELSA: https://arxiv.org/abs/2510.01650
- Repositorio EHWS (código de podado y evaluación): https://github.com/KimiaGholami/EHWS/tree/main/semi-structured
- Modelo EHWS comparable: https://huggingface.co/ikimyaii/OPT-125M-semi-structured-EHWS-80pct
