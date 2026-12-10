# ikimyaii/HGRN-340M-unstructured-SparseGPT-30pct

## Resumen

HGRN-340M-unstructured-SparseGPT-30pct es una variante podada del modelo base m-a-p/340M-20B-HGRN-pure-baseline, un transformer de tipo HGRN (Hierarchically Gated Recurrent Network) entrenado sobre 20.000 millones de tokens. El autor, ikimyaii, aplica poda unaria no estructurada al 30% de dispersión mediante el código oficial de SparseGPT en modo one-shot, sin reentrenamiento posterior. El resultado es un checkpoint de 341.148.672 parámetros que conserva prácticamente el rendimiento del modelo denso original.

La relevancia de esta ficha es metodológica: sirve como línea base para una familia de modelos EHWS del mismo autor y demuestra que la poda one-shot con SparseGPT traslada bien a arquitecturas recurrentes lineales como HGRN, no solo a OPT y LLaMA, que son las que soportan los drivers oficiales. El checkpoint permite evaluar el coste real de la dispersión no estructurada en perplexidad y en tareas zero-shot sin necesidad de reentrenar.

No se dispone de información sobre licencia, idiomas soportados ni pipeline de despliegue en la model card ni en los metadatos de Hugging Face. El repositorio ocupa 0,7 GB y el modelo se publicó el 10 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HGRN (Hierarchically Gated Recurrent Network), transformer recurrente lineal |
| Parametros totales | 341.148.672 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el calibrado usa secuencias de 2.048 tokens) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 en el checkpoint) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Dispersion | 30% no estructurada en capas lineales (168 capas podadas) |
| Modelo base | m-a-p/340M-20B-HGRN-pure-baseline |
| Tamano del repo | 0,7 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura HGRN del checkpoint base, una red recurrente con compuertas jerárquicas que sustituye la atención cuadrática por recurrencia lineal, lo que reduce el coste computacional en secuencias largas. El modelo base se entrenó sobre 20.000 millones de tokens según indica su nombre (340M-20B). Sobre ese checkpoint se aplicó poda unaria no estructurada al 30% con el código oficial de SparseGPT (IST-DASLab/sparsegpt, commit 147d215, variante `fasterprune`, blocksize 128, damping 0,01).

El proceso de calibración usó el loader oficial con 128 secuencias de C4 de 2.048 tokens y semilla 0. Los bloques se podan en orden, recalibrando cada uno sobre las salidas de los bloques ya podados, siguiendo la lógica de los drivers oficiales. El recorrido de capas es código nuevo del autor, ya que los drivers oficiales solo cubren OPT y LLaMA; las matemáticas de poda son las oficiales. La poda se realizó en bfloat16 y tardó 1,6 minutos en una A100 de 40 GB. Todas las capas lineales dentro de los bloques se podan; embeddings y lm_head permanecen densos. La máscara usa un umbral por bloque de 128 columnas, por lo que las filas acaban con distinto número de ceros: la fila más densa tiene de media 1,18 veces los no-ceros de la fila media, con un peor caso de 1,28 veces en la capa más desequilibrada.

## Capacidades

- Generación de texto autoregresiva con el tokenizador y vocabulario del modelo base.
- Razonamiento de sentido común y respuesta a preguntas evaluable en tareas zero-shot (ARC, BoolQ, HellaSwag, OpenBookQA, RTE, Winogrande).
- Modelado de lenguaje y cálculo de perplexidad sobre WikiText-2 y C4.
- Requiere `flash-linear-attention` instalado (`import fla`) para cargarse con `AutoModelForCausalLM.from_pretrained`.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo thinking.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación sobre poda de modelos: sirve como referencia controlada para comparar técnicas de dispersión no estructurada frente a la poda one-shot con SparseGPT en arquitecturas recurrentes lineales.
- Evaluación de arquitecturas HGRN: permite medir el impacto de la dispersión en perplexidad y tareas zero-shot sin reentrenar, aislando el efecto de la máscara.
- Línea base para modelos EHWS: el autor lo declara explícitamente como baseline de su familia EHWS, útil para cuantificar mejoras de métodos posteriores.
- Experimentos de eficiencia en inferencia: al tener el 30% de los pesos lineales a cero, permite estudiar kernels dispersos y comparar throughput frente al checkpoint denso.
- Docencia y reproducción: el pipeline es reproducible (semilla 0, C4, blocksize 128, damping 0,01) y el coste de poda es de 1,6 minutos en A100, lo que facilita replicar el experimento en cursos o talleres.
- Estudio de desequilibrio de filas: la métrica de densidad por fila (1,18x de media, 1,28x en el peor caso) permite analizar cómo afecta el umbral por bloque a la distribución de no-ceros y a la calidad final.

## Benchmarks y rendimiento

Perplexidad con el protocolo de evaluación de ELSA (conjuntos de test WikiText-2 y C4, fp16):

| Modelo | WikiText-2 | C4 |
|---|---|---|
| Denso (base) | 21,96 | 21,94 |
| Este modelo (30% sparsity) | 22,61 | 22,37 |

Precisión zero-shot con lm-evaluation-harness:

| Tarea | Denso | Este modelo |
|---|---|---|
| arc_challenge | 0,2628 | 0,2679 |
| arc_easy | 0,6153 | 0,6111 |
| boolq | 0,6028 | 0,6067 |
| hellaswag | 0,3423 | 0,3378 |
| openbookqa | 0,2380 | 0,2300 |
| rte | 0,5126 | 0,5379 |
| winogrande | 0,5059 | 0,5083 |
| Media | 0,4400 | 0,4428 |

La dispersión medida sobre estos pesos es exactamente 0,3000 en las capas podadas.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 0,7 GB de pesos, más activaciones y caché; cabe holgadamente en cualquier GPU consumer con 8 GB o más.
- GPU recomendadas: A100 40 GB (usada para la poda), H100, RTX 4090, RTX 3090; cualquier GPU con soporte bfloat16.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y similares.
- Opciones de despliegue: `AutoModelForCausalLM.from_pretrained` con `flash-linear-attention` instalado; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La poda no estructurada no garantiza aceleración sin kernels específicos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Sparsity | Perplexidad WikiText-2 | Licencia |
|---|---|---|---|---|---|
| Este modelo | 341M | no disponible | 30% no estructurada | 22,61 | no disponible |
| m-a-p/340M-20B-HGRN-pure-baseline (denso) | 340M | no disponible | 0% | 21,96 | no disponible |
| SparseGPT sobre OPT/LLaMA (referencia metodológica) | variable | no disponible | variable | no disponible | según modelo base |

La comparación directa más relevante es contra su propio modelo base denso, ya que no se han identificado otros checkpoints HGRN podados publicados con los que contrastar.

## Limitaciones y advertencias

- El modelo es un artefacto de investigación sobre poda; no está pensado para uso en producción sin validación adicional.
- Licencia no disponible: no se puede confirmar el uso comercial permitido.
- Idiomas soportados no documentados; se desconoce la cobertura multilingüe.
- Longitud de contexto no documentada; el calibrado usó secuencias de 2.048 tokens, lo que sugiere ese orden de magnitud pero no lo confirma.
- La poda no estructurada no produce aceleración directa en hardware estándar sin kernels dispersos; el checkpoint puede ser más lento que el denso en GPUs convencionales.
- Riesgo de alucinación inherente a un modelo de 340M parámetros; no se han publicado evaluaciones de seguridad ni de sesgos.
- Requiere `flash-linear-attention` para cargarse; sin esa dependencia la carga falla.
- El desequilibrio de filas (hasta 1,28x en la capa más desbalanceada) puede introducir heterogeneidad en el comportamiento por capa.
- Solo 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikimyaii/HGRN-340M-unstructured-SparseGPT-30pct
- Modelo base: https://huggingface.co/m-a-p/340M-20B-HGRN-pure-baseline
- Código oficial de SparseGPT: https://github.com/IST-DASLab/sparsegpt (commit 147d215)
- flash-linear-attention: no disponible enlace directo en la información proporcionada
