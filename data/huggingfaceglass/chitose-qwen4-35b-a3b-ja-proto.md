# huggingfaceglass/chitose-Qwen4-35B-A3B-JA-proto

## Resumen

chitose-Qwen4-35B-A3B-JA-proto es un ajuste fino en japonés del modelo Qwen4-35B-A3B, publicado por el usuario huggingfaceglass. Se distribuye como un GGUF cuantizado en Q4_K_M dividido en tres fragmentos (unos 33 GB en total) y está pensado para generar respuestas en japonés sin intrusiones de palabras o caracteres de otros idiomas, manteniendo al mismo tiempo las capacidades multilingües, de código y de llamada a herramientas del modelo base.

El modelo se presenta explícitamente como un prototipo (checkpoint intermedio) de cara a una versión final denominada chitose. El ajuste combina SFT en japonés con LoRA, una etapa de autodestilación de salida y un entrenamiento por preferencias con IPO, con las LoRA fusionadas sobre los pesos ya cuantizados. Su relevancia actual radica en que aborda un problema concreto y medible: la contaminación lingüística (caracteres chinos simplificados, hangul o palabras en inglés) en respuestas en japonés, especialmente cuando el modelo emplea modo de razonamiento con etiquetas think.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen4-35B-A3B, presumiblemente transformer MoE según la nomenclatura A3B, no confirmado en la información) |
| Parámetros totales | 55.518.065.792 (metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parámetros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible (el ejemplo de uso con llama-server emplea `-c 32768`) |
| Tipos de cuantización | GGUF Q4_K_M (3 fragmentos, ~33 GB) |
| Idiomas soportados | japonés, inglés, chino, coreano |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Qwen4-35B-A3B más allá de su nombre y del hecho de que es un modelo de generación de texto; el ajuste publicado es de solo texto y no incluye el fichero mmproj para entrada de imagen. El proceso de ajuste documentado consta de tres fases: primero SFT en japonés mediante LoRA; después una autodestilación de salida en la que el propio modelo, instruido para responder en japonés, actúa como profesor para corregir fragmentos contaminados con palabras o caracteres extranjeros; y finalmente entrenamiento por preferencias con IPO sobre pares de respuestas corregidas y originales.

Los conjuntos de preferencias empleados cubren tres bloques: mejora de calidad de redacción, moderación de afirmaciones excesivamente categóricas y conocimiento sobre la propia lengua japonesa (significados, etimología, keigo). Se mezclaron además ejemplos de reentrenamiento para llamada a herramientas y respuestas sin censura sobre temas relacionados con China. Las LoRA se fusionaron en cada etapa sobre los pesos cuantizados. Parte de los datos de entrenamiento fue generada por un modelo interno denominado Nipponium, que verificaba hechos mediante búsqueda, para corregir respuestas sobre temas de China sin censura, errores de conocimiento del japonés y razonamientos (etiquetas think) que no eran utilizables tal cual.

## Capacidades

- Generación de texto conversacional en japonés con énfasis en naturalidad y riqueza léxica.
- Capacidad multilingüe: responde en inglés, chino y coreano cuando se le solicita en esos idiomas.
- Generación de código y llamada a herramientas (tool calling), conservadas del modelo base.
- Modo de razonamiento con etiquetas think, aunque el propio autor advierte de que parte del razonamiento puede aparecer en inglés.
- Reducción de intrusiones de caracteres chinos simplificados, hangul y palabras extranjeras en respuestas en japonés, tanto con como sin modo de razonamiento.
- Respuestas sobre temas relacionados con China con menos reescrituras de tipo censura que el modelo base, según el autor.
- Solo texto: no incluye capacidades de visión (sin mmproj).

## Casos de uso

- Atención al cliente en japonés: el modelo está ajustado para producir respuestas naturales y sin mezcla de idiomas, lo que reduce el riesgo de respuestas incoherentes en conversaciones multi-turno; el ejemplo de despliegue con llama-server usa una ventana de 32768 tokens.
- Generación de contenido editorial en japonés: la etapa de IPO incluye pares de "mejora de calidad" orientados a un estilo de escritura más rico y natural, adecuado para redacción de artículos o correos.
- Asistentes con llamada a herramientas en entornos japoneses: el autor reporta 29/30 aciertos en tareas de tool calling sin razonamiento y 28/30 con razonamiento en su evaluación interna, lo que lo hace apto para integraciones con APIs y funciones.
- Traducción y localización: mantiene la capacidad de responder en chino, inglés y coreano cuando se le pide, y el autor indica que las tareas de traducción de japonés a chino simplificado se resolvieron correctamente en todos los modelos evaluados.
- Procesamiento de documentación técnica con código: conserva la generación de código del modelo base y puede integrarse en pipelines de asistencia a programadores en japonés.
- Despliegue en hardware de consumo: al distribuirse como GGUF Q4_K_M de ~33 GB, puede ejecutarse con llama.cpp en estaciones de trabajo con suficiente memoria, sin necesidad de GPUs de datacenter.
- Evaluación de modelos japoneses: como prototipo con métricas internas publicadas (tasa de contaminación, naturalidad), sirve como referencia para comparar ajustes en japonés.

## Benchmarks y rendimiento

El autor publica evaluaciones internas de pequeño tamaño (52 tareas en japonés), no benchmarks estándar. Se reproducen a continuación tal como aparecen en la model card.

Respuestas con palabras o caracteres extranjeros (contaminación):

| Modelo | Sin razonamiento | Con razonamiento |
|---|---|---|
| Solo SFT | 5/52 (9,6 %) | 19/52 (36,5 %) |
| Tras autodestilación de salida | 4/52 (7,7 %) | 11/52 (21,2 %) |
| Enpitsu-JA v2.1 (modelo de terceros) | 2/52 (3,8 %) | 15/52 (28,8 %) |
| Esta versión | 1/52 (1,9 %) | 5/52 (9,6 %) |

Presencia de caracteres chinos simplificados o hangul:

| Modelo | Respuesta sin razonamiento | Respuesta con razonamiento | Dentro del razonamiento |
|---|---|---|---|
| Solo SFT | 4/52 | 18/52 | 22/52 |
| Tras autodestilización de salida | 2/52 | 6/52 | 8/52 |
| Enpitsu-JA v2.1 (terceros) | 3/52 | 8/52 | 9/52 |
| Esta versión | 2/52 | 6/52 | 6/52 |

Tareas de petición de chino simplificado: esta versión respondió en japonés en 1 de 4 respuestas (frente a 0/4 tras autodestilización y 2/4 de Enpitsu-JA v2.1). Llamada a herramientas (30 tareas): esta versión 29/30 sin razonamiento y 28/30 con razonamiento; Enpitsu-JA v2.1 29/29; tras autodestilización 29/30.

Comparativa de naturalidad a ciegas (104 respuestas por modelo, escala de 5):

| Modelo | Media sin razonamiento | Media con razonamiento | 1.º puesto | 3.er puesto |
|---|---|---|---|---|
| Enpitsu-JA v2.1 (terceros) | 3,58 | 3,04 | 28 | 45 |
| Tras autodestilización de salida | 3,83 | 3,38 | 44 | 25 |
| Esta versión | 4,06 | 3,48 | 54 | 19 |

En comparación 1 a 1 frente a Enpitsu-JA v2.1: 57 victorias, 31 empates y 16 derrotas. El autor advierte de que son evaluaciones pequeñas y que los motores de inferencia difieren (llama.cpp para Enpitsu-JA v2.1, Strata-Red para el resto).

## Requisitos de hardware

- Tamaño del repositorio: 32,9 GB; el GGUF Q4_K_M ocupa aproximadamente 33 GB en tres fragmentos.
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del fichero, se necesita memoria suficiente para cargar ~33 GB de pesos más la caché KV (el ejemplo usa 32768 tokens de contexto).
- GPU recomendadas: no indicadas en la información; por tamaño, encaja en GPUs con 48 GB o más (A6000, A100 80 GB, H100) o en configuraciones multi-GPU.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB a Q4_K_M completo; sería necesario cuantizar más agresivamente (no se ofrecen otras cuantizaciones en el repo).
- Opciones de despliegue: llama.cpp (el autor muestra `llama-server -m Qwen4-35B-A3B-Q4_K_M-00001-of-00003.gguf -c 32768`), y en general cualquier motor compatible con GGUF. El autor menciona Strata-Red como motor usado en sus evaluaciones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (evaluación interna del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chitose-Qwen4-35B-A3B-JA-proto | 55,5B (metadatos); nombre 35B-A3B | no disponible | Contaminación 1/52 sin razonamiento, 5/52 con razonamiento; naturalidad 4,06 / 3,48 | Apache-2.0 | GGUF Q4_K_M, 3 fragmentos |
| Enpitsu-JA v2.1 (terceros) | no disponible | no disponible | Contaminación 2/52 y 15/52; naturalidad 3,58 / 3,04; tool calling 29/29 | no disponible | GGUF Q4_K_M según el autor |
| Qwen4-35B-A3B (base) | 35B-A3B según nombre | no disponible | No evaluado en la model card | Apache-2.0 | No disponible en la información |

## Limitaciones y advertencias

- Es un prototipo: el propio autor advierte de que el contenido puede cambiar sustancialmente en versiones futuras.
- La exactitud factual no se ha mejorado en esta versión; el foco del ajuste es la calidad y pureza del japonés.
- Parte del razonamiento (etiquetas think) puede aparecer en inglés.
- Las LoRA se fusionaron sobre pesos cuantizados Q4_K_M, por lo que hay diferencias finas respecto a la versión BF16 del modelo base.
- El detector usado en las evaluaciones no capta contaminación consistente en palabras chinas escritas con kanji japoneses (por ejemplo, 塑料 o 微波炉); el autor señala que este tipo de contaminación era frecuente en Enpitsu-JA v2.1.
- Persiste el fallo de escribir en japonés cuando se pide chino simplificado en algunas tareas de redacción (1/4 en la evaluación del autor).
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es un lanzamiento reciente y sin validación comunitaria.
- La licencia Apache-2.0 permite uso comercial, pero al ser un prototipo conviene validar el comportamiento en el dominio de producción antes de desplegarlo.
- No incluye capacidades de visión (sin mmproj).

## Enlaces

- Hugging Face: https://huggingface.co/huggingfaceglass/chitose-Qwen4-35B-A3B-JA-proto
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
