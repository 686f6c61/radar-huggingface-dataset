# litert-community/voyage-4-nano

## Resumen

voyage-4-nano es un modelo de embeddings de texto multilingüe desarrollado por Voyage AI (MongoDB) y convertido a LiteRT (`.tflite`) por la comunidad litert-community para inferencia en dispositivo ("on-device"). Genera vectores densos de 2048 dimensiones, normalizados en L2, y su propósito es producir representaciones semánticas de alta calidad para tareas de recuperación de información, búsqueda semántica y pipelines de RAG sin depender de servicios en la nube.

La relevancia de esta conversión concreta reside en que toda la lógica de post-proceso (proyección de 1024 a 2048 dimensiones, mean pooling y normalización L2) está embebida dentro del grafo del modelo: una única llamada de inferencia devuelve directamente el embedding final. El artefacto int8 recomendado ocupa 364 MB y funciona completamente offline sobre CPU, lo que lo hace apto para aplicaciones de escritorio, navegador o dispositivos con recursos limitados.

El modelo pertenece a la familia Voyage 4, que comparte un único espacio de embeddings entre todas sus variantes (large, base, lite y nano). Esto permite una arquitectura de despliegue híbrida: construir el índice del lado servidor con el modelo grande en precisión completa y consultar en dispositivo con la variante nano cuantizada a int8, manteniendo la compatibilidad de los vectores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3), encoder de embeddings con mean pooling y normalización L2 en grafo |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens en el grafo estático on-device (el modelo upstream acepta 32768) |
| Tipos de cuantización | int8 dynamic-range (recomendada), fp16 (solo escritorio) |
| Idiomas soportados | Multilingüe (sin lista cerrada publicada; verificados en, ko, es, ar, ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT `.tflite` (artefactos: `voyage-4-nano_wi8fc.tflite` 364 MB, `voyage-4-nano_fp16.tflite` 696 MB) |

## Arquitectura y entrenamiento

El modelo subyacente es un encoder transformer basado en Qwen3, entrenado por Voyage AI para producir embeddings de texto multilingües. La conversión a LiteRT mantiene la arquitectura del encoder y añade dentro del grafo tres operaciones: la proyección de 1024 a 2048 dimensiones, el mean pooling enmascarado sobre los estados de token proyectados y la normalización L2. El resultado es un tensor float32 de forma `[1, 2048]`.

El artefacto expone cuatro firmas de forma estática con batch 1 y padding a la derecha: `embed_64`, `embed_128`, `embed_256` y `embed_512`, correspondientes a longitudes de secuencia de 64, 128, 256 y 512 tokens. El mean pooling se calcula sobre `sum(mask)` dentro del grafo, por lo que el resultado es independiente de la firma utilizada: el mismo texto produce vectores idénticos bit a bit a través de cualquiera de las cuatro firmas, y los tokens de relleno no influyen en la salida. El modelo está entrenado con Matryoshka Representation Learning (MRL), lo que permite truncar la salida de 2048 dimensiones a 1024, 512 o 256 y renormalizar. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de embeddings de texto de 2048 dimensiones, normalizados en L2, listos para similitud coseno mediante producto escalar.
- Recuperación de información asimétrica (query frente a documento) con prompts diferenciados para cada lado.
- Tareas simétricas (similitud semántica, clustering) sin prompt, codificando el texto en crudo.
- Soporte multilingüe con espacio de embeddings compartido entre idiomas (verificados inglés, coreano, español, árabe y japonés).
- Dimensiones Matryoshka: truncado de la salida a 1024, 512 o 256 dimensiones con renormalización.
- Inferencia completamente offline sobre CPU, sin dependencia de red ni de GPU.
- Compatibilidad de vectores con las variantes large, base y lite de la familia Voyage 4.
- No soporta tool calling, agentes, visión ni audio; es exclusivamente un modelo de extracción de características.

## Casos de uso

- Búsqueda semántica en dispositivo: aplicación de escritorio o móvil que indexa documentos locales y permite consultas en lenguaje natural sin enviar datos a un servidor, usando el artefacto int8 de 364 MB sobre CPU.
- RAG híbrido con índice servidor y consulta en cliente: el índice se construye con `voyage-4-large` en precisión completa y las consultas se codifican en dispositivo con la variante nano int8, aprovechando el espacio de embeddings compartido (nDCG@10 de 0,9283 frente a 0,9292 del control todo en PyTorch).
- Clasificación y deduplicación de documentos: agrupación por similitud coseno de artículos, tickets o registros con vectores truncados a 256 dimensiones para reducir memoria y latencia.
- Filtrado de contenido y moderación semántica: comparación de textos entrantes contra un conjunto de referencia de políticas o ejemplos etiquetados, ejecutada localmente para preservar la privacidad.
- Búsqueda multilingüe en aplicaciones de soporte: consultas en un idioma contra documentos en otro, gracias al espacio compartido entre idiomas (verificado con pares es-en y en-ar).
- Recomendación de contenido: cálculo de similitud entre el historial de un usuario y un catálogo de artículos, con embeddings de 256 dimensiones para mantener el índice en memoria.
- Análisis de documentos en navegador: integración vía LiteRT en aplicaciones web o extensiones que necesitan embeddings sin backend, con chunking de textos superiores a 512 tokens.

## Benchmarks y rendimiento

Los datos publicados corresponden a verificaciones de la conversión frente a la referencia PyTorch fp32, no a benchmarks estándar de la literatura.

| Prueba | PyTorch fp32 | int8 | fp16 |
|---|---|---|---|
| JSTS (japonés, Spearman, 300 pares) | 0,8406 | 0,8407 | 0,8406 |
| JSQuAD retrieval (nDCG@10, 150 consultas) | 0,9292 | 0,9275 | idéntico a PyTorch |
| JSQuAD retrieval (hit@1) | 0,860 | 0,860 | idéntico a PyTorch |
| Retrieval cruzado (docs PyTorch, queries int8, nDCG@10) | 0,9292 (control) | 0,9283 | no disponible |
| Retrieval cruzado a 256 dimensiones (nDCG@10) | 0,8990 (control) | 0,8989 | no disponible |
| STS17 en-en (Spearman, 100 pares) | no disponible | 0,873 | no disponible |
| STS17 ko-ko (Spearman, 100 pares) | no disponible | 0,844 | no disponible |
| STS17 es-en (Spearman, 100 pares) | no disponible | 0,758 | no disponible |
| STS17 en-ar (Spearman, 100 pares) | no disponible | 0,775 | no disponible |

Las diferencias del int8 frente a la referencia son inferiores a 0,003 en coseno en la prueba de la model card original y de hasta 0,009 en las pruebas multilingües. El truncado Matryoshka a 256 dimensiones en la prueba japonesa de retrieval arroja nDCG@10 de 0,8962 frente a 0,9275 a 2048 dimensiones.

## Requisitos de hardware

- VRAM o memoria RAM estimada: aproximadamente 364 MB para el artefacto int8 y 696 MB para el fp16, más el espacio de trabajo del intérprete.
- El artefacto int8 está pensado para CPU y cabe holgadamente en cualquier equipo de escritorio o portátil moderno; no requiere GPU.
- El artefacto fp16 está indicado solo para escritorio por su mayor consumo de memoria.
- Despliegue mediante el intérprete `ai_edge_litert` de LiteRT (`Interpreter` con `get_signature_runner`); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Configuración de hilos ajustable (`num_threads=8` en el ejemplo oficial); no se publican cifras de latencia ni throughput.
- El tokenizador se obtiene de `voyageai/voyage-4-nano` mediante `transformers.AutoTokenizer`, con `PAD_ID` 151643.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dimensiones | Licencia | Formato on-device |
|---|---|---|---|---|---|
| voyage-4-nano (LiteRT int8) | no disponible | 512 (grafo) / 32768 (upstream) | 2048 (MRL 1024/512/256) | Apache 2.0 | Sí (`.tflite`) |
| voyage-4-lite | no disponible | no disponible | compatible con la familia | no disponible | no disponible |
| voyage-4-large | no disponible | no disponible | compatible con la familia | no disponible | no disponible |
| voyage-4 (base) | no disponible | no disponible | compatible con la familia | no disponible | no disponible |

No se dispone de datos de parámetros ni de rendimiento comparativo de las variantes lite, base y large en la información proporcionada; la comparación relevante es la compatibilidad de espacio de embeddings, que permite mezclar variantes en un mismo índice.

## Limitaciones y advertencias

- La longitud de contexto efectiva en el grafo es de 512 tokens; los textos más largos deben trocearse, aunque el modelo upstream acepte 32768.
- El padding debe ser contiguo a la derecha; un enmascarado incorrecto produce resultados incorrectos.
- Los prompts de consulta y documento forman parte del contrato del modelo y deben aplicarse en el lado correspondiente para tareas asimétricas.
- El truncado Matryoshka introduce una pérdida medible de calidad (aproximadamente 0,03 nDCG al pasar de 2048 a 256 dimensiones en la prueba japonesa).
- Las cifras de los benchmarks internos provienen de corpus submuestreados y no son comparables con benchmarks publicados; con 150 consultas no se resuelven diferencias inferiores a un par de puntos porcentuales.
- No se publica información sobre sesgos, riesgo de alucinación (limitado por ser un modelo de embeddings, no generativo) ni composición del dataset de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base `MongoDB/voyage-4-nano` y de `voyageai/voyage-4-nano`.
- La lista completa de idiomas soportados no está publicada; las verificaciones cubren solo un subconjunto.
- El proyecto tiene un volumen de descargas muy bajo (81) y ningún "like", lo que indica escasa validación por parte de la comunidad.

## Enlaces

- [litert-community/voyage-4-nano en Hugging Face](https://huggingface.co/litert-community/voyage-4-nano)
- [Modelo base MongoDB/voyage-4-nano](https://huggingface.co/MongoDB/voyage-4-nano)
- [Modelo original voyageai/voyage-4-nano](https://huggingface.co/voyageai/voyage-4-nano)
