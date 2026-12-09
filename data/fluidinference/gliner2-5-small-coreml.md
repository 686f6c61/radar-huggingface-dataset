# FluidInference/gliner2-5-small-coreml

## Resumen

GLiNER2.5 small Core ML classification es una conversión a Core ML del modelo GLiNER2.5 small de Fastino, realizada por FluidInference. No se trata de una reimplementación completa: el paquete exporta únicamente el encoder y la cabeza de clasificación entrenada del modelo original, con 70.944.385 parámetros de los 73.881.879 totales. Las cabezas de extracción de entidades, relaciones, registros, conteos y spans quedan fuera de esta conversión, por lo que para esas tareas debe usarse el checkpoint original.

El modelo resuelve un problema muy concreto: ejecutar clasificación de texto con etiquetas definidas en tiempo de inferencia (zero-shot classification) sobre Apple Silicon, aprovechando Core ML y el Neural Engine. Acepta hasta ocho etiquetas por petición con el esquema nativo de GLiNER2 y devuelve la etiqueta elegida, su confianza y las probabilidades por clase. El objetivo de despliegue es iOS 17 o macOS 14 en adelante.

La relevancia actual está en el nicho de inferencia local en dispositivos Apple: el paquete FP16 ocupa 151.542.752 bytes (unos 145 MiB), el repositorio completo 0.3 GB, y la validación reportada por el autor muestra una latencia mediana de 7,72 ms por llamada a `MLModel.predict` en un Apple M5 Pro con macOS 27.0. Es una pieza de infraestructura para aplicaciones Apple que necesiten clasificación ligera sin depender de la nube, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo DeBERTa (base GLiNER2.5 small) con cabeza de clasificación; conversión Core ML con dos expresiones de atención estáticas congeladas |
| Parametros totales | 73.881.879 en el modelo original; 70.944.385 en esta exportación (encoder + cabeza de clasificación) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explícita; el paquete se designa L128/K8, lo que sugiere ventana de 128 tokens y hasta 8 etiquetas |
| Tipos de cuantizacion | FP16 (recomendado), LUT8 per-tensor (experimental), int8 solo en embeddings de tokens (experimental) |
| Idiomas soportados | no disponible en la información proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML `.mlpackage` (coremltools); incluye tokenizer y scripts `preprocessing.py` y `runtime.py` |

## Arquitectura y entrenamiento

La exportación parte del checkpoint `fastino/gliner2.5-small-v1` (revisión `7e6f537f10337497069276892a5ef435028252ce`), un modelo GLiNER2 de 73,8 millones de parámetros. GLiNER2 es una familia de modelos de extracción de información que combina un encoder transformer con cabezas específicas para entidades, relaciones, registros, conteos y spans. Esta conversión conserva el encoder y la cabeza de clasificación, y descarta el resto de cabezas.

El trabajo de FluidInference se centra en la conversión, no en el entrenamiento. El exportador congela dos expresiones de atención estáticas del encoder DeBERTa y emplea un valor centinela finito en la máscara FP16; los tests sobre el modelo real y las comprobaciones nativo frente a Core ML cubren esa reescritura. El paquete FP16 se valida contra el clasificador nativo en 100 peticiones elegibles de una suite fija, con una diferencia máxima de confianza en la etiqueta elegida de 0,001723. No se documentan en la información disponible detalles sobre el corpus de entrenamiento original, número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de texto zero-shot con etiquetas definidas en tiempo de inferencia (hasta ocho por petición).
- Renderizado nativo del esquema GLiNER2 para la tarea de clasificación.
- Devolución de etiqueta elegida, confianza y vector de probabilidades por clase.
- Ejecución en dispositivo mediante Core ML, con soporte de CPU y Neural Engine.
- Integración con Python a través de `runtime.py` y `preprocessing.py`, sin cargar los pesos originales en inferencia.
- No incluye extracción de entidades, relaciones, registros, conteos ni spans; esas capacidades requieren el checkpoint original.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.

## Casos de uso

- Clasificación de temas en aplicaciones iOS o macOS: el modelo etiqueta textos cortos (por ejemplo, "science", "sports", "politics") directamente en el dispositivo, con latencia de milisegundos y sin enviar datos a un servidor.
- Moderación de contenido local: clasificar mensajes de usuario en categorías predefinidas antes de mostrarlos, aprovechando que las etiquetas se definen en cada petición y pueden ajustarse sin reentrenar.
- Enrutado de tickets o correos en herramientas de productividad: asignar una etiqueta de categoría a entradas de texto para dirigirlas al flujo adecuado, con el modelo ejecutándose dentro de la app.
- Clasificación de intención en asistentes de voz o chat: determinar la intención de una consulta corta (hasta 128 tokens) para seleccionar la respuesta o el módulo correspondiente.
- Etiquetado de reseñas y feedback en apps nativas: procesar opiniones de usuarios en local para agregar métricas de sentimiento o categoría sin depender de servicios externos.
- Filtrado previo en pipelines de datos en Mac: clasificar lotes de textos breves antes de un procesamiento más costoso, usando el paquete int8 para reducir el tamaño a 102.771.476 bytes con una latencia prácticamente idéntica a FP16.
- Prototipado de clasificadores personalizados: validar esquemas de etiquetas sobre un conjunto de textos antes de entrenar un modelo dedicado, gracias a la flexibilidad de etiquetas en tiempo de inferencia.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Coincidencia de etiqueta elegida (FP16 frente a nativo, 100 peticiones) | 100/100 |
| Diferencia máxima de confianza en etiqueta elegida (FP16) | 0,001723 |
| Latencia mediana `MLModel.predict` (FP16, M5 Pro, macOS 27.0, incluye dispatch Python/Core ML) | 7,72 ms |
| Coincidencia de etiqueta elegida (LUT8 per-tensor, 100 peticiones) | 100/100 |
| Diferencia máxima de confianza (LUT8 per-tensor) | 0,07859 |
| Coincidencia de etiqueta elegida (int8 embeddings, 100 peticiones) | 100/100 |
| Diferencia máxima de confianza (int8 embeddings) | 0,01685 |
| Latencia mediana CPU+ANE, batería (FP16 / int8 embeddings) | 3,701 ms / 3,719 ms |
| Tamaño paquete FP16 | 151.542.752 bytes |
| Tamaño paquete LUT8 per-tensor | 76.211.068 bytes |
| Tamaño paquete int8 embeddings | 102.771.476 bytes (32,2 % menos que FP16) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; la validación se limita a paridad frente al clasificador nativo y latencia.

## Requisitos de hardware

- Ejecución en Apple Silicon con Core ML; el runtime requiere macOS para realizar la predicción Core ML.
- Objetivo de despliegue: iOS 17 o macOS 14; el LUT8 con canales agrupados requiere iOS 18 o superior y no ha sido evaluado.
- Paquete FP16 de unos 145 MiB, apto para iPhone, iPad y Mac recientes; no requiere GPU dedicada.
- Validado en Apple M5 Pro con macOS 27.0; no se documentan pruebas en otros chips.
- Despliegue mediante coremltools y los scripts incluidos (`runtime.py`, `preprocessing.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia reportada: 3,7 ms por predicción en CPU+ANE a batería y 7,72 ms incluyendo dispatch de Python; no se documenta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| FluidInference/gliner2-5-small-coreml | 70,9 M (exportación) | 128 tokens (L128/K8) | Core ML | Apache-2.0 | Solo clasificación; validado en Apple Silicon |
| fastino/gliner2.5-small-v1 | 73,9 M | no disponible | safetensors (original) | Apache-2.0 | Modelo completo con cabezas de entidades, relaciones, registros, conteos y spans |
| Otros conversores Core ML de GLiNER | no disponible | no disponible | Core ML | no disponible | No se dispone de datos en la información proporcionada |

La comparación principal es con el checkpoint original: este paquete sacrifica las cabezas de extracción a cambio de un artefacto Core ML de 145 MiB con latencia de milisegundos y validación de paridad documentada.

## Limitaciones y advertencias

- Solo implementa la ruta de clasificación; no sirve para extracción de entidades, relaciones, registros, conteos ni spans.
- Acepta como máximo ocho etiquetas por petición; las peticiones con más opciones requieren otro diseño y no están cubiertas.
- Las entradas que superan la capacidad del bucket necesitan un bucket mayor; el runtime no debe truncarlas.
- El paquete LUT8 per-tensor, aunque mantiene la etiqueta elegida, presenta una diferencia de confianza de hasta 0,07859, por lo que no se recomienda como artefacto de paridad.
- La validación se limita a 100 peticiones de una suite fija; no establece un índice de decisión ni precisión en aplicaciones más amplias.
- El runtime requiere macOS para ejecutar la predicción Core ML.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación; al ser un clasificador, el riesgo principal es la asignación errónea de etiquetas fuera de la distribución de validación.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios no evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FluidInference/gliner2-5-small-coreml
- Modelo base: https://huggingface.co/fastino/gliner2.5-small-v1
- Repositorio de informes de verificación: carpeta `reports/` dentro del repositorio del modelo (incluye `verify-application100.json`)
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
