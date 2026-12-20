# MEN22/haredi-gemma4-e4b-gguf

## Resumen

`MEN22/haredi-gemma4-e4b-gguf` es un ajuste fino (fine-tuning) del modelo base `google/gemma-4-E4B-it` orientado a hebreo y adaptado al registro y las convenciones del público jaredí (ultraortodoxo). El autor, MEN22, distribuye únicamente una versión cuantizada en formato GGUF (Q4_K_M) de 5,3 GB, pensada para ejecutarse en LM Studio y llama.cpp sobre equipos con 16 GB de RAM sin GPU dedicada.

El modelo resuelve tres problemas concretos: generar hebreo estándar con estilo adecuado al público objetivo, aplicar un filtro de contenido estricto con rechazo explícito de temas considerados prohibidos (incluida una frase fija de reproche ante intentos de jailbreak) y funcionar como agente de código con tool calling en el formato de Gemma 4, entrenado sobre el sistema de agente KtavAgent. La relevancia actual radica en que demuestra un caso de uso de alineación cultural y de seguridad muy específico sobre un modelo abierto pequeño, con despliegue en hardware de consumo.

El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y fue creado y actualizado el 20 de diciembre de 2026. Los metadatos del Hub indican 7.518.069.290 parámetros de pesos completos, aunque la model card describe el modelo base como "E4B" (categoría de eficiencia de Gemma), sin detallar la arquitectura interna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de google/gemma-4-E4B-it; la model card no detalla la arquitectura) |
| Parametros totales | 7.518.069.290 (según metadatos del Hub para los pesos completos); el nombre del modelo indica la variante "E4B" de Gemma 4 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (única cuantización publicada en el repo) |
| Idiomas soportados | hebreo (he) |
| Licencia | Gemma (sujeta a los términos de uso de Gemma de Google) |
| Formato de pesos | GGUF (archivo `haredi-e4b-Q4_K_M.gguf`, 5,3 GB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base `google/gemma-4-E4B-it`; únicamente indica que el ajuste se realizó mediante LoRA con rango r=32 sobre datos en hebreo. El conjunto de entrenamiento incluyó conocimiento extraído de la enciclopedia "HaMikhlol" (המכלול), junto con ejemplos de rechazo de contenido y ejemplos de uso como agente de código. Tras la fase LoRA se aplicó DPO (Direct Preference Optimization) sobre pares de preferencia recogidos a partir de errores del propio modelo.

La innovación técnica destacable no está en la arquitectura sino en el procedimiento de alineación: un filtro de contenido deliberadamente conservador ("mejor un rechazo de más que una respuesta prohibida") con una frase fija de reproche ante intentos de jailbreak, y un entrenamiento específico de tool calling en el formato de Gemma 4, con una sola llamada a herramienta por mensaje, sobre el sistema de agente KtavAgent. La model card indica explícitamente que la decodificación especulativa (MTP) no está soportada en esta versión.

## Capacidades

- Generación de texto en hebreo: conversación, explicaciones, redacción y resumen.
- Filtro de contenido: rechazo de temas considerados prohibidos; ante intentos de jailbreak, el modelo debe responder con una frase de reproche predefinida (aunque la model card advierte que no siempre es exacta y a veces se limita a un rechazo genérico).
- Tool calling / function calling en el formato de Gemma 4, con una sola llamada por mensaje.
- Uso como agente de código, entrenado sobre el sistema KtavAgent.
- Conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Compatibilidad con endpoints y con LM Studio / llama.cpp.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistente conversacional en hebreo para comunidades jaredíes: el modelo está ajustado para responder en hebreo estándar con un registro adaptado al público objetivo, lo que lo hace adecuado para portales de consulta, atención comunitaria o asistencia educativa en ese idioma.
- Filtrado de contenido en plataformas comunitarias: su política de rechazo deliberadamente estricta permite usarlo como capa de moderación o como asistente que evita temas sensibles, aceptando el coste de falsos positivos en solicitudes legítimas.
- Agente de código con tool calling: al estar entrenado sobre KtavAgent y soportar el formato de tool calling de Gemma 4, puede integrarse en flujos de automatización que requieran una única llamada a herramienta por turno (por ejemplo, consultar una API o ejecutar una acción concreta).
- Despliegue local sin GPU: el GGUF Q4_K_M de 5,3 GB se ejecuta en LM Studio o llama.cpp en equipos con 16 GB de RAM sin tarjeta gráfica, lo que facilita su uso en entornos domésticos o institucionales con hardware modesto.
- Generación y resumen de textos en hebreo: redacción de correos, resúmenes de documentos y explicaciones didácticas en hebreo, aprovechando el ajuste LoRA sobre datos en ese idioma.
- Prototipado de asistentes con alineación cultural específica: sirve como referencia para investigar cómo un LoRA + DPO sobre un modelo abierto pequeño puede imponer un registro y una política de contenido muy concretos sin reentrenar desde cero.
- Evaluación de robustez frente a jailbreak: el comportamiento documentado (frase fija de reproche, rechazos excesivos) lo convierte en un caso de estudio para medir tasas de rechazo y de evasión en modelos filtrados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el autor indica que el GGUF Q4_K_M (5,3 GB) funciona en un equipo con 16 GB de memoria RAM sin tarjeta gráfica.
- GPU recomendadas: no disponible (la model card no especifica GPU; el caso de uso declarado es CPU con 16 GB de RAM).
- Cabe en GPU de consumo: no confirmado por el autor; por tamaño de archivo (5,3 GB en Q4_K_M) sería compatible con GPUs de consumo con 8 GB o más de VRAM, pero no hay datos publicados de rendimiento en GPU.
- Opciones de despliegue: LM Studio (importación del archivo `haredi-e4b-Q4_K_M.gguf` y plantilla de chat de Gemma 4), llama.cpp; el repo incluye el tag `endpoints_compatible`.
- Latencia y throughput estimados: no disponible.
- Nota: la decodificación especulativa (MTP) no está soportada en esta versión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| MEN22/haredi-gemma4-e4b-gguf | 7.518.069.290 (pesos completos según Hub) | no disponible | he | Gemma | GGUF (Q4_K_M) | Ajuste LoRA + DPO sobre gemma-4-E4B-it; filtro de contenido y agente KtavAgent |
| google/gemma-4-E4B-it (modelo base) | no disponible en la información | no disponible | no disponible | Gemma | no disponible | Modelo base oficial de Google; sin el ajuste cultural ni el filtro |
| Otros ajustes en hebreo sobre Gemma | no disponible | no disponible | he | Gemma | GGUF | No se dispone de datos comparables en la información proporcionada |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada, por lo que la comparativa se limita a la relación con el modelo base.

## Limitaciones y advertencias

- Alucinación: la model card advierte explícitamente de que el modelo puede inventar referencias bibliográficas, nombres y hechos religiosos; no debe usarse como fuente y requiere verificación contra el original.
- Frase de reproche imprecisa: la respuesta fija ante jailbreak no siempre es exacta y en algunos casos el modelo se limita a un rechazo genérico.
- Exceso de bloqueo: pueden producirse rechazos ante solicitudes legítimas, por diseño ("mejor un rechazo de más que una respuesta prohibida").
- Contexto: la longitud de contexto no está documentada en la información disponible.
- Idioma: el modelo está ajustado únicamente para hebreo; no hay datos sobre su rendimiento en otros idiomas.
- Licencia: derivado de Gemma y sujeto a los términos de uso de Gemma de Google; es necesario revisar las restricciones de uso comercial de dichos términos antes de desplegarlo en producción.
- Sin MTP: la decodificación especulativa no está soportada, lo que limita las optimizaciones de latencia disponibles.
- Madurez: el repositorio tiene 0 descargas y 1 like, y la model card lo describe como versión inicial ("הגרסה הראשית"), sin benchmarks publicados.
- Tool calling limitado a una llamada por mensaje, lo que restringe flujos de agente que requieran múltiples herramientas en un mismo turno.

## Enlaces

- Hugging Face: https://huggingface.co/MEN22/haredi-gemma4-e4b-gguf
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
