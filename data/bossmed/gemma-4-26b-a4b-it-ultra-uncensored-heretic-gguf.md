# bossmed/gemma-4-26B-A4B-it-ultra-uncensored-heretic-GGUF

## Resumen

`bossmed/gemma-4-26B-A4B-it-ultra-uncensored-heretic-GGUF` es un espejo de respaldo publicado en Hugging Face de una cuantización GGUF derivada del modelo `gemma-4-26B-A4B-it`, en su variante denominada "ultra-uncensored-heretic". El autor del repositorio es `bossmed`, y el modelo original del que procede la cuantización es `llmfan46/gemma-4-26B-A4B-it-ultra-uncensored-heretic-GGUF`. Se trata, por tanto, de una redistribución de pesos ya cuantizados, no de un entrenamiento nuevo.

El nombre indica que se basa en un modelo Gemma de cuarta generación con arquitectura MoE (26B de parámetros totales y aproximadamente 4B activos, según la nomenclatura A4B), ajustado para eliminar o reducir los mecanismos de rechazo ("uncensored") y con modificaciones adicionales ("heretic"). Los metadatos del Hub confirman 25.233.142.046 parámetros en los pesos completos y un tamaño de repositorio de 18,0 GB, coherente con un conjunto de ficheros GGUF en varias cuantizaciones.

La relevancia de este repositorio es limitada: se trata de un espejo con 0 descargas y 0 likes en el momento de la consulta, sin model card técnica propia más allá de una línea que remite al repositorio original. Para evaluar el modelo conviene acudir a la fuente original y a la documentación de Gemma 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida de la nomenclatura A4B); detalles no disponibles |
| Parametros totales | 25.233.142.046 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo. La nomenclatura `26B-A4B` sugiere un transformer con mezcla de expertos (MoE) de 26 mil millones de parámetros totales y aproximadamente 4 mil millones activos por token, pero no se proporcionan detalles sobre número de capas, dimensión oculta, número de expertos, mecanismo de atención ni estrategia de enrutamiento.

Tampoco se documenta el proceso de entrenamiento: no hay datos sobre número de tokens, composición del dataset, fases de preentrenamiento, ajuste supervisado, RLHF o DPO. El sufijo "ultra-uncensored-heretic" indica que el modelo ha pasado por alguna forma de modificación de alineamiento (abliteración o fine-tuning para reducir rechazos), pero el repositorio no describe la metodología empleada. Al ser un espejo de cuantizaciones GGUF, no se ha realizado ningún entrenamiento adicional en este repositorio.

## Capacidades

- Generación de texto conversacional, según el tag `conversational` del Hub.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- Capacidades de razonamiento, código o matemáticas: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas no está informado).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Comportamiento "uncensored": el nombre indica una reducción deliberada de rechazos, sin documentación técnica que lo respalde.

## Casos de uso

- Evaluación comparativa de cuantizaciones GGUF: el repositorio contiene varios ficheros GGUF del mismo modelo base, lo que permite medir el impacto de la cuantización en perplejidad, latencia y calidad de respuesta en un mismo entorno de ejecución.
- Despliegue local en estaciones de trabajo: al estar en formato GGUF, el modelo puede cargarse con llama.cpp u Ollama en equipos con GPU de consumo, siempre que el tamaño de la cuantización elegida encaje en la VRAM disponible.
- Experimentación con modelos desalineados: útil para investigadores que estudian el efecto de eliminar mecanismos de rechazo en la tasa de respuestas dañinas, la utilidad percibida y la deriva de estilo.
- Generación de texto conversacional en entornos aislados: el tag `conversational` y la compatibilidad con endpoints permiten integrarlo en prototipos de chat sin conexión a servicios externos.
- Pruebas de seguridad y red-teaming: como modelo con rechazos reducidos, puede emplearse como referencia en evaluaciones de robustez de filtros y clasificadores de contenido.
- Archivado y replicación: al ser un espejo de respaldo, sirve para garantizar la disponibilidad de los pesos si el repositorio original se retira o cambia de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. El repositorio ocupa 18,0 GB en total, repartidos entre varias cuantizaciones; una cuantización Q4 de un modelo de ~25B suele situarse en torno a 14-16 GB, y una Q8 en torno a 26-28 GB, pero estos valores son estimaciones generales, no datos del repositorio.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, una cuantización de 4 bits podría caber en GPUs de consumo con 16-24 GB (RTX 4080, RTX 4090), y las cuantizaciones mayores requerirían A100 40/80 GB o H100.
- Cabe en GPU de consumo: probablemente sí en cuantizaciones bajas, sin confirmación del autor.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con la infraestructura de endpoints de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| bossmed/gemma-4-26B-A4B-it-ultra-uncensored-heretic-GGUF | 25,2B totales (activos no disponibles) | no disponible | apache-2.0 | Espejo en HF, 0 descargas |
| llmfan46/gemma-4-26B-A4B-it-ultra-uncensored-heretic-GGUF | no disponible | no disponible | no disponible | Repositorio original referenciado |
| Gemma 4 26B-A4B-it (base) | ~26B totales | no disponible | no disponible | Modelo base de Google |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El repositorio es un espejo de respaldo con 0 descargas y 0 likes; no hay evidencia de uso ni de validación por parte de la comunidad.
- La model card no aporta información técnica: no hay datos de arquitectura, entrenamiento, idiomas ni benchmarks.
- El sufijo "uncensored" implica una reducción deliberada de rechazos; en producción aumenta el riesgo de generar contenido dañino, sesgado o inapropiado, y puede incumplir políticas de uso aceptable.
- La licencia declarada es apache-2.0, pero el modelo deriva de Gemma 4, cuyos términos originales pueden imponer restricciones adicionales; conviene verificar la licencia del modelo base antes de un uso comercial.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto e idioma: no disponibles.
- El campo de idiomas no está informado en el Hub, por lo que no se puede confirmar el soporte multilingüe.
- Al tratarse de cuantizaciones GGUF, la calidad puede degradarse respecto a los pesos originales en precisión completa, especialmente en cuantizaciones bajas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bossmed/gemma-4-26B-A4B-it-ultra-uncensored-heretic-GGUF
- Repositorio original referenciado en la model card: https://huggingface.co/llmfan46/gemma-4-26B-A4B-it-ultra-uncensored-heretic-GGUF
