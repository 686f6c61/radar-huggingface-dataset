# janlu89/ncm-12gb

## Resumen

ncm-12gb es un conjunto de checkpoints de investigación de Next-Concept Models (NCM), una familia de modelos generativos que producen texto de forma jerárquica, de grueso a fino. Un tokenizador VQ-VAE codifica una historia completa en una jerarquía de 12 niveles de códigos discretos y un generador predice esa jerarquía nivel a nivel. El autor es Gianluca Meola (usuario janlu89) y el trabajo se documenta en el repositorio de código "Training a Next-Concept Model on a single 12 GB GPU".

El objetivo del proyecto es demostrar que un NCM puede entrenarse en una única GPU de 12 GB, con presupuestos de entrenamiento muy inferiores a los del artículo original. Los checkpoints incluyen tokenizadores de 36,4 M de parámetros y generadores de 88,6 M de parámetros, entrenados sobre TinyStories, SimpleStories y Cosmopedia. La versión 0.3 añade un tokenizador entrenado sobre un dataset mixto y tres generadores estándar de 12 capas entrenados durante 5.529.600 textos.

Es relevante ahora por su valor metodológico: documenta de forma reproducible el efecto del tokenizador, las arquitecturas con capas compartidas en bucle (looped transformer) y el crecimiento progresivo de profundidad, con resultados de perplejidad generativa publicados para cada variante. No son modelos de producción, sino checkpoints de estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Next-Concept Model: tokenizador VQ-VAE jerárquico de 12 niveles + generador transformer (12 capas estándar o looped con bloque de 4 capas compartido) |
| Parametros totales | Tokenizador: 36,4 M; generador: 88,6 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | No disponible (repo de 4,6 GB con carpetas de checkpoints) |

## Arquitectura y entrenamiento

El modelo separa la generación en dos piezas. El tokenizador es un VQ-VAE que comprime una historia completa en una jerarquía de 12 niveles de códigos discretos; los codebooks se inicializan a partir de los datos y los códigos muertos se reinician durante los primeros 1.200 pasos. El generador predice la jerarquía nivel a nivel, con corrupción constante de 0,5, FlexAttention y tasa de aprendizaje 1e-3.

Las variantes v0.2 exploran generadores con bucle: 4 capas, un bloque de 4 capas aplicado con pesos compartidos y 4 capas finales, lo que da 16 capas aplicadas (88,6 M de parámetros). Algunas variantes crecen en profundidad durante el entrenamiento (de 12 a 16 capas en el paso 1.600, o de 12 a 16 y luego a 20 en los pasos 1.067 y 2.133). La v0.3 entrena un tokenizador sobre un dataset mixto (TinyStories, SimpleStories y Cosmopedia, piezas de hasta 128 tokens) con 480.000 pasos × 256 = 122,88 M de piezas, y tres generadores estándar de 12 capas durante 43.200 pasos × 128 = 5.529.600 textos, con una única semilla (42). No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto en inglés, orientada a historias cortas de estilo TinyStories.
- Generación jerárquica de grueso a fino mediante códigos discretos VQ-VAE.
- Predicción nivel a nivel de la jerarquía de códigos del tokenizador.
- Entrenamiento y evaluación reproducibles con tokenizadores propios y oficiales.
- Variantes con profundidad creciente durante el entrenamiento (12 → 16 → 20 capas aplicadas).
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Investigación sobre tokenización jerárquica: usar los checkpoints para reproducir los experimentos de la v0.3 y comparar el efecto del tokenizador (oficial frente a mixto) sobre la perplejidad generativa.
- Estudio de arquitecturas con pesos compartidos: evaluar los generadores looped (16 y 20 capas aplicadas) frente al generador estándar de 12 capas con el mismo presupuesto de 409.600 historias.
- Análisis de crecimiento de profundidad: comparar las variantes que crecen de 12 a 16 capas en el paso 1.600 con las entrenadas desde cero, usando las perplejidades publicadas (24,25–24,78 frente a 25,00–25,20).
- Reproducción en hardware modesto: entrenar o afinar variantes en una única GPU de 12 GB, que es el presupuesto declarado del estudio.
- Generación de historias sintéticas de estilo TinyStories para aumentar datasets de entrenamiento de modelos pequeños.
- Validación de métricas: usar los resultados de perplejidad generativa (por ejemplo, 20,59 frente a 18,66 en la variante bridge) como referencia para comprobar implementaciones propias.

## Benchmarks y rendimiento

| Modelo / variante | Presupuesto | Perplejidad generativa |
|---|---|---|
| Tokenizador 38.400 pasos (generador de 51.200 historias) | — | 91,46 |
| Tokenizador 2.400 pasos (media de 2 semillas) | — | 108,17 |
| Generador estándar sobre tokenizador propio 2.400 pasos | 409.600 historias | 42,76 |
| Generador estándar sobre tokenizador oficial | 409.600 historias | 26,04 |
| Looped 16 capas desde cero (semilla 42 / 43) | 409.600 historias | 25,20 / 25,00 |
| Looped crecido 12 → 16 en paso 1.600 (semilla 42 / 43) | 409.600 historias | 24,78 / 24,25 |
| Looped crecido 12 → 16 → 20 (semilla 42 / 43) | 409.600 historias | 24,53 / 23,81 |
| Generador v0.1 de 12 capas sobre tokenizador oficial (semilla 42) | 409.600 historias | 26,04 |
| Generador bridge v0.3 sobre texto TinyStories | 5.529.600 textos | 20,59 |
| Generador v0.3 sobre tokenizador oficial | 5.529.600 textos | 18,66 |
| Generador v0.3 entrenado sobre el mix | 5.529.600 textos | 184,54 (9,85× el texto mixto real) |

## Requisitos de hardware

- Presupuesto declarado de entrenamiento: una única GPU de 12 GB.
- Tamaño del repositorio: 4,6 GB, con todos los checkpoints incluidos.
- VRAM de inferencia estimada: no disponible de forma explícita; con 88,6 M de parámetros por generador, cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no disponibles; el estudio se diseñó para 12 GB, por lo que cualquier GPU de consumo con al menos 12 GB es suficiente para entrenar.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el uso previsto es mediante el repositorio de código.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ncm-12gb (tokenizador + generador) | 36,4 M + 88,6 M | No disponible | MIT | Hugging Face y GitHub |
| TinyStories (modelos de referencia) | No disponible | No disponible | No disponible | No disponible |
| Modelos NCM originales del artículo | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Son checkpoints de investigación con presupuestos muy inferiores a los del artículo original; no son modelos de producción.
- Solo inglés.
- El generador entrenado sobre el dataset mixto puntúa 184,54 (9,85 veces el texto mixto real) y no cumple la guarda de entropía del estudio: el 37 % de sus muestras terminan antes de tiempo. El autor lo incluye para poder verificar los números, no como modelo usable.
- La comparación del tokenizador bridge se basa en una única semilla de entrenamiento y un único tokenizador; entre las dos ejecuciones cambian a la vez los datos de entrenamiento del tokenizador, su BPE y su exposición a TinyStories.
- El tokenizador oficial citado es la release de octubre de 2026; los autores lo reemplazaron el 23 de noviembre de 2026 y nada del repositorio se entrenó ni evaluó con la versión nueva.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Licencia MIT: permite uso comercial, pero el estado experimental de los pesos desaconseja su uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/janlu89/ncm-12gb
- Repositorio de código: https://github.com/janlu89/ncm-12gb
- CHANGELOG: https://github.com/janlu89/ncm-12gb/blob/main/CHANGELOG.md
- Artículo NCM: https://arxiv.org/abs/2610.14162
- Artículos adicionales citados: https://arxiv.org/abs/2504.09184 y https://arxiv.org/abs/2609.19107
- DOI v0.3: 10.5281/zenodo.24749412
- DOI v0.2: 10.5281/zenodo.24478988
- DOI v0.1: 10.5281/zenodo.24408541
- Checkpoints oficiales de TinyStories: hazyresearch/ncm-checkpoints (revisión d342ce8aaea58830eef3b8ad473664673e41f692)
- Datasets: roneneldan/TinyStories, SimpleStories/SimpleStories, HuggingFaceTB/cosmopedia
