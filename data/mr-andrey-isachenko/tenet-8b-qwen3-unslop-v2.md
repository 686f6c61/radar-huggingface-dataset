# mr-andrey-isachenko/Tenet-8B-Qwen3-Unslop-v2

## Resumen

Tenet-8B-Qwen3-Unslop-v2 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3-8B publicado por el desarrollador independiente mr-andrey-isachenko dentro de su línea de trabajo "Tenet". El modelo parte de los 8.190.735.360 parámetros del Qwen3-8B original y aplica una combinación de técnicas propietarias que el autor denomina "Tri-Anchor Lancet surgery", "Dual-Window Length-Calibrated Gated GRPO" y cuantización calibrada por dominio en GGUF Q4_K_M. El objetivo declarado es mejorar la integridad de las etiquetas think, reducir el "slop" (texto de relleno y rechazos innecesarios) y reforzar el razonamiento, el uso de herramientas y la generación de SQL.

La relevancia del modelo reside en su enfoque: en lugar de entrenar desde cero, el autor interviene quirúrgicamente sobre un modelo base consolidado para corregir patologías concretas del ajuste conversacional (colapso de longitud, fugas de contenido, degradación de las etiquetas de razonamiento). Publica además métricas internas de sus propias compuertas de calidad (10/10 release gates, 100% de integridad de etiquetas think, 0,0% de colapso de longitud) y benchmarks estándar ejecutados con vLLM.

Es un modelo de texto de 8B parámetros, licencia Apache 2.0, con pesos en safetensors y GGUF, pensado para despliegue en vLLM y compatible con endpoints tipo OpenRouter. Su ventana de contexto no se especifica en la información disponible, aunque hereda la del Qwen3-8B base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Qwen3-8B) |
| Tipos de cuantizacion | FP8 E4M3, GGUF Q4_K_M (i1-CKA calibrado por dominio); el autor menciona variantes Compact/Edge v4 en su familia |
| Idiomas soportados | en, zh, ru (declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 8B parámetros que hereda la arquitectura de Qwen3-8B. Sobre esa base, el autor aplica un proceso por fases que denomina "Tri-Anchor Lancet surgery", con tres anclas: una de autocorrección de la cadena de razonamiento dentro de las etiquetas think, una de razonamiento y otra de herramientas/SQL. A esto se suma un entrenamiento con GRPO ("Dual-Window Length-Calibrated Gated GRPO"), es decir, aprendizaje por refuerzo con verificación, con ventanas de longitud calibradas para evitar el colapso de longitud de las respuestas.

El autor declara el uso de tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. No se especifica el número de tokens de entrenamiento ni la composición detallada del corpus. Entre las innovaciones destacadas están la cuantización GGUF calibrada por dominio (i1-CKA-Q4_K_M), la verificación de integridad de las etiquetas think y métricas internas de "re-leakage" en subespacios FP8 E4M3 (2,72%) y de crest-factor por filas (4,37, con umbral < 25,0). No se documenta el uso de decodificación especulativa ni de atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modo "thinking" mediante etiquetas think, con integridad declarada del 100%.
- Razonamiento matemático (GSM8K, MATH-500) y científico (GPQA Diamond).
- Generación y razonamiento sobre código, con soporte declarado para tool use y agentes.
- Generación de SQL de solo lectura, con 6/6 casos superados en la validación interna del autor.
- Seguimiento de instrucciones verificables (IFEval).
- Capacidades multilingües en inglés, chino y ruso.
- Reducción de "slop" y rechazos innecesarios (100% de tasa de superación "unslop" según el autor).
- Compatibilidad con despliegue en vLLM y con endpoints tipo OpenRouter.

## Casos de uso

- Asistencia conversacional multi-turno: el modelo mantiene contexto largo heredado de Qwen3-8B y está ajustado para evitar rechazos y relleno, lo que reduce la fricción en atención al cliente automatizada.
- Generación de SQL en entornos de análisis: el ajuste específico sobre Tenet-Incident-SQL-RLVR y la validación 6/6 en consultas de solo lectura lo hacen adecuado para asistentes que traducen preguntas en lenguaje natural a consultas SQL de lectura.
- Razonamiento matemático asistido: con un 90,9% en GSM8K y un 72,2% en MATH-500, puede emplearse en tutores o verificadores de problemas de nivel escolar y preuniversitario.
- Pipelines de agentes con tool calling: el soporte declarado de tool use y razonamiento multi-paso permite integrarlo en flujos que encadenan llamadas a APIs y verificación de resultados.
- Generación de código en CI/CD: puede integrarse como revisor o generador de parches en pipelines, con la ventaja de su licencia Apache 2.0 para uso comercial.
- Despliegue en infraestructura modesta: al ser un modelo denso de 8B con cuantizaciones GGUF Q4_K_M, cabe en GPUs de consumo y en Mac, lo que facilita prototipos locales y entornos con presupuesto limitado.
- Moderación y reescritura de contenido: su ajuste "unslop" y su control de longitud lo hacen útil para tareas de normalización de respuestas y eliminación de texto redundante.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index de la model card, ejecutados con Tenet OpenEvals sobre vLLM; no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,807763 |
| IFEval | Instruction-level Strict Accuracy | 0,868106 |
| MATH-500 | Accuracy | 0,722 |
| GSM8K | Strict Match | 0,893101 |
| GSM8K | Accuracy | 0,909022 |
| GSM8K | Flexible Extract | 0,909022 |
| GPQA Diamond | Accuracy (zero-shot) | 0,40404 |
| MMLU-Pro | Accuracy | 0,597222 |

El autor reporta además métricas internas de sus compuertas de calidad: 10/10 release gates superadas, 100,0 HP (24/24 artefactos válidos) en la H17 Arena House Series, 100% de integridad de etiquetas think, 0,0% de colapso de longitud, 0,0% de slop/rechazo, 6/6 en SQL de solo lectura, 100% de tasa de superación unslop, 2,72% de re-leakage en subespacios FP8 E4M3 y crest-factor por filas de 4,37 (umbral < 25,0).

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16/BF16, aproximadamente 16-17 GB para los pesos, más overhead de KV cache; en FP8 E4M3, en torno a 8-9 GB; en GGUF Q4_K_M, aproximadamente 5-6 GB.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue de alta concurrencia en BF16; L40S o A10G para FP8; RTX 4090 (24 GB) para BF16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (BF16/FP8) y en GPUs de 8-12 GB con cuantización GGUF Q4_K_M; también en Apple Silicon.
- Opciones de despliegue: vLLM (usado por el autor para las evaluaciones), llama.cpp/Ollama para GGUF, TGI (el repo incluye la etiqueta text-generation-inference) y endpoints compatibles tipo OpenRouter.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-8B-Qwen3-Unslop-v2 | 8,19B | no disponible | Apache 2.0 | Fine-tune de Qwen3-8B con GRPO y ajuste anti-slop |
| Qwen/Qwen3-8B | 8,19B | no disponible en esta ficha | Apache 2.0 | Modelo base del que deriva; sin los ajustes Tenet |
| Fine-tunes comunitarios de Qwen3-8B | ~8B | variable | Apache 2.0 en su mayoría | Alternativas de la misma categoría; rendimiento variable y sin benchmarks comparables publicados aquí |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada, por lo que la comparación numérica directa no está disponible.

## Limitaciones y advertencias

- Los benchmarks y métricas de calidad están declarados por el autor y no han sido verificados de forma independiente (el campo "verified" es falso en el model-index).
- El modelo declara solo inglés, chino y ruso; el rendimiento en castellano no está documentado y puede degradarse respecto al modelo base.
- La longitud de contexto no se especifica en la información disponible; conviene consultar la model card del Qwen3-8B base antes de asumir una ventana concreta.
- Riesgo de alucinación inherente a los modelos de 8B, especialmente en GPQA Diamond (40,4%) y MMLU-Pro (59,7%), donde el margen de error es considerable.
- El ajuste con GRPO y las técnicas "Lancet" pueden introducir sesgos específicos del dataset del autor (Tenet-Contrast-TriAnchor y Tenet-Incident-SQL-RLVR), no evaluados externamente.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo base Qwen3-8B también es Apache 2.0, por lo que no hay restricciones adicionales conocidas; aun así, conviene revisar los términos del modelo base.
- La model card incluye enlaces promocionales y de venta (Pro Pack, créditos de GPU); no constituyen documentación técnica y deben tratarse con cautela.
- El repositorio tiene 8.283 descargas y 0 likes en el momento de la consulta, lo que sugiere una adopción todavía limitada y poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Qwen3-Unslop-v2
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio GitHub tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook de Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Colección HF Tenet v2: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v2-thinking-safe-tri-anchor-unslop-and-domain-cka-gguf-6b00aec98d01429c224654d4
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
