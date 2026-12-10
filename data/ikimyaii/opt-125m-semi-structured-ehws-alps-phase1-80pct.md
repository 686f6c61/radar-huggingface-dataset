# ikimyaii/OPT-125M-semi-structured-EHWS-ALPS-phase1-80pct

## Resumen

OPT-125M-semi-structured-EHWS-ALPS-phase1-80pct es una variante podada del modelo facebook/opt-125m publicada por el usuario ikimyaii. El modelo aplica una poda semi-estructurada por filas que elimina el 80% de los pesos en las capas lineales, conservando el 20% superior de cada fila. Las embeddings de tokens (atadas con lm_head) y las embeddings posicionales permanecen densas. Los pesos se guardan en float32 con los ceros almacenados explícitamente.

El método EHWS combina una fase 1 de poda capa por capa mediante ADMM estilo ALPS, seguida de un reajuste de los pesos conservados, y una fase 2 de entrenamiento global con ADMM sobre una pérdida de entropía cruzada más destilación de conocimiento (alpha 0.5), manteniendo la esparsidad del 80%. El resultado es un checkpoint de 125.239.296 parámetros totales (aunque con esparsidad efectiva del 79,97%) orientado a investigación sobre compresión de modelos y despliegue eficiente.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de poda semi-estructurada aplicable a modelos transformer pequeños; por otro, advierte de que el modelo es un artefacto de investigación con calidad degradada respecto al denso original, licencia "other" y un único idioma soportado (inglés). No es un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (OPT, facebook/opt-125m) |
| Parametros totales | 125.239.296 (esparsidad medida del 79,97% en capas lineales podadas) |
| Parametros activos | No aplica (no es MoE); parámetros efectivos no nulos en capas lineales aproximadamente el 20% de los originales |
| Longitud de contexto | 2.048 tokens (heredada de OPT-125M; usada en el entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos publicados en float32 con ceros almacenados) |
| Idiomas soportados | Inglés (en) |
| Licencia | other |
| Formato de pesos | safetensors (repo de 0,5 GB) |

## Arquitectura y entrenamiento

La arquitectura es la de OPT-125M: un transformer decoder-only con atención multi-cabeza estándar, embeddings de tokens atadas con la cabeza de lenguaje y embeddings posicionales aprendidas. Sobre esta base se aplica una poda semi-estructurada por filas: cada fila de cada capa lineal podada conserva exactamente el mismo número de pesos no nulos (el 20% superior). Las capas LayerNorm, las embeddings de tokens y las embeddings posicionales no se podan.

El entrenamiento de EHWS consta de dos fases. La fase 1 poda cada capa de forma independiente al 80% con ADMM estilo ALPS y reajusta los pesos conservados usando 256 secuencias de C4. La fase 2 entrena el modelo completo con ADMM sobre una pérdida combinada de entropía cruzada y destilación de conocimiento (alpha 0.5), manteniendo la esparsidad del 80%. Los hiperparámetros de la fase 2 son: 128 rondas de 32 pasos, batch 8, semilla 0, learning rate 4e-4 con decaimiento lineal, lambda 3e-3, Adam con beta2 0.999, precisión fp32 en todo el proceso y 32.768 secuencias de C4 de 2.048 tokens (los mismos datos que el código de ELSA). También se entrenan LayerNorms y embeddings. El barrido de hiperparámetros reportado indica que con lambda 1e-3 (el de ELSA para OPT-125M) se obtuvieron perplejidades de 82,31 en WikiText-2 y 55,69 en C4, y con lr 6e-4 se obtuvieron 73,85 y 52,52.

## Capacidades

- Generación de texto autoregresiva en inglés, con calidad degradada respecto al modelo denso original.
- Razonamiento básico y respuesta a preguntas de opción múltiple, con caídas notables en tareas como openbookqa y arc_easy.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés.
- No dispone de modo thinking, visión ni audio.
- El modelo es un artefacto de investigación sobre poda, no un asistente conversacional afinado.

## Casos de uso

- Investigación en compresión de modelos: sirve como referencia reproducible para comparar técnicas de poda semi-estructurada (EHWS frente a ELSA) sobre un transformer pequeño, con código y resultados publicados.
- Estudio de métodos ADMM para poda: permite analizar el efecto de la fase 1 (poda por capas) frente a la fase 2 (entrenamiento global con destilación) en la perplejidad final.
- Despliegue en entornos con restricciones extremas de memoria: al tener el 80% de los pesos lineales a cero, el checkpoint puede comprimirse mucho más que el denso, útil para experimentos de inferencia en dispositivos de muy baja capacidad.
- Evaluación de la degradación por esparsidad: útil para medir cuánto cae el rendimiento en tareas de lm-evaluation-harness (arc, boolq, hellaswag, etc.) al aplicar poda por filas.
- Docencia y demostraciones: ejemplo didáctico de pipeline completo de poda, reajuste y evaluación con perplejidad en WikiText-2 y C4.
- Baseline para nuevas técnicas de poda: cualquier método nuevo puede compararse contra estas cifras (66,65 en WikiText-2 y 49,45 en C4) en las mismas condiciones de evaluación.

## Benchmarks y rendimiento

Perplejidad con el código de evaluación de ELSA (WikiText-2 y C4, fp16), una ejecución con semilla 0:

| Modelo | WikiText-2 | C4 |
|---|---|---|
| Denso (OPT-125M) | 27,61 | 26,52 |
| Este modelo (EHWS row-wise) | 66,65 | 49,45 |
| ELSA row-wise | 75,86 | 53,45 |
| ELSA unstructured (paper ELSA) | 65,30 | 47,74 |

Precisión zero-shot (lm-evaluation-harness, 0-shot):

| Tarea | Denso | Este modelo |
|---|---|---|
| arc_challenge | 0,1869 | 0,1758 |
| arc_easy | 0,4297 | 0,3561 |
| boolq | 0,5621 | 0,6165 |
| hellaswag | 0,2924 | 0,2671 |
| openbookqa | 0,1660 | 0,1220 |
| rte | 0,4910 | 0,5271 |
| winogrande | 0,5138 | 0,5004 |
| media | 0,3774 | 0,3664 |

La esparsidad medida es del 79,97% y se verifica que cada fila tiene el mismo número de no nulos en estos pesos. La cifra de ELSA unstructured procede del paper de ELSA y no fue reproducida por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 0,5 GB en float32 con ceros almacenados; al eliminar los ceros, el peso efectivo ronda los 100 MB en fp32, aproximadamente 50 MB en fp16 y 25-30 MB en cuantizaciones de 4 bits.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es más que suficiente; también cabe en GPUs de gama baja e incluso en CPU.
- Cabe holgadamente en GPU consumer; no requiere A100 ni H100.
- Opciones de despliegue: transformers (carga directa con AutoModelForCausalLM), y previsiblemente llama.cpp u Ollama si se convierte a GGUF, aunque no se documenta conversión oficial.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (EHWS 80%) | 125,2 M (80% esparso) | 2.048 | 66,65 | other | Hugging Face (20 descargas) |
| OPT-125M denso | 125,2 M | 2.048 | 27,61 | OPT-175B license (uso comercial con condiciones) | Hugging Face (oficial Meta) |
| ELSA row-wise OPT-125M 80% | 125,2 M (80% esparso) | 2.048 | 75,86 | no disponible | Hugging Face (ikimyaii) |

El modelo denso de referencia es claramente superior en perplejidad; entre las variantes podadas, EHWS row-wise mejora a ELSA row-wise en WikiText-2 y C4, pero queda por debajo de la cifra unstructured del paper de ELSA (no reproducida por el autor).

## Limitaciones y advertencias

- Calidad degradada: la perplejidad en WikiText-2 pasa de 27,61 a 66,65 y la media zero-shot cae de 0,3774 a 0,3664, con caídas fuertes en openbookqa (0,1660 a 0,1220) y arc_easy (0,4297 a 0,3561).
- Sesgos conocidos: hereda los sesgos del corpus C4 y del modelo base OPT-125M; no se documenta ninguna mitigación.
- Riesgo de alucinación: alto, propio de un modelo de 125M parámetros y agravado por la poda; no debe usarse para respuestas factuales sin verificación.
- Limitaciones de contexto e idioma: ventana de 2.048 tokens y solo inglés.
- Restricciones de licencia: la licencia es "other" y no se detallan los términos; el modelo base OPT-125M tiene su propia licencia, por lo que el uso comercial requiere revisar ambas.
- Caveat para producción: es un artefacto de investigación con 20 descargas y una sola semilla de entrenamiento; no hay garantías de estabilidad ni soporte.
- El repositorio de la model card menciona una ruta de carga ("ikimyaii/OPT-125M-semi-structured-EHWS-80pct") que no coincide exactamente con el ID del modelo; conviene verificar la ruta antes de usarla.
- Los pesos se guardan en float32 con los ceros incluidos, lo que infla el tamaño del repo (0,5 GB) respecto al peso efectivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikimyaii/OPT-125M-semi-structured-EHWS-ALPS-phase1-80pct
- Modelo base: https://huggingface.co/facebook/opt-125m
- Variante ELSA row-wise del mismo autor: https://huggingface.co/ikimyaii/OPT-125M-semi-structured-ELSA-80pct
- Código EHWS (semi-structured): https://github.com/KimiaGholami/EHWS/tree/main/semi-structured
