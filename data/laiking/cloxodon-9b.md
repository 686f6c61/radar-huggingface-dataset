# laiking/Cloxodon-9B

## Resumen

Cloxodon-9B es un modelo de 9.000 millones de parámetros desarrollado por Mathieu Laï-king (laiking) y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de decisión genómica de "Sistema 1": en lugar de generar cadenas de razonamiento largas, lee secuencias de ADN y preguntas biológicas en un único pase hacia adelante y emite probabilidades calibradas sobre opciones candidatas. Está afinado a partir de `baselabs/elephant-1` (una variante de Qwen3.5-9B) y destilado del profesor de razonamiento `HuggingFaceBio/Carbon-X` (14,8B).

Su relevancia radica en la eficiencia: según el autor, logra el 83,8 % de la puntuación de un profesor de 14,8B con cadena de pensamiento, pero con una inferencia aproximadamente 4,2 veces más rápida (unos 109 ms por decisión en una NVIDIA H100, unas 9,2 decisiones por segundo). Sobre cinco benchmarks genómicos adaptados (6.091 filas de evaluación) eleva la media del modelo base del 40,61 % al 55,88 %, con un AUROC de 0,830 en variantes no-SNV (indels y variantes complejas).

La arquitectura combina capas Gated DeltaNet con atención completa bidireccional por bloques, junto con una cabeza de lectura de opciones `OneJev` (`slot_lm`). El modelo está orientado a inglés y secuencias de ADN IUPAC/ACGT con tokenización híbrida de 6-mer.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Gated DeltaNet + atención completa bidireccional por bloques (`Qwen3_5ForCausalLM` con lectura de opciones `OneJev` `slot_lm`) |
| Parámetros totales | 8.998.892.032 (~9B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (se evalúan ventanas de hasta 8.192 pb en FrontierVEP) |
| Tipos de cuantización | No disponible (pesos en safetensors; el repo ocupa 18,0 GB) |
| Idiomas soportados | Inglés + secuencias de ADN IUPAC/ACGT |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

Cloxodon-9B parte de `baselabs/elephant-1`, un modelo de decisión basado en Qwen3.5-9B, y conserva su arquitectura híbrida: capas Gated DeltaNet (atención lineal con estado recurrente) combinadas con atención completa bidireccional por bloques. La salida no es texto libre generado token a token, sino una distribución de probabilidad calibrada sobre un conjunto de opciones candidatas mediante el mecanismo `OneJev` `slot_lm`. Esto permite clasificar o puntuar en un único pase hacia adelante.

El entrenamiento combina ajuste fino supervisado y destilación de conocimiento desde el profesor `HuggingFaceBio/Carbon-X` (14,8B), que emplea cadena de pensamiento. Los datos provienen de varios corpus genómicos: `HuggingFaceBio/FineDNA`, `wanglab/variant_effect_coding`, `wanglab/variant_effect_non_snv`, `HuggingFaceBio/genomeqa`, `HuggingFaceBio/clinvar-vep`, `GenerTeam/variant-effect-prediction` y `GenerTeam/sequence-recovery`. La tokenización híbrida de 6-mer permite representar secuencias de ADN de forma compacta. No se especifican en la información disponible el número total de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Clasificación y puntuación calibrada de variantes genómicas (SNV codificantes, inserciones, deleciones y variantes complejas) en una sola pasada.
- Predicción de efecto de variantes (VEP) en ventanas de hasta 8.192 pb (evaluado en FrontierVEP sobre ClinVar).
- Clasificación regulatoria y taxonómica de ADN: motivos de secuencia, enhancers frente a promotores, sitios de unión de factores de transcripción y clados eucariotas.
- Recuperación de bases faltantes en secuencias (tarea NextBase-Choice de `GenerTeam/sequence-recovery`).
- Respuesta a preguntas genómicas de opción múltiple (GenomeQA, 6 subtareas).
- Salida de probabilidades calibradas apta para umbrales de confianza y cascadas de escalado Sistema 1 / Sistema 2.
- No dispone de tool calling, capacidades de agente, visión ni audio según la información disponible; el modelo está especializado en decisión genómica y texto en inglés.

## Casos de uso

- Triaje de alto rendimiento de efectos de variantes: el modelo puntúa SNV codificantes, indels y variantes complejas en ventanas de hasta 8.192 pb a unas 8,5–8,8 decisiones por segundo en una sola H100, lo que permite filtrar miles de variantes por hora antes de un análisis más costoso.
- Cascadas Sistema 1 / Sistema 2: aceptar localmente las llamadas de alta confianza (el autor reporta 95,0 % de precisión selectiva en BioReason Non-SNV y 100 % en BioReason Coding con confianza ≥ 0,80) y derivar solo los casos dudosos a un modelo de razonamiento lento o a revisión humana.
- Clasificación regulatoria de secuencias: identificar enhancers, promotores y sitios de unión de factores de transcripción en genomas anotados, usando la ventana de contexto y la tokenización 6-mer para capturar motivos locales.
- Clasificación taxonómica y de clados eucariotas a partir de fragmentos de ADN, útil en pipelines metagenómicos o de control de calidad.
- Apoyo a la anotación clínica de variantes: con salida calibrada y AUROC de 0,830 en variantes no-SNV, el modelo puede priorizar variantes benignas frente a patogénicas en conjuntos ClinVar antes de la validación experimental.
- Recuperación de bases en secuencias incompletas (NextBase-Choice): reconstruir posiciones faltantes en ensamblajes o lecturas con huecos, como paso previo a la anotación.
- Evaluación y benchmarking de modelos genómicos: servir como referencia rápida de Sistema 1 frente a profesores de cadena de pensamiento en experimentos de destilación.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados de forma independiente):

| Benchmark | Métrica | Valor |
|---|---|---|
| BioReason Coding (`wanglab/variant_effect_coding`, test) | Balanced Accuracy | 58,44 |
| BioReason Coding (`wanglab/variant_effect_coding`, test) | AUROC | 0,6158 |
| BioReason Non-SNV (`wanglab/variant_effect_non_snv`, test) | Balanced Accuracy | 75,72 |
| BioReason Non-SNV (`wanglab/variant_effect_non_snv`, test) | AUROC | 0,8296 |
| GenomeQA (6 subtareas, `mcq_carbon`, train) | Subtask Macro Accuracy | 54,23 |
| NextBase-Choice (`GenerTeam/sequence-recovery`, test) | Accuracy | 35,50 |
| FrontierVEP (8.192 pb ClinVar SNV, test) | Accuracy | 55,50 |
| FrontierVEP (8.192 pb ClinVar SNV, test) | AUROC | 0,6120 |
| 5-Benchmark Average (6.091 filas, test) | Mean Primary Score | 55,88 |

Según el autor, la media de cinco benchmarks sube del 40,61 % (modelo base `baselabs/elephant-1` sin modificar) al 55,88 % (+15,27 pp), con una media de dos semillas de 55,30 % ± 0,57 pp. El modelo retiene el 83,8 % de la puntuación del profesor `HuggingFaceBio/Carbon-X` (14,8B) con una inferencia unas 4,2 veces más rápida.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 9B parámetros en safetensors (repo de 18,0 GB), la inferencia en precisión nativa (bf16/fp16) requiere del orden de 18–20 GB de VRAM; en cuantización de 8 bits rondaría los 10–12 GB y en 4 bits unos 6–8 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: el autor reporta mediciones en NVIDIA H100 (~109 ms por decisión, 8,5–9,2 decisiones por segundo). No se publican mediciones en otras GPU.
- ¿Cabe en GPU de consumo? No hay datos del autor; por tamaño, sería viable en tarjetas de 24 GB (RTX 4090, RTX 3090) en bf16 ajustado o en cuantizaciones de 8/4 bits, pero no está verificado.
- Opciones de despliegue: el modelo usa la librería `transformers` y la arquitectura `Qwen3_5ForCausalLM` con la cabeza `OneJev` `slot_lm`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI. El repositorio de entrenamiento y evaluación es `mathieulaiking/decision-dna`.
- Latencia y throughput: ~109 ms por decisión y ~9,2 decisiones por segundo en una H100 según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | Licencia | Notas |
|---|---|---|---|---|
| Cloxodon-9B | ~9B | Sistema 1, decisión calibrada en un pase | Apache 2.0 | Media 55,88 % en 5 benchmarks genómicos; ~109 ms/decisión en H100 |
| `baselabs/elephant-1` | ~9B | Modelo de decisión base (Qwen3.5-9B) | No disponible | Modelo base sin ajuste genómico; media 40,61 % en los mismos 5 benchmarks |
| `HuggingFaceBio/Carbon-X` | 14,8B | Profesor con cadena de pensamiento | No disponible | Referencia de destilación; Cloxodon-9B retiene el 83,8 % de su puntuación con ~4,2× más throughput |

No se dispone de comparativas con otros modelos genómicos especializados (por ejemplo, modelos de efecto de variantes basados en transformers de secuencia) en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y figuran como no verificados (`verified: false`) en el `model-index`; deben tratarse con cautela hasta su reproducción independiente.
- El modelo está especializado en decisión genómica y texto en inglés; no es un modelo de propósito general y su rendimiento fuera de tareas de ADN/biología no está documentado.
- La precisión en algunas tareas es moderada: 35,50 % en NextBase-Choice y 55,50 % de accuracy en FrontierVEP, lo que limita su uso como único criterio en decisiones clínicas.
- Riesgo de alucinación y de sobreconfianza: aunque la salida es calibrada, no se documentan análisis de calibración fuera de los conjuntos de evaluación del autor.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a secuencias fuera de distribución.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base (`baselabs/elephant-1`) y el profesor (`HuggingFaceBio/Carbon-X`) tienen licencias no especificadas en la información disponible; conviene verificar su compatibilidad antes de un despliegue comercial.
- No se especifican requisitos de hardware fuera de la H100 ni soporte en motores de inferencia habituales (vLLM, llama.cpp, Ollama), lo que puede complicar el despliegue en producción.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laiking/Cloxodon-9B
- Modelo base: https://huggingface.co/baselabs/elephant-1
- Profesor de destilación: https://huggingface.co/HuggingFaceBio/Carbon-X
- Repositorio de entrenamiento y evaluación: https://github.com/mathieulaiking/decision-dna
- Corpus de entrenamiento: https://huggingface.co/datasets/HuggingFaceBio/FineDNA
- Dataset de efecto de variantes codificantes: https://huggingface.co/datasets/wanglab/variant_effect_coding
- Dataset de variantes no-SNV: https://huggingface.co/datasets/wanglab/variant_effect_non_snv
- Dataset GenomeQA: https://huggingface.co/datasets/HuggingFaceBio/genomeqa
- Dataset ClinVar VEP: https://huggingface.co/datasets/HuggingFaceBio/clinvar-vep
- Dataset de predicción de efecto de variantes: https://huggingface.co/datasets/GenerTeam/variant-effect-prediction
- Dataset de recuperación de secuencias: https://huggingface.co/datasets/GenerTeam/sequence-recovery
- Suite de evaluación de 5 benchmarks: https://huggingface.co/datasets/decision-dna/5-benchmark-suite
