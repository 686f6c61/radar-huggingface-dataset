# aimlapi/Ling-3.3-flash-GGUF

## Resumen

Ling-3.3-flash-GGUF es una conversión a formato GGUF anunciada por aimlapi del modelo Ling-3.3-flash, desarrollado por inclusionAI. El modelo original es un Mixture-of-Experts de gran escala con 560.000 millones de parámetros totales y 25.000 millones activos por token, pensado para generación de texto y razonamiento en contextos muy largos de hasta 1 millón de tokens. Admite entrada multimodal de texto, imagen y vídeo según los datos publicados del modelo base.

El repositorio de Hugging Face, publicado el 25 de diciembre de 2026, es por ahora un anuncio de intención de publicación: la model card indica explícitamente que los pesos todavía no están disponibles y que se publicarán más adelante. Lo relevante para desarrolladores es que el objetivo de la conversión es ejecutar un MoE de 560B en cuantizaciones de 2 bits (IQ2_XXS e IQ2_M) muy agresivas, con un coste de almacenamiento estimado entre 175 GB y 218 GB.

La ficha siguiente distingue de forma explícita entre los datos verificados del modelo original publicados por el autor del GGUF y los detalles que no están disponibles en la información proporcionada. Cualquier uso en producción debe considerarse bloqueado hasta que aparezcan los ficheros GGUF y la versión de llama.cpp compatible con el nuevo indexador de atención del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE); detalles internos no disponibles |
| Parametros totales | 560B |
| Parametros activos | 25B por token |
| Longitud de contexto | 1M tokens (1.000.000) |
| Tipos de cuantizacion | GGUF IQ2_XXS (~175 GB estimado) e IQ2_M (~218 GB estimado) |
| Idiomas soportados | Ingles y chino (etiquetas `en`, `zh`) |
| Licencia | MIT |
| Formato de pesos | GGUF (repositorio de cuantización); pesos originales en el repo `inclusionAI/Ling-3.3-flash` |
| Entradas multimodales | Texto, imagen y video (según el modelo original; soporte en GGUF no confirmado) |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts de 560B de parámetros totales con 25B activos por token, lo que permite una ventana de contexto de 1 millón de tokens manteniendo un coste computacional por token equivalente a un modelo denso de gran tamaño. La model card del GGUF menciona un "nuevo indexador de atención" (*attention indexer*) introducido en Ling-3.3-flash, que afecta a llama.cpp y requiere soporte previo en la librería. No se han publicado en la información disponible la composición del dataset de entrenamiento, el número de tokens vistos durante el preentrenamiento, las técnicas de alineación (RLHF, DPO u otras) ni detalles sobre capas, número de expertos o mecanismos de decodificación.

En cuanto al proceso de cuantización, aimlapi indica que se trata de una conversión directa sin cambios de comportamiento respecto a los pesos originales, preparada como builds de 2 bits (IQ2_XXS e IQ2_M, formatos propios de llama.cpp con cuantización de mezcla de expertos). El autor advierte literalmente en la model card que una build de 2 bits obtendrá puntuaciones distintas a las del modelo original.

## Capacidades

- Generación de texto con razonamiento y tareas complejas de múltiples pasos (el modelo original se evalúa en índices de inteligencia y benchmarks de naturaleza científica y de automatización).
- Capacidad multimodal de entrada: texto, imagen y vídeo (confirmado en el modelo original; no confirmado en la build GGUF).
- Ventana de contexto de hasta 1M tokens, útil para documentación muy extensa, repositorios de código o conversaciones de larga duración.
- Soporte multilingüe limitado oficialmente a inglés y chino según las etiquetas del repositorio.
- No se menciona en la información disponible soporte explícito de *tool calling*, *function calling* ni de modo de razonamiento con etiquetas think. No confundir con su ausencia real: simplemente no está documentado aquí.
- El nombre del modelo sugiere una variante "flash" orientada a latencia, pero la model card no incluye datos de latencia o throughput.

## Casos de uso

- Analítica de documentación técnica masiva: con 1M de tokens de contexto, el modelo puede ingerir manuales completos o bases de conocimiento enteras sin chunking, útil para búsqueda semántica asistida o resúmenes de contratos y normativas extensas.
- Revisión de repositorios y código a gran escala: la ventana de contexto permite pasar ficheros enteros y múltiples módulos en una sola llamada, adecuado para auditoría de seguridad o migraciones de código dentro de pipelines internos.
- Investigación científica asistida: los benchmarks de Terminal-Bench-Science y HLE Diamond del modelo original (39,0% y 37,1 respectivamente) apuntan a un uso como asistente de razonamiento científico en tareas de análisis experimental, validando hipótesis sobre datos tabulares o de texto.
- Flujos de automatización agéntica: la puntuación de AutomationBench-AA (78,7) sugiere la capacidad de encadenar múltiples acciones en entornos simulados; se usaría como orquestador de tareas de automatización siempre que se verifique soporte de herramienta en la build GGUF.
- Análisis de grabaciones y material audiovisual: la entrada de vídeo permitiría procesar resúmenes de reuniones, transcripciones con contexto visual o clasificación de clips, siempre que la conversión GGUF acabe soportando la entrada multimodal (no confirmado).
- Despliegue en clústeres con VRAM limitada mediante cuantización de 2 bits: si el rendimiento tras cuantizar sigue siendo aceptable, el modelo puede ejecutarse en máquinas con 200 GB de memoria agregada en lugar de exigir el tamaño completo del modelo en BF16 (más de 1 TB de VRAM).
- Atención al cliente de dominio muy técnico en inglés o chino: el contexto de 1M tokens permite mantener el historial completo de incidencias y la documentación de producto en la misma ventana.

## Benchmarks y rendimiento

Resultados publicados por inclusionAI para el modelo original (según la model card del GGUF; aimlapi declara no haberlos reproducido):

| Benchmark | Ling-3.2-flash | Ling-3.3-flash |
|---|---:|---:|
| Artificial Analysis Intelligence Index v5.1.1 | 30 | 41 |
| Terminal-Bench-Science 0.1 | 19,1% | 39,0% |
| HLE Diamond | 18,5 | 37,1 |
| AutomationBench-AA | 64,4 | 78,7 |
| AA-Omniscience hallucination rate (menor es mejor) | 34,7% | 20,8% |

No hay resultados publicados para la build GGUF de 2 bits: la model card indica que la comparación con los pesos originales se añadirá cuando los ficheros estén disponibles. Tampoco se han publicado MMLU, HumanEval, GSM8K ni otros benchmarks clásicos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para la build GGUF IQ2_XXS: aproximadamente 175 GB en disco y en memoria al cargar; IQ2_M: aproximadamente 218 GB. Ambas cifras son estimaciones del autor basadas en builds de Ling-3.1-flash.
- Por tamaño, no cabe en ninguna GPU de consumo (ni siquiera en RTX 4090 con 24 GB). Es necesaria memoria agregada en múltiples aceleradores de centro de datos (H100 de 80 GB, A100 de 80 GB, múltiples A6000, etc.).
- Cabe en un nodo con varias H100 (por ejemplo, 4x H100 80 GB = 320 GB sería el mínimo práctico para IQ2_M con margen para KV cache; con 1M de contexto el KV cache puede hacer crecer mucho el requisito, que no está cuantificado).
- Opciones de despliegue: llama.cpp (requiere versión con soporte del nuevo *attention indexer* del modelo, aún por anunciar). Los formatos GGUF son compatibles con offload parcial a CPU vía llama.cpp, lo que puede ser la vía práctica si no hay VRAM suficiente para el modelo completo.
- No se dispone de datos de latencia ni throughput en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.3-flash | 560B | 25B | 1M | MIT | Pesos originales en `inclusionAI/Ling-3.3-flash`; GGUF pendiente |
| Ling-3.2-flash | no disponible | no disponible | no disponible | MIT (según inclusionAI) | Pesos y builds GGUF (Ling-3.1-flash) publicados anteriormente |
| Ling-3.1-flash | no disponible | no disponible | no disponible | MIT (según inclusionAI) | Disponible en Hugging Face y en AI/ML API |

No hay en la información proporcionada una comparación con modelos de la misma categoría de otros laboratorios (por ejemplo, alternativas MoE de 500-600B) con datos verificables. El único contraste disponible es con la generación anterior del propio Ling (Ling-3.2-flash), cuyos resultados están en la tabla de benchmarks.

## Limitaciones y advertencias

- El repositorio GGUF no contiene pesos todavía: solo existe el anuncio con tamaños estimados. No es desplegable hoy.
- Las puntuaciones publicadas son del modelo original en precisión alta; una cuantización de 2 bits (IQ2) previsiblemente degradará el rendimiento significativamente, y el autor así lo advierte. La distancia exacta respecto al modelo original no está cuantificada aún.
- Requiere una versión de llama.cpp con soporte del nuevo *attention indexer*: sin ese soporte el modelo no cargará correctamente.
- El soporte multimodal (entrada de imagen y vídeo) en la conversión GGUF no está confirmado; no debe asumirse en producción.
- Idiomas oficiales: inglés y chino. El rendimiento en castellano no está documentado y probablemente sea inferior.
- Riesgo de alucinación: el modelo original reporta una tasa de 20,8% en AA-Omniscience, lo que sigue siendo alto en un contexto de uso profesional; en 2 bits puede empeorar.
- Sin datos sobre sesgos de género, etnia, idioma o dominio; sin documentación de seguridad operativa.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución y sin garantía. La conversión GGUF de aimlapi hereda esa licencia.
- El nombre "flash" implica optimización por latencia pero no hay mediciones publicadas que lo respalden.
- El anuncio enlaza a una página de AI/ML API para Ling-3.1-flash (no 3.3), por lo que no debe confundirse la disponibilidad comercial de una generación con la otra.

## Enlaces

- Repositorio GGUF: https://huggingface.co/aimlapi/Ling-3.3-flash-GGUF
- Modelo original: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Página de AI/ML API del predecesor: https://aimlapi.com/models/ling-3-1-flash
- Discord del autor de la cuantización: https://discord.gg/pnv9K7D3Dg
