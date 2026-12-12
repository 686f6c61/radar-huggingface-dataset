# mradermacher/Tane-Heretic-Gemma-4-E2B-i1-GGUF

## Resumen

Tane-Heretic-Gemma-4-E2B-i1-GGUF es una cuantización GGUF del modelo Project-Ikusei/Tane-Heretic-Gemma-4-E2B, un derivado de la familia Gemma 4 con modificaciones de tipo "heretic" y "abliterated" (eliminación de mecanismos de rechazo). El trabajo de cuantización lo firma mradermacher, mantenedor habitual de cuantizaciones GGUF en Hugging Face, y emplea el formato i1 (imatrix) con el objetivo de preservar la calidad del modelo original en el menor tamaño posible.

El modelo base declara 4.628.569.635 parámetros (aproximadamente 4,6 mil millones), lo que lo sitúa en la gama media-baja y permite su despliegue en GPUs de consumo. La model card lo describe explícitamente como un modelo de visión, con ficheros mmproj alojados en el repositorio estático complementario. La licencia declarada es Apache 2.0.

La relevancia de esta ficha reside en que agrupa un conjunto amplio de cuantizaciones (desde IQ1_S de 2,4 GB hasta Q6_K de 3,9 GB) que cubren desde entornos con memoria muy limitada hasta configuraciones casi sin pérdida. No obstante, la información publicada por el autor es escasa: no se detallan datos de entrenamiento, contexto ni benchmarks, por lo que muchos campos de esta ficha quedan marcados como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de Gemma 4; detalles no publicados en la información disponible) |
| Parámetros totales | 4.628.569.635 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K_S, Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | inglés (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); safetensors en el modelo base |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su pertenencia a la familia Gemma 4 y de la etiqueta "gemma4". No se publican datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas del modelo base.

Lo que sí se deduce de las etiquetas es el proceso de modificación: "heretic" y "abliterated" indican que el modelo ha sido sometido a técnicas de eliminación o atenuación de comportamientos de rechazo, típicamente mediante intervenciones sobre direcciones de activación o ajustes de pesos orientados a reducir las negativas del modelo. El resultado es un modelo conversacional con menor tendencia a declinar peticiones. Esta modificación no viene acompañada de documentación técnica sobre el método exacto empleado.

En cuanto al proceso de cuantización, mradermacher emplea cuantizaciones ponderadas con fichero imatrix (incluido en el repositorio, de 0,1 GB), lo que permite generar cuantizaciones de baja precisión con una pérdida de perplejidad menor que las cuantizaciones estáticas equivalentes. Las cuantizaciones estáticas están disponibles en un repositorio separado.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta "conversational".
- Capacidades de visión: la model card indica explícitamente que se trata de un modelo de visión, con ficheros mmproj en el repositorio estático.
- Procesamiento en inglés como único idioma declarado.
- Comportamiento "abliterated": menor tendencia a rechazar peticiones, orientado a usos donde el modelo base resultaría restrictivo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking o etiquetas think: no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (3,5 GB) e IQ4_XS (3,4 GB) permiten ejecutar el modelo en GPUs con 6-8 GB de VRAM, lo que facilita prototipado local sin infraestructura dedicada.
- Asistente conversacional local con visión: al incluir ficheros mmproj, puede emplearse para describir imágenes y responder preguntas sobre ellas en entornos de escritorio, usando llama.cpp u Ollama.
- Investigación sobre alineación y rechazo: el carácter "abliterated" lo convierte en una referencia útil para estudiar cómo varía la tasa de rechazo respecto al modelo Gemma 4 original, comparando respuestas ante el mismo conjunto de prompts.
- Generación de contenido sin filtros en entornos controlados: para tareas creativas o de redacción donde las negativas del modelo base resultan un obstáculo, siempre dentro de un marco de uso responsable y con revisión humana.
- Evaluación de cuantizaciones: el repositorio ofrece un espectro amplio de cuantizaciones (de IQ1_S a Q6_K) que permite medir empíricamente la degradación de calidad por tamaño, útil para investigar técnicas de cuantización con imatrix.
- Procesamiento por lotes en CPU: las cuantizaciones más pequeñas (IQ2_M, 2,7 GB) pueden ejecutarse en CPU con llama.cpp para tareas de generación masiva donde la latencia no es crítica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del fichero GGUF más el overhead de contexto. Las cuantizaciones van de 2,4 GB (IQ1_S) a 3,9 GB (Q6_K); con contexto moderado, entre 3 y 6 GB de VRAM son suficientes en la mayoría de configuraciones.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 8/16 GB, RTX 4070, RTX 4090 para las cuantizaciones mayores con contexto amplio; A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU con 8 GB o más, e incluso en modelos de 6 GB con cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base puede servirse con vLLM o TGI en formato safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables del modelo base en la información proporcionada, por lo que la comparación cuantitativa no es posible. A modo orientativo por categoría:

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Tane-Heretic-Gemma-4-E2B (este) | 4,63 B | no disponible | Apache 2.0 | GGUF / safetensors |
| Gemma 4 original (familia) | no disponible | no disponible | según variante | safetensors |
| Qwen3-30B-A3B-abliterated (mradermacher) | 30 B (MoE) | no disponible | no disponible | GGUF |

La comparación con alternativas de la misma categoría (modelos de ~4-5 B con visión) no está disponible en la información consultada.

## Limitaciones y advertencias

- La modificación "abliterated" elimina o atenúa los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido inapropiado, ofensivo o dañino; requiere supervisión y filtros adicionales en producción.
- Riesgo de alucinación inherente a los modelos de ~4,6 B, superior al de modelos de mayor tamaño; conviene validar las salidas en tareas factuales.
- Solo se declara inglés como idioma soportado; el rendimiento en castellano no está documentado y probablemente sea inferior.
- No se publican datos de contexto, por lo que no puede garantizarse el comportamiento en conversaciones largas.
- La licencia Apache 2.0 permite uso comercial, pero la modificación heretic/abliterated puede entrar en conflicto con los términos de uso del modelo Gemma original; conviene revisar las condiciones de la familia Gemma antes de un despliegue comercial.
- Las cuantizaciones de baja precisión (IQ1_S, IQ2_XXS) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- El repositorio i1 no incluye los ficheros mmproj; para usar la visión hay que descargarlos del repositorio estático.

## Enlaces

- Repositorio Hugging Face (i1): https://huggingface.co/mradermacher/Tane-Heretic-Gemma-4-E2B-i1-GGUF
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/Tane-Heretic-Gemma-4-E2B-GGUF
- Modelo base: https://huggingface.co/Project-Ikusei/Tane-Heretic-Gemma-4-E2B
- Página de descargas del autor: https://hf.tst.eu/model#Tane-Heretic-Gemma-4-E2B-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f
- Perfil del autor en GitHub: https://github.com/mradermacher
