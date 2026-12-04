# joamCriff123/zils-lite-l1201p

## Resumen

zils-lite-l1201p es un modelo de decisión ("decision-model") publicado por el usuario joamCriff123 en Hugging Face, construido como un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-0.8B. Con 852.985.920 parámetros reales según los pesos en safetensors, se posiciona en la franja de los modelos pequeños, diseñados para ejecutarse en hardware modesto y para tareas de clasificación o extracción de características más que para generación abierta de texto.

El modelo se etiqueta explícitamente como un "d3-lite decision body" para el "Zils subnet 127 lite pool", lo que sugiere que forma parte de un ecosistema propietario o de una subred específica (Zils) orientada a la toma de decisiones automatizada. La pipeline declarada es feature-extraction, lo que indica que su uso previsto es producir representaciones o puntuaciones internas en lugar de texto libre.

Su relevancia actual es limitada pero concreta: se trata de un artefacto muy reciente (creado el 30 de noviembre de 2026), con solo 11 descargas y 0 likes, y una model card extremadamente escueta que no aporta detalles sobre entrenamiento, datos, benchmarks ni idiomas. La licencia Apache-2.0 y la compatibilidad con endpoints de Hugging Face facilitan su integración técnica, pero la falta de documentación obliga a tratar cualquier afirmación sobre su rendimiento con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, según tags `qwen3_5`); detalles de capas y atención no disponibles |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible indica únicamente que el modelo deriva de Qwen/Qwen3.5-0.8B mediante un ajuste fino, y que emplea la arquitectura de la familia Qwen3.5 (tag `qwen3_5`). No se especifican el número de capas, la dimensión oculta, el tipo de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa. Tampoco se detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO o similares.

El autor lo describe como un "decision body" para el "Zils subnet 127 lite pool", lo que sugiere un entrenamiento orientado a tareas de decisión dentro de un pipeline concreto, pero no se aporta ninguna especificación técnica adicional sobre ese proceso. Cualquier afirmación sobre el régimen de entrenamiento más allá del finetune sobre Qwen3.5-0.8B sería especulativa.

## Capacidades

- Extracción de características (feature-extraction): es la pipeline declarada, por lo que el modelo está pensado para producir representaciones vectoriales o puntuaciones internas.
- Toma de decisiones: la etiqueta `decision-model` y la descripción "d3-lite decision body" indican un uso previsto como componente de decisión dentro de un sistema mayor.
- Generación de texto: no se declara explícitamente; al derivar de un modelo de lenguaje Qwen3.5-0.8B podría conservar cierta capacidad generativa, pero no está documentada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas está vacío).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Clasificación y enrutamiento dentro de la subred Zils: el modelo puede emplearse como "decision body" para puntuar o clasificar entradas en el pool lite de la subnet 127, que es su propósito declarado.
- Extracción de embeddings para búsqueda semántica: al ser un modelo de feature-extraction, puede generar representaciones para indexar y recuperar documentos en un pipeline de RAG.
- Filtrado previo en sistemas de moderación: con 853M de parámetros puede actuar como clasificador ligero de contenido antes de pasar a modelos mayores.
- Componente de decisión en pipelines de agentes: integrado como paso intermedio que decide la siguiente acción a partir de representaciones, delegando la generación a otro modelo.
- Prototipado rápido en hardware de consumo: su tamaño reducido permite experimentar con ajustes finos o inferencia local sin necesidad de GPUs de datacenter.
- Evaluación de ecosistemas de modelos pequeños: útil para investigadores que comparan arquitecturas derivadas de Qwen3.5-0.8B en tareas de decisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, aproximadamente 1,7 GB solo para pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits, alrededor de 0,9 GB; en 4 bits, en torno a 0,5 GB (estimaciones a partir del recuento de parámetros, no verificadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y en la mayoría de casos sobredimensionadas.
- Cabe en GPU de consumo: sí, con holgura, en tarjetas de gama media y alta; también podría ejecutarse en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles de Hugging Face; vLLM, llama.cpp u Ollama no están documentados para este modelo y requerirían conversión de pesos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zils-lite-l1201p | 852.985.920 | no disponible | Apache-2.0 | Hugging Face (11 descargas) |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible en la informacion | no disponible en la informacion | Hugging Face |
| Alternativas de ~1B para feature-extraction | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos de rendimiento que permitan una comparación cuantitativa con alternativas de la misma categoría. El único comparable directo documentado es el modelo base Qwen/Qwen3.5-0.8B, del que este modelo hereda arquitectura y tamaño.

## Limitaciones y advertencias

- Documentación mínima: la model card no describe datos de entrenamiento, idiomas, contexto ni evaluación, lo que impide validar su comportamiento en producción.
- Sesgos conocidos: no documentados; al derivar de Qwen3.5-0.8B podría heredar sesgos del modelo base, pero no hay información al respecto.
- Riesgo de alucinación: no evaluado; si se usa para generación de texto, no hay garantías documentadas.
- Limitaciones de contexto e idioma: el campo de idiomas está vacío y la longitud de contexto no se especifica.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor remite a LICENSE y NOTICE para atribuciones de terceros; conviene revisar esos archivos antes de redistribuir.
- Madurez: con 11 descargas y 0 likes, es un artefacto sin validación comunitaria; no se recomienda para sistemas críticos sin evaluación propia.
- Uso previsto restringido: su etiqueta de "decision body" para una subred concreta sugiere que su rendimiento óptimo está ligado a ese contexto y no a tareas generales.

## Enlaces

- Hugging Face: https://huggingface.co/joamCriff123/zils-lite-l1201p
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
