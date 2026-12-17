# elrashid/sae-gemma-3-4b-it-topk-l17

## Resumen

`elrashid/sae-gemma-3-4b-it-topk-l17` es un sparse autoencoder (SAE) entrenado sobre la capa 17 del modelo `google/gemma-3-4b-it`. Lo publica el usuario `elrashid` en Hugging Face como artefacto de interpretabilidad mecanística y seguridad de IA, no como un modelo generativo: su función es descomponer las activaciones del modelo base en características dispersas y monitorizables.

El SAE emplea una arquitectura top-k, un diseño habitual en interpretabilidad que fuerza un número fijo de características activas por token y evita el colapso de características típico de los SAE con pérdida L1. Se entrenó sobre el dataset `monology/pile-uncopyrighted`, según los metadatos de la model card.

Su relevancia es acotada pero específica: permite a investigadores inspeccionar representaciones internas de Gemma 3 4B IT (un modelo de 4.000 millones de parámetros con ventana de contexto amplia) y auditar comportamientos antes de desplegarlo. El acceso está restringido mediante un acuerdo de uso para investigación y el repositorio ocupa 0,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse autoencoder top-k sobre activaciones de la capa 17 de Gemma 3 4B IT |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | research-use-access-agreement (acceso restringido) |
| Formato de pesos | PyTorch (librería `pytorch`), tamaño del repo 0,8 GB |
| Modelo base | google/gemma-3-4b-it |
| Capa objetivo | 17 |
| Dataset de entrenamiento | monology/pile-uncopyrighted |
| DOI | 10.57967/hf/9444 |

## Arquitectura y entrenamiento

El artefacto es un SAE top-k entrenado sobre las activaciones de la capa 17 del transformer `google/gemma-3-4b-it`. La familia Gemma 3 de Google emplea una arquitectura transformer decoder-only con atención de ventana deslizante y atención global intercaladas; el SAE actúa como un diccionario aprendido que mapea el vector de activación de cada token en una representación dispersa con un número fijo `k` de características activas. Este diseño (top-k) se usa en interpretabilidad para evitar el colapso de características y obtener reconstrucciones más limpias que las variantes con penalización L1.

El entrenamiento se realizó sobre el dataset `monology/pile-uncopyrighted`, una versión filtrada del Pile sin material con derechos de autor. Los metadatos no indican el número de tokens de entrenamiento, el tamaño del diccionario (número de características), el valor de `k`, la función de pérdida exacta ni si hubo ajuste fino posterior. Tampoco se documentan métricas de reconstrucción (varianza explicada, L0, pérdida de reconstrucción) que son habituales en la literatura de SAE.

## Capacidades

- Extracción de características dispersas a partir de las activaciones de la capa 17 de Gemma 3 4B IT.
- Reconstrucción aproximada de activaciones del modelo base a partir de la representación dispersa.
- Análisis de interpretabilidad: identificación de características asociadas a conceptos, tokens o comportamientos concretos.
- Soporte para estudios de seguridad de IA (detección de rasgos asociados a toxicidad, sesgo o contenido sensible), siempre que el investigador entrene clasificadores o anotaciones sobre las características.
- No es un modelo generativo: no produce texto, código ni respuestas.
- No soporta tool calling, agentes ni razonamiento multi-paso por sí mismo.
- Capacidades multilingües: no disponibles (dependen del corpus y del modelo base sobre el que se entrenó).
- No dispone de modo de pensamiento, visión ni audio.

## Casos de uso

- Auditoría de representaciones internas de Gemma 3 4B IT: investigadores que quieran inspeccionar qué características se activan ante prompts sensibles (por ejemplo, contenido médico, legal o político) pueden usar el SAE para localizar direcciones interpretables en la capa 17 y correlacionarlas con la salida del modelo.
- Detección de rasgos de toxicidad o sesgo: entrenando clasificadores lineales sobre las características dispersas extraídas por el SAE, es posible construir sondas que identifiquen activaciones asociadas a estereotipos o lenguaje ofensivo antes de que el modelo genere la respuesta.
- Investigación en seguridad de IA y alineamiento: el SAE sirve como herramienta para estudiar cómo se representan conceptos abstractos en modelos de 4.000 millones de parámetros y para comparar con SAE entrenados en otras capas o modelos.
- Análisis de mecanismos de edición y steering: las características identificadas pueden usarse para construir vectores de dirección que permitan modular el comportamiento del modelo base (por ejemplo, suprimir una característica asociada a un concepto concreto) en experimentos controlados.
- Reproducibilidad de estudios de interpretabilidad: al publicar el SAE con DOI y modelo base identificado, otros grupos pueden reproducir análisis sobre la capa 17 de Gemma 3 4B IT sin reentrenar el diccionario.
- Educación y formación en interpretabilidad mecanística: el artefacto es útil como ejemplo práctico de SAE top-k aplicado a un modelo abierto de tamaño medio, adecuado para cursos y talleres.
- Comparación entre capas y modelos: combinado con SAE equivalentes en otras capas del mismo modelo o en modelos de tamaño similar, permite estudiar cómo cambia la estructura de características a lo largo de la profundidad de la red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

No hay métricas de reconstrucción (varianza explicada, L0 medio, pérdida de reconstrucción), ni comparaciones con SAE de referencia, ni evaluaciones de interpretabilidad (por ejemplo, puntuaciones de autoexplicación o de detección de características).

## Requisitos de hardware

- El repositorio ocupa 0,8 GB, lo que sugiere un diccionario de tamaño moderado; la VRAM necesaria para cargar el SAE es del orden de 1-2 GB, aunque no se especifica.
- Para usar el SAE es necesario ejecutar también el modelo base `google/gemma-3-4b-it` para obtener las activaciones de la capa 17. Ese modelo, en precisión bf16, requiere aproximadamente 8-9 GB de VRAM; en cuantización de 4 bits, unos 3-4 GB.
- GPU recomendadas: cualquier GPU con al menos 12 GB de VRAM para el modelo base en bf16 (RTX 3060 12 GB, RTX 4070, RTX 4090, A10, L4); para cuantización 4 bits, una RTX 3060 6 GB o similar puede ser suficiente.
- En consumer GPU: sí, cabe en RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090 ejecutando el modelo base en bf16; en GPUs de 8 GB es necesario cuantizar.
- Opciones de despliegue: el SAE se carga con PyTorch; el modelo base puede servirse con vLLM, TGI, llama.cpp u Ollama, aunque para extraer activaciones de una capa concreta conviene usar PyTorch/Transformers con hooks.
- Latencia y throughput: no disponibles. La inferencia del SAE es rápida (una pasada lineal sobre las activaciones), pero el coste dominante es la ejecución del modelo base.

## Comparativa con modelos similares

No se dispone de información sobre otros SAE comparables en la información proporcionada. Como referencia estructural, los SAE top-k publicados por laboratorios como Anthropic, OpenAI o Google DeepMind sobre modelos de tamaño similar (por ejemplo, GPT-2 small, Gemma 2 2B o Llama 3 8B) siguen el mismo paradigma, pero no se han encontrado datos concretos en la búsqueda para comparar parámetros, contexto, rendimiento, licencia y disponibilidad.

| Modelo | Base | Capa | Licencia | Disponibilidad |
|---|---|---|---|---|
| elrashid/sae-gemma-3-4b-it-topk-l17 | Gemma 3 4B IT | 17 | research-use-access-agreement | Gated en Hugging Face |
| SAE comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un SAE, no un modelo generativo: no debe usarse para producir texto, código ni respuestas.
- El acceso está restringido (gated) y sujeto a un acuerdo de uso para investigación; el uso comercial no está permitido sin autorización explícita.
- La licencia `research-use-access-agreement` es más restrictiva que las licencias abiertas habituales (Apache 2.0, MIT) y debe revisarse antes de cualquier publicación derivada.
- No se documentan métricas de calidad del SAE (varianza explicada, L0, pérdida de reconstrucción, número de características muertas), por lo que no es posible evaluar su fidelidad sin reproducir el entrenamiento.
- El SAE solo cubre la capa 17 del modelo base; no captura representaciones de otras capas ni del modelo completo.
- El dataset de entrenamiento (`monology/pile-uncopyrighted`) condiciona los conceptos representados; características asociadas a dominios ausentes del corpus pueden estar mal formadas.
- No se especifican los idiomas cubiertos; el comportamiento multilingüe del SAE depende del modelo base y del corpus, y no está garantizado.
- Riesgo de alucinación: no aplica directamente al SAE, pero sí al modelo base cuando se usa junto a él; las características extraídas pueden reflejar sesgos del modelo base.
- La fecha de creación (2026-07-02) y la fecha de actualización (2026-11-25) indican que el artefacto es reciente y puede no haber sido validado por terceros.
- No se han publicado resultados de benchmarks ni evaluaciones de interpretabilidad en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/elrashid/sae-gemma-3-4b-it-topk-l17
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/monology/pile-uncopyrighted
- DOI: https://doi.org/10.57967/hf/9444
