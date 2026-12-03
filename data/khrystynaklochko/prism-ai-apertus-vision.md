# khrystynaklochko/prism-ai-apertus-vision

## Resumen

PrismAI · Apertus Vision es un clasificador de imagenes de producto desarrollado por el equipo PrismAI (autoria de la model card atribuida a khrystynaklochko) para el catalogo de imagenes de producto de Galaxus. El modelo asigna seis etiquetas a cada imagen combinando caracteristicas extraidas por tres codificadores visuales preentrenados (SigLIP, DINOv2 y V-JEPA 2) que se proyectan al espacio de embeddings de Apertus v1.5 8B, el cual actua como backbone de lenguaje con adaptadores LoRA y es el encargado de emitir las etiquetas finales.

La arquitectura es un ensemble de cinco ejecuciones: una configuracion "Apertus-lead" en la que Apertus procesa directamente las caracteristicas visuales proyectadas, y cuatro ejecuciones de fusion que usan Apertus como backbone de lenguaje sobre distintas combinaciones de caracteristicas. La prediccion final es la media ponderada de las cinco salidas con pesos 1, 1, 2, 1 y 2. El modelo reporta un 0,894 en el leaderboard publico sobre las imagenes de desarrollo y se aplico con los mismos pesos a las 5.292 imagenes finales.

Es relevante como ejemplo de reutilizacion de un modelo de lenguaje abierto (Apertus 8B, familia suiza de modelos abiertos) como cabeza de clasificacion multimodal mediante proyeccion de features y LoRA, sin reentrenar el backbone completo. El repositorio ocupa 0,9 GB y se distribuye bajo licencia Apache 2.0, aunque su aplicacion esta acotada al dominio concreto de imagenes de producto de Galaxus.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de clasificacion multimodal: codificadores SigLIP, DINOv2 y V-JEPA 2 para features, proyeccion al espacio de embeddings de Apertus v1.5 8B y backbone de lenguaje Apertus con LoRA |
| Parametros totales | No disponible (el backbone Apertus v1.5 es de 8B; el numero total del ensemble no se especifica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la tarea es clasificacion de imagenes, no generacion de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos PyTorch (`.pt`): `runs/ff-lead-4/lead_model.pt` y `runs/ff-dev-1`, `runs/ff-dev-2`, `runs/ff-dev-3`, `runs/ff-dev-5` |

## Arquitectura y entrenamiento

El modelo no entrena un codificador visual desde cero ni ajusta por completo un modelo multimodal. En su lugar, extrae caracteristicas de tres codificadores preentrenados independientes (SigLIP, DINOv2 y V-JEPA 2), las proyecta a un espacio comun alineado con los embeddings de Apertus v1.5 8B y utiliza Apertus, con adaptadores LoRA, como modulo de decision que produce las seis etiquetas. La configuracion "Apertus-lead" corresponde a la ejecucion en la que Apertus lidera la fusion; las otras cuatro ejecuciones (`ff-dev-1`, `ff-dev-2`, `ff-dev-3`, `ff-dev-5`) son variantes de fusion con Apertus como backbone de lenguaje.

La prediccion final se obtiene promediando las salidas de las cinco ejecuciones con pesos 1, 1, 2, 1 y 2, lo que da mayor peso a dos de las ejecuciones de fusion. No se detalla en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO (poco probables en una tarea de clasificacion supervisada). Tampoco se especifican innovaciones de decodificacion o atencion.

## Capacidades

- Clasificacion de imagenes de producto en seis etiquetas por imagen.
- Fusion multimodal de caracteristicas visuales de tres codificadores distintos (SigLIP, DINOv2, V-JEPA 2).
- Uso de un backbone de lenguaje (Apertus v1.5 8B) como modulo de decision sobre features visuales proyectadas.
- Ensemble de cinco ejecuciones con ponderacion fija para la prediccion final.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni vision generativa.
- No se documentan capacidades multilingues.

## Casos de uso

- Etiquetado automatico de catalogos de producto: el modelo clasifica imagenes de producto de Galaxus en seis etiquetas, lo que permite poblar metadatos de catalogo a escala (5.292 imagenes procesadas con los mismos pesos en la evaluacion final).
- Moderacion y control de calidad de fichas de producto: al asignar etiquetas consistentes, permite detectar imagenes mal categorizadas antes de publicarlas en la tienda.
- Enriquecimiento de busqueda y filtros: las etiquetas generadas alimentan filtros facetados y busqueda por categoria en un comercio electronico.
- Deduplicacion y agrupacion de imagenes: la clasificacion permite agrupar imagenes por categoria para detectar duplicados o variantes de un mismo producto.
- Automatizacion de pipelines de ingesta: integrado como paso de clasificacion en el pipeline de incorporacion de nuevos productos, reduciendo la revision manual.
- Investigacion en fusion de features visuales: sirve como referencia reproducible de como proyectar SigLIP, DINOv2 y V-JEPA 2 al espacio de un LLM abierto con LoRA para tareas de clasificacion.
- Base para adaptacion a otros catalogos: al ser Apache 2.0 y usar pesos PyTorch, puede reutilizarse como punto de partida para clasificadores de producto en otros dominios, reentrenando las cabezas y los adaptadores.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Leaderboard publico (imagenes de desarrollo) | 0,894 |
| Imagenes finales evaluadas | 5.292 (mismos pesos) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que la tarea es clasificacion de imagenes y no generacion de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio de pesos ocupa 0,9 GB, pero el backbone Apertus v1.5 8B y los tres codificadores visuales anaden requisitos no detallados.
- GPU recomendadas: no disponible. Por el tamano del backbone (8B) y los codificadores visuales, es previsible que requiera GPU con memoria suficiente para cargar Apertus y los extractores de features, pero no se especifica.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: no se documentan (no se mencionan vLLM, llama.cpp, Ollama ni TGI); los pesos son ficheros `.pt` de PyTorch y el codigo esta en GitHub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismAI · Apertus Vision | Backbone 8B + 3 codificadores visuales (total no disponible) | No disponible | 0,894 en leaderboard interno | Apache 2.0 | Hugging Face y GitHub |
| CLIP (OpenAI) | ~150M-1B segun variante | No aplica | No comparable en este leaderboard | MIT / otras | Amplia |
| SigLIP (Google) | ~400M-1B segun variante | No aplica | No comparable en este leaderboard | Apache 2.0 | Amplia |
| DINOv2 (Meta) | ~86M-1,1B segun variante | No aplica | No comparable en este leaderboard | Apache 2.0 (mayoria de variantes) | Amplia |

No se dispone de comparaciones directas con otros clasificadores de producto en la informacion proporcionada; los modelos citados son componentes del propio ensemble o alternativas genericas de representacion visual, no equivalentes funcionales exactos.

## Limitaciones y advertencias

- El modelo esta disenado especificamente para imagenes de producto de Galaxus; su rendimiento fuera de ese dominio no esta validado.
- Solo se documentan seis etiquetas de salida; no es un clasificador general de imagenes.
- No se detallan sesgos conocidos, pero al entrenarse sobre un catalogo comercial concreto puede heredar sesgos de ese catalogo.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de clasificacion erronea en imagenes atipicas o fuera de distribucion.
- No se especifican limitaciones de contexto ni de idioma.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- El repositorio no incluye imagenes de competicion ni fichero de etiquetas, lo que limita la reproducibilidad exacta del 0,894.
- El ensemble de cinco ejecuciones incrementa el coste de inferencia frente a un unico modelo.

## Enlaces

- Hugging Face: https://huggingface.co/khrystynaklochko/prism-ai-apertus-vision
- Codigo: https://github.com/khrystynaklochko/prism-ai-apertus-vision
- Demo: https://youtu.be/eGgZI5lAWw8
