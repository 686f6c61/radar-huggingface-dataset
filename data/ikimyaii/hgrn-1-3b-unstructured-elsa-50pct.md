# ikimyaii/HGRN-1.3B-unstructured-ELSA-50pct

## Resumen

HGRN-1.3B-unstructured-ELSA-50pct es una variante podada del modelo base fla-hub/hgrn-1.3B-100B, desarrollada por el usuario ikimyaii. Aplica una poda no estructurada del 50% mediante el metodo ELSA (paper arXiv:2510.01650), un procedimiento basado en ADMM que busca umbrales de magnitud por capa y conserva los pesos con los valores mas altos. El resultado es un modelo de 1.364.396.032 parametros con una esparsidad medida del 50,00%, pensado como baseline para la investigacion en compresion de modelos y en metodos de poda semi-estructurada (EHWS).

El modelo conserva la arquitectura HGRN (Hierarchically Gated Recurrent Network) del modelo original, una red recurrente con puertas jerarquicas que combina elementos de RNN y de atencion lineal. Al tratarse de una poda no estructurada, los ceros se almacenan fisicamente en los pesos y las filas no quedan balanceadas: la fila mas densa tiene de media 1,59 veces mas valores no nulos que la media, con un maximo de 1,98 veces en la peor capa. Embeddings y lm_head no se podan.

Su relevancia es fundamentalmente experimental: sirve como punto de comparacion para evaluar tecnicas de poda (ELSA frente a EHWS) sobre un mismo modelo base, y demuestra el coste en calidad de perplexity y en tareas zero-shot al aplicar una esparsidad del 50% no estructurada. No esta pensado como modelo de produccion, sino como artefacto de investigacion reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HGRN (Hierarchically Gated Recurrent Network) |
| Parametros totales | 1.364.396.032 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16/fp16; ceros almacenados en los pesos) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es fla-hub/hgrn-1.3B-100B, un HGRN de aproximadamente 1.300 millones de parametros entrenado sobre 100.000 millones de tokens. HGRN es una arquitectura recurrente con puertas jerarquicas que sustituye la atencion cuadratica por una recurrencia lineal, lo que reduce el coste computacional en secuencias largas. Sobre este modelo se aplico el codigo oficial de ELSA con la proyeccion por defecto (`--admm_comparison_group=layer`) y los ajustes recomendados para HGRN-1.3B al 80%.

El entrenamiento de poda consistio en 4.096 pasos ADMM con un paso z cada 32 pasos, learning rate 2e-4, lambda 1e-2, Adam con beta2 0.95, batch de 8 con acumulacion de 1x8, precision bf16 y 32.768 secuencias de C4 de 2.048 tokens cada una, semilla 0. La ejecucion completo en 5,3 horas sobre una unica A100 de 40 GB. La esparsidad resultante es no estructurada: cada capa usa un unico umbral de magnitud, de modo que las filas acaban con distinto numero de valores no nulos. Los embeddings y la lm_head se mantienen densos y los ceros se almacenan en los pesos, por lo que el ahorro de memoria no es directo sin un formato de almacenamiento disperso.

## Capacidades

- Generacion de texto autoregresiva en el estilo del modelo base HGRN-1.3B-100B.
- Razonamiento basico y respuesta a preguntas de conocimiento general (evaluado en ARC, BoolQ, HellaSwag, OpenBookQA, RTE y WinoGrande).
- Modelado de lenguaje y calculo de perplexity sobre WikiText-2 y C4.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; la evaluacion se limita a tareas en ingles.
- Capacidad especial: no dispone de modo thinking, vision ni audio. Su unica particularidad es la esparsidad no estructurada del 50%.

## Casos de uso

- Baseline de investigacion en poda: sirve para comparar tecnicas de compresion (ELSA, EHWS u otras) sobre el mismo modelo base HGRN-1.3B-100B, midiendo perplexity y precision zero-shot con protocolos reproducibles.
- Estudio de esparsidad no estructurada frente a semi-estructurada: permite analizar el impacto del desbalanceo de filas (hasta 1,98x en la peor capa) en el rendimiento del modelo.
- Evaluacion de pipelines de inferencia con pesos dispersos: util para probar kernels o librerias que explotan ceros almacenados en los pesos y medir ganancias reales de velocidad y memoria.
- Reproduccion de experimentos de compresion: el autor documenta hiperparametros, semilla y coste computacional (5,3 horas en A100 40GB), lo que facilita replicar el resultado y validar metodologias.
- Analisis de degradacion de calidad: el modelo permite cuantificar la caida de precision zero-shot (de 0,4376 a 0,4148 de media) al aplicar el 50% de esparsidad, informacion util para decidir umbrales de compresion en produccion.
- Docencia y formacion en eficiencia de modelos: como ejemplo practico de poda con ADMM y de evaluacion con lm-evaluation-harness sobre un modelo recurrente de 1.300 millones de parametros.

## Benchmarks y rendimiento

Perplexity (fp16, codigo de evaluacion de ELSA, una ejecucion con semilla 0):

| Modelo | WikiText-2 | C4 |
|---|---|---|
| Denso (base) | 11,81 | 16,09 |
| EHWS row-wise 50% | 17,48 | 16,92 |
| ELSA row-wise 50% | 19,97 | 19,72 |
| Este modelo (ELSA unstructured 50%) | 19,58 | 19,59 |

Reevaluacion con el pipeline de EHWS sobre los mismos pesos:

| Metrica | WikiText-2 | C4 |
|---|---|---|
| Este modelo | 19,60 | 19,63 |

Precision zero-shot (lm-evaluation-harness, 0-shot):

| Tarea | Denso | Este modelo |
|---|---|---|
| arc_challenge | 0,2432 | 0,2201 |
| arc_easy | 0,5644 | 0,4924 |
| boolq | 0,5758 | 0,5801 |
| hellaswag | 0,3828 | 0,3660 |
| openbookqa | 0,2300 | 0,2040 |
| rte | 0,5379 | 0,5343 |
| winogrande | 0,5288 | 0,5067 |
| media | 0,4376 | 0,4148 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 5,5 GB en safetensors, coherente con pesos en bf16/fp16 de 1.364 millones de parametros. Al no aprovecharse la esparsidad sin kernels especificos, la memoria requerida es similar a la del modelo denso.
- GPU recomendadas: A100 40GB (usada para el entrenamiento de poda), H100, o cualquier GPU con al menos 8-12 GB de VRAM para inferencia en fp16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas (RTX 3060 12GB, RTX 4070, RTX 4090) en fp16; con cuantizacion a 8 bits o 4 bits cabria en GPUs de 6-8 GB, aunque no se han publicado pesos cuantizados.
- Opciones de despliegue: requiere `flash-linear-attention` instalado y `trust_remote_code=True` en transformers. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor solo reporta el coste de la poda (5,3 horas en una A100 40GB), no metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WikiText-2 | C4 | Media zero-shot | Licencia |
|---|---|---|---|---|---|---|
| Este modelo (ELSA unstructured 50%) | 1.364 M | no disponible | 19,58 | 19,59 | 0,4148 | no disponible |
| HGRN-1.3B-semi-structured-EHWS-50pct | ~1.364 M | no disponible | 17,48 | 16,92 | no disponible | no disponible |
| HGRN-1.3B-semi-structured-ELSA-50pct | ~1.364 M | no disponible | 19,97 | 19,72 | no disponible | no disponible |
| fla-hub/hgrn-1.3B-100B (denso) | ~1.300 M | no disponible | 11,81 | 16,09 | 0,4376 | no disponible |

La comparativa se limita a las variantes del mismo modelo base documentadas por el autor. El modelo denso mantiene la mejor perplexity y precision; entre las variantes podadas al 50%, EHWS row-wise obtiene mejor perplexity en WikiText-2 (17,48 frente a 19,58) y en C4 (16,92 frente a 19,59), mientras que la variante ELSA no estructurada supera ligeramente a la ELSA row-wise en ambas metricas.

## Limitaciones y advertencias

- Degradacion de calidad notable: la perplexity en WikiText-2 sube de 11,81 a 19,58 y la precision media zero-shot cae de 0,4376 a 0,4148 respecto al modelo denso.
- Esparsidad no estructurada con filas desbalanceadas: la fila mas densa tiene 1,59 veces mas valores no nulos que la media (hasta 1,98 veces en la peor capa), lo que complica la explotacion eficiente de la esparsidad.
- Los ceros se almacenan en los pesos, por lo que el ahorro de memoria no es automatico sin un formato disperso o kernels especificos.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. Conviene verificar la licencia del modelo base fla-hub/hgrn-1.3B-100B antes de cualquier uso en produccion.
- Idiomas soportados no documentados; la evaluacion se limita a tareas en ingles y no hay datos sobre rendimiento en castellano.
- Longitud de contexto no documentada en la informacion disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de sesgos. Al ser un modelo pequeno (1.300 millones de parametros) y podado, cabe esperar una tasa de error superior a la de modelos mayores.
- Resultados basados en una unica ejecucion con semilla 0, sin intervalos de confianza ni multiples semillas.
- Modelo orientado a investigacion, no a produccion: no hay pipeline declarado, soporte de tool calling ni integraciones de despliegue documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikimyaii/HGRN-1.3B-unstructured-ELSA-50pct
- Modelo base: https://huggingface.co/fla-hub/hgrn-1.3B-100B
- Variante EHWS row-wise: https://huggingface.co/ikimyaii/HGRN-1.3B-semi-structured-EHWS-50pct
- Variante ELSA row-wise: https://huggingface.co/ikimyaii/HGRN-1.3B-semi-structured-ELSA-50pct
- Paper de ELSA: https://arxiv.org/abs/2510.01650
- Repositorio de codigo EHWS: https://github.com/KimiaGholami/EHWS/tree/main/semi-structured
