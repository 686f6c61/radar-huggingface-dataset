# DylanCouzon/zero-query-encoder-v1

## Resumen

Constella Zero (ID `DylanCouzon/zero-query-encoder-v1`) es un codificador de consultas en inglés desarrollado por DylanCouzon para el sistema de recuperación Constella de Qdrant. A diferencia de los modelos de embeddings basados en transformers, Zero convierte una consulta de búsqueda en un vector mediante una única búsqueda en una tabla de consulta (lookup table) por token, sin ejecutar ninguna red neuronal autoconsciente en el momento de la consulta. Deriva del modelo base NovaSearch/stella_en_400M_v5, pero el artefacto distribuido ocupa unos 31 MB (el repositorio completo pesa 0,3 GB) y los pesos completos registrados en los metadatos del Hub suman 31.285.050 parámetros.

Su relevancia radica en el coste de inferencia: según la model card, la mediana de tiempo de codificación de una consulta en una CPU Apple M5 Pro con cuatro hilos es de 44 microsegundos, frente a 2,25 ms de Constella Nano y 31,6 ms de Stella. Está pensado como encoder de consultas en arquitecturas de doble encoder asimétrico: los documentos se indexan con un modelo basado en transformer (Stella 400M) y las consultas se codifican con Zero, de modo que ambos encoders pueden intercambiarse en tiempo de consulta sin reindexar. Está empaquetado para FastEmbed en formato ONNX y cuantizado a 8 bits, con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla de consulta (lookup table) por token, sin transformer en tiempo de consulta; doble encoder asimétrico |
| Parametros totales | 31.285.050 (metadatos del Hub); tabla de consulta de 31 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | 8 bits (tag `8-bit`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | ONNX y safetensors (biblioteca FastEmbed) |
| Dimension de embedding | 1.024 |
| Metrica de distancia recomendada | Coseno |
| Modelo base | NovaSearch/stella_en_400M_v5 |
| Pipeline | feature-extraction |
| Descargas / likes | 348 / 7 |
| Creado / actualizado | 2026-09-03 / 2026-12-23 |

## Arquitectura y entrenamiento

Zero abandona el transformer en la fase de consulta: cada token de la consulta se proyecta mediante una única consulta a una tabla de vectores, y el resultado se ensambla en un embedding de 1.024 dimensiones. Esto lo convierte en un encoder de bolsa de tokens en la práctica, por lo que el orden de las palabras no se conserva: la propia model card advierte que "Paris to Rome" y "Rome to Paris" producen el mismo vector. Cuando el orden importa, el autor recomienda usar Constella Nano o Stella con su prompt `s2p_query`.

El modelo se deriva de NovaSearch/stella_en_400M_v5, un encoder de 400 millones de parámetros, cuantizado a 8 bits y exportado a ONNX para FastEmbed. La model card no detalla el corpus de entrenamiento, el número de tokens vistos, ni si hubo fases de RLHF o DPO; esa información no está disponible. La innovación técnica principal es operativa: al ser independiente del encoder de documentos, permite intercambiar Zero, Nano y Stella en tiempo de consulta sobre el mismo índice sin re-embeddear los documentos.

## Capacidades

- Generación de embeddings de consultas en inglés de hasta 512 tokens, con salida de 1.024 dimensiones normalizadas (producto escalar equivalente a similitud coseno).
- Recuperación asimétrica: las consultas se codifican con Zero y los documentos con Stella 400M (o con el encoder de documentos de Qdrant).
- Intercambio en caliente de encoders de consulta (Zero, Nano, Stella) sin reconstruir el índice.
- Integración con FastEmbed (`TextEmbedding` y método `query_embed`) y con Qdrant.
- Búsqueda híbrida combinando Zero con BM25 y fusión DBSF en Qdrant.
- Codificación de muy baja latencia apta para dispositivos de borde (edge) y ejecución en CPU.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento: es exclusivamente un encoder de consultas.

## Casos de uso

- Búsqueda en dispositivo (on-device): aplicaciones móviles o de escritorio que necesitan codificar consultas del usuario en microsegundos sin cargar un transformer; Zero ocupa 31 MB y funciona en CPU.
- Búsqueda híbrida léxico-semántica: combinar Zero con BM25 en Qdrant mediante fusión DBSF; según la model card, esto eleva el nDCG@10 medio en BEIR-15 de 45,72 a 49,33 sin transformer en tiempo de consulta.
- Sistemas de recuperación con presupuesto de latencia estricto: servidores que atienden miles de consultas por segundo y donde el coste de codificación de consultas es el cuello de botella, dado el tiempo mediano de 0,044 ms por consulta.
- Conmutación dinámica de calidad: usar Zero por defecto y cambiar a Nano o Stella en tiempo de consulta para consultas sensibles al orden de palabras o que requieran máxima precisión, sin reindexar.
- Búsqueda documental interna (FAQ, base de conocimiento): indexar pasajes de hasta 512 tokens con Stella y consultar con Zero para obtener respuestas de baja latencia en portales de ayuda.
- Filtrado previo en pipelines RAG: primera etapa de recuperación rápida con Zero sobre un índice denso y reordenación posterior con un modelo más costoso solo sobre los candidatos.
- Prototipado y evaluación de recuperación: dado su bajo coste, permite iterar rápidamente sobre umbrales y estrategias de fusión antes de desplegar un encoder más pesado.

## Benchmarks y rendimiento

La model card recoge resultados de recuperación en BEIR-15 (media exacta sobre 15 conjuntos de datos, escala 0-100, nDCG@10) y tiempos medianos de codificación medidos en una CPU Apple M5 Pro con cuatro hilos, 100 consultas de 5 a 12 palabras, una a una tras calentamiento:

| Encoder de consulta | BEIR-15 nDCG@10 | Codificación mediana |
|---|---:|---:|
| Zero | 45,72 | 0,044 ms |
| Nano | 50,81 | 2,25 ms |
| Stella | 56,14 | 31,6 ms |
| Zero + BM25 (híbrido, Qdrant) | 49,33 | no disponible |

Los resultados por conjunto de datos y la metodología completos están en el archivo `EVIDENCE.md` del repositorio del autor. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.), ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM para inferencia: no requiere GPU; el artefacto principal es una tabla de consulta de 31 MB (repositorio de 0,3 GB), por lo que cabe sobradamente en memoria RAM de cualquier equipo.
- GPU recomendadas: no aplica; está diseñado para CPU (mediciones en Apple M5 Pro con cuatro hilos).
- Cabe en cualquier GPU de consumo e incluso en dispositivos de borde sin GPU, al no ejecutar una red neuronal en tiempo de consulta.
- Opciones de despliegue: FastEmbed (>= 0.10.0), que descarga el modelo ONNX y expone `query_embed`; para el encoder de documentos asociado, Stella ONNX en FastEmbed o Stella 400M con Sentence Transformers.
- Latencia estimada: 44 microsegundos de mediana por consulta en Apple M5 Pro con cuatro hilos; el rendimiento en otras CPUs no está disponible.
- El modelo de documentos (Stella 400M o equivalente) sí requiere más recursos, aunque la model card no detalla sus requisitos de memoria.

## Comparativa con modelos similares

| Aspecto | Zero (Constella) | Nano (Constella) | Stella 400M v5 |
|---|---|---|---|
| Arquitectura | Tabla de consulta sin transformer | Encoder contextual en CPU | Transformer (base de Zero) |
| Uso | Solo consultas | Consultas y documentos | Documentos y consultas |
| BEIR-15 nDCG@10 | 45,72 | 50,81 | 56,14 |
| Codificación mediana | 0,044 ms | 2,25 ms | 31,6 ms |
| Sensibilidad al orden de palabras | No conserva orden | Sí | Sí (`s2p_query`) |
| Longitud de contexto | 512 tokens | 512 tokens | 512 tokens |
| Licencia | MIT | No disponible | No disponible |
| Formato | ONNX / safetensors (FastEmbed) | ONNX (FastEmbed) | Safetensors / ONNX (FastEmbed) |

## Limitaciones y advertencias

- Diseñado únicamente para consultas: no debe usarse para embeber documentos; la model card indica explícitamente emparejarlo con Stella 400M para los documentos.
- Insensible al orden de las palabras: "Paris to Rome" y "Rome to Paris" producen el mismo vector, por lo que no es adecuado para consultas donde el orden altera el significado.
- Solo inglés: no cubre otros idiomas.
- Contexto limitado a 512 tokens; los documentos o consultas más largos deben dividirse en pasajes antes de la indexación.
- Calidad de recuperación inferior a Nano y Stella en BEIR-15 (45,72 frente a 50,81 y 56,14); el híbrido con BM25 sube a 49,33, pero sigue por debajo de los encoders neuronales.
- La model card no documento datos de sesgo ni tasas de alucinación (el modelo no genera texto), por lo que no hay evidencia publicada sobre sesgos.
- Licencia MIT, apta para uso comercial, aunque la model card no detalla si hay restricciones adicionales derivadas del modelo base Stella.
- Dependencia de paquetes concretos: FastEmbed >= 0.10.0; el ejemplo con Sentence Transformers y Stella requiere `trust_remote_code` sobre el repositorio original con revisión fijada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DylanCouzon/zero-query-encoder-v1
- Modelo base Stella 400M v5: https://huggingface.co/NovaSearch/stella_en_400M_v5
- Stella 400M v5 en ONNX para documentos: https://huggingface.co/Qdrant/stella-en-400M-v5-doc-onnx
- Constella Nano: https://huggingface.co/Qdrant/constella-nano
- Repositorio Constella: https://huggingface.co/Qdrant/constella-zero
- Evidencia y metodología de benchmarks: https://github.com/Dylancouzon/asymmetric-dual-encoders/blob/main/m15/EVIDENCE.md
- FastEmbed: https://github.com/qdrant/fastembed
