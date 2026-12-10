# ikimyaii/HGRN-1.3B-semi-structured-ELSA-50pct

## Resumen

HGRN-1.3B-semi-structured-ELSA-50pct es una variante podada del modelo base fla-hub/hgrn-1.3B-100B, desarrollada por el usuario ikimyaii como referencia (baseline) para su propio método de poda denominado EHWS. La poda se ha realizado con el código oficial de ELSA (paper arXiv:2510.01650) aplicando una proyección fila a fila que deja exactamente el 50% de los pesos no nulos en cada fila de cada capa lineal podada, manteniendo los embeddings y la lm_head sin tocar.

El modelo conserva la arquitectura original HGRN (Hierarchically Gated Recurrent Network, una familia de redes recurrentes lineales con puertas jerárquicas implementada en la librería flash-linear-attention), con 1.364.396.032 parámetros totales según los safetensors del repositorio. Los ceros se almacenan físicamente en los pesos, por lo que el ahorro de memoria no es inmediato sin un motor que explote la dispersión.

Su relevancia es fundamentalmente metodológica: sirve como punto de comparación reproducible para investigar técnicas de poda semi-estructurada sobre arquitecturas recurrentes lineales, y permite medir el coste en perplejidad y en tareas zero-shot de mantener una dispersión uniforme por filas frente a alternativas no estructuradas o al propio método EHWS del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HGRN (red recurrente lineal con puertas jerárquicas), transformer-like causal LM |
| Parametros totales | 1.364.396.032 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento de poda usó secuencias de 2.048 tokens) |
| Tipos de cuantizacion | no disponible (pesos en bf16/fp16 según safetensors; no se publican GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Dispersión | 50,00% medida, uniforme por filas en las 168 capas lineales podadas |
| Modelo base | fla-hub/hgrn-1.3B-100B |
| Tamano del repo | 5,5 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es HGRN, una red recurrente lineal con compuertas jerárquicas que sustituye la atención cuadrática por recurrencia lineal, lo que permite un coste de inferencia lineal con la longitud de secuencia. El modelo base fue entrenado con 100B tokens (según el identificador del checkpoint original) y esta variante no se reentrena desde cero: se parte de los pesos densos y se aplica un proceso de poda con ADMM.

El procedimiento de poda sigue la configuración oficial de ELSA para HGRN-1.3B: learning rate 2e-4, lambda 1e-2, beta2 de Adam 0,95, 4.096 pasos ADMM con actualización de la variable z cada 32 pasos, batch de 8 con acumulación de 8, precisión bf16, 32.768 secuencias de C4 de 2.048 tokens y semilla 0. La proyección es row-wise (`--admm_comparison_group=row`), de modo que cada fila de cada capa lineal podada conserva el mismo número de pesos no nulos (el top 50%). El entrenamiento de poda consumió 4,9 horas en una única A100 de 40 GB. No se aplican embeddings ni lm_head a la poda, y los ceros quedan almacenados en los tensores de pesos.

## Capacidades

- Generación de texto causal autoregresiva, heredada del modelo base HGRN-1.3B-100B.
- Modelado de lenguaje y evaluación de perplejidad sobre WikiText-2 y C4.
- Razonamiento básico de sentido común evaluado en tareas zero-shot (ARC, HellaSwag, OpenBookQA, Winogrande, BoolQ, RTE).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; no se documenta composición idiomática.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en poda de modelos: sirve como baseline reproducible para comparar técnicas de poda semi-estructurada (ELSA row-wise frente a EHWS row-wise o ELSA no estructurada) sobre arquitecturas recurrentes lineales, con protocolo de evaluación fijado.
- Estudio de la relación entre dispersión uniforme por filas y degradación de perplejidad: permite analizar por qué la perplejidad en WikiText-2 sube de 11,81 a 19,97 mientras que en C4 lo hace de 16,09 a 19,72, un comportamiento asimétrico útil para entender la sensibilidad al dominio.
- Benchmarking de kernels dispersos: al conservar los ceros en los pesos y una dispersión exacta del 50% por fila, es un candidato directo para validar aceleradores o kernels que exploten dispersión semi-estructurada (por ejemplo, formatos 2:4 o sparse tensor cores), comparando velocidad real frente al modelo denso.
- Evaluación de pipelines de lm-evaluation-harness sobre modelos podados: el repositorio publica resultados de 7 tareas zero-shot, lo que facilita reproducir y extender la comparación con otras variantes podadas.
- Docencia y experimentación con arquitecturas HGRN: el modelo permite cargar y ejecutar un HGRN de 1,3B con `trust_remote_code=True` y la librería flash-linear-attention en un entorno de investigación sin necesidad de entrenar desde cero.
- Análisis de robustez en tareas de comprensión lectora y sentido común: comparar la caída de accuracy (por ejemplo, ARC-Easy de 0,5644 a 0,4941) frente a la del modelo denso para estudiar qué tipos de tarea toleran mejor la poda al 50%.

## Benchmarks y rendimiento

Perplejidad (código de evaluación de ELSA, fp16, una ejecución con semilla 0):

| Modelo | WikiText-2 | C4 |
|---|---|---|
| Denso (base) | 11,81 | 16,09 |
| EHWS row-wise 50% | 17,48 | 16,92 |
| Este modelo (ELSA row-wise 50%) | 19,97 | 19,72 |
| ELSA unstructured 50% | 19,58 | 19,59 |

Reevaluación con el pipeline de EHWS sobre estos mismos pesos: WikiText-2 20,00 y C4 19,75.

Accuracy zero-shot (lm-evaluation-harness, 0-shot):

| Tarea | Denso | Este modelo |
|---|---|---|
| arc_challenge | 0,2432 | 0,2244 |
| arc_easy | 0,5644 | 0,4941 |
| boolq | 0,5758 | 0,5942 |
| hellaswag | 0,3828 | 0,3640 |
| openbookqa | 0,2300 | 0,2060 |
| rte | 0,5379 | 0,5307 |
| winogrande | 0,5288 | 0,5091 |
| media | 0,4376 | 0,4175 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 2,7 GB solo para pesos (1,36B parámetros × 2 bytes), más overhead de activaciones y caché; en la práctica, entre 4 y 6 GB para secuencias cortas.
- Al almacenar los ceros en los pesos, el tamaño en disco y en memoria no se reduce respecto a un modelo denso del mismo número de parámetros, salvo que se aplique una compresión o un motor que explote la dispersión.
- GPU recomendadas: A100 40 GB (usada para el proceso de poda), H100, y en general cualquier GPU con al menos 8 GB para inferencia en fp16.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090 y similares con 8 GB o más.
- Opciones de despliegue: el modelo requiere `trust_remote_code=True` y la librería `flash-linear-attention`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WikiText-2 | C4 | Licencia |
|---|---|---|---|---|---|
| Este modelo (ELSA row-wise 50%) | 1,36B | no disponible | 19,97 | 19,72 | no disponible |
| HGRN-1.3B-semi-structured-EHWS-50pct | 1,36B (50% disperso) | no disponible | 17,48 | 16,92 | no disponible |
| HGRN-1.3B-unstructured-ELSA-50pct | 1,36B (50% disperso) | no disponible | 19,58 | 19,59 | no disponible |
| fla-hub/hgrn-1.3B-100B (denso) | 1,36B | no disponible | 11,81 | 16,09 | no disponible |

Las tres variantes podadas comparten modelo base y protocolo de evaluación, por lo que la comparación es directa: EHWS row-wise obtiene la mejor perplejidad en ambos conjuntos, mientras que la variante no estructurada de ELSA queda ligeramente por debajo de esta en WikiText-2 y C4.

## Limitaciones y advertencias

- Degradación notable de calidad: la perplejidad en WikiText-2 pasa de 11,81 a 19,97 y la media zero-shot cae de 0,4376 a 0,4175; no es un modelo apto para producción sin validación específica.
- La poda row-wise uniforme penaliza más que la poda no estructurada en WikiText-2 (19,97 frente a 19,58), lo que sugiere un sesgo hacia la preservación de pesos por fila que no siempre es óptimo.
- Los ceros se almacenan en los pesos: no hay reducción de tamaño de archivo ni de VRAM sin un motor que explote la dispersión, y no se documenta ninguno.
- Licencia no disponible: no se puede asumir uso comercial; debe consultarse con el autor antes de cualquier despliegue.
- Idiomas soportados no documentados; el modelo base se entrenó presumiblemente sobre C4 en inglés y no hay garantía de comportamiento en castellano.
- Riesgo de alucinación y sesgos: no evaluados en la model card; al ser un modelo de 1,3B podado, se espera una fiabilidad limitada en generación abierta.
- Requiere `trust_remote_code=True` y `flash-linear-attention`, lo que añade dependencias y superficie de riesgo en entornos de producción.
- Solo una ejecución con semilla 0 en la evaluación: no se reporta varianza entre semillas.
- Longitud de contexto no documentada; el entrenamiento de poda usó 2.048 tokens, por lo que no hay evidencia de buen comportamiento más allá.
- Repositorio con 6 descargas y 0 likes: ecosistema de validación muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikimyaii/HGRN-1.3B-semi-structured-ELSA-50pct
- Modelo base: https://huggingface.co/fla-hub/hgrn-1.3B-100B
- Variante EHWS row-wise 50%: https://huggingface.co/ikimyaii/HGRN-1.3B-semi-structured-EHWS-50pct
- Variante ELSA no estructurada 50%: https://huggingface.co/ikimyaii/HGRN-1.3B-unstructured-ELSA-50pct
- Paper de ELSA: https://arxiv.org/abs/2510.01650
- Repositorio EHWS (código semi-estructurado): https://github.com/KimiaGholami/EHWS/tree/main/semi-structured
- Librería flash-linear-attention: https://github.com/fla-org/flash-linear-attention
