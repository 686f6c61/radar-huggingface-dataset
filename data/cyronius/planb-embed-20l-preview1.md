# Cyronius/planb-embed-20l-preview1

## Resumen

`planb-embed-20l-preview1` es un modelo de embeddings multilingüe de 20 capas y 484,6 millones de parámetros desarrollado por Cyronius, parte de la colección PlanB orientada a RAG sobre CPU. Se construye a partir de `Qwen/Qwen3-Embedding-0.6B` mediante reentrenamiento para escribir directamente en el espacio vectorial de `Qwen/Qwen3-Embedding-8B`, seguido de un colapso de capas (de 28 a 20) y un proceso de "sanación" de los bloques fusionados.

Su propuesta principal es la intercambiabilidad: tres modelos de la familia (este 20L, el `planb-embed-fast-preview1` basado en tablas de búsqueda y el 8B original) comparten el mismo índice vectorial sin necesidad de re-embeddear. Este modelo se posiciona como el todoterreno multilingüe rápido, con una mejora del 33-48 % en velocidad frente al 0.6B original de 28 capas en CPU, manteniendo una alineación coseno de aproximadamente 0,88 con el 8B.

Es relevante ahora porque permite despliegues de búsqueda semántica y RAG en contenedores CPU-only, con latencias de búsqueda de unos 60 ms en 4 núcleos, sin requerir GPU ni los 15-44 GB de memoria del 8B.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3 (28 capas colapsadas a 20) |
| Parametros totales | 484.619.264 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16, fp16, int8 (Q8_0), q4 (Q4_0) |
| Idiomas soportados | en, es, pt, fr, de, it, nl, pl, ru, ja, ko, hi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF para llama.cpp |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-Embedding-0.6B`, un transformer de 28 capas con 596 millones de parámetros (según se desprende de la arquitectura base), y se reentrena para alinear su salida con el espacio vectorial de `Qwen/Qwen3-Embedding-8B`. Posteriormente, las capas 8 a 23 se colapsan por pares (de 28 a 20 capas) y los bloques fusionados se someten a un proceso de reparación. El resultado final tiene 484.619.264 parámetros.

No se dispone de información detallada sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de métodos de alineación como RLHF o DPO. La innovación técnica destacable es el colapso de capas con reparación posterior, que reduce el coste computacional en un 33-48 % frente al modelo base manteniendo alta alineación semántica (coseno ~0,88) con el 8B, lo que permite reutilizar índices vectoriales existentes.

## Capacidades

- Generación de embeddings de texto multilingües (12 idiomas: inglés, español, portugués, francés, alemán, italiano, neerlandés, polaco, ruso, japonés, coreano, hindi).
- Extracción de características vectoriales para búsqueda semántica y RAG.
- Intercambiabilidad con el espacio vectorial de `Qwen/Qwen3-Embedding-8B`, lo que permite mezclar modelos de la familia PlanB sobre un mismo índice.
- Inferencia en CPU con rendimiento optimizado (bf16 sobre Zen 4/5, AVX-512, Apple Silicon/NEON).
- Compatible con `text-embeddings-inference` y con la API de transformers (`feature-extraction`).
- Soporte de cuantización a int8 y q4 para reducir el tamaño de descarga y despliegue.
- No dispone de capacidades de generación de texto, tool calling, agentes, visión ni audio; su tarea es exclusivamente de embeddings.

## Casos de uso

- Búsqueda semántica multilingüe en aplicaciones web: el modelo indexa y consulta documentos en 12 idiomas con una latencia de ~60 ms por consulta en 4 núcleos, lo que permite ofrecer búsqueda en tiempo real sin infraestructura GPU.
- RAG sobre documentos en producción con contenedores CPU-only: al integrarse en proceso dentro del worker de la API, elimina los viajes de ida y vuelta a servicios externos de embeddings y reduce costes frente a desplegar el 8B (que exige 15-44 GB de memoria).
- Atención al cliente automatizada multilingüe: recupera fragmentos de FAQs y documentación en el idioma del usuario, ya que el modelo mantiene calidad en inglés, español, francés, alemán, italiano y otras lenguas europeas y asiáticas.
- Indexación incremental de corpus con cuantización int8: los pesos Q8_0 (564 MB) permiten desplegar el modelo en entornos con memoria RAM limitada manteniendo calidad casi idéntica al bf16.
- Migración sin re-embeddear desde el 8B: los equipos que ya tienen un índice construido con `Qwen3-Embedding-8B` pueden sustituir consultas y nuevos documentos por este 20L sin reconstruir el índice, gracias a la alineación vectorial (~0,88 de coseno) y a la interoperabilidad de la familia PlanB.
- Enrutamiento mixto por idioma: usar `planb-embed-fast-preview1` para ingesta masiva en inglés y derivar a este modelo las consultas o contenidos no ingleses, donde el modelo rápido pierde 12-15 puntos, manteniendo un único índice compartido.
- Recuperación semántica en dispositivos de borde (edge) con Apple Silicon: el modelo funciona en CPU con NEON y bf16, lo que permite ejecutarlo localmente en portátiles sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor proporciona métricas de latencia y rendimiento en CPU frente a otros modelos de la familia:

| Metrica | planb-embed-20l-preview1 | Qwen3-Embedding-8B | planb-embed-fast-preview1 |
|---|---|---|---|
| Latencia por busqueda (CPU, 4 hilos) | ~62 ms | 4.843 ms (1 hilo) / 1.367 ms (8 hilos) | ~6 ms |
| Consultas por segundo (CPU, 4 nucleos) | 16,2 /s | no disponible | no disponible |
| Throughput de chunks (CPU, 4 nucleos) | 2,0 chunks/s (+33 % vs 0.6B 28L) | 0,19 chunks/s | 102-201 chunks/s |
| Tamano de pesos | 999 MB bf16 / 564 MB Q8_0 / 369 MB Q4_0 | ~15 GB bf16 | 3,0 GB fp16 |
| Alineacion coseno con el 8B | ~0,88 | referencia | no disponible |

Mediciones realizadas en un AMD Ryzen AI Max+ 395 con PyTorch 2.15. En llama.cpp sobre 4 hilos: bf16 alcanza 27 ms por búsqueda con 6,6 chunks/s; Q8_0 alcanza 49 ms y 3,3 chunks/s; Q4_0 alcanza 27 ms y 5,8 chunks/s.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,2 GB en bf16; menos de 600 MB en Q8_0 y menos de 400 MB en Q4_0.
- GPU recomendadas: no requiere GPU; en caso de usarse, cualquier GPU consumer con 2 GB o más de VRAM (por ejemplo RTX 4090) maneja con holgura el modelo en bf16.
- Compatibilidad en GPU consumer: sí, cabe en cualquier GPU consumer moderna e incluso en muchas integradas, aunque el punto óptimo declarado por el autor es CPU.
- CPU: recomendado 4-8 núcleos con bf16 sobre Zen 4/5, AVX-512 o Apple Silicon/NEON; un solo núcleo es aproximadamente 3,5 veces más lento.
- Opciones de despliegue: transformers, llama.cpp (formatos GGUF), text-embeddings-inference y despliegue en proceso dentro de la aplicación.
- Latencia y throughput estimados: ~62 ms por consulta y 16,2 búsquedas/s en 4 núcleos bf16; 2,0 chunks/s en CPU a 4 núcleos; en GPU no hay mediciones publicadas, pero el autor señala cientos de chunks por segundo en lote con una única GPU consumer o cloud.
- Memoria RAM necesaria: coherente con el tamaño de los pesos (aproximadamente 1 GB en bf16), muy inferior a los 15-44 GB que exige el 8B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Espacio vectorial | Rendimiento CPU | Licencia |
|---|---|---|---|---|---|
| planb-embed-20l-preview1 | 484,6M (20 capas) | no disponible | Qwen3-Embedding-8B | ~62 ms/consulta, 16,2 búsquedas/s (4 nucleos) | Apache 2.0 |
| Qwen3-Embedding-0.6B (base) | 596M (28 capas) | no disponible | propio | 33-48 % más lento que planb-20l | Apache 2.0 |
| planb-embed-fast-preview1 | 3,0 GB fp16 (tablas de búsqueda) | no disponible | Qwen3-Embedding-8B | ~6 ms/consulta, 102-201 chunks/s | Apache 2.0 |
| Qwen3-Embedding-8B | 8B | no disponible | propio | 1.367-4.843 ms/consulta; requiere GPU de 16-24 GB | Apache 2.0 |

La ventaja diferencial del 20L frente al 0.6B es la alineación con el espacio del 8B y una velocidad superior; frente al fast-preview1 es la calidad multilingüe; frente al 8B es la viabilidad en CPU con una fracción de la memoria y latencias dos órdenes de magnitud inferiores.

## Limitaciones y advertencias

- Es una versión preview (`preview1`), por lo que la calidad y los pesos pueden cambiar en futuras liberaciones; no se recomienda para producción sin validación previa en el dominio objetivo.
- El autor declara que el modelo rápido de la familia pierde 12-15 puntos cuando la consulta o el contenido no están en inglés, y recomienda este modelo para tráfico no inglés; no obstante, los benchmarks formales por idioma no están publicados, por lo que el rendimiento fuera del inglés debe verificarse empíricamente.
- La alineación coseno con el 8B es de aproximadamente 0,88: no es identidad exacta, así que reemplazar un 8B por este modelo en un índice existente puede introducir pequeñas variaciones en la recuperación.
- El modelo es de extracción de características: no genera texto ni soporta instrucciones, tool calling ni razonamiento; no debe usarse como LLM.
- No se dispone de información sobre sesgos de entrenamiento, composición del dataset ni comportamiento ante dominios especializados (jurídico, médico, técnico).
- Riesgo de alucinación: no aplica al no generar texto, pero la búsqueda semántica puede devolver fragmentos irrelevantes si el umbral de similitud no está calibrado.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, a condición de conservar los avisos de atribución y licencia.
- En producción, conviene validar la latencia real en el hardware objetivo, ya que las mediciones publicadas se obtuvieron en un AMD Ryzen AI Max+ 395 y en llama.cpp con 4 hilos.

## Enlaces

- Hugging Face: https://huggingface.co/Cyronius/planb-embed-20l-preview1
- Colección PlanB: https://huggingface.co/collections/Cyronius/planb-6b3310d9c3ba1867c9614817
- Modelo rápido complementario: https://huggingface.co/Cyronius/planb-embed-fast-preview1
- Reranker de la colección PlanB: https://huggingface.co/Cyronius/planb-slotrag-preview1
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Modelo 8B de referencia: https://huggingface.co/Qwen/Qwen3-Embedding-8B
