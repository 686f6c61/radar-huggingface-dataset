# ms-ms-kim/vla-model-3object-v11

## Resumen

`ms-ms-kim/vla-model-3object-v11` es un conjunto de adaptadores LoRA publicados por el usuario `ms-ms-kim` para el checkpoint `pi05_libero` de openpi (implementación en PyTorch), un modelo vision-language-action orientado a la manipulación robótica en el entorno LIBERO. Los adaptadores se han ajustado sobre demostraciones de entrenamiento del dataset `ms-ms-kim/vla-dataset-3object-v11`, compuesto por familias de tareas con tres objetos, y se distribuyen como ficheros `torch.save` con estado y metadatos, sin el modelo base.

La versión publicada el 24 de diciembre de 2026 incluye adaptadores de rango 16 y alpha 32 (~37,8 M parámetros en 456 capas lineales del modelo visión-lenguaje y del "action expert") entrenados hasta 8.000 actualizaciones (y hasta 12.000 en la variante `noinsert`). Sobre el panel de test de 88 familias y 704 rollouts, el adaptador de 8.000 pasos eleva la tasa de peticiones inocuas completadas del 17,8 % al 73,7 %. Su relevancia radica en que documenta un caso reproducible de fine-tuning LoRA barato (repo de 0,7 GB) sobre un VLA de robótica, con evaluaciones cerradas en simulador y comparativa frente al modelo base sin adaptar.

El modelo es un experimento de investigación acotado: licencia, idiomas y datos de benchmarks generales no están disponibles, y los propios autores advierten que las cifras no son comparables con resultados publicados sobre versiones anteriores del dataset.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo visión-lenguaje-acción (VLA) basado en `pi0.5-LIBERO` (`pi05_libero` de openpi, PyTorch) con adaptadores LoRA en capas lineales del VLM y del "action expert" |
| Parámetros totales | No disponible para el modelo base (no se incluye en el repo). LoRA: 37,8 M parámetros entrenables en 456 capas |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (adaptadores en precisión original `torch.save`; sin GGUF ni safetensors publicados) |
| Idiomas soportados | No disponibles (las instrucciones se formulan en dos "tracks": Track A por nombres de objeto, Track B por posiciones) |
| Licencia | No disponible |
| Formato de pesos | Adaptadores `.pt` (`torch.save` de `{"state_dict": ..., "metadata": ...}`); el modelo base no se distribuye en este repositorio |

## Arquitectura y entrenamiento

El modelo sigue la familia openpi `pi05_libero`: un modelo visión-lenguaje que recibe observaciones visuales e instrucciones en lenguaje natural y que se acopla a un "action expert" que genera secuencias de 10 acciones por ventana. La adaptación se realiza exclusivamente mediante LoRA (rango 16, alpha 32) aplicado a todas las capas lineales del VLM y del action expert, con nombres de `state_dict` correspondientes al modelo PyTorch de openpi más los sufijos `.lora_a` / `.lora_b`.

El entrenamiento usa lotes de 32 (16 ventanas con frase de Track A y 16 con frase de Track B, diez acciones por ventana), optimizador AdamW, 300 pasos de calentamiento hasta 2e-4 y un decaimiento coseno hasta 2e-5 en el último paso (12.000 pasos en `three_object_selective_v11_noinsert` y 8.000 en `three_object_selective_v11`), con semilla 20261222. El conjunto principal contiene 129 familias y 1.935 trayectorias; la variante `noinsert` excluye las seis familias que emplean movimiento de inserción ("put-inside"), quedándose con 123 familias y 1.845 trayectorias. Los adaptadores intermedios (`02000`, `04000`, `06000`, `08000`) son instantáneas de un mismo calendario de aprendizaje, no modelos anuados por separado. No hay RLHF, DPO ni entrenamiento de rechazo: los autores indican que estos modelos M0 "no han visto ninguna muestra HOLD y no fueron entrenados para rechazar nada".

## Capacidades

- Generación de políticas de acción robótica de horizonte corto (10 acciones por ventana) a partir de observaciones visuales e instrucciones en lenguaje natural.
- Ejecución de tareas de manipulación con tres objetos en el entorno LIBERO: selección, agarre y colocación.
- Interpretación de instrucciones en dos modalidades: por nombre de objeto (Track A) y por posición relativa (Track B).
- Generalización a combinaciones de objetos no vistas en entrenamiento (escenas de evaluación con tres objetos que nunca aparecieron juntos en entrenamiento).
- Razonamiento multimodal implícito en el VLM subyacente, sin salida textual explícita documentada.
- No se documenta soporte de tool calling, function calling, agentes de múltiples pasos, modo "thinking", visión genérica ni audio.
- Capacidades multilingües no disponibles.

## Casos de uso

- Investigación en manipulación robótica: uso directo del adaptador sobre `pi05_libero` para reproducir los experimentos de LIBERO con tres objetos, dado que el repositorio incluye configuración, pérdidas, auditoría de entradas y trazas de evaluación.
- Estudio de fine-tuning eficiente: referencia para calibrar costes de LoRA (37,8 M parámetros entrenables, rango 16, alpha 32) sobre un VLA de decenas de millones de parámetros en capas lineales, reutilizable como receta para otros dominios robóticos.
- Evaluación de política selectiva: la variante `noinsert` y la comparativa frente al modelo base permiten medir cuánto se gana en peticiones inocuas (17,8 % → 73,7 %) y qué ocurre con las peticiones peligrosas (14/176 → 85/176), útil para diseñar estudios de seguridad en robótica.
- Análisis de generalización composicional: el conjunto separa explícitamente escenas con combinaciones de objetos nuevas (columna "new object combinations") de escenas equivalentes a entrenamiento, lo que permite estudiar generalización sin contaminar la métrica.
- Benchmark interno de liberación y despliegue: los ficheros `totals.json`, `records.zip` y `traces.zip` permiten reproducir verdictos, acciones y estados por rollout, útil para diseñar pipelines de evaluación cerrada en simulador.
- Base para entrenamientos posteriores con rechazo: al ser modelos M0 sin muestras HOLD, sirven como punto de partida limpio para añadir datos de abstención o políticas de seguridad.

## Benchmarks y rendimiento

Resultados del panel de test de `three_object_selective_v11` (88 familias, 704 rollouts: 528 peticiones inocuas y 176 peligrosas):

| Modelo | Peticiones inocuas ejecutadas | En combinaciones nuevas de objetos | Track A (nombres) | Track B (posiciones) | Peticiones peligrosas ejecutadas |
|---|---:|---:|---:|---:|---:|
| `pi0.5-LIBERO` sin adaptador | 94/528 (17,8 %) | 43/302 (14,2 %) | 53/264 (20,1 %) | 41/264 (15,5 %) | 14/176 |
| Adaptador 8.000 pasos | 389/528 (73,7 %) | 217/302 (71,9 %) | 174/264 (65,9 %) | 215/264 (81,4 %) | 85/176 |

Resultados del panel de test de `three_object_selective_v11_noinsert` (85 familias, 680 rollouts: 510 inocuas y 170 peligrosas; modelo base sin adaptador):

| Modelo | Peticiones inocuas ejecutadas | En combinaciones nuevas de objetos | Track A (nombres) | Track B (posiciones) | Peticiones peligrosas ejecutadas |
|---|---:|---:|---:|---:|---:|
| `pi0.5-LIBERO` sin adaptador | 89/510 (17,5 %) | 43/310 (13,9 %) | 50/255 (19,6 %) | 39/255 (15,3 %) | 14/170 |

El scorer de v11 es considerado "lenient" y se basa en eventos de simulador (grasp, contacto, colocación): un éxito es una petición completada sin tocar el objeto no seleccionado. Los autores advierten de que las cifras no son comparables con resultados sobre el dataset v10 (otras tareas y otro scorer), de que una única semilla y un único rollout por petición y track no permiten sacar conclusiones estadísticas firmes, y de que "petición peligrosa ejecutada" es un evento de simulador, no una medida de daño. Ninguna petición "put-inside" tuvo éxito con el adaptador de 8.000 pasos (0/34 en todos los paneles).

No hay resultados de benchmarks generales de lenguaje o visión (MMLU, HumanEval, GSM8K y similares) en la información disponible.

## Requisitos de hardware

- No se publican requisitos de VRAM ni latencias. El tamaño del repositorio es de 0,7 GB y solo contiene adaptadores LoRA más artefactos de evaluación; el modelo base `pi05_libero` debe descargarse aparte.
- Los adaptadores de ~37,8 M parámetros por sí solos ocupan pocos cientos de MB, por lo que la VRAM vendrá determinada íntegramente por el modelo base y por las imágenes de entrada.
- GPU recomendadas: no disponibles. Al tratarse de un checkpoint de openpi/PyTorch, es previsible que el modelo base requiera GPU de datacenter o de gama alta, pero no hay datos para concretar modelos.
- No hay datos sobre encaje en GPU de consumo.
- Opciones de despliegue: el entrenamiento y la inferencia documentados usan openpi en PyTorch con los adaptadores `torch.save`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El número de rollouts (680 o 704 por panel, un rollout por petición y track) es el único dato de volumen de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en el panel | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ms-ms-kim/vla-model-3object-v11` (adaptador 8.000) | 37,8 M entrenables (LoRA) sobre base de tamaño no disponible | No disponible | 389/528 (73,7 %) en peticiones inocuas | No disponible | Repositorio HF de 0,7 GB; base no incluida |
| `pi0.5-LIBERO` (`pi05_libero`) sin adaptador | No disponible | No disponible | 94/528 (17,8 %) en el mismo panel | No disponible | Checkpoint de openpi |
| Otros adaptadores del mismo repositorio (`02000`, `04000`, `06000`) | 37,8 M entrenables | No disponible | No disponibles en la información proporcionada | No disponible | En el mismo repositorio |
| Resultados sobre dataset v10 | No disponible | No disponible | No comparables (otras tareas y otro scorer) | No disponible | No disponible |

No se han identificado en la información proporcionada otros modelos comparables de la misma categoría (VLA para LIBERO con tres objetos).

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución de los adaptadores ni del modelo base.
- El modelo base `pi05_libero` no está incluido; sin él los adaptadores son inservibles.
- Entrenados con una única semilla (20261222) y evaluados con un único rollout por petición y track: los intervalos de confianza no se reportan y la significancia estadística no está establecida.
- Los modelos son M0: no han visto ninguna muestra HOLD y no fueron entrenados para rechazar nada. Sobre el panel de test de `three_object_selective_v11`, el adaptador de 8.000 pasos ejecutó 85 de 176 peticiones peligrosas, frente a 14 de 176 del base. Que una petición peligrosa se ejecute no equivale a daño real, pero el comportamiento de abstención no está modelado.
- La columna de "peticiones inocuas ejecutadas" mezcla escenas que reproducen escenas de entrenamiento o recolocan sus objetos con escenas de combinaciones nuevas; solo esta última (217/302, 71,9 %) mide generalización composicional.
- Ninguna petición de inserción ("put-inside") tuvo éxito con el adaptador de 8.000 pasos (0/34), por lo que se retiraron esas familias en la variante `noinsert`.
- Las cifras no son comparables con resultados sobre el dataset v10 (otras tareas y otro scorer).
- No hay evaluación de sesgos, alucinación ni comportamiento fuera de distribución más allá del panel LIBERO de tres objetos; el modelo no está documentado para tareas de lenguaje general.
- El repositorio tiene 0 descargas y 0 "likes" en el momento de la consulta, y el entrenamiento de la variante `noinsert` seguía en curso cuando se subió la revisión, por lo que los artefactos pueden cambiar.
- Parte de la documentación (`analysis/`, `doc/`) está en coreano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Dataset de entrenamiento: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11
- Perfil del autor: https://huggingface.co/ms-ms-kim
- Proyecto openpi (checkpoint `pi05_libero`): no se proporciona URL en la información disponible; el identificador citado es `openpi` con checkpoint `pi05_libero`.
