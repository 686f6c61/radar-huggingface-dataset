# alea-institute/alea-dory-1b-45b-loop1-fp8

## Resumen

Alea Dory 1.16B es un modelo de lenguaje recurrente en fase de vista previa de investigación, publicado por alea-institute. Su rasgo diferencial es que reutiliza sus bloques intermedios compartidos en un único bucle: el checkpoint se denomina "1b-45b-loop1" y describe un modelo de unos 1.158 millones de parámetros entrenado sobre un currículo de 45B posiciones, con una sola pasada por los bloques centrales compartidos. La ficha se distribuye en FP8 (proyecciones por bloques en FP8) y con arquitectura "Dory" soportada por Transformers mediante carga estándar y `trust_remote_code=False`.

El modelo está entrenado con el tokenizador SW64K y una mezcla de datos que incluye material fundacional, texto natural y ejemplos de tareas, con enmascarado de respuesta en los casos especificados. El checkpoint publicado corresponde al paso 044000, tras 23.034.616.725 posiciones de entrada, y parte del checkpoint de continuación de una pasada enlazado desde el propio autor. Su relevancia actual es, sobre todo, metodológica: documenta una variante recurrente de bajo parámetro y contexto de entrenamiento largo (45B posiciones) orientada a generación de texto conversacional.

Se trata de un lanzamiento de investigación con muy baja tracción (323 descargas y 1 me gusta), sin licencia ni idiomas declarados en los metadatos del Hub y sin resultados de benchmarks publicados en la información disponible. El tamaño del repositorio (129,7 GB) es muy superior al esperado para 1.158 millones de parámetros, lo que sugiere que contiene múltiples artefactos o precisiones además de los pesos FP8.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente "Dory" con bloques intermedios compartidos y un solo bucle (loop1); proyecciones por bloques en FP8 |
| Parametros totales | 1.158.184.960 (según metadatos de pesos completos del Hub); la model card indica "1.16B" |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada (la model card menciona un currículo de entrenamiento de 45B posiciones, no una ventana de contexto de inferencia) |
| Tipos de cuantizacion | FP8 (proyecciones por bloques en FP8, según la model card); no se detallan otras cuantizaciones |
| Idiomas soportados | no disponible (sin idiomas declarados en los metadatos) |
| Licencia | no disponible (no aparece en metadatos ni en la model card) |
| Formato de pesos | safetensors (librería transformers) |
| Tokenizador | SW64K |
| Checkpoint | paso 044000, 23.034.616.725 posiciones de entrada |
| Biblioteca de carga | Transformers con soporte Dory estándar, `trust_remote_code=False` |
| Tamaño del repositorio | 129,7 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer recurrente de la familia "Dory": los bloques intermedios se comparten y se recorren en una única pasada (loop1). El modelo parte del checkpoint de continuación de una pasada del experimento "opening replay" del autor. La model card indica que el paso 17298 precede al cambio a proyecciones por bloques en FP8 y que los pasos posteriores usan precisión mixta durante el entrenamiento. Los pesos guardados cargan con Transformers ordinario usando el soporte Dory estándar, sin código remoto.

El entrenamiento emplea el tokenizador SW64K y un currículo de 45B posiciones. La mezcla de datos incluye material fundacional, texto natural y ejemplos de tareas, con enmascarado de respuesta donde se especifica. El checkpoint publicado es el paso 044000, acumulando 23.034.616.725 posiciones de entrada. Los detalles del manifiesto de datos y de la configuración de entrenamiento se remiten al archivo `training_progress.json` incluido en el repositorio. No se documenta en la información disponible el uso de RLHF, DPO ni otras etapas de alineación posteriores.

## Capacidades

- Generación de texto en modo conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Investigación de arquitecturas recurrentes: permite estudiar el efecto de compartir bloques intermedios con un solo bucle.
- Formato de pesos FP8 por bloques para proyecciones, con carga estándar en Transformers.
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- Capacidad multilingüe, visión, audio, tool calling, function calling y modo "thinking": no disponible en la información proporcionada.
- Etiquetas think: la model card no las menciona.

## Casos de uso

- Investigación en arquitecturas recurrentes: el modelo sirve como punto de partida reproducible para estudiar si compartir bloques intermedios en un solo bucle mantiene calidad frente a transformers de tamaño comparable. Se cargaría con Transformers y el soporte Dory, usando `trust_remote_code=False`.
- Experimentos de bajo presupuesto de parámetros: con 1,16B parámetros totales es viable entrenar variantes o continuar el ajuste fino con recursos limitados, siempre que se respete la licencia (no disponible) antes de reutilizarlo.
- Evaluación de tokenizadores de vocabulario amplio: el tokenizador SW64K ofrece un punto de comparación para medir impacto en eficiencia y compresión de texto frente a vocabularios más pequeños.
- Prototipos de generación conversacional en investigación: el pipeline `text-generation` con etiqueta `conversational` permite integrarlo en demos de diálogo para validar coherencia de un modelo entrenado con currículo largo.
- Estudio de currículos de 45B posiciones: el checkpoint del paso 044000 con 23.034.616.725 posiciones de entrada se puede analizar frente a pasos anteriores para trazar la evolución del aprendizaje durante el currículo.
- Análisis de cuantización FP8 por bloques: las proyecciones en FP8 permiten comparar degradación frente a precisión mixta y medir si la calidad se mantiene en el paso 17298 y posteriores.
- Uso residual en entornos de endpoints compatibles: la etiqueta `endpoints_compatible` habilita desplegarlo detrás de una API compatible para pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 1.158 millones de parámetros en FP16 se situaría aproximadamente en torno a 2,3 GB de pesos, y en FP8 alrededor de 1,2 GB (cálculo indicativo a partir del número de parámetros, no publicado por el autor).
- GPU recomendadas: no disponibles en la información proporcionada.
- ¿Cabe en GPU de consumo?: por tamaño de parámetros sería compatible con GPUs de consumo, aunque no hay especificación oficial del autor.
- Formato de pesos: safetensors, cargable con Transformers y `trust_remote_code=False`.
- Opciones de despliegue: Transformers estándar. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.
- Repositorio: 129,7 GB, por lo que conviene prever espacio en disco y descarga selectiva de artefactos.

## Comparativa con modelos similares

No hay en la información proporcionada modelos comparables identificados. A continuación se presenta una tabla orientativa con datos exclusivamente del modelo descrito y columnas de comparación marcadas como no disponibles.

| Modelo | Parametros totales | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alea Dory 1.16B (alea-dory-1b-45b-loop1-fp8) | 1.158.184.960 | no disponible | no publicados | no disponible | Hugging Face, 323 descargas, 1 me gusta |
| Alternativa 1 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativa 2 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no declarada: no se especifica licencia en los metadatos ni en la model card, lo que impide determinar derechos de uso comercial; conviene contactar con el autor antes de cualquier despliegue.
- Idiomas no declarados: no hay soporte idiomático documentado.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de 1,16B parámetros en fase de investigación, es esperable una fiabilidad limitada, pero no hay datos publicados.
- Es una vista previa de investigación (step 044000 de un currículo de 45B posiciones), no un modelo final.
- Contexto de inferencia no especificado: la mención a 45B posiciones se refiere al currículo de entrenamiento, no a la ventana de contexto.
- Sesgos conocidos: no documentados.
- Compatibilidad: requiere soporte Dory en Transformers; la carga debe hacerse con `trust_remote_code=False`, lo que exige una versión de Transformers que soporte la arquitectura.
- Tamaño del repositorio elevado (129,7 GB) para 1,16B parámetros: verificar qué artefactos se descargan.
- Sin benchmarks publicados, no es posible validar la calidad frente a transformers convencionales de tamaño comparable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alea-institute/alea-dory-1b-45b-loop1-fp8
- Checkpoint de partida citado en la model card: https://huggingface.co/alea-institute/alea-dory-1b-phase0-one-loop-replay
- Resultados de búsqueda web: sin relaciones con el modelo. Los dominios devueltos (aleaoffice.com, mathalea.fr, aleaonline.com) pertenecen a muebles de oficina, ejercicios de matemáticas y un juego, respectivamente, y no guardan relación con alea-institute.
