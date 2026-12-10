# axsapronov/FRIDA-Embeddings-V2-2B-Legal-GGUF

## Resumen

FRIDA-Embeddings-V2-2B-Legal-GGUF es la versión cuantizada en formato GGUF Q8_0 de FRIDA-Embeddings-V2-2B-Legal, un modelo de embeddings densos especializado en recuperación semántica (retrieval) sobre derecho ruso. Lo desarrolla el usuario axsapronov a partir de un ajuste fino LoRA sobre ai-forever/FRIDA-Embeddings-V2-2B, el modelo base de embeddings de la familia FRIDA. Su propósito es servir como motor de búsqueda semántica y RAG en dominios jurídicos rusos, tanto en legislación como en jurisprudencia y actos normativos.

El artefacto que nos ocupa no introduce cambios arquitectónicos ni de entrenamiento: es el mismo checkpoint fusionado en bf16 reconvertido a GGUF de 8 bits mediante llama.cpp, lo que reduce el peso de 4,2 GB a 1,9 GB y permite despliegues locales o híbridos CPU+GPU. El modelo base declara 1.881.825.088 parámetros totales y produce vectores densos de 2048 dimensiones con truncamiento Matryoshka.

Es relevante porque cubre un nicho poco atendido (retrieval jurídico en ruso) con una licencia MIT permisiva, y porque su formato GGUF lo hace desplegable en infraestructura modesta mediante llama-server con API compatible con OpenAI. La model card advierte que el impacto de la cuantización sobre la calidad de recuperación no se ha medido de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con rama SSM (arch override Qwen3.5) para embeddings; rama token/multivector congelada |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens (entrenado y validado en esa longitud) |
| Tipos de cuantizacion | GGUF Q8_0 (esta version); BF16 y AWQ W4A16 disponibles en otros repositorios |
| Idiomas soportados | ru, en |
| Licencia | MIT |
| Formato de pesos | GGUF (Q8_0); safetensors en el modelo base |

| Parametro adicional | Valor |
|---|---|
| Dimension del vector | 2048 (denso, normalizado L2); truncamiento Matryoshka heredado |
| Tamano del repositorio | 2,0 GB (pesos Q8_0: 1,9 GB; bf16: 4,2 GB) |
| Libreria / runtime | llama.cpp (llama-server) |
| Pooling | last |
| Modelo base | axsapronov/FRIDA-Embeddings-V2-2B-Legal (a su vez LoRA sobre ai-forever/FRIDA-Embeddings-V2-2B) |

## Arquitectura y entrenamiento

El modelo es un encoder de embeddings densos construido sobre la arquitectura de FRIDA-Embeddings-V2-2B, que combina atención transformer con componentes de espacio de estados (SSM); la conversión a GGUF se realizó con un arch_override específico para la arquitectura Qwen3.5 (SSM). La rama densa es la que se ha ajustado mediante LoRA para el dominio jurídico ruso, mientras que la rama token/multivector permanece congelada. La salida es un vector denso de 2048 dimensiones con normalización L2 y truncamiento Matryoshka, lo que permite reducir la dimensionalidad en indexación sin reentrenar.

El ajuste fino LoRA se realizó sobre un corpus jurídico ruso compuesto por los datasets irlspbru/RusLawOD (legislación), kamjke/federal-general-courts-ru (tribunales federales), Alexey5676/russian-supreme-court-plenum-acts (actos del pleno del Tribunal Supremo) y letitbE/russian-legal-contradiction-benchmark (benchmark de contradicciones jurídicas). La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; esa información se remite a la ficha del modelo base. El contexto de entrenamiento y validación es de 1024 tokens, valor que debe pasarse explícitamente con `-c 1024` en llama.cpp.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica y recuperación de documentos (pipeline feature-extraction).
- Recuperación densa (dense retrieval) especializada en dominio jurídico ruso: legislación, jurisprudencia y actos normativos.
- Soporte de truncamiento Matryoshka sobre el vector de 2048 dimensiones, útil para reducir coste de índice.
- Bilingüe ruso-inglés, con foco principal en ruso jurídico.
- Compatible con API OpenAI de embeddings (`POST /v1/embeddings`) a través de llama-server.
- Integrable en pipelines RAG y sistemas de búsqueda híbrida CPU+GPU.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso; su función es exclusivamente vectorizar texto.

## Casos de uso

- Búsqueda semántica en bases de legislación rusa: indexar artículos y recuperar los más relevantes para una consulta en lenguaje natural, aprovechando el ajuste sobre RusLawOD y la ventana de 1024 tokens por fragmento.
- Asistente jurídico RAG en producción: la model card indica que esta misma familia se usa en el asistente «Усидчивый Юрист» (LawIQ); el GGUF permite desplegar el retrieval en servidor local o híbrido sin depender de GPU dedicada.
- Recuperación de jurisprudencia y actos del Tribunal Supremo: indexar resoluciones y actos del pleno para localizar precedentes relevantes ante una consulta concreta.
- Detección de contradicciones normativas: usar los embeddings para comparar fragmentos y señalar pasajes potencialmente conflictivos, apoyándose en el benchmark de contradicciones del dataset de entrenamiento.
- Despliegue en infraestructura modesta: con 1,9 GB en Q8_0 y soporte de fallback CPU, se puede ejecutar en estaciones de trabajo sin GPU dedicada o en servidores con VRAM limitada.
- Prototipado y evaluación local de pipelines RAG jurídicos: al ser MIT y funcionar con llama.cpp, permite iterar sobre el índice y la política de prefijos sin coste de licencia.
- Búsqueda multilingüe ru-en en documentación legal: consultas en inglés sobre corpus en ruso, dentro de las capacidades bilingües declaradas.

## Benchmarks y rendimiento

Los resultados publicados corresponden al checkpoint bf16 del modelo base; la model card advierte explícitamente que la delta introducida por la cuantización GGUF no se ha medido. Métricas: Recall@5 / nDCG@10 (%).

| Modelo | plenum (271 q / 13.597 d) | parlorsky (22 / 9.162) | MIRACL-ru (100 / 219.114) | norm-precision (204 / 2.765) | RusLawOD (4.951 / 43.399) |
|---|---|---|---|---|---|
| bge-m3-russian-legal (baseline) | 30,3 / 24,8 | 1,2 / 75,4 | 16,4 / 30,7 | 56,4 / 48,8 | 43,5 / 54,5 |
| FRIDA-V2-2B out-of-box | 40,2 / 35,7 | 1,1 / 75,6 | 6,0 / 11,2 | 66,7 / 57,6 | 50,6 / 64,1 |
| FRIDA-Embeddings-V2-2B-Legal (bf16) | 42,1 / 35,5 | 1,2 / 79,3 | 6,1 / 12,4 | 68,6 / 59,3 | 51,8 / 65,1 |

Rendimiento medido en esta versión GGUF: en una RTX 3090 compartida con fallback parcial a CPU por falta de VRAM, aproximadamente 425 ms por consulta corta y unos 5 documentos por segundo en textos largos (~900 caracteres). Para indexación masiva (>100k fragmentos) la model card recomienda el variant AWQ con vLLM sobre GPU dedicada.

## Requisitos de hardware

- VRAM estimada: los pesos Q8_0 ocupan 1,9 GB; con overhead de contexto de 1024 tokens y pooling, un despliegue cómodo requiere en torno a 2,5-3 GB de VRAM.
- GPU recomendadas: RTX 3090, RTX 4090, A100 o H100 para despliegues dedicados; también funciona en GPUs consumer de gama media con suficiente VRAM.
- Cabe en GPU consumer: sí, en tarjetas con 4 GB o más de VRAM; también admite ejecución híbrida CPU+GPU con fallback parcial.
- Opciones de despliegue: llama.cpp (llama-server con `--embeddings --pooling last -np 4 -fa on -c 1024`), API compatible con OpenAI; para alto rendimiento, el variant AWQ con vLLM.
- Latencia y throughput: ~425 ms por consulta corta y ~5 doc/s en textos largos en RTX 3090 compartida con fallback CPU; no hay cifras publicadas para GPU dedicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| FRIDA-Embeddings-V2-2B-Legal-GGUF | 1,88 B | 1024 | Embeddings densos jurídico ruso | MIT | GGUF Q8_0 |
| bge-m3-russian-legal | no disponible | no disponible | Embeddings jurídico ruso (baseline de producción) | no disponible | no disponible |
| ai-forever/FRIDA-Embeddings-V2-2B | no disponible | no disponible | Embeddings generales ru/en | no disponible | safetensors |
| axsapronov/FRIDA-Embeddings-V2-2B-Legal-AWQ | 1,88 B (aprox.) | 1024 | Mismo modelo, cuantizado W4A16 para vLLM | MIT | AWQ |

En los cinco conjuntos de recuperación evaluados, el ajuste jurídico supera al baseline bge-m3-russian-legal y al FRIDA base en plenum, norm-precision y RusLawOD, mientras que en MIRACL-ru (prueba de olvido de conocimiento general) queda por debajo del baseline, lo que refleja la especialización del ajuste.

## Limitaciones y advertencias

- La calidad de recuperación tras la cuantización GGUF Q8_0 no se ha medido de forma independiente respecto al bf16; los benchmarks publicados corresponden al checkpoint bf16.
- Ventana de contexto limitada a 1024 tokens: textos más largos deben fragmentarse, lo que puede afectar a la coherencia de la recuperación.
- Especialización muy marcada en derecho ruso: el rendimiento en MIRACL-ru cae notablemente frente al baseline (6,1 / 12,4 frente a 16,4 / 30,7), lo que indica pérdida de conocimiento general.
- Riesgo de alucinación no aplica a la generación (no genera texto), pero sí puede recuperar pasajes irrelevantes o desactualizados si el corpus no está curado.
- Idiomas limitados a ruso e inglés; no se declara soporte para castellano ni otras lenguas.
- Licencia MIT permite uso comercial, pero el usuario debe verificar las licencias de los datasets de entrenamiento y del modelo base para su caso concreto.
- La model card no documenta sesgos específicos, composición exacta del dataset ni número de tokens de entrenamiento.
- Para indexación a gran escala, el throughput de esta versión GGUF (~5 doc/s) puede ser insuficiente; se recomienda el variant AWQ con vLLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axsapronov/FRIDA-Embeddings-V2-2B-Legal-GGUF
- Modelo base bf16: https://huggingface.co/axsapronov/FRIDA-Embeddings-V2-2B-Legal
- Variante AWQ W4A16: https://huggingface.co/axsapronov/FRIDA-Embeddings-V2-2B-Legal-AWQ
- Modelo original ai-forever: https://huggingface.co/ai-forever/FRIDA-Embeddings-V2-2B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Asistente LawIQ: https://lawiq.ru/
- Dataset RusLawOD: https://huggingface.co/datasets/irlspbru/RusLawOD
- Dataset federal-general-courts-ru: https://huggingface.co/datasets/kamjke/federal-general-courts-ru
- Dataset russian-supreme-court-plenum-acts: https://huggingface.co/datasets/Alexey5676/russian-supreme-court-plenum-acts
- Dataset russian-legal-contradiction-benchmark: https://huggingface.co/datasets/letitbE/russian-legal-contradiction-benchmark
