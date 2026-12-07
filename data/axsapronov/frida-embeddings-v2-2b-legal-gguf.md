# axsapronov/FRIDA-Embeddings-V2-2B-Legal-GGUF

## Resumen

FRIDA-Embeddings-V2-2B-Legal-GGUF es la versión cuantizada en formato GGUF (Q8_0) del modelo de embeddings densos FRIDA-Embeddings-V2-2B-Legal, un fine-tune mediante LoRA del modelo ai-forever/FRIDA-Embeddings-V2-2B especializado en recuperación semántica de documentación jurídica rusa. Lo publica el usuario axsapronov dentro del ecosistema del asistente legal LawIQ («Усидчивый Юрист») y está pensado para despliegues locales o híbridos CPU+GPU mediante llama.cpp, con un tamaño de 1,9 GB frente a los 4,2 GB del checkpoint bf16 original.

El modelo resuelve el problema de la búsqueda semántica y el retrieval en el dominio del derecho ruso: actos normativos, jurisprudencia del Tribunal Supremo, resoluciones plenarias y pares de pregunta-respuesta práctica. Produce vectores densos de 2048 dimensiones con soporte de truncado Matryoshka, lo que permite ajustar el coste de almacenamiento e inferencia reduciendo la dimensionalidad del embedding. La ventana de contexto está entrenada y validada en 1024 tokens.

La relevancia de esta ficha concreta es operativa: no aporta capacidades nuevas respecto al modelo base, sino un artefacto listo para servir con llama-server y una API compatible con OpenAI (`POST /v1/embeddings`). Es la pieza adecuada cuando se quiere montar un pipeline RAG jurídico en infraestructura propia sin depender de GPUs de gran VRAM ni de servicios en la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (backbone de FRIDA-Embeddings-V2-2B), con rama token/multivector congelada |
| Parámetros totales | 1.881.825.088 (~1,88 mil millones) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens (entrenado y validado); se configura con `-c 1024` |
| Tipos de cuantización | GGUF Q8_0 (8 bits); el modelo base ofrece bf16 y AWQ W4A16 |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (Q8_0); el checkpoint base está en safetensors bf16 |
| Dimensión del embedding | 2048 (denso, normalizado L2), con truncado Matryoshka |
| Tamaño del repositorio | 2,0 GB (archivo Q8_0 de 1,9 GB) |
| Librería / runtime | llama.cpp |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El artefacto es una conversión a GGUF Q8_0 del checkpoint fusionado bf16 de FRIDA-Embeddings-V2-2B-Legal, que a su vez es un fine-tune LoRA del modelo ai-forever/FRIDA-Embeddings-V2-2B. La arquitectura subyacente es un transformer denso de aproximadamente 1,88 mil millones de parámetros que genera embeddings de 2048 dimensiones mediante pooling de la última capa (`--pooling last`). El modelo conserva una rama token/multivector que permanece congelada, igual que en el modelo base, por lo que el uso efectivo es el de la rama densa.

El ajuste se realizó sobre corpus jurídicos rusos: el dataset RusLawOD (legislación), resoluciones de tribunales federales y generales (kamjke/federal-general-courts-ru), actos plenarios del Tribunal Supremo ruso (Alexey5676/russian-supreme-court-plenum-acts) y un benchmark de contradicciones legales (letitbE/russian-legal-contradiction-benchmark). Los hiperparámetros de entrenamiento, la composición exacta del dataset y el número de tokens de entrenamiento no se detallan en la información disponible; la model card remite a la del modelo base. No se documenta en esta ficha el uso de RLHF o DPO, algo esperable en un modelo de embeddings y no de generación.

La innovación práctica de esta variante es exclusivamente el formato: la conversión a Q8_0 reduce el peso a menos de la mitad (1,9 GB frente a 4,2 GB) manteniendo el mismo grafo computacional, lo que habilita despliegues en CPU y en configuraciones híbridas CPU+GPU. La model card advierte explícitamente de no fijar `-ngl` en GPUs compartidas, ya que bloquea el auto-fit de llama.cpp y provoca OOM.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica y recuperación de documentos (retrieval).
- Embeddings densos de 2048 dimensiones, normalizados L2, aptos para similitud coseno.
- Truncado Matryoshka heredado del modelo base: permite reducir la dimensionalidad del vector a costa de calidad.
- Soporte bilingüe ruso-inglés, con especialización fuerte en el dominio jurídico ruso.
- Servicio de embeddings vía API compatible con OpenAI (`POST /v1/embeddings`) mediante `llama-server`.
- Soporte de procesamiento por lotes y múltiples slots (`-np 4`) en llama.cpp.
- No es un modelo generativo: no produce texto, no soporta tool calling, agentes ni razonamiento multi-paso por sí mismo; se integra como componente de recuperación en pipelines RAG.
- No dispone de capacidades de visión ni audio.

## Casos de uso

- Búsqueda semántica en bases de legislación rusa: indexar artículos y leyes (por ejemplo, RusLawOD con 43.399 documentos) y recuperar los fragmentos relevantes para una consulta en lenguaje natural, aprovechando el ajuste específico sobre normativa.
- Asistente jurídico con RAG: integrar el modelo como recuperador en un asistente legal (como LawIQ), donde el LLM generador consume los fragmentos recuperados; el modelo aporta el paso de retrieval con 1024 tokens de contexto por fragmento.
- Recuperación de jurisprudencia y actos plenarios: localizar resoluciones del Tribunal Supremo ruso relevantes para un caso concreto, un escenario donde el fine-tune supera al baseline en nDCG@10 (79,3 frente a 75,4 en el conjunto parlorsky).
- Detección de contradicciones normativas: usar los embeddings para comparar pares de disposiciones legales y detectar inconsistencias, apoyándose en el dataset de contradicciones legales incluido en el entrenamiento.
- Despliegue en infraestructura sin GPU dedicada: servir el modelo en CPU o en modo híbrido CPU+GPU con llama.cpp, adecuado para despachos u organismos con hardware limitado, gracias a los 1,9 GB del Q8_0.
- Deduplicación y clustering de documentos jurídicos: calcular embeddings de grandes volúmenes de textos legales para agrupar documentos similares o detectar duplicados antes de indexarlos.
- Filtrado previo en pipelines de e-discovery: reducir el conjunto de documentos candidatos en revisiones legales masivas mediante similitud semántica antes de la revisión humana.

## Benchmarks y rendimiento

Los resultados publicados corresponden al checkpoint bf16 del modelo base, no al GGUF; la model card indica que la delta introducida por la cuantización no se midió por separado. Métricas Recall@5 / nDCG@10 (%).

| Modelo | plenum | parlorsky | MIRACL-ru | norm-precision | RusLawOD |
|---|---|---|---|---|---|
| bge-m3-russian-legal (baseline) | 30,3 / 24,8 | 1,2 / 75,4 | 16,4 / 30,7 | 56,4 / 48,8 | 43,5 / 54,5 |
| FRIDA-V2-2B out-of-box | 40,2 / 35,7 | 1,1 / 75,6 | 6,0 / 11,2 | 66,7 / 57,6 | 50,6 / 64,1 |
| FRIDA-Embeddings-V2-2B-Legal (bf16) | 42,1 / 35,5 | 1,2 / 79,3 | 6,1 / 12,4 | 68,6 / 59,3 | 51,8 / 65,1 |

Tamaños de los conjuntos: plenum 271 consultas / 13.597 documentos; parlorsky 22 / 9.162; MIRACL-ru 100 / 219.114; norm-precision 204 / 2.765; RusLawOD 4.951 / 43.399. La model card advierte de que las diferencias de ±1 a 4 puntos porcentuales no se han sometido a pruebas de significación estadística y que, con n pequeño (parlorsky 22, MIRACL-ru 100), parte de las deltas puede estar dentro del ruido. El rendimiento del formato GGUF Q8_0 no está medido.

## Requisitos de hardware

- VRAM estimada: el archivo Q8_0 ocupa 1,9 GB; con overhead de contexto y buffers de llama.cpp, un despliegue en GPU requiere aproximadamente 2,5-3 GB de VRAM.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM sirve para inferencia completa; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas, aunque el modelo es pequeño y no aprovecha las GPU de gama alta.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con al menos 4 GB de VRAM; también funciona en CPU pura.
- Opciones de despliegue: llama.cpp (`llama-server` con `--embeddings --pooling last -np 4 -fa on -c 1024`), y por tanto integrable en entornos que usen la API compatible con OpenAI. El modelo base ofrece además AWQ W4A16 para vLLM y bf16 para otros runtimes.
- Latencia y throughput: no disponibles en la información proporcionada. Al ser un modelo de 1,88 mil millones de parámetros en Q8_0, se espera un throughput alto en CPU y muy alto en GPU, pero no hay cifras publicadas.
- Advertencia de despliegue: no fijar `-ngl` manualmente en GPUs compartidas; dejar que el auto-fit de llama.cpp seleccione las capas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dimensión embedding | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| FRIDA-Embeddings-V2-2B-Legal-GGUF | ~1,88 B | 1024 | 2048 (Matryoshka) | MIT | GGUF Q8_0 | Especializado en derecho ruso; este artefacto |
| FRIDA-Embeddings-V2-2B-Legal (bf16) | ~1,88 B | 1024 | 2048 (Matryoshka) | MIT | safetensors | Mismo modelo sin cuantizar; 4,2 GB |
| ai-forever/FRIDA-Embeddings-V2-2B | ~1,88 B | no disponible | 2048 | no disponible | safetensors | Modelo base generalista; peor en retrieval jurídico |
| Roflmax/bge-m3-russian-legal | no disponible | no disponible | no disponible | no disponible | no disponible | Baseline de producción; menor nDCG@10 en los conjuntos jurídicos evaluados |

La comparativa se limita a los modelos presentes en la información disponible; no se dispone de datos de otros modelos de embeddings jurídicos rusos para ampliarla.

## Limitaciones y advertencias

- El modelo es exclusivamente un extractor de embeddings: no genera texto ni razona; cualquier uso generativo requiere un LLM adicional en el pipeline.
- Ventana de contexto de solo 1024 tokens; fragmentos más largos deben dividirse, lo que puede degradar la recuperación en documentos extensos.
- El rendimiento del formato GGUF Q8_0 no se ha medido de forma independiente; se asume una degradación mínima respecto al bf16, pero no está cuantificada.
- Las diferencias frente a los modelos comparados no se han validado estadísticamente; en conjuntos pequeños como parlorsky (22 consultas) o MIRACL-ru (100 consultas) las deltas pueden ser ruido.
- El ajuste está orientado al derecho ruso; el rendimiento en otros dominios o en inglés no está documentado y probablemente sea inferior.
- Riesgo de sesgo derivado del corpus de entrenamiento: la legislación y jurisprudencia rusas pueden contener sesgos históricos o institucionales que se reflejen en los embeddings.
- No se documentan evaluaciones de robustez ante consultas adversarias ni de alucinación (no aplica directamente al ser un modelo de recuperación, pero sí la calidad del ranking).
- Licencia MIT: permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento citados, que no se detallan.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axsapronov/FRIDA-Embeddings-V2-2B-Legal-GGUF
- Modelo base dense bf16: https://huggingface.co/axsapronov/FRIDA-Embeddings-V2-2B-Legal
- Variante AWQ W4A16 para vLLM: https://huggingface.co/axsapronov/FRIDA-Embeddings-V2-2B-Legal-AWQ
- Modelo original ai-forever: https://huggingface.co/ai-forever/FRIDA-Embeddings-V2-2B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Asistente legal LawIQ: https://lawiq.ru/
- Dataset RusLawOD: https://huggingface.co/datasets/irlspbru/RusLawOD
- Dataset de tribunales federales y generales rusos: https://huggingface.co/datasets/kamjke/federal-general-courts-ru
- Dataset de actos plenarios del Tribunal Supremo ruso: https://huggingface.co/datasets/Alexey5676/russian-supreme-court-plenum-acts
- Benchmark de contradicciones legales rusas: https://huggingface.co/datasets/letitbE/russian-legal-contradiction-benchmark
