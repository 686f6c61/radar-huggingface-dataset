# litert-community/hs-rerank-1

## Resumen

hs-rerank-1 en formato LiteRT es una conversión cuantizada del reranker multilingüe hindsight-ai/hs-rerank-1, publicada por la comunidad litert-community para su despliegue en dispositivos Android y en CPU de escritorio. El modelo recibe un par consulta-pasaje y devuelve un logit de relevancia que el script de referencia transforma en probabilidad; puntuaciones más altas indican mayor correspondencia semántica entre la consulta y el texto.

La conversión se distribuye como archivos TFLite con múltiples ventanas de contexto (desde L16 hasta L1024 tokens) y una variante principal `hs_rerank_1_multi_fp16_int8emb.tflite` de 139,7 MB que sustituye a cuatro archivos CPU anteriores (547,4 MB en total) con mejores tiempos: 2,5 ms por par de 24 tokens en un Mac M4 Max y 3,0-3,6 ms para pares de hasta 32 tokens en un Snapdragon Galaxy S26.

Su relevancia actual radica en que permite recuperación en dos etapas completamente offline: combinado con el embedder hs-embed-1, filtra primero por similitud coseno y luego reordena con precisión, algo útil en aplicaciones móviles de búsqueda local, notas o documentación sin conexión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (reranker de type cross-encoder, detalles del backbone no publicados) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | ventanas discretas de 16, 32, 64, 128, 256, 512 y 1024 tokens (consulta + pasaje + 3 tokens especiales) |
| Tipos de cuantización | fp16 con embeddings int8 (`multi_fp16_int8emb`), formato TFLite |
| Idiomas soportados | en, es, fr, de, pt, ja, ko, zh |
| Licencia | MIT |
| Formato de pesos | TFLite (LiteRT); archivo principal 139,7 MB, repo 1,2 GB |

## Arquitectura y entrenamiento

El modelo base es hindsight-ai/hs-rerank-1, un reranker de tipo cross-encoder que lee conjuntamente consulta y pasaje y produce un logit de relevancia. La versión de litert-community es una conversión cuantizada (`base_model_relation: quantized`) a LiteRT/TFLite, con un único archivo principal que cubre las ventanas de 16 a 1024 tokens y comparte tokenizador (`tokenizer.json`, basado en la librería `tokenizers` de Hugging Face).

No se han publicado en la información disponible detalles sobre el número de parámetros, la composición del dataset de entrenamiento, el número de tokens vistos ni si se emplearon técnicas de ajuste como RLHF o DPO. La model card tampoco describe innovaciones arquitectónicas del backbone; la aportación de esta conversión es la compactación de pesos (fp16 + embeddings int8) y la exposición de múltiples firmas de entrada (`L16` a `L1024`) para elegir la ventana mínima que cabe en cada par, evitando padding y truncado automáticos.

## Capacidades

- Puntuación de relevancia consulta-pasaje (text-ranking) con salida en logit convertida a probabilidad.
- Soporte multilingüe para ocho idiomas: inglés, español, francés, alemán, portugués, japonés, coreano y chino.
- Gestión adaptativa de longitud: selecciona la ventana TFLite más pequeña que cabe (16 a 1024 tokens) y aplica padding manual.
- Ejecución completamente offline tras la descarga.
- Integración con el embedder hs-embed-1 para una pipeline de recuperación en dos etapas (filtrado por similitud coseno de hasta 20 pasajes y reordenación posterior).
- API Python (`score`, `search`) y clase Kotlin (`Reranker`) para Android con LiteRT 2.5.0.
- No se indica soporte de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Búsqueda local en aplicaciones Android: integrar `Reranker` y `SearchTokenizer` en una app de notas para reordenar pasajes almacenados en el dispositivo sin conexión, con latencias de 3,0-3,6 ms por par de hasta 32 tokens en CPU de móvil.
- Recuperación aumentada en el borde (RAG on-device): combinar hs-embed-1 para preseleccionar hasta 20 fragmentos y hs-rerank-1 para reordenarlos antes de pasarlos a un LLM local o remoto, reduciendo el ruido en el contexto.
- Búsqueda documental offline en escritorio: usar el script `hs_search.py` sobre ficheros UTF-8 separados por líneas en blanco para consultar manuales o documentación interna en un Mac o Linux sin servicios externos.
- Filtrado de resultados en un buscador interno multilingüe: dado que soporta ocho idiomas, puede reordenar candidatos en español, inglés, francés, alemán, portugués, japonés, coreano y chino con un único modelo.
- Clasificación de pares pregunta-respuesta en evaluación de FAQ: puntuar pares de la base de conocimiento para detectar respuestas de baja relevancia antes de publicarlas.
- Deduplicación y priorización de chunks en pipelines de ingestión: puntuar cada fragmento frente a una consulta representativa para ordenar o descartar secciones poco informativas.
- Asistente de notas con búsqueda semántica: el ejemplo de la model card (consulta "When does the ferry leave?" con probabilidades 0,998706 para el pasaje correcto y 0,000058 para el irrelevante) ilustra la separación entre pasajes relevantes y ruido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Solo se reportan mediciones de latencia de la conversión LiteRT: 2,5 ms por par de 24 tokens en CPU de Mac M4 Max (frente a 6,1 ms de los archivos anteriores) y 3,0-3,6 ms por par de hasta 32 tokens en CPU de Snapdragon Galaxy S26, frente a 7,1 ms y 12,6-15,2 ms de la variante antigua más pequeña según la prueba citada.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo principal ocupa 139,7 MB en disco; los pesos fp16 con embeddings int8 permiten ejecución en CPU sin GPU, con huella de memoria del orden de cientos de MB (no se publica cifra exacta).
- GPU recomendadas: no disponibles; la model card indica explícitamente que las GPUs y NPUs de móvil deben usar los archivos anteriores, no el archivo principal `multi_fp16_int8emb`.
- Cabe en hardware de consumo: sí, en CPU de portátiles (Mac M4 Max) y en CPU de móviles Android (Snapdragon Galaxy S26) con latencias de milisegundos.
- Opciones de despliegue: LiteRT 2.5.0 (Python con `ai-edge-litert` y Android con `com.google.ai.edge.litert:litert:2.5.0`), script `hs_search.py` o clase `Reranker` en Kotlin. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,5 ms por par de 24 tokens en CPU de Mac M4 Max (script Python, dos hilos); 3,0-3,6 ms por par de hasta 32 tokens en CPU de Galaxy S26 (clase Kotlin, cuatro hilos). No se reporta throughput agregado.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| litert-community/hs-rerank-1 | reranker cross-encoder LiteRT | 16-1024 tokens (ventanas) | 8 | MIT | Android, CPU LiteRT |
| hindsight-ai/hs-rerank-1 | reranker original | no disponible | 8 | MIT | no disponible |
| litert-community/hs-embed-1 | embedder bi-encoder LiteRT | no disponible | no disponible | no disponible | Android, CPU LiteRT |

No se dispone de datos de benchmarks ni de otros rerankers comparables en la información proporcionada.

## Limitaciones y advertencias

- No se publican datos de entrenamiento, sesgos conocidos ni evaluaciones de calidad; el comportamiento en dominios específicos no está documentado.
- La salida es un logit convertido a probabilidad; la calibración de esa probabilidad no está validada fuera de los ejemplos de la model card.
- El contexto máximo real es de 1024 tokens por par (consulta + pasaje + 3 tokens especiales); pasajes más largos requieren truncado manual o fragmentación.
- El archivo principal está optimizado para CPU; las GPUs y NPUs de móvil deben usar los archivos antiguos (la model card no detalla sus nombres dentro del README citado).
- En Android, `SearchTokenizer` lee `tokenizer.json` desde almacenamiento privado (no desde `assets`) y tarda aproximadamente un segundo en un Pixel 11 Pro; conviene instanciarlo una sola vez.
- Con Kotlin 2.2 es necesario añadir `-Xskip-metadata-version-check` en `freeCompilerArgs`; con Kotlin 2.3 o superior no hace falta.
- El script Python usa dos hilos de CPU y el Reranker de Android cuatro; hay que reiniciar el proceso tras cambiar archivos de modelo.
- Licencia MIT: permite uso comercial sin restricciones adicionales conocidas, pero mantiene la ausencia de garantías.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/hs-rerank-1
- Modelo base: https://huggingface.co/hindsight-ai/hs-rerank-1/tree/851aa68bc7bf7504ec6325d726093617d6056435
- Embedder complementario: https://huggingface.co/litert-community/hs-embed-1
- Tokenizador Android de referencia: https://github.com/john-rocky/LiteRT-Models/blob/main/notes-rerank/app/src/main/java/com/johnrocky/notesrerank/SearchTokenizer.kt
