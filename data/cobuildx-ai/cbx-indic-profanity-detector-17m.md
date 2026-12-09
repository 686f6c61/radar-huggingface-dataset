# CobuildX-AI/cbx-indic-profanity-detector-17M

## Resumen

El cbx-indic-profanity-detector-17M es un clasificador de contenido ofensivo desarrollado por CobuildX-AI, diseñado para detectar profanidad, insultos, discurso de odio y contenido sexual en 12 idiomas de la India (hindi, bengalí, maratí, tamil, telugu, kannada, malayalam, gujarati, punyabí, odia, asamés y urdu) además de inglés. El modelo acepta texto en escritura nativa, romanizado y code-mixed, un escenario habitual en redes sociales del subcontinente, y devuelve cuatro etiquetas independientes más un indicador global de ofensividad.

Se trata de un fine-tuning del modelo base jhu-clsp/mmBERT-small, una arquitectura ModernBERT multilingüe, destilado a 16,7 millones de parámetros mediante una tabla de palabras factorizada (rango 128) y la retención de 6 de las 22 capas originales. Con ese tamaño, el modelo está pensado para moderación de contenido a gran escala con coste computacional mínimo: aproximadamente 4 ms por comentario corto en CPU de 8 hilos en fp32 y 17 ms para un fragmento completo de 256 tokens.

La relevancia actual del modelo radica en su enfoque práctico para la moderación multilingüe en un contexto donde la mayoría de los clasificadores de toxicidad están centrados en inglés. Su licencia Apache-2.0 y su reducido tamaño lo hacen desplegable en infraestructura modesta, aunque sus métricas para la etiqueta de odio (F1 0,49) aconsejan usarlo como herramienta de triaje y no como decisor autónomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), destilado de mmBERT-small |
| Parametros totales | 16.677.637 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors, fp32 por defecto) |
| Idiomas soportados | hi, bn, mr, ta, te, kn, ml, gu, pa, or, as, ur, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small (58M parámetros), un encoder ModernBERT multilingüe, y se destila a 16,7M mediante dos mecanismos: una tabla de embeddings de palabras factorizada con rango 128 y la poda de capas, conservando 6 de las 22 capas del modelo original. El resultado es un clasificador multi-etiqueta con cinco cabezas de salida (profanity, insult, hate, sexual y offensive), donde las cuatro primeras son independientes y la quinta es una cabeza separada que actúa como indicador global.

El entrenamiento se realizó sobre un corpus que combina comentarios de redes sociales de los splits de test de los datasets de origen (aproximadamente 300 por idioma, sin datos etiquetados para gujarati, punyabí, odia y asamés) y pasajes web de FineWeb-2. El conjunto de test gold (3.980 textos) fue etiquetado por dos LLMs de forma independiente (Gemma 4 31B y Claude Haiku 5.5) siguiendo una guía de anotación escrita, con Claude Sonnet 5.5 resolviendo desacuerdos; no hubo revisión humana de las etiquetas gold. Los umbrales de decisión se ajustaron sobre validación para maximizar F1: profanity 0,60, insult 0,60, hate 0,28, sexual 0,82 y offensive 0,45.

## Capacidades

- Clasificación multi-etiqueta de texto: devuelve simultáneamente las etiquetas profanity, insult, hate, sexual y offensive, con puntuaciones por etiqueta.
- Detección en escritura nativa, romanizada y texto code-mixed (por ejemplo, hindi escrito en caracteres latinos mezclado con inglés).
- Procesamiento de documentos largos mediante `classify_document`, que divide el texto en fragmentos de 256 tokens y devuelve la puntuación máxima por etiqueta junto con el número de fragmentos marcados.
- Clasificación por lotes: acepta listas de textos y devuelve listas de resultados.
- Umbrales configurables por etiqueta para ajustar el equilibrio precisión/recall según el caso de uso.
- Soporte de CPU y GPU, con inferencia en CPU de aproximadamente 4 ms por comentario corto y 17 ms por fragmento de 256 tokens (8 hilos, fp32).
- Integración con la librería transformers y con text-embeddings-inference (endpoints compatibles).

## Casos de uso

- Moderación de comentarios en redes sociales: el modelo clasifica cada comentario entrante y marca con la etiqueta offensive los que requieren revisión humana, usando las cuatro etiquetas restantes para priorizar y enrutar el caso al equipo adecuado. Su latencia de 4 ms por comentario permite procesar volúmenes altos en CPU.
- Filtrado de contenido en foros y comunidades de la India: al cubrir 12 idiomas y texto romanizado y code-mixed, puede aplicarse a plataformas donde los usuarios alternan escritura nativa y latina sin necesidad de normalización previa.
- Triaje previo a revisión humana: dado que la etiqueta offensive alcanza un recall de 0,89, el modelo puede usarse como primera capa que descarta el contenido limpio y deriva a moderadores solo los casos sospechosos, reduciendo la carga de revisión manual.
- Detección de spam y publicidad sexual: la etiqueta sexual (precisión 0,96, F1 0,85) identifica anuncios de pornografía, escort y sex-chat, útil en plataformas de anuncios clasificados o comentarios públicos.
- Monitorización de comunidades de soporte y salud: el modelo está diseñado para no marcar como ofensivo el contenido de educación sexual, medicina o noticias sobre delitos, lo que permite desplegarlo en foros de salud o ayuda sin generar falsos positivos sistemáticos en esos temas.
- Análisis de toxicidad en investigación social: investigadores pueden procesar corpus multilingües de comentarios para estudiar la prevalencia de insultos y discurso de odio por idioma y región, usando las puntuaciones continuas por etiqueta en lugar de solo el flag binario.
- Prefiltrado en pipelines de anotación: al ser un modelo pequeño (16,7M parámetros) y con licencia Apache-2.0, puede integrarse en pipelines de curación de datos para eliminar contenido ofensivo antes de entrenar otros modelos, con coste de cómputo despreciable.

## Benchmarks y rendimiento

Métricas sobre el conjunto de test gold (3.980 textos, etiquetado por LLMs sin revisión humana):

| Etiqueta | Precisión | Recall | F1 | PR-AUC |
|---|---:|---:|---:|---:|
| profanity | 0,93 | 0,64 | 0,76 | 0,91 |
| insult | 0,89 | 0,52 | 0,66 | 0,83 |
| hate | 0,45 | 0,53 | 0,49 | 0,45 |
| sexual | 0,96 | 0,76 | 0,85 | 0,94 |
| offensive | 0,87 | 0,89 | 0,88 | 0,96 |

La model card menciona además la tasa de textos limpios marcados (sobre 1.693 textos gold sin ninguna etiqueta) y el recall de hate en Hindi HateCheck (2.488 casos de test), pero los valores concretos no están disponibles en la información proporcionada. No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (16,7M parámetros, aproximadamente 67 MB de pesos); en fp16 o cuantización de 8 bits, decenas de MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo no requiere A100 ni H100. Una RTX 4090 o incluso una GTX 1650 pueden ejecutarlo sin problema.
- Cabe en cualquier GPU consumer y en CPU: el caso de uso principal es CPU, con 4 ms por comentario corto y 17 ms por fragmento de 256 tokens en 8 hilos y fp32.
- Opciones de despliegue: transformers (librería nativa), text-embeddings-inference (endpoints compatibles), y el paquete propio `cbx_profanity` con la clase `ProfanityClassifier`. No se mencionan integraciones con vLLM, llama.cpp u Ollama, que además no son adecuadas para un encoder de clasificación.
- Latencia y throughput: 4 ms por comentario corto y 17 ms por fragmento de 256 tokens en CPU (8 hilos, fp32); el throughput en GPU no está disponible.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia estructural, el modelo base jhu-clsp/mmBERT-small (58M parámetros) es la alternativa directa dentro de la misma familia, y la model card menciona otras variantes del propio clasificador (58M y 36M) sin detallar sus métricas. No hay datos disponibles sobre comparaciones con clasificadores de toxicidad multilingües de otros autores.

## Limitaciones y advertencias

- El modelo es una ayuda para revisión de contenido, no un juez: la model card indica explícitamente que no debe usarse para decidir sobre personas ni como única instancia de moderación.
- La etiqueta hate tiene un rendimiento bajo (F1 0,49, precisión 0,45), por lo que no es fiable para detección automática de discurso de odio sin revisión humana.
- Las etiquetas profanity e insult tienen recall limitado (0,64 y 0,52 respectivamente): el modelo es preciso cuando marca, pero deja pasar muchos casos.
- Los textos gold fueron etiquetados por LLMs sin revisión humana, por lo que las métricas reportadas contienen errores de anotación.
- No hay datos de entrenamiento etiquetados para gujarati, punyabí, odia y asamés, lo que probablemente reduce el rendimiento en esos idiomas.
- El modelo solo ve el texto: no tiene acceso a la conversación, la imagen o el vídeo a los que se refiere un comentario, lo que puede generar falsos positivos o negativos en contextos dependientes de la referencia.
- La ventana de contexto es de 256 tokens; los textos más largos se truncan, y para documentos largos hay que usar `classify_document`.
- Ajustar los umbrales a la baja para aumentar el recall multiplica la proporción de textos limpios marcados (según la model card, triplica esa tasa en sus pruebas).
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de clasificaciones erróneas en textos ambiguos, sarcásticos o que mencionan palabras ofensivas sin usarlas como insulto.
- La licencia Apache-2.0 permite uso comercial, pero la model card remite a la sección de uso previsto y descargo de responsabilidad antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CobuildX-AI/cbx-indic-profanity-detector-17M
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Hindi HateCheck (Röttger et al. 2022): referencia citada en la model card, sin enlace directo disponible en la información proporcionada.
- FineWeb-2: dataset citado en la model card, sin enlace directo disponible en la información proporcionada.
