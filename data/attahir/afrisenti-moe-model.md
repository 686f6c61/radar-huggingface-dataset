# Attahir/AfriSenti-MOE-Model

## Resumen

AfriSenti-MOE-Model (también denominado AfriSenti-MOE-Lang en su model card) es un modelo de clasificación de sentimiento multilingüe desarrollado por el autor Attahir para 14 lenguas africanas y el portugués de Mozambique. Se construye sobre el encoder multilingüe Tadesse/AfroXLMR-Social y aplica una arquitectura de mezcla de expertos por idioma (Language-Wise Mixture-of-Experts, LW-MoE): un encoder compartido genera representaciones contextuales y cada entrada se enruta, mediante su identificador de idioma, a una cabeza de clasificación específica de esa lengua.

El modelo resuelve la clasificación de sentimiento en tres clases (positivo, negativo, neutro) sobre el conjunto de datos AfriSenti, un benchmark de referencia para el procesamiento del lenguaje natural en lenguas africanas de bajos recursos. Su relevancia radica en que demuestra que especializar cabezas por idioma sobre un encoder compartido mejora ligeramente el rendimiento medio frente al ajuste fino multilingüe convencional, con un Macro-F1 medio del 67,7 % frente al 66,9 %.

Con 559.890.432 parámetros y pesos en formato safetensors, es un modelo compacto orientado a extracción de características y clasificación de texto, no a generación. La licencia MIT facilita su reutilización comercial, aunque su alcance está acotado a la tarea de análisis de sentimiento y a los idiomas cubiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder multilingüe (XLM-R) con mezcla de expertos por idioma (LW-MoE): encoder compartido y cabezas de clasificación independientes por lengua |
| Parametros totales | 559.890.432 |
| Parametros activos | No aplica en el sentido de MoE disperso por token; el enrutamiento es por idioma, no por token (no disponible el desglose exacto por experto) |
| Longitud de contexto | No disponible (heredada del encoder AfroXLMR-Social; no especificada en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | amh, arq, ary, hau, ibo, kin, orm, pcm, por, swa, tir, tso, twi, yor (14 lenguas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de encoder transformer multilingüe (familia XLM-R) sobre la base Tadesse/AfroXLMR-Social, adaptada específicamente al dominio de redes sociales. Sobre el encoder compartido se añaden cinco componentes: identificación de idioma, un enrutador de expertos por idioma, cabezas de clasificación independientes por lengua y una etapa final de predicción de sentimiento. El enrutamiento es determinista y se basa en el identificador de idioma de la entrada, de modo que cada experto se especializa en su lengua asignada mientras comparte las representaciones multilingües del encoder común.

El entrenamiento se realizó sobre el conjunto de datos AfriSenti, con etiquetas de tres clases (positivo, negativo, neutro) y Macro-F1 como métrica principal de evaluación, al dar el mismo peso a cada clase. La model card indica que la ventaja del esquema LW-MoE depende del encoder: se observa con AfroXLMR-Social pero no con AfroBERTa-large. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de ajuste adicionales como RLHF o DPO (no aplicables a una tarea de clasificación).

## Capacidades

- Clasificación de sentimiento en tres clases (positivo, negativo, neutro) para 14 lenguas africanas y portugués de Mozambique.
- Extracción de características (feature-extraction) mediante el encoder compartido.
- Enrutamiento por idioma: selecciona automáticamente el experto correspondiente a partir del identificador de lengua.
- Procesamiento multilingüe con representaciones compartidas entre lenguas de bajos recursos.
- Especialización por experto que permite ajustar el comportamiento por lengua sin duplicar el encoder completo.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un modelo discriminativo de clasificación.
- No dispone de capacidades de visión ni audio.

## Casos de uso

- Análisis de sentimiento en redes sociales para lenguas africanas: el modelo clasifica publicaciones en amhárico, suajili, yoruba u otras lenguas cubiertas, aprovechando el ajuste al dominio social de AfroXLMR-Social.
- Monitorización de opinión pública en mercados africanos: permite agregar sentimiento por idioma en paneles de medios sociales, con cabezas especializadas que reducen la interferencia entre lenguas.
- Moderación de contenido asistida: clasificación de comentarios positivos, negativos o neutros en plataformas multilingües para priorizar revisiones humanas.
- Investigación en NLP de bajos recursos: sirve como línea base reproducible para estudios de mezcla de expertos y especialización por lengua sobre AfriSenti.
- Análisis de reseñas de productos o servicios en portugués de Mozambique y lenguas locales, integrable en pipelines de extracción de características con la librería transformers.
- Enriquecimiento de corpus para anotación: el modelo puede preetiquetar grandes volúmenes de texto antes de la revisión humana, acelerando la creación de datasets etiquetados.
- Evaluación comparativa de encoders multilingües: permite medir el efecto del esquema LW-MoE frente al ajuste fino convencional en distintos encoders.

## Benchmarks y rendimiento

| Configuracion | Macro-F1 medio (%) |
|---|---|
| Ajuste fino multilingüe | 66,9 |
| Language-Wise MoE (este modelo) | 67,7 |

La model card indica que el esquema LW-MoE logra el mayor Macro-F1 medio entre las seis configuraciones evaluadas con AfroXLMR-Social, con una mejora de 0,8 puntos porcentuales sobre el ajuste fino multilingüe. También señala que la ventaja no se reproduce con AfroBERTa-large. No se han publicado en la información disponible resultados desglosados por idioma ni comparaciones con otros benchmarks como MMLU, HumanEval o GSM8K, que no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, los 559,9 millones de parámetros ocupan aproximadamente 2,2 GB; en fp16, alrededor de 1,1 GB; en int8, en torno a 0,6 GB (estimaciones a partir del recuento de parámetros, no confirmadas en la model card).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; se recomiendan RTX 3060, RTX 4060, RTX 4090, A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM, incluidas GTX 1650, RTX 3050 y superiores.
- Opciones de despliegue: transformers (librería nativa), Text Embeddings Inference (el modelo está marcado como compatible con endpoints), y servidores de inferencia estándar de Hugging Face. No se confirma soporte de llama.cpp, Ollama o vLLM en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AfriSenti-MOE-Model | 559,9 M | No disponible | Clasificación de sentimiento (14 lenguas) | MIT | Hugging Face |
| Tadesse/AfroXLMR-Social (base) | No disponible | No disponible | Encoder multilingüe de dominio social | No disponible | Hugging Face |
| Ajuste fino multilingüe sobre AfroXLMR-Social | No disponible | No disponible | Clasificación de sentimiento | No disponible | Referencia experimental en la model card |
| AfroBERTa-large | No disponible | No disponible | Encoder multilingüe africano | No disponible | Hugging Face |

La comparación principal disponible es interna al estudio: el esquema LW-MoE supera en 0,8 puntos de Macro-F1 al ajuste fino multilingüe sobre el mismo encoder, mientras que la ventaja no se mantiene con AfroBERTa-large. No se dispone de comparaciones con otros modelos de clasificación de sentimiento africanos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está limitado a clasificación de sentimiento en tres clases; no genera texto ni realiza otras tareas.
- La cobertura se restringe a las 14 lenguas del conjunto AfriSenti; el rendimiento en otras lenguas o variantes dialectales no está evaluado.
- El enrutamiento depende de un identificador de idioma fiable; errores en la detección de lengua pueden dirigir la entrada a un experto inadecuado.
- El Macro-F1 medio del 67,7 % indica un margen de error considerable; no es adecuado para decisiones automatizadas de alto riesgo sin revisión humana.
- La ventaja del esquema LW-MoE es dependiente del encoder y modesta (0,8 puntos), por lo que no debe generalizarse a otros encoders sin validación.
- Riesgo de sesgo inherente a los datos de redes sociales de AfriSenti, con posibles desequilibrios por lengua, dominio y registro.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de clasificaciones erróneas en textos ambiguos, irónicos o con mezcla de lenguas.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción ni sobre la exactitud de las etiquetas.
- No se documentan en la información disponible el contexto máximo, los detalles de cuantización ni el desglose de parámetros por experto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Attahir/AfriSenti-MOE-Model
- Modelo base: https://huggingface.co/Tadesse/AfroXLMR-Social
- Dataset AfriSenti: https://huggingface.co/datasets/Tadesse/Afrisenti
- Paper de referencia (enviado a TACL): "Language Family and Script as Routing Signals for African Multilingual Text Classification" (no disponible el enlace directo en la información proporcionada)
