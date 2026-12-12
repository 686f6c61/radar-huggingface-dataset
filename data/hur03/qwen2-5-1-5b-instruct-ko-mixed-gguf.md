# hur03/qwen2.5-1.5b-instruct-ko-mixed-gguf

## Resumen

Este repositorio contiene una colección de ocho variantes GGUF cuantizadas del modelo Qwen2.5-1.5B-Instruct, desarrolladas por el usuario hur03 con el objetivo de optimizar la inferencia en dispositivos móviles. Se trata de un trabajo experimental de cuantización de precisión mixta: todas las variantes parten de una base Q4_0 y aplican protección selectiva de tensores concretos (capas de atención, FFN, proyecciones K y V) en F16 o Q8_0 para preservar la calidad del modelo original. El modelo base es un transformer denso de 1.500 millones de parámetros desarrollado por Alibaba Qwen, con 1.543.714.304 parámetros reales según los pesos en safetensors.

La relevancia de este repositorio radica en su enfoque metodológico: no se limita a publicar una cuantización estándar, sino que presenta siete candidatos con distintas estrategias de protección de tensores, evaluados con métricas de perplejidad (PPL), divergencia KL, acuerdo top-1, benchmarks coreanos (KoBEST, KMMLU) y velocidad de decodificación tanto en CPU de Mac como en un iPhone 17 Pro. Esto permite a desarrolladores elegir el compromiso óptimo entre tamaño, calidad y latencia para despliegue móvil.

El contexto de uso es claramente el coreano: se emplea una imatrix específica para coreano y se evalúa con conjuntos de test coreanos e ingleses. La licencia Apache 2.0 del modelo base se mantiene, lo que facilita su uso comercial con las obligaciones habituales de atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), derivado cuantizado a GGUF |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | Q4_0 base con tensores selectivos en F16 o Q8_0 (variantes C3, C4, C5, C6, C7, T1, T2) |
| Idiomas soportados | Coreano e ingles (evaluado en ambos; el modelo base es multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors para el modelo base original) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-1.5B-Instruct, un transformer denso decoder-only de 1.500 millones de parámetros entrenado por Alibaba Qwen. La arquitectura incluye atención con RoPE, normalización RMSNorm y capas FFN con activación SwiGLU, además de un proceso de ajuste por instrucciones (instruction tuning) sobre el modelo base. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original.

La innovación de este repositorio no reside en el entrenamiento, sino en la cuantización: se parte de una cuantización Q4_0 con imatrix coreana y se seleccionan tensores específicos para mantenerlos en mayor precisión. Las variantes protegen combinaciones distintas: la capa 0 de salida de atención, capas FFN concretas (1, 26, 27), proyecciones V (capas 18, 23) y proyecciones K (capa 20). La variante C7 mantiene esos tensores en Q8_0 en lugar de F16, logrando un tamaño menor (934,3 MiB) con métricas de calidad muy próximas a las variantes F16. Las variantes T1 y T2 corresponden a experimentos de equipos externos con criterios de selección diferentes (selección de cabezas aproximada por capa en T2).

## Capacidades

- Generación de texto conversacional multi-turno, heredada del ajuste de instrucciones de Qwen2.5-1.5B-Instruct.
- Razonamiento básico y respuesta a preguntas (evaluado con BoolQ y COPA en la model card).
- Comprensión lectora y sentido común en coreano (KoBEST HellaSwag/SentiNeg) e inglés.
- Capacidad multilingüe limitada al coreano e inglés según la evaluación realizada; el modelo base soporta más idiomas, pero no se validan en esta ficha.
- No se documenta soporte de tool calling, function calling ni capacidades de agente en la información proporcionada.
- No se documenta soporte de visión, audio ni modo thinking.
- Inferencia optimizada para CPU y dispositivos móviles gracias al formato GGUF y a las cuantizaciones de bajo bit.

## Casos de uso

- Asistentes conversacionales en aplicaciones móviles: las variantes C7 y C5 caben en menos de 1 GiB y alcanzan 62,6 y 58,4 tok/s en un iPhone 17 Pro, lo que permite integrarlas en apps de chat sin conexión con latencia aceptable para respuestas cortas.
- Traducción y procesamiento de texto coreano en dispositivos: la imatrix específica para coreano y la evaluación con KoBEST y KMMLU hacen que estas variantes sean adecuadas para tareas de clasificación, análisis de sentimiento y respuesta a preguntas en coreano.
- Prototipado rápido en entornos con recursos limitados: el tamaño reducido (894-1068 MiB) permite ejecutar el modelo en portátiles sin GPU dedicada mediante llama.cpp u Ollama, facilitando pruebas de concepto.
- Evaluación comparativa de técnicas de cuantización: el repositorio incluye métricas detalladas (PPL, KLD, acuerdo top-1, velocidad, RSS) que sirven como referencia para investigadores que estudien selección de tensores en cuantización mixta.
- Generación de texto en inglés para tareas de sentido común y QA: los resultados en BoolQ (66-68%) y COPA (57-58%) indican un rendimiento moderado adecuado para tareas no críticas.
- Filtrado y clasificación de contenido en pipelines ligeros: el modelo puede emplearse para etiquetado o moderación de texto en coreano e inglés donde no se requiera alta precisión.
- Despliegue en entornos edge con restricciones de memoria: el pico de RSS en Mac oscila entre 1125 y 1298 MiB, lo que permite ejecución en dispositivos con 2 GB de RAM disponible.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor. La pérdida PPL se expresa como incremento porcentual medio respecto a la referencia F16 en tres grupos de test coreanos e ingleses. KoBEST se mide en porcentaje de acierto. La velocidad de decodificación en Mac corresponde a CPU del equipo de evaluación; la de teléfono es la media de dos ejecuciones en PocketPal (PP 512, TG 128, 3 repeticiones) en un iPhone 17 Pro.

| Candidato | Tamano (MiB) | PPL coreano | PPL ingles | BoolQ | COPA | Decode Mac (tok/s) | RSS pico Mac (MiB) | Decode telefono (tok/s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| F16 (referencia) | 2950,4 | 0,00% | 0,00% | 67,24% | 58,50% | 37,5 | 3181 | no disponible |
| base | 894,1 | 9,01% | 7,08% | 66,38% | 58,10% | 75,5 | 1125 | 65,0 |
| C6_max | 1067,9 | 7,33% | 6,32% | 67,24% | 57,90% | 66,9 | 1298 | 55,7 |
| C5_core3_small | 1011,3 | 7,54% | 6,46% | 66,95% | 58,20% | 65,7 | 1242 | 58,4 |
| C7_core3_small_q8 | 934,3 | 7,53% | 6,47% | 67,17% | 58,20% | 66,1 | 1165 | 62,6 |
| C3_core_late | 1012,2 | 7,69% | 5,95% | 67,38% | 58,40% | 67,8 | 1243 | 57,5 |
| C4_core3 | 1009,7 | 7,80% | 6,70% | 67,31% | 58,10% | 68,2 | 1240 | 58,6 |
| T1_teamB | 951,2 | 7,92% | 6,38% | 68,80% | 57,90% | 70,6 | 1182 | 60,6 |
| T2_teamC | 964,2 | 7,39% | 6,14% | 68,73% | 57,30% | 71,4 | 1195 | 59,6 |

Métricas de fidelidad respecto a F16 en texto coreano:

| Candidato | KLD coreano | Acuerdo top-1 coreano | Acuerdo top-1 ingles |
|---|---:|---:|---:|
| base | 0,120 | 82,4% | 84,9% |
| C7_core3_small_q8 | 0,099 | 84,0% | 86,3% |
| C5_core3_small | 0,099 | 84,0% | 86,3% |
| C6_max | 0,096 | 84,2% | 86,2% |
| C4_core3 | 0,100 | 83,8% | 86,1% |
| C3_core_late | 0,103 | 83,8% | 86,2% |
| T2_teamC | 0,096 | 84,1% | 86,1% |
| T1_teamB | 0,105 | 83,6% | 85,8% |

En KoBEST HellaSwag/SentiNeg y en un subconjunto de 2.250 preguntas de KMMLU no se observaron diferencias más allá del error estándar entre los modelos cuantizados. Según las métricas de modelado de lenguaje, C7_core3_small_q8 es el más eficiente y T2_teamC el más cercano a F16.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser cuantizaciones GGUF de 894-1068 MiB, la memoria necesaria es aproximadamente el tamaño del archivo más overhead. El pico de RSS medido en Mac oscila entre 1125 y 1298 MiB según la variante.
- GPU recomendadas: no requiere GPU dedicada; está diseñado para CPU y dispositivos móviles. Puede ejecutarse en cualquier GPU con al menos 2 GB de VRAM libre si se usa un backend compatible con GGUF (por ejemplo, llama.cpp con CUDA o Metal).
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con 2 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.), aunque el rendimiento óptimo se obtiene en CPU o en Apple Silicon por Metal.
- Opciones de despliegue: llama.cpp, Ollama, PocketPal (medido en iPhone 17 Pro), y cualquier runtime compatible con GGUF. El repositorio incluye la etiqueta endpoints_compatible, lo que sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: 65,0 tok/s en iPhone 17 Pro para la variante base; 62,6 tok/s para C7; 55,7 tok/s para C6_max. En CPU de Mac, entre 65,7 y 75,5 tok/s según variante. La decodificación en Mac es más rápida que en teléfono para la base (75,5 vs 65,0 tok/s), pero las variantes protegidas rinden mejor en Mac que en teléfono en términos relativos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| hur03/qwen2.5-1.5b-instruct-ko-mixed-gguf (este) | 1,54B | no disponible | Apache 2.0 | GGUF (Q4_0 mixto) | Cuantización experimental con imatrix coreana y proteccion selectiva de tensores |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | 32.768 (según documentación del modelo base) | Apache 2.0 | safetensors | Modelo original sin cuantizar; referencia F16 en la model card |
| Qwen/Qwen2.5-1.5B-Instruct-GGUF (oficial) | 1,54B | 32.768 (según documentación del modelo base) | Apache 2.0 | GGUF (Q4_0, Q4_K_M, Q8_0, etc.) | Cuantizaciones estándar sin imatrix específica para coreano |
| huihui-ai/Qwen2.5-1.5B-Instruct-abliterated | 1,54B | 32.768 (según documentación del modelo base) | Apache 2.0 | safetensors | Variante sin censura; no comparable en calidad coreana |

La comparativa directa con cuantizaciones oficiales de Qwen2.5-1.5B-Instruct no está disponible en la información proporcionada, ya que la model card solo compara contra la referencia F16 del mismo modelo. No se dispone de datos de benchmarks de modelos alternativos en la información suministrada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al derivar de Qwen2.5-1.5B-Instruct, hereda los sesgos del modelo base, no evaluados en esta ficha.
- Riesgo de alucinación: no se han publicado métricas de alucinación. El modelo base es de tamaño reducido (1,5B), lo que incrementa el riesgo de respuestas incorrectas en tareas de conocimiento factual.
- Limitaciones de contexto e idioma: la evaluación se limita a coreano e inglés. No se confirma la longitud de contexto efectiva tras la cuantización; el modelo base soporta 32.768 tokens, pero no se valida en esta ficha.
- Problema de repetición en generación larga en coreano: en 200 problemas de GSM8K coreano (greedy, 512 tokens, Mac), la tasa de bucles de repetición fue del 3,0% para F16, 7,5% para la base, 12,5% para C7 y 14,0% para T2 (test de signos emparejado frente a base: p=0,03 y p=0,002). La selección de tensores basada en PPL no mejoró, sino que empeoró, la repetición en generación larga. La precisión fue de aproximadamente el 8% para todos los modelos, incluido F16. Se recomienda validar la calidad de generación y considerar una penalización por repetición antes del despliegue.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías. No se especifican restricciones adicionales en la model card.
- Caveat para producción: son derivados cuantizados experimentales; el autor recomienda validar rendimiento y memoria en el teléfono objetivo antes del despliegue. Las mediciones de velocidad y RSS son de referencia en un Mac de evaluación y pueden diferir en otros dispositivos.
- El repositorio tiene 0 likes y 3690 descargas, lo que sugiere adopción limitada y ausencia de validación comunitaria extensa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hur03/qwen2.5-1.5b-instruct-ko-mixed-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Documentación de Qwen2.5: no disponible en la información proporcionada
- Paper de Qwen2.5: no disponible en la información proporcionada
- Repositorio de llama.cpp: no disponible en la información proporcionada
- PocketPal (runtime móvil): no disponible en la información proporcionada
- Archivo de métricas stage4_final_ko.csv: mencionado en la model card, no se proporciona enlace directo
