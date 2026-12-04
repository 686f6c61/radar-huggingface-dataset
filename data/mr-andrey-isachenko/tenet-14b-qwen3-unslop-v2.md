# mr-andrey-isachenko/Tenet-14B-Qwen3-Unslop-v2

## Resumen

Tenet-14B-Qwen3-Unslop-v2 es un ajuste fino del modelo Qwen3-14B de Alibaba, desarrollado por un laboratorio de investigación independiente unipersonal (mr-andrey-isachenko) bajo la marca Tenet. El modelo aplica una batería de técnicas propietarias agrupadas como "Tenet v2": cirugía de subespacios ("Lancet Surgery") para preservar el razonamiento en cadena, GRPO con ventana de calibración de longitud, cuantización mixta CKA y verificación mecánica en un banco de pruebas propio. El objetivo declarado es conservar la capacidad de razonamiento y el uso de herramientas del modelo base mientras se eliminan comportamientos de rechazo y "slop" (texto de relleno) en escritura creativa.

El modelo tiene 14.768.307.200 parámetros en formato safetensors (BF16/FP8), se distribuye bajo licencia Apache 2.0 y admite los idiomas inglés, chino y ruso. Su relevancia actual radica en que es un ejemplo de ajuste fino agresivo orientado a "abliteración" (eliminación de rechazos) combinado con preservación del razonamiento, un equilibrio difícil de conseguir y de interés para quienes despliegan modelos locales sin filtros.

No obstante, los benchmarks publicados por el propio autor muestran un rendimiento muy degradado en tareas estándar (GSM8K al 5 % de precisión estricta, IFEval al 25 % a nivel de prompt), lo que sugiere que el proceso de ajuste ha sacrificado capacidades generales en favor de los objetivos específicos del autor. Esta ficha debe leerse con esa advertencia presente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-14B); el autor menciona "MoE router gates" en avisos sobre cuantización, pero el modelo base Qwen3-14B es denso |
| Parámetros totales | 14.768.307.200 |
| Parámetros activos | no disponible (modelo base denso) |
| Longitud de contexto | no disponible en la información proporcionada (el ejemplo de llama.cpp usa `-c 16384`) |
| Tipos de cuantización | BF16, FP8 (E4M3), GGUF: IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; receta mixta CKA de 5.014 bpw (Q8_0 en capas 0, 11, 12, 18, 39; Q6_K en 10, 13, 22; resto Q4_K_M) |
| Idiomas soportados | inglés, chino, ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo complementario) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-14B, un transformer denso con modo de razonamiento (etiquetas think) y soporte de tool calling. Sobre esa base, el autor aplica cuatro etapas: (1) "H15 Phase-Segmented Tri-Anchor Lancet Surgery", que separa los tokens de deliberación (entre etiquetas think) de los tokens de superficie posteriores y protege tres anclas ortogonales (autocorrección del CoT, razonamiento formal y Tool/SQL) en las capas de mayor ratio de contribución [18, 11, 22, 12, 13, 10], con restauración de norma L2 por fila; (2) "H16 Dual-Window Length-Calibrated Gated GRPO", un entrenamiento con GRPO que usa una ventana gaussiana asimétrica de calibración de longitud y proyección LoRA ortogonal (sin LoRA fusionado, `merged_lora_count == 0`); (3) "H14+ CKA Mixed-Precision GGUF", una receta de cuantización mixta que protege determinadas capas en Q8_0 y Q6_K; y (4) "H17 24-Seed Arena House Verification", una evaluación determinista sobre 24 prompts propios y 6 comprobaciones SQL de solo lectura en DuckDB.

Los datasets de entrenamiento citados son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, todos del propio autor. No se especifica el número de tokens de entrenamiento ni la composición detallada del dataset. El autor declara un "FP8 re-leakage" del 2,5898 % y un valor "Crest" de 3,5974 (por debajo del umbral de 25,0) como criterios de aptitud para FP8. No hay información sobre RLHF/DPO más allá del GRPO mencionado.

## Capacidades

- Generación de texto conversacional en inglés, chino y ruso.
- Razonamiento en modo "thinking" (etiquetas think), con preservación declarada de la autocorrección del CoT.
- Razonamiento formal y matemático (aunque los benchmarks propios muestran degradación severa en GSM8K).
- Generación de código y consultas SQL; el autor incluye un banco de pruebas SQL de solo lectura sobre DuckDB.
- Tool calling / function calling y uso en entornos agénticos (etiquetas agentic, tool-use).
- Escritura creativa con baja tasa de rechazo y de "slop" (8,33 % combinado según EQ-Bench).
- Modelo "abliterated"/"uncensored": reducción deliberada de rechazos.
- Compatible con despliegue en vLLM, llama.cpp, Ollama y LM Studio.

## Casos de uso

- Escritura creativa sin filtros: el modelo declara una tasa combinada de slop y rechazo del 8,33 % en EQ-Bench, lo que lo hace adecuado para generar narrativa, diálogos o ficción sin las negativas típicas de modelos alineados de forma conservadora.
- Generación de consultas SQL en pipelines de datos: el autor valida 6 comprobaciones SQL de solo lectura en DuckDB con la variante CKA-Q4_K_M, por lo que encaja en asistentes que traducen lenguaje natural a SQL sobre almacenes analíticos.
- Agentes con tool calling en local: al ser un modelo de 14B con soporte de function calling y cuantizaciones GGUF, puede ejecutarse en una sola GPU de consumo y usarse como cerebro de agentes que invocan APIs o herramientas.
- Asistencia conversacional multilingüe (inglés, chino, ruso): útil para soporte o chat en esos tres idiomas, aunque no se garantiza cobertura de otros.
- Prototipado de razonamiento con etiquetas think: sirve para experimentar con cadenas de razonamiento visibles y su post-procesado en aplicaciones de análisis.
- Despliegue con presupuesto de VRAM ajustado: la escalera GGUF (IQ4_XS a Q8_0) y la receta mixta de 5,014 bpw permiten elegir el equilibrio precisión/memoria en una única GPU.
- Investigación sobre abliteración y preservación de capacidades: el modelo y su pipeline documentado son un caso de estudio para quienes estudian cómo eliminar rechazos sin destruir el razonamiento.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`), medidos con Tenet OpenEvals sobre vLLM:

| Benchmark | Métrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,25 |
| IFEval | Instruction-level Strict Accuracy | 0,444444 |
| GSM8K | Strict Match | 0,05 |
| GSM8K | Accuracy | 0,05 |
| GSM8K | Flexible Extract | 0,25 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0,083333 |

Además, el autor reporta en la model card puntuaciones internas del "Arena House" de 91,67–95,83 HP en variantes GGUF de 4 bits, con 5 de 10 puertas de release superadas, y una tasa de cumplimiento directo de 1,00 y de paso de unslop de 0,917 en una auditoría de 12 semillas. Estos datos no son benchmarks estándar y no permiten comparación directa con otros modelos.

## Requisitos de hardware

- VRAM estimada: en BF16, aproximadamente 29,5 GB solo para pesos (14,77 B × 2 bytes), más KV cache; en FP8, unos 14,8 GB; en Q8_0, unos 15,7 GB; en Q6_K, unos 12,2 GB; en Q5_K_M, unos 10,2 GB; en Q4_K_M, unos 8,9 GB; en IQ4_XS, unos 8,1 GB (estimaciones a partir del número de parámetros, sin overhead).
- GPU recomendadas: A100 40/80 GB o H100 para BF16 con contexto largo; L40S o RTX 6000 Ada para FP8; RTX 4090 (24 GB) para FP8 o Q8_0 con contexto moderado; RTX 3090/4080 (16–24 GB) para Q4_K_M–Q6_K.
- Cabe en GPU de consumo: sí, en RTX 4090 con Q8_0 o FP8, y en GPUs de 12–16 GB con Q4_K_M o IQ4_XS.
- Opciones de despliegue: vLLM (usado por el autor para las evaluaciones), llama.cpp (`llama-cli -ngl 99 -c 16384 -cnv`), Ollama (`ollama run hf.co/...:Q4_K_M`), LM Studio, y TGI por compatibilidad con transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-14B-Qwen3-Unslop-v2 | 14,77 B | no disponible | Apache 2.0 | Ajuste abliterado con benchmarks propios degradados (GSM8K 5 %) |
| Qwen/Qwen3-14B (base) | 14,77 B | no disponible en la información | Apache 2.0 | Modelo original con alineación estándar y rendimiento de referencia superior en tareas generales |
| Alternativas abliteradas de la comunidad sobre Qwen3-14B | ~14,77 B | variable | Apache 2.0 | Existen múltiples variantes; no se dispone de datos comparativos verificados en la información proporcionada |

No se dispone de resultados de benchmarks verificados de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa queda como "no disponible".

## Limitaciones y advertencias

- Degradación severa de capacidades generales: GSM8K al 5 % de precisión estricta e IFEval al 25 % a nivel de prompt, muy por debajo de lo esperable en Qwen3-14B; no recomendable para matemáticas o instrucciones estrictas sin validación previa.
- Benchmarks no verificados: todos los resultados son declarados por el autor (`verified: false`) y varios proceden de suites internas no estándar.
- Riesgo de alucinación y de contenido inapropiado: al ser un modelo "abliterated"/"uncensored", la reducción de rechazos implica menor protección frente a salidas dañinas, sesgadas o falsas; requiere moderación externa en producción.
- Idiomas limitados: solo inglés, chino y ruso declarados; el castellano no está soportado de forma oficial.
- Contexto no documentado: no se especifica la longitud de contexto oficial; el ejemplo de llama.cpp usa 16 384 tokens, pero no debe asumirse como máximo garantizado.
- Cuantizaciones de terceros: el autor advierte de que los cuantizadores uniformes genéricos degradan el subespacio Lancet y recomienda usar solo los GGUF oficiales del repo complementario.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume la responsabilidad sobre el contenido generado y sobre el cumplimiento normativo.
- Laboratorio unipersonal: el proyecto depende de un único autor; la sostenibilidad, el soporte y la reproducibilidad de los resultados son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-14B-Qwen3-Unslop-v2
- Repositorio GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3-14B-Abliterated-Unslop-v2-GGUF
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab (LoRA Studio en T4): https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del proyecto: https://doi.org/10.5281/zenodo.24705758
