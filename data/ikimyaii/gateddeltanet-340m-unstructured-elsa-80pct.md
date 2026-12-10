# ikimyaii/GatedDeltaNet-340M-unstructured-ELSA-80pct

## Resumen

GatedDeltaNet-340M-unstructured-ELSA-80pct es una variante podada al 80% de dispersión no estructurada del modelo base m-a-p/340M-20B-GatedDeltaNet-pure-baseline, publicado por el usuario ikimyaii. El modelo aplica la técnica ELSA (paper arXiv:2510.01650) mediante su código oficial, con el objetivo de servir como baseline para el método EHWS. No es un modelo entrenado desde cero, sino un artefacto de investigación que cuantifica el impacto de la poda agresiva sobre una arquitectura GatedDeltaNet de 340M de parámetros.

La arquitectura subyacente es GatedDeltaNet, una variante de atención lineal con compuertas que sustituye la atención cuadrática clásica por un mecanismo recurrente de estado finito, lo que reduce el coste computacional en secuencias largas. El modelo conserva los 399.531.200 parámetros en disco, pero el 80% de los pesos de las capas lineales son cero, con umbrales de magnitud por capa que dejan filas desbalanceadas. Las embeddings y la lm_head no se podan.

La relevancia de esta ficha es acotada: se trata de un modelo de investigación con 12 descargas y sin licencia declarada, pensado para comparar métodos de poda (ELSA frente a EHWS row-wise) sobre una misma base. Su interés técnico radica en documentar la degradación de perplejidad y accuracy zero-shot a ese nivel de dispersión, no en su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GatedDeltaNet (atención lineal con compuertas, tipo recurrent state) |
| Parametros totales | 399.531.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16/fp16 según model card; el repo no documenta GGUF ni otras) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Dispersión | 80,00% no estructurada (medida) |
| Modelo base | m-a-p/340M-20B-GatedDeltaNet-pure-baseline |
| Tamano del repo | 1,6 GB |

## Arquitectura y entrenamiento

El modelo base es un GatedDeltaNet de 340M de parámetros, una arquitectura de atención lineal con compuertas delta que mantiene un estado recurrente y evita el coste cuadrático de la atención estándar. Sobre esa base, este artefacto aplica poda no estructurada mediante el código oficial de ELSA con la proyección por defecto (`--admm_comparison_group=layer`). Se emplean los hiperparámetros que ELSA fijó para HGRN-1.3B al 80%: lr 2e-4, lambda 1e-2, Adam con beta2 0.95, 4.096 pasos ADMM con paso z cada 32 pasos, batch 8 (1 x 8 de acumulación), bf16, 32.768 secuencias de C4 de 2.048 tokens y semilla 0. El proceso completo requirió 5,4 horas en una A100 de 40 GB.

La poda es no estructurada y se aplica con un umbral de magnitud por capa, de modo que las filas quedan desbalanceadas: la fila más densa tiene de media 2,58 veces los nonzeros de la fila media, y en la peor capa la ratio llega a 4,37x. El dato se verificó sobre las 240 capas del modelo. Los ceros se almacenan físicamente en los pesos, por lo que no hay ahorro de memoria en el fichero safetensors pese a la dispersión declarada. Las embeddings y la lm_head quedan intactas. No se documenta ningún proceso de RLHF, DPO ni ajuste fino posterior a la poda.

## Capacidades

- Generación de texto autoregresiva sobre la arquitectura GatedDeltaNet del modelo base.
- Razonamiento y respuesta a preguntas de opción múltiple, aunque con degradación severa frente al modelo denso (ver benchmarks).
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingües: no disponibles; la model card no declara idiomas.
- No se documenta modo thinking, visión ni audio.
- El modelo requiere la librería `flash-linear-attention` y `trust_remote_code=True` para cargarse con Transformers.

## Casos de uso

- Baseline de investigación en poda: sirve para comparar la degradación de ELSA no estructurada frente a métodos row-wise (EHWS, ELSA row-wise) sobre la misma base de 340M; es su propósito declarado en la model card.
- Estudio de sensibilidad a la dispersión: permite analizar cómo afecta el desbalanceo de filas (hasta 4,37x en la peor capa) a la perplejidad en WikiText-2 y C4.
- Evaluación de pipelines de pruning: útil para validar el código de ELSA y los scripts de evaluación de EHWS en un modelo pequeño y rápido de ejecutar.
- Reproducibilidad de experimentos: con semilla 0 y configuración documentada, permite repetir el run en una A100 40GB en aproximadamente 5,4 horas.
- Investigación sobre atención lineal: al conservar la arquitectura GatedDeltaNet, sirve para estudiar el comportamiento de modelos de estado recurrente bajo compresión agresiva de pesos.
- Docencia y divulgación: ejemplo didáctico de poda no estructurada con ADMM y de sus límites prácticos (ceros almacenados, sin ganancia real de memoria).
- No es adecuado para atención al cliente, generación de código en producción, agentes ni ninguna tarea que requiera fiabilidad, dado su nivel de degradación.

## Benchmarks y rendimiento

Perplejidad (código de evaluación de ELSA, fp16, semilla 0):

| Modelo | WikiText-2 | C4 |
|---|---|---|
| Denso (base) | 16,42 | 19,94 |
| EHWS row-wise 80% | 36,54 | 32,09 |
| ELSA row-wise 80% | 47,47 | 38,31 |
| Este modelo (ELSA unstructured 80%) | 45,95 | 38,18 |

Re-evaluación con el pipeline de EHWS sobre los mismos pesos: WikiText-2 45,94 y C4 38,15.

Accuracy zero-shot (lm-evaluation-harness, 0-shot):

| Tarea | Denso | Este modelo |
|---|---|---|
| arc_challenge | 0,2645 | 0,1860 |
| arc_easy | 0,6023 | 0,4045 |
| boolq | 0,5985 | 0,6220 |
| hellaswag | 0,3461 | 0,2815 |
| openbookqa | 0,2300 | 0,1260 |
| rte | 0,5162 | 0,5271 |
| winogrande | 0,5036 | 0,4838 |
| media | 0,4373 | 0,3758 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 1,6 GB en safetensors; en bf16/fp16 la inferencia requiere aproximadamente 1,6-2 GB de VRAM más overhead de activaciones y del estado recurrente.
- GPU recomendadas: el run de poda se ejecutó en una A100 40GB, pero la inferencia cabe holgadamente en GPUs consumer.
- Cabe en GPUs consumer: sí, en cualquier GPU con 4 GB o más de VRAM (RTX 3050, RTX 4060, RTX 4090, etc.).
- Opciones de despliegue: Transformers con `trust_remote_code=True` y `flash-linear-attention` instalado. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; al no haber pesos GGUF, llama.cpp y Ollama no son opciones directas.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Dispersión | WikiText-2 | C4 | Media zero-shot | Licencia |
|---|---|---|---|---|---|---|
| Este modelo (ELSA unstructured 80%) | 399,5M | 80% no estructurada | 45,95 | 38,18 | 0,3758 | no disponible |
| GatedDeltaNet-340M-semi-structured-EHWS-80pct | ~340M | 80% semi-estructurada | 36,54 | 32,09 | no disponible | no disponible |
| GatedDeltaNet-340M-semi-structured-ELSA-80pct | ~340M | 80% semi-estructurada | 47,47 | 38,31 | no disponible | no disponible |
| m-a-p/340M-20B-GatedDeltaNet-pure-baseline (denso) | ~340M | 0% | 16,42 | 19,94 | 0,4373 | no disponible |

## Limitaciones y advertencias

- Degradación severa: la perplejidad en WikiText-2 casi se triplica (16,42 a 45,95) y la media zero-shot cae de 0,4373 a 0,3758; openbookqa baja de 0,2300 a 0,1260.
- Los ceros se almacenan en los pesos: no hay ahorro de memoria ni de cómputo real en el fichero safetensors pese al 80% de dispersión declarado.
- Filas desbalanceadas: la fila más densa tiene 2,58x los nonzeros de la media y hasta 4,37x en la peor capa, lo que complica cualquier despliegue con kernels dispersos.
- Licencia no disponible: no se puede confirmar el uso comercial; el modelo base tampoco declara licencia en la información proporcionada.
- Idiomas no declarados: no hay garantía de comportamiento multilingüe.
- Longitud de contexto no documentada: no se puede planificar su uso en secuencias largas sin verificar el modelo base.
- Requiere `flash-linear-attention` y `trust_remote_code=True`, lo que añade dependencias y superficie de riesgo en producción.
- Riesgo de alucinación: no evaluado en la model card; la degradación de accuracy sugiere mayor propensión a respuestas incorrectas.
- Sesgos: no documentados.
- Artefacto de investigación con 12 descargas y 0 likes: sin mantenimiento ni soporte comunitario.
- No apto para producción: es un baseline experimental, no un modelo afinado para tareas reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikimyaii/GatedDeltaNet-340M-unstructured-ELSA-80pct
- Modelo base: https://huggingface.co/m-a-p/340M-20B-GatedDeltaNet-pure-baseline
- Paper de ELSA: https://arxiv.org/abs/2510.01650
- Repositorio EHWS: https://github.com/KimiaGholami/EHWS/tree/main/semi-structured
- Variante EHWS row-wise: https://huggingface.co/ikimyaii/GatedDeltaNet-340M-semi-structured-EHWS-80pct
- Variante ELSA row-wise: https://huggingface.co/ikimyaii/GatedDeltaNet-340M-semi-structured-ELSA-80pct
