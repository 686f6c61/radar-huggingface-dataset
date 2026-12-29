# midagedev/Ling-3.3-flash-GGUF

## Resumen

Ling-3.3-flash-GGUF es una cuantización GGUF del modelo Ling-3.3-flash de inclusionAI, un transformer MoE de 564 mil millones de parámetros totales con 25 mil millones activos por token. La publica el usuario midagedev y su objetivo es hacer viable la inferencia de un modelo de este tamaño en una única GPU de consumo de 32 GB, manteniendo los pesos de los expertos en memoria del sistema.

El repositorio contiene 12 shards que suman 183,2 GB, con la mayoría de los pesos de expertos comprimidos a unos dos bits (IQ2_XXS), y un modelo borrador DSpark de 3,89 GB para decodificación especulativa. No funciona con el `llama.cpp` principal: requiere la herramienta bloomery 0.4.17 o superior, o un fork específico de llama.cpp.

Su relevancia radica en que demuestra que un MoE de 560B puede servirse a ~58-70 tok/s en una RTX 5090 con 256 GB de RAM, aunque el autor advierte explícitamente de que no ha medido la pérdida de calidad frente a los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con atención latente (latent attention) |
| Parametros totales | 564.013.730.368 (≈560B) |
| Parametros activos | ≈25B por token |
| Longitud de contexto | 262.144 posiciones por defecto en bloomery |
| Tipos de cuantizacion | IQ2_XXS (expertos, gate y up), Q3_K (expertos down), Q4_K (resto del tronco), Q8_0 (output y matrices de atención latente), F32 (router, indexer y normas) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | GGUF (12 shards) + borrador GGUF DSpark |

## Arquitectura y entrenamiento

El modelo base es inclusionAI/Ling-3.3-flash, un transformer con arquitectura MoE de 560B parámetros totales y 25B activos por token. Incluye capas de atención latente y un router con indexer, cuyos pesos se conservan en F32 en esta cuantización para preservar la estabilidad del enrutamiento de expertos. La fuente original almacena las proyecciones en FP8 con una escala por bloque de 128x128, por lo que esta versión es una recuantización de los pesos FP8 publicados por inclusionAI.

El proceso de cuantización utiliza una importance matrix de aproximadamente 270.000 tokens de texto en el formato de chat propio del modelo, generada con la herramienta bloomery. Se acompaña de un modelo borrador DSpark (`dspark-Ling-3.3-flash-Q4_K_M.gguf`, 3,89 GB) convertido desde `inclusionAI/Ling-3.3-flash-dspark` para decodificación especulativa. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens vistos durante el preentrenamiento ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Modo de razonamiento explícito (etiquetas think): el modelo piensa antes de responder salvo que se desactive mediante `chat_template_kwargs` con `{"enable_thinking": false}` o `reasoning_effort` con valor `none`.
- Soporte de tool calling y function calling (el modelo emite texto y llamadas a herramientas).
- Razonamiento multi-paso orientado a agentes.
- Procesamiento de prompts muy largos: se ha probado con éxito un prompt de 239.477 tokens, con una latencia de 244 s para leerlo y 0,32 s para iniciar la siguiente pregunta sobre el mismo contexto.
- La ventana de visión no está soportada en bloomery 0.4.17 (la torre de visión no se lee).

## Casos de uso

- Atención al cliente automatizada en inglés y chino: el modelo gestiona conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite mantener el historial completo de un cliente y documentación de producto sin truncamiento.
- Análisis de documentos extensos: con un prompt verificado de 239.477 tokens y capacidad de recuperar hechos plantados en el texto, es adecuado para revisar contratos, informes técnicos o expedientes largos en una sola pasada.
- Asistentes de código con tool calling: la emisión de llamadas a funciones permite integrarlo en flujos de CI/CD o IDEs para generación de código y ejecución de acciones sobre el repositorio.
- Agentes autónomos multi-paso: el modo de razonamiento con etiquetas think y el soporte de tool calling lo habilitan para tareas que requieren planificación y uso de herramientas encadenadas.
- Resumen y extracción estructurada sobre corpus grandes: el contexto de 262K tokens permite condensar libros o conjuntos de artículos completos sin dividirlos en fragmentos.
- Experimentación e investigación con MoE masivos en hardware de consumo: sirve como banco de pruebas para evaluar cuantizaciones agresivas de modelos de 560B en una única RTX 5090 antes de decidir si se necesita infraestructura mayor.
- Generación de texto multilingüe inglés-chino: útil para traducción y redacción en ambos idiomas, en particular en entornos que mezclan documentación en inglés y chino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad en la información disponible. El autor indica explícitamente que no ha medido la cuantización frente a los pesos originales y que no ofrece cifra de calidad.

Sí se publican mediciones de velocidad en bloomery 0.4.17 sobre una RTX 5090 a 600 W con un Threadripper PRO 5975WX de 32 núcleos y 256 GB de DDR4:

| Prompt (tokens) | Tiempo de lectura | Tokens/s escritura |
|---|---:|---:|
| 444 | 2,1 s | 58,3 tok/s |
| 1.350 | 3,2 s | 69,7 tok/s |
| 3.737 | 5,5 s | 60,7 tok/s |
| 14.419 | 14,1 s | 65,1 tok/s |

Con el borrador DSpark, la velocidad de escritura pasa de 43,0 a 58,9 tok/s (media geométrica sobre cuatro textos: una prueba, código, un chat en inglés y un texto en coreano, 256 tokens cada uno). Con el fork XylolabsInc/llama.cpp sin borrador y contexto de 32.768 tokens, los tiempos de lectura son de 4,7, 6,3, 7,9 y 18,5 s, y la escritura es de 30,7 tok/s.

## Requisitos de hardware

- VRAM: una GPU NVIDIA de 32 GB. Los pesos de los expertos residen en memoria del sistema. El autor solo ha probado en una RTX 5090 con 256 GB de RAM; no ha probado configuraciones menores.
- Memoria del sistema: los 12 shards suman 183,2 GB más el borrador de 3,89 GB, por lo que la cantidad de RAM debe cubrir los pesos cargados. Se recomienda almacenamiento SSD.
- Opciones de despliegue: bloomery 0.4.17 o superior (obligatorio), o el fork XylolabsInc/llama.cpp en el commit `360f8500e`. El `llama.cpp` principal no abre este modelo.
- Latencia estimada: lectura de prompts de 2,1 a 14,1 s según longitud (hasta 239.477 tokens en 244 s), escritura de ~58-70 tok/s con borrador en RTX 5090.
- Restricciones conocidas: con `--parallel 2` o más, el borrador DSpark se desactiva. La caché de atención se guarda en 4 bits y, a partir de 8.192 posiciones, compite por espacio con los expertos en la tarjeta.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| midagedev/Ling-3.3-flash-GGUF (este) | ≈560B | ≈25B | 262.144 en bloomery | MIT | GGUF, 187,1 GB de repo |
| inclusionAI/Ling-3.3-flash (original) | ≈560B | ≈25B | no disponible | MIT | Pesos FP8 en el Hub |
| inclusionAI/Ling-3.3-flash-dspark | no disponible | no disponible | no disponible | incluida en Ling-3.3-flash | GGUF/Q4_K_M del borrador, 3,89 GB |

No se dispone de información sobre otros modelos comparables de la misma categoría en los datos proporcionados.

## Limitaciones y advertencias

- Pérdida de calidad no medida: la cuantización reduce la mayoría de los pesos de expertos a unos dos bits (IQ2_XXS). El autor advierte de que las respuestas serán peores que con los pesos originales y recomienda probarlo antes de usarlo en producción.
- El borrador DSpark publicado en `main` (2026-12-25) contiene páginas de ceros; bloomery rechaza ese borrador por nombre. Debe usarse la revisión `5f452e1905d30e78829b2fb0b3bdd9ad461c80db`.
- Idiomas limitados a inglés y chino; el soporte de otros idiomas no está garantizado.
- Sin soporte de visión ni vídeo en bloomery 0.4.17 (la torre de visión no se lee).
- Sin soporte de la fase Spark en bloomery 0.4.17.
- La decodificación especulativa (DSpark) se desactiva con `--parallel 2` o más.
- Riesgo de alucinación estándar en modelos de lenguaje; no hay evaluación de fiabilidad documentada para esta cuantización.
- La licencia MIT de los pesos originales se mantiene; los cambios realizados (cuantización GGUF y conversión del borrador) se documentan en el repositorio.
- Hardware exigente: 183,2 GB de pesos en disco y suficiente RAM del sistema para alojar los expertos.
- Dependencia de una herramienta específica (bloomery) o de un fork de llama.cpp; no es compatible con el `llama.cpp` principal.

## Enlaces

- Hugging Face: https://huggingface.co/midagedev/Ling-3.3-flash-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Borrador DSpark: https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark
- Herramienta bloomery: https://github.com/midagedev/bloomery
- Fork compatible de llama.cpp: https://github.com/XylolabsInc/llama.cpp
