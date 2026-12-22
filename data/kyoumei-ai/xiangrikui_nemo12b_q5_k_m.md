# Kyoumei-Ai/xiangrikui_nemo12b_Q5_K_M

## Resumen

Xiangrikui (向日葵) es un modelo conversacional en japonés e inglés obtenido mediante ajuste fino de `cyberagent/Mistral-Nemo-Japanese-Instruct-2408`, un transformer de 12.247 millones de parámetros. Lo publica el usuario Kyoumei-Ai en Hugging Face como cuantización GGUF Q5_K_M del modelo ajustado, con un tamaño de repositorio de 8,7 GB. El objetivo declarado es mejorar la naturalidad de la conversación: turn-taking, arranques proactivos de conversación y tono flexible, evitando preámbulos rígidos de asistente.

El ajuste se realizó sobre el dataset Stella, al que se añadieron 13 entradas de "disparadores de habla autónoma" (autonomous speech triggers) cuyo contenido concreto no se ha divulgado. El modelo está pensado para compañeros de IA locales, asistentes de escritorio con voz y entornos de streaming interactivo donde se busca un ritmo humano y comentarios espontáneos.

Es relevante porque demuestra un patrón de ajuste muy específico sobre una base japonesa ya existente (Mistral-Nemo-Japanese-Instruct-2408) y porque el autor afirma que mantiene la naturalidad incluso en cuantizaciones agresivas como Q4, algo útil para despliegue en hardware de consumo. La licencia es Apache 2.0 y el modelo se publica en formato GGUF listo para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Mistral-Nemo), ajuste fino de `cyberagent/Mistral-Nemo-Japanese-Instruct-2408` |
| Parametros totales | 12.247.802.880 (12B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q5_K_M (esta publicacion); el autor menciona que el ajuste tolera Q4 |
| Idiomas soportados | ja, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Mistral-Nemo a través de la base `cyberagent/Mistral-Nemo-Japanese-Instruct-2408`, que a su vez parte de Mistral-Nemo (12B). No se detallan en la información disponible ni el número de tokens de entrenamiento, ni la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO en el ajuste de Kyoumei-Ai.

El ajuste fino de Kyoumei-Ai se realizó sobre el dataset Stella, ampliado con 13 entradas de disparadores de habla autónoma. Según la model card, esas entradas están diseñadas para que el modelo inicie y continúe conversaciones de forma natural durante momentos de silencio o tareas en curso, sin recurrir a preámbulos genéricos de asistente. El autor indica que el ajuste está calibrado para conservar la formulación natural y el seguimiento de instrucciones en cuantizaciones bajas (Q4), y que, aunque el entrenamiento es principalmente en japonés, la base multilingüe de Mistral-Nemo permite respuestas naturales también con prompts en inglés. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto conversacional en japonés e inglés.
- Turn-taking natural y arranques proactivos de conversación mediante los 13 disparadores de habla autónoma.
- Evitación de preámbulos rígidos de asistente ("分かりました", "了解しました") en favor de respuestas más naturales.
- Seguimiento de instrucciones conversacionales, con comportamiento estable incluso en cuantizaciones Q4.
- Soporte de roleplay y conversación de compañero, según las etiquetas de la model card.
- Capacidad multilingüe experimental en inglés aprovechando la base Mistral-Nemo.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Compañero de IA local: el modelo puede mantener conversaciones multi-turno en japonés con arranques espontáneos durante pausas, gracias a los disparadores de habla autónoma, lo que encaja con el uso previsto por el autor.
- Asistente de escritorio con voz: integrado en un pipeline de STT/TTS, el modelo genera respuestas sin preámbulos rígidos, adecuado para interacción por voz en tiempo real.
- Streaming interactivo con personaje: la etiqueta roleplay y la naturalidad en el turn-taking permiten mantener un personaje conversacional en directo sin guiones cerrados.
- Evaluación de ajustes conversacionales: sirve como caso de estudio de ajuste fino específico sobre Mistral-Nemo-Japanese-Instruct-2408 con datos de disparadores de habla.
- Despliegue en hardware de consumo: al publicarse en GGUF Q5_K_M y tolerar Q4, puede ejecutarse en equipos con GPU modesta mediante llama.cpp u Ollama.
- Prototipado multilingüe ja/en: útil para probar respuestas naturales en inglés con prompts experimentales aprovechando la base multilingüe de Mistral-Nemo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio GGUF Q5_K_M ocupa 8,7 GB, por lo que la inferencia requiere aproximadamente 9-11 GB de VRAM según el contexto y el overhead del runtime; en Q4 el autor indica que el modelo mantiene calidad, lo que reduciría el requisito a unos 7-8 GB.
- GPU recomendadas: no hay datos específicos publicados; por tamaño, cabría en RTX 3090, RTX 4090, A100 o H100, y en GPUs de consumo de 12 GB o más en Q5_K_M.
- ¿Cabe en consumer GPU?: sí, previsiblemente en tarjetas de 12 GB o más con Q5_K_M y en tarjetas de 8 GB con cuantizaciones Q4.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes compatibles con GGUF; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Xiangrikui (Q5_K_M) | 12B | no disponible | ja, en | Apache 2.0 | GGUF | Ajuste conversacional con disparadores de habla autónoma |
| cyberagent/Mistral-Nemo-Japanese-Instruct-2408 | 12B | no disponible | ja, en | no disponible en la informacion | safetensors (base) | Modelo base del ajuste |
| Mistral-Nemo (original) | 12B | no disponible | multilingüe | Apache 2.0 | safetensors | Base multilingüe de Mistral AI |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un ajuste sobre datos conversacionales en japonés, pueden aparecer sesgos propios del dataset Stella y del modelo base.
- Riesgo de alucinación: no evaluado; el ajuste está orientado a naturalidad conversacional, no a precisión factual.
- Limitaciones de contexto e idioma: el entrenamiento es principalmente en japonés; el inglés se describe como experimental. La longitud de contexto no está documentada en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `cyberagent/Mistral-Nemo-Japanese-Instruct-2408` y del dataset Stella.
- Caveats para producción: el contenido de los 13 disparadores de habla autónoma es privado, lo que dificulta auditar el comportamiento proactivo; el modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria; la model card no documenta benchmarks ni evaluación de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/Kyoumei-Ai/xiangrikui_nemo12b_Q5_K_M
- Modelo base: https://huggingface.co/cyberagent/Mistral-Nemo-Japanese-Instruct-2408
