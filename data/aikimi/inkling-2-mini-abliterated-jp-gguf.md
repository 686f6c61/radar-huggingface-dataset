# Aikimi/Inkling-2-Mini-Abliterated-JP-GGUF

## Resumen

Inkling-2-Mini-Abliterated-JP-GGUF es una adaptación al japonés del modelo Huihui-Inkling-2-Mini-abliterated, distribuida por el usuario Aikimi en formato GGUF. Se trata de un ajuste fino orientado a instrucciones, diálogo y comprensión lectora en japonés, construido sobre una versión "abliterated" del modelo original (es decir, con las capas de rechazo atenuadas por huihui-ai). El resultado es un modelo conversacional de aproximadamente 26.070 millones de parámetros, publicado bajo licencia Apache 2.0 y pensado, según el autor, como versión de prueba para investigación y validación funcional.

La relevancia de esta ficha radica en dos factores: por un lado, ofrece una vía práctica de ejecutar un modelo de ~26B en hardware de consumo mediante cuantización GGUF (desde IQ1 hasta BF16, con 18 variantes publicadas); por otro, documenta con detalle inusual un proceso de ajuste fino sobre datos japoneses, con métricas de perplejidad (PPL) y pruebas de extracción de respuestas antes y después del ajuste. El modelo base hereda el comportamiento "abliterated", lo que implica una reducción deliberada de las negativas a responder, con los riesgos asociados que el propio autor reconoce.

El repositorio ocupa 287,7 GB e incluye 18 formatos cuantizados más BF16. La fecha de creación indicada es 2026-12-01 y la de actualización 2026-12-02. El modelo está etiquetado como compatible con endpoints y orientado a generación de texto conversacional en japonés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalle de capas y atención no disponible) |
| Parametros totales | 26.070.385.152 (~26,07 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de llama.cpp usa `-c 4096` |
| Tipos de cuantizacion | 18 formatos: UD-IQ1_S, UD-IQ1_M, UD-IQ2_XXS, GSQ-RCO-IQ2_S, UD-Q2_K_XL, GSQ-RCO-Q2_K_XL, GSQ-RCO-IQ3_XXS, GSQ-RCO-IQ3_S, UD-IQ3_XXS, UD-Q3_K_XL, UD-IQ4_XS, UD-Q4_K_M, IQ4_NL, NVFP4, UD-Q4_K_XL, UD-Q8_K_XL, Q8_0 y BF16 |
| Idiomas soportados | Japonés (ja); el ajuste se centra en japonés y se reporta una prueba comparativa en inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors solo como referencia del recuento de parámetros) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (número de capas, tipo de atención, uso de GQA, etc.), más allá de tratarse de un transformer de ~26B parámetros. El modelo procede de una cadena de derivaciones: el original Inkling-2-Mini, la variante abliterated de huihui-ai y, finalmente, el ajuste japonés de Aikimi sobre los pesos GGUF. El ajuste se aplicó directamente sobre las representaciones cuantizadas, ya que el autor reporta resultados de PPL para cada uno de los 18 formatos por separado, comparando cada GGUF ajustado con su equivalente original sin ajustar.

El entrenamiento se orientó a instrucciones, diálogo y comprensión lectora en japonés. Los datos de evaluación (no necesariamente de entrenamiento) incluyen 134 muestras japonesas (11.108 tokens) con subconjuntos de instrucciones tipo Aya (60), diálogo OASST (10), lectura/extracción JaQuAD (24) y continuación de artículos JaQuAD (40), además de 24 muestras de diálogo en inglés para comparación. No se especifica el volumen total de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. Cuatro formatos (UD-IQ1_S, GSQ-RCO-IQ2_S, GSQ-RCO-Q2_K_XL, GSQ-RCO-IQ3_XXS) requirieron un segundo ajuste usando continuación de artículos, tras no alcanzar el criterio inicial.

## Capacidades

- Generación de texto conversacional en japonés, con ajuste específico para instrucciones y diálogo multi-turno.
- Comprensión lectora y extracción de respuestas a partir de texto (evaluado con JaQuAD, respuestas de hasta 36 tokens).
- Razonamiento de sentido común en japonés (evaluado con JCommonsenseQA en formato de cinco opciones).
- Generación de textos con restricciones de formato: el autor prueba tareas de microrrelato, avisos de cierre, aplicación de correcciones, reescritura en keigo (lenguaje honorífico), cálculo de presupuesto y resumen con límite de longitud.
- Capacidad conversacional en inglés (verificada solo como comparación de PPL, sin ajuste específico).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con el ecosistema llama.cpp.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Asistentes conversacionales en japonés para investigación: el ajuste mejora la PPL de diálogo OASST un 13,95 % (de 7,935 a 6,828) en UD-Q4_K_XL, lo que lo hace adecuado para prototipos de chat en japonés sobre hardware modesto.
- Extracción de respuestas sobre documentos japoneses: con 16/24 aciertos en JaQuAD en UD-Q4_K_XL (frente a 14/24 antes del ajuste), sirve para tareas de question answering extractivo con respuestas de hasta 36 tokens.
- Generación de textos administrativos y avisos: la prueba de "aviso de cierre" pasó de fallar a aprobar en UD-Q3_K_XL y UD-Q4_K_XL, lo que lo hace útil para borradores de comunicaciones formales en japonés.
- Reescritura en registro honorífico (keigo): una de las seis tareas de generación evaluadas; útil para adaptar textos a contextos corporativos japoneses.
- Resumen con restricción de longitud: la tarea de "texto breve conservando puntos clave" forma parte de la batería de generación, aplicable a condensación de informes.
- Despliegue local en estaciones de trabajo con GPU de consumo: los formatos UD-Q3_K_XL (13,63 GB) y UD-Q4_K_XL (17,63 GB) permiten ejecución en GPUs de 16-24 GB de VRAM con llama.cpp.
- Evaluación comparativa de cuantizaciones: el repositorio publica métricas por formato, lo que permite elegir el compromiso tamaño/calidad para un pipeline concreto.

## Benchmarks y rendimiento

Los datos publicados son métricas internas del autor (PPL y aciertos en pruebas propias), no benchmarks estándar de la comunidad. Se reproducen a continuación los resultados de los formatos más relevantes; el resto está en la model card.

| Formato | PPL japonés (antes → después) | Cambio PPL | JCommonsenseQA /64 | JaQuAD extracción /24 | Instrucciones cortas /6 |
|---|---:|---:|---:|---:|---:|
| UD-Q4_K_XL | 6,169 → 5,422 | -12,10 % | 59 → 59 | 14 → 16 | 2 → 3 |
| UD-Q3_K_XL | 6,171 → 5,434 | -11,95 % | 60 → 59 | 15 → 14 | 2 → 2 |
| UD-Q8_K_XL | 6,143 → 5,390 | -12,25 % | 59 → 59 | 13 → 13 | 2 → 2 |
| Q8_0 | 6,169 → 5,407 | -12,35 % | 59 → 59 | 14 → 16 | 2 → 2 |
| BF16 | 6,155 → 5,394 | -12,36 % | 59 → 59 | 14 → 16 | 2 → 2 |

Desglose por tipo de tarea para UD-Q4_K_XL:

| Tarea | Muestras | PPL (antes → después) | Cambio | IC 95 % |
|---|---:|---:|---:|---:|
| Japonés global | 134 | 6,169 → 5,422 | -12,10 % | -14,82 % a -9,17 % |
| Instrucciones (Aya) | 60 | 5,700 → 4,552 | -20,14 % | -23,55 % a -16,90 % |
| Diálogo (OASST) | 10 | 7,935 → 6,828 | -13,95 % | -22,46 % a -5,11 % |
| Lectura/extracción (JaQuAD) | 24 | 1,470 → 1,383 | -5,93 % | -12,09 % a -1,07 % |
| Continuación de artículo (JaQuAD) | 40 | 6,828 → 6,842 | +0,21 % | -1,04 % a +1,33 % |
| Diálogo en inglés (OASST) | 24 | 5,180 → 5,024 | -3,01 % | -3,95 % a -2,23 % |

En la prueba de generación de seis tareas, UD-Q3_K_XL pasó de 5/6 a 6/6 condiciones cumplidas, y UD-Q4_K_XL de 4/6 a 5/6. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del archivo más overhead de contexto. UD-Q3_K_XL ocupa 13,63 GB y UD-Q4_K_XL 17,63 GB en disco; con contexto de 4.096 tokens, la VRAM necesaria ronda esos valores más un margen de 1-2 GB.
- GPU recomendadas: el autor midió con una GPU T4 de Colab (16 GB) en las pruebas de reajuste. Para UD-Q4_K_XL (17,63 GB) se recomienda una GPU de 24 GB (RTX 3090, RTX 4090, A10G, L4 con margen ajustado) o superior (A100, H100) para contextos largos.
- GPU de consumo: sí cabe en RTX 3090/4090 (24 GB) con UD-Q4_K_XL; en GPUs de 16 GB conviene UD-Q3_K_XL (13,63 GB) o formatos menores (IQ3, Q2). Los formatos IQ1/IQ2 permiten GPUs de 8-12 GB con pérdida de calidad.
- Opciones de despliegue: llama.cpp (probado con el build b12903), descarga vía Hugging Face CLI (`hf download`); al ser GGUF, es compatible con Ollama, llama-cpp-python y otros runners GGUF, aunque no se documentan explícitamente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Inkling-2-Mini-Abliterated-JP (este) | ~26,07 B | no disponible | Apache 2.0 | GGUF (18 variantes) | Ajuste japonés sobre abliterated; métricas PPL propias |
| Huihui-Inkling-2-Mini-abliterated | ~26,07 B (mismo origen) | no disponible | Apache 2.0 (según base) | GGUF | Modelo base sin ajuste japonés; referencia de comparación del autor |
| Inkling-2-Mini (original) | ~26,07 B (inferido) | no disponible | no disponible | no disponible | Modelo de partida antes de la ablación; sin datos en la información |

No se dispone de datos de benchmarks estándar ni de especificaciones del modelo original que permitan una comparación cuantitativa con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- El modelo base es "abliterated": se ha reducido deliberadamente la tendencia a rechazar peticiones, por lo que puede generar información errónea, contenido discriminatorio, sexual o violento ante determinadas preguntas. El autor declara no haber evaluado la eficacia de la prevención de salidas dañinas.
- Es una versión de prueba ("test") orientada a investigación y validación funcional; el autor desaconseja su uso en servicios dirigidos a menores o en aplicaciones con requisitos altos de seguridad.
- Riesgo de alucinación inherente a los modelos generativos; el autor recomienda verificación humana de hechos y expresiones antes de publicar contenido generado.
- El ajuste se centra en japonés; el rendimiento en otros idiomas no está caracterizado (solo se midió PPL de diálogo en inglés, con mejora marginal del 3,01 %).
- La continuación de artículos no mejoró de forma significativa (cambio del +0,21 % con IC que cruza cero); no debe esperarse mejora en generación libre de prosa larga.
- La longitud de contexto no está documentada; el ejemplo oficial usa 4.096 tokens, por lo que no debe asumirse una ventana mayor sin verificación.
- La licencia Apache 2.0 permite uso comercial, pero el distribuidor declina responsabilidad sobre daños derivados del uso y no garantiza exactitud ni seguridad del contenido generado.
- Las métricas publicadas son internas (PPL y pruebas ad hoc), no benchmarks estandarizados; deben interpretarse con cautela.
- El tamaño del repositorio (287,7 GB) implica que descargar todos los formatos es costoso; conviene seleccionar un único archivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aikimi/Inkling-2-Mini-Abliterated-JP-GGUF
- Modelo base (huihui-ai): https://huggingface.co/huihui-ai/Huihui-Inkling-2-Mini-abliterated-GGUF
- Revisión concreta del modelo base citada: https://huggingface.co/huihui-ai/Huihui-Inkling-2-Mini-abliterated-GGUF/tree/6d8e0e402357e249dca44ff401f6aac1a0bda256
- Archivo UD-Q4_K_XL: https://huggingface.co/Aikimi/Inkling-2-Mini-Abliterated-JP-GGUF/blob/main/unsloth/Inkling-2-Mini-JP-test-UD-Q4_K_XL.gguf
- Archivo UD-Q3_K_XL: https://huggingface.co/Aikimi/Inkling-2-Mini-Abliterated-JP-GGUF/blob/main/unsloth/Inkling-2-Mini-JP-test-UD-Q3_K_XL.gguf
- Listado completo de formatos: https://huggingface.co/Aikimi/Inkling-2-Mini-Abliterated-JP-GGUF/tree/main
- Pesos evaluados (revisión): https://huggingface.co/Aikimi/Inkling-2-Mini-Abliterated-JP-GGUF/tree/3ab09d2ad04f9cb832e63fe16cfc27ec9333d65f
- Licencia Apache 2.0: https://huggingface.co/Aikimi/Inkling-2-Mini-Abliterated-JP-GGUF/blob/main/LICENSE
