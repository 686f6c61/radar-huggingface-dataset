# latentport/LPCompact-Qwen3.6-35B-A3B

## Resumen

LPCompact-Qwen3.6-35B-A3B es una adaptación de Qwen/Qwen3.6-35B-A3B desarrollada por LatentPort (Simon P. Villani) que incorpora un selector aprendido de compactación de memoria de atención, expuesto a través de la API `state.compact()`. El componente añadido evalúa los valores de atención en las capas 3, 15 y 31 y decide qué claves y valores retener, preservando el estado recurrente, el historial de convolución y el reloj lógico de continuación. No resume texto ni reproduce tokens históricos.

El problema que aborda es el coste de memoria del KV-cache en contextos largos: con una ratio de compactación por defecto de 8, el modelo retiene aproximadamente una octava parte de las entradas de atención a partir de las 65.536 posiciones físicas, manteniendo las primeras y últimas 512 posiciones con un suelo de 1.024. Esto es relevante ahora porque reduce el almacenamiento de KV en inferencia de contexto largo sin modificar los pesos del modelo base, y el selector es compatible con BF16, NF4 y GGUF (UD-Q4_K_M y Q8_0 fijados).

El repositorio contiene únicamente el selector (`model.safetensors`) y `config.json`; los pesos del modelo base se distribuyen por separado. La licencia del selector y del código de LatentPort es Apache-2.0, mientras que el modelo base y las dependencias mantienen sus licencias originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Qwen/Qwen3.6-35B-A3B con selector aprendido de compactación de memoria de atención (evaluado en capas 3, 15 y 31) |
| Parametros totales | 196,865 millones segun metadatos del Hub (corresponden al modelo base); parametros del selector no disponibles |
| Parametros activos | No disponible |
| Longitud de contexto | 128.000 tokens evaluados; activación de la compactación por defecto a partir de 65.536 posiciones físicas |
| Tipos de cuantizacion | BF16, NF4; GGUF UD-Q4_K_M y Q8_0 (archivos fijados de unsloth) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (selector y código LatentPort); el modelo base y dependencias mantienen sus licencias originales |
| Formato de pesos | safetensors (selector); pesos del modelo base por separado; GGUF compatible mediante librería nativa de LatentPort 0.4.12 |

## Arquitectura y entrenamiento

El componente LPCompact es un selector aprendido que puntúa valores de atención en las capas 3, 15 y 31 del modelo base Qwen3.6-35B-A3B y decide qué entradas históricas de clave y valor retener. La política conserva las primeras y últimas 512 posiciones con un suelo de 1.024, y la ratio de compactación por defecto es 8 (configurable a, por ejemplo, 4 para retener más memoria). La salida soporta append, guardado/carga y fork, y puede usarse como sesión con `model.session(compacted).ask(...)`.

El entrenamiento se realizó con el modelo base BF16 congelado, que proporcionó todas las características y la supervisión derivada de la atención. La fase de warm-up con etiquetas de registro usó 16 historias independientes de 16.000 tokens y 256 actualizaciones AdamW. El entrenamiento de utilidad empleó 32 historias adicionales de 16K, 32K, 64K y 128K, con 32 preguntas de estudio disjuntas por historia y 1.024 actualizaciones. Las etiquetas estiman el cambio en la salida en espacio de valores de una cabeza al eliminar una entrada histórica. El selector desplegado toma únicamente tensores de estado.

## Capacidades

- Compactación de memoria de atención mediante `state.compact()`, con ratio configurable (por defecto 8).
- Preservación de estado recurrente, historial de convolución y reloj lógico de continuación.
- Soporte de append, guardado/carga y fork sobre el estado compactado.
- Sesiones con preguntas sobre el historial compactado (`model.session(compacted).ask(...)`).
- Compatibilidad con backends BF16, NF4 y GGUF (UD-Q4_K_M y Q8_0 fijados).
- Integración con la librería LatentPort 0.4.12 o superior en Python 3.11+ con CUDA PyTorch.
- Evaluación en tareas sintéticas de recuperación: búsqueda de funciones en repositorio, recuperación de la última decisión, recuperación de registro estructurado y búsqueda de documento en dos saltos.
- Capacidades específicas del modelo base (generación, razonamiento, código, tool calling, idiomas): no disponibles en la información proporcionada.

## Casos de uso

- Análisis de repositorios de código extensos: el modelo puede retener un historial de código fuente y responder consultas de localización de funciones; en la evaluación obtuvo 32/32 en la tarea de búsqueda de funciones tanto con memoria completa como con compactación 8× y 0 respuestas perdidas.
- Asistentes con historial conversacional largo: con 65.536 o 128.000 tokens de historial, el estado compactado reduce el almacenamiento de KV manteniendo las respuestas correctas sobre la última decisión (32/32 en ambos casos).
- Recuperación de registros estructurados en pipelines de datos: el modelo mantiene la capacidad de responder sobre registros estructurados con 32/32 aciertos y 0 pérdidas tras compactar.
- Procesamiento de documentos largos con consultas de dos saltos: la compactación 8× mejoró el resultado en esta tarea (21/32 frente a 11/32 con memoria completa), con 10 respuestas ganadas y 0 perdidas.
- Inferencia de contexto largo con restricciones de VRAM: la ratio de compactación 8 reduce aproximadamente el almacenamiento de KV a una octava parte de las entradas a partir de 65.536 posiciones, permitiendo despliegues donde el KV-cache completo no cabe.
- Sesiones con ramificación y reanudación: el estado compactado admite append, save/load y fork, lo que permite explorar varias continuaciones a partir de un historial largo ya compactado.
- Despliegue con cuantización NF4 o GGUF: el selector es compatible con estos backends, adecuado para entornos con GPU de menor capacidad donde se use el modelo base cuantizado.

## Benchmarks y rendimiento

Evaluación del selector congelado frente al modelo BF16 sin compresión, con 8 sondas por cada una de 8 historias independientes por longitud:

| Tokens de historial | Memoria completa | Compactación 8× | Respuestas de memoria completa retenidas |
| ---: | ---: | ---: | ---: |
| 65.536 | 54/64 | 56/64 | 54/54 |
| 131.072 | 53/64 | 61/64 | 53/53 |

Desglose por tarea, ambas longitudes combinadas:

| Tarea | Memoria completa | Compactación 8× | Perdidas tras compactar | Ganadas tras compactar |
|---|---:|---:|---:|---:|
| Búsqueda de funciones en repositorio | 32/32 | 32/32 | 0 | 0 |
| Última decisión | 32/32 | 32/32 | 0 | 0 |
| Búsqueda de registro estructurado | 32/32 | 32/32 | 0 | 0 |
| Búsqueda de documento en dos saltos | 11/32 | 21/32 | 0 | 10 |

Los resultados provienen de una única semilla de entrenamiento y de tareas sintéticas de recuperación. El Párrafo "Rápida evaluación" del autor menciona un subconjunto fijo de semillas de evaluación retenidas originalmente; el panel de calidad completo se ejecutó en BF16 y la disponibilidad de backend no implica calificación de calidad idéntica.

## Requisitos de hardware

- VRAM para inferencia: no disponible en la información proporcionada. El modelo base tiene 196,865 millones de parámetros según metadatos del Hub; el selector añade almacenamiento mínimo (repositorio de 0.0 GB).
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Entorno de ejecución: Python 3.11+, CUDA PyTorch y dependencias del backend elegido; LatentPort 0.4.12 o superior. Para GGUF, instalación de la librería nativa con `python -m latentport install-native` y suministro de `model_path` y una librería nativa compatible.
- Backends compatibles: BF16, NF4 y GGUF (UD-Q4_K_M y Q8_0 fijados).
- Latencia y throughput: no disponibles en la información proporcionada.
- El ahorro de memoria se aplica al almacenamiento de KV de atención; no reduce los pesos del modelo base ni toda la memoria máxima de trabajo.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye modelos comparables ni datos de comparación con alternativas.

## Limitaciones y advertencias

- La compactación es con pérdida y dependiente de la tarea; puede degradar respuestas en tareas no cubiertas por la evaluación.
- Reduce el almacenamiento de KV de atención, no los pesos del modelo base ni toda la memoria máxima de trabajo.
- Un origen compactado no puede pasarse actualmente a un bridge.
- La calidad medida en un modelo, backend o panel de tareas no debe asumirse para otro; la disponibilidad de backend no implica calificación de calidad idéntica.
- Los resultados proceden de una semilla de entrenamiento y de tareas sintéticas de recuperación.
- Las respuestas exactas dependen del modelo base y del historial.
- Restricciones de licencia: el selector y el código LatentPort son Apache-2.0; el modelo base Qwen y las dependencias conservan sus licencias originales, que deben respetarse para uso comercial.
- La activación por defecto comienza a las 65.536 posiciones físicas; historiales más cortos no se modifican por defecto.
- No hay datos sobre sesgos, idiomas soportados ni riesgo de alucinación en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/latentport/LPCompact-Qwen3.6-35B-A3B
- GitHub de LatentPort: https://github.com/LatentPort/latentport
- PyPI: https://pypi.org/project/latentport/
- Guía de instalación: https://github.com/LatentPort/latentport/blob/main/docs/installation.md
- Documentación de API: https://github.com/LatentPort/latentport/blob/main/docs/api.md
- Archivos GGUF fijados: https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF/tree/a483e9e6cbd595906af30beda3187c2663a1118c
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Contacto del autor: simon@latentport.com
