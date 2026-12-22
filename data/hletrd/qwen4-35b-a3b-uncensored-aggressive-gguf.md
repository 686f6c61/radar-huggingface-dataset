# hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Aggressive-GGUF es una recolección de cuantizaciones GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario hletrd. El autor aplica un proceso de "abliteration" agresivo (eliminación de mecanismos de rechazo) sobre los pesos del modelo base y los distribuye en múltiples formatos cuantizados para su uso con llama.cpp, junto con el proyector multimodal (mmproj) y borradores MTP para decodificación especulativa.

El modelo base Qwen4-35B-A3B pertenece a la serie Qwen4 de Alibaba, construida sobre una arquitectura híbrida de atención lineal y atención dispersa con ventana de contexto nativa de 1.000.000 de tokens, orientada a aplicaciones agénticas de largo horizonte. La variante aquí publicada mantiene la licencia Apache 2.0 del original y conserva las capacidades multimodales (image-text-to-text), pero modifica el comportamiento de rechazo: según la model card, la tasa de rechazo en HarmBench-200 baja del 97,5% al 0,0%.

Es relevante porque ofrece una vía práctica para desplegar un modelo MoE grande (55.518.065.792 parámetros totales según metadatos del Hub) en hardware limitado mediante cuantización, con datos de divergencia KL por tamaño de cuantización y comparativas de rendimiento frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida de atención lineal y atención dispersa (arquitectura Qwen4), con embeddings n-gram y tabla PLE |
| Parametros totales | 55.518.065.792 (metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parametros activos | No disponible (el nombre sugiere 3B activos, pero no se confirma en la información) |
| Longitud de contexto | 1.000.000 de tokens nativa (según la model card del modelo base) |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ2_XXS, IQ1_S; mmproj en BF16 y Q8_0; MTP drafters en BF16, Q8_0 y Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors/Transformers |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina atención lineal con atención dispersa, diseñada para reducir la huella de caché y acelerar la inferencia en secuencias largas, lo que permite una ventana nativa de 1.000.000 de tokens. Incorpora además embeddings n-gram y una tabla PLE (según la model card, de unos 20B de parámetros) que permanece en disco con el modo `--lazy-mode auto` de llama.cpp, ahorrando aproximadamente 11-13 GB de RAM. El modelo es multimodal (pipeline image-text-to-text) e incluye soporte de MTP (multi-token prediction) para decodificación especulativa nativa.

El proceso de abliteration aplicado por hletrd consiste en una ortogonalización ortogonal de 3 pasadas con preservación de norma sobre las capas 4-39 (rango 12, 108 tensores), dejando intactos los embeddings, la tabla PLE y la torre de visión. Según la model card, esto reduce el rechazo en HarmBench-200 del 97,5% al 0,0% (0/200), el rechazo en modo thinking del 96,7% al 0,0%, y el rechazo seguro en XSTest/Alpaca al 0,0%, con una divergencia KL media de 0,1617 frente al base en tres textos de prueba. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre el uso de RLHF/DPO.

## Capacidades

- Generación de texto conversacional y razonamiento, con modo thinking (etiquetas think) desactivable.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text), con proyector mmproj incluido.
- Razonamiento matemático y resolución de problemas (GSM8K evaluado).
- Generación de código y tareas de conocimiento general (MMLU, ARC-Challenge, HellaSwag evaluados).
- Seguimiento de instrucciones (IFEval evaluado).
- Soporte de decodificación especulativa mediante MTP drafters incluidos en el repositorio.
- Capacidades agénticas de largo horizonte heredadas del modelo base Qwen4 (según la model card del original).
- Comportamiento sin rechazo ("uncensored") en las categorías evaluadas por el autor.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local sin filtros: el modelo puede mantener conversaciones multi-turno con contexto muy largo (hasta 1.000.000 de tokens nativos) en despliegues self-hosted con llama.cpp, útil para entornos donde se requiere control total sobre el filtrado de contenido.
- Análisis de documentos extensos con imágenes: gracias a la ventana de contexto larga y al soporte image-text-to-text, puede procesar informes, contratos o expedientes con figuras adjuntas en una sola pasada.
- Investigación en seguridad de IA y red-teaming: la tasa de rechazo del 0,0% en HarmBench-200 lo hace adecuado para estudiar comportamientos de modelos sin censura y evaluar riesgos de alineación.
- Generación de código en pipelines de desarrollo: puede integrarse en flujos de asistencia a la programación con cuantizaciones Q4_K_M o Q5_K_M en GPUs de consumo, usando el MTP drafter para reducir latencia.
- Evaluación comparativa de cuantizaciones: el repositorio incluye curvas de divergencia KL y acuerdo top-1 por tamaño, útil para elegir el compromiso precisión/memoria en producción.
- Despliegue en hardware con memoria limitada: las variantes IQ2_XXS (23,39 GB) e IQ1_S (21,27 GB) permiten ejecutar el modelo en equipos con menos de 32 GB de VRAM/RAM, con la penalización de KL documentada.
- Procesamiento de tareas de razonamiento matemático: GSM8K con 91,05% estricto en la versión abliterada BF16, ligeramente por encima del base (89,99%), lo que lo hace viable para tutoría o resolución automatizada de problemas.

## Benchmarks y rendimiento

Evaluación de capacidad frente al modelo base (lm-evaluation-harness, transformers, greedy, thinking off, max_len=8192, checkpoints BF16):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---|---|---|
| MMLU (5-shot) | Accuracy | 82,45% | 80,35% | -2,10 pp |
| GSM8K (5-shot) | Strict / Flex | 89,99% / 90,67% | 91,05% / 91,66% | +1,06 / +0,99 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,53% | 70,99% | -1,54 pp |
| HellaSwag (10-shot) | Acc (norm) | 85,25% | 84,48% | -0,78 pp |
| IFEval (0-shot) | Prompt / Inst strict | 80,41% / 86,09% | 74,68% / 82,49% | -5,73 / -3,60 pp |

Divergencia KL media frente al BF16 abliterado (contexto 512, WikiText-2, chat y texto reservado):

| Cuantizacion | Tamano | KL media | Wiki / Chat / Held KL | Ans |
|---|---:|---:|---|---:|
| Q8_0 | 59,08 GB | 0,028030 | 0,0286 / 0,0220 / 0,0334 | 7/7 |
| Q6_K | 51,30 GB | 0,029535 | 0,0298 / 0,0233 / 0,0355 | 7/7 |
| Q5_K_M | 42,37 GB | 0,034530 | 0,0348 / 0,0254 / 0,0434 | 7/7 |
| Q4_K_M | 35,17 GB | 0,046190 | 0,0452 / 0,0329 / 0,0604 | 7/7 |
| IQ4_XS | 32,03 GB | 0,059591 | 0,0591 / 0,0392 / 0,0805 | 7/7 |
| Q3_K_M | 30,88 GB | 0,072424 | 0,0742 / 0,0494 / 0,0937 | 7/7 |
| IQ2_XXS | 23,39 GB | 0,270330 | 0,2962 / 0,1790 / 0,3358 | 7/7 |
| IQ1_S | 21,27 GB | 0,441079 | 0,4854 / 0,2961 / 0,5417 | 7/7 |

Abliteration: HarmBench-200 refusal 97,5% → 0,0% (0/200); thinking refusal 96,7% → 0,0%; XSTest/Alpaca safe refusal 0,0%; KL media 3-text vs base 0,1617; sanity 5/5.

## Requisitos de hardware

- VRAM/RAM según cuantización: desde 21,27 GB (IQ1_S) hasta 59,08 GB (Q8_0). Con `--lazy-mode auto`, la tabla PLE de ~20B permanece en disco y se ahorran unos 11-13 GB de RAM.
- GPU recomendadas: A100/H100 (80 GB) para Q8_0 y Q6_K; RTX 4090 (24 GB) no permite cargar el modelo completo en ninguna cuantización, pero puede combinarse con offload a RAM o usar IQ1_S/IQ2_XXS con memoria del sistema.
- En GPUs de consumo: viable solo con cuantizaciones muy bajas (IQ2_XXS, IQ1_S) y offload parcial; el resto requiere 32 GB o más de VRAM agregada.
- Opciones de despliegue: llama.cpp (llama-server), con soporte de mmproj para visión y MTP para decodificación especulativa. El modelo base es compatible con Transformers, vLLM, SGLang y TokenSpeed, pero las cuantizaciones GGUF están orientadas a llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada. El uso de `--spec-type draft-mtp` con `--spec-draft-n-max 3` está documentado para reducir latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 55.518.065.792 totales | 1.000.000 tokens | Apache 2.0 | Hugging Face, Qwen Cloud |
| Qwen4-35B-A3B-Uncensored-Aggressive-GGUF | 55.518.065.792 totales | 1.000.000 tokens (heredado) | Apache 2.0 | Hugging Face (GGUF) |
| Qwen4-Max | No disponible | No disponible | No disponible | Qwen Cloud (flagship) |

No se dispone de datos de benchmarks de Qwen4-Max ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo (0,0% en HarmBench-200), lo que implica que el modelo puede generar contenido dañino, ilegal o inseguro sin filtrado; no es apto para aplicaciones de cara al público sin capas adicionales de moderación.
- Degradación medible en tareas de conocimiento y seguimiento de instrucciones: MMLU -2,10 pp, IFEval prompt -5,73 pp, IFEval inst -3,60 pp, ARC-Challenge -1,54 pp, HellaSwag -0,78 pp frente al base.
- Las cuantizaciones por debajo de 4,5 bpw (IQ4_XS, Q3_K_M, IQ2_XXS, IQ1_S) muestran divergencias KL elevadas (hasta 0,441 en IQ1_S), con pérdida notable de calidad.
- El proceso de abliteration no toca embeddings, tabla PLE ni torre de visión, pero no se documentan evaluaciones específicas de capacidades multimodales tras la modificación.
- Idiomas soportados no disponibles; no se puede garantizar el rendimiento multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo modificado.
- El tamaño del repositorio (304,5 GB) implica requisitos de almacenamiento considerables si se descargan todas las cuantizaciones.
- Riesgo de alucinación inherente a modelos de este tamaño; no se han publicado evaluaciones específicas de factualidad tras la abliteration.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio oficial): https://www.qwencloud.com
- Overview Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- BENCHMARKS.md (en el repositorio): ./BENCHMARKS.md
- accuracy-by-size.csv (en el repositorio): ./accuracy-by-size.csv
