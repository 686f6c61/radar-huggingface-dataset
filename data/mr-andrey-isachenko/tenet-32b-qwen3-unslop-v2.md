# mr-andrey-isachenko/Tenet-32B-Qwen3-Unslop-v2

## Resumen

Tenet-32B-Qwen3-Unslop-v2 es un ajuste fino del modelo Qwen/Qwen3-32B publicado por mr-andrey-isachenko, un laboratorio de investigación independiente de una sola persona que opera bajo la marca Tenet Lab. El modelo aplica un pipeline propio denominado Tenet v2 sobre la base de Qwen3-32B, combinando cuatro componentes: una cirugía de subespacios llamada Lancet (H15), un entrenamiento GRPO con ventana dual y calibración de longitud (H16), una receta de cuantización mixta protegida por CKA para GGUF (H14+) y un protocolo de verificación de 24 semillas denominado Arena House (H17).

El objetivo declarado es corregir dos problemas frecuentes en modelos ajustados: la verbosidad excesiva o "slop" en las respuestas y la degradación del razonamiento en cadena al cuantizar. El autor reporta que las versiones BF16, FP8, GGUF F16 y GGUF CKA-Q4_K_M alcanzan 100 puntos en su propio benchmark interno Arena House (24 de 24 artefactos válidos), con integridad del razonamiento think al 100 % y una tasa de "unslop" del 100 %.

Se distribuye con licencia Apache 2.0, con pesos en safetensors y una escalera de cuantizaciones GGUF en un repositorio complementario. El modelo está pensado para despliegue en vLLM, llama.cpp, Ollama y LM Studio, y incluye soporte declarado para tool calling, uso agéntico y generación de código. Es relevante para quien busque un 32B denso con comportamiento de instrucciones estricto y cuantizaciones de 4 bits que preserven el modo de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-32B) |
| Parametros totales | 32.762.123.264 (32,76 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de llama.cpp usa `-c 16384`) |
| Tipos de cuantizacion | BF16, FP8 E4M3, GGUF F16, IQ4_XS, Q4_K_M (receta CKA, 4,952 bpw de diseno / 4,896 bpw reales), Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles, chino, ruso (segun metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16/FP8) y GGUF (repositorio complementario) |

## Arquitectura y entrenamiento

La base es Qwen3-32B, un transformer denso de 32,76 mil millones de parámetros con modo de razonamiento explícito mediante etiquetas think. Sobre esa base, el autor aplica el pipeline Tenet v2, que consta de cuatro etapas documentadas en la model card. La etapa H15 consiste en una "Phase-Segmented Tri-Anchor Lancet Surgery", una intervención sobre subespacios de pesos que, según el autor, preserva la ortogonalidad de un subespacio denominado Lancet y evita la degradación que sufren los cuantizadores uniformes genéricos. La etapa H16 es un entrenamiento GRPO (Group Relative Policy Optimization) con ventana dual y calibración de longitud, orientado a controlar la verbosidad y reforzar el cumplimiento de instrucciones.

La etapa H14+ define una receta de cuantización mixta GGUF protegida por CKA (Centered Kernel Alignment), con un presupuesto de 4,952 bits por peso en el diseño y 4,896 bpw reales en el artefacto Q4_K_M. La etapa H17 es un protocolo de verificación de 24 semillas que evalúa integridad del razonamiento, ausencia de slop, ejecución de SQL de solo lectura y clasificación de artefactos. El autor reporta un valor de "Crest" de 4,3593 (umbral < 25,0) para BF16/FP8 y una "FP8 re-leakage" del 2,5579 %. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó DPO además de GRPO. Los datasets propios citados son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR.

## Capacidades

- Generación de texto conversacional multi-turno con modo de razonamiento explícito (etiquetas think).
- Razonamiento matemático: resolución de problemas de competición y aritmética de varios pasos.
- Generación y análisis de código, con soporte declarado para flujos agénticos.
- Tool calling y function calling, etiquetado explícitamente en los metadatos del modelo.
- Ejecución de consultas SQL de solo lectura en escenarios de diagnóstico de incidentes (6 de 6 en el benchmark interno del autor).
- Capacidades multilingües limitadas a inglés, chino y ruso según los metadatos.
- Cumplimiento estricto de instrucciones con formato controlado, medido mediante IFEval.
- Despliegue en FP8 E4M3 con pérdida de razonamiento declarada inferior al 2,56 %.
- Modo "unslop": reducción de muletillas y verbosidad, verificado al 100 % en el protocolo Arena House del autor.

## Casos de uso

- Atención al cliente automatizada: el modelo mantiene conversaciones multi-turno con modo de razonamiento y un comportamiento de instrucciones medido en IFEval (84,47 % a nivel de prompt en modo estricto), lo que reduce respuestas fuera de formato en flujos con plantillas fijas.
- Generación de código en producción: con soporte de tool calling y despliegue en vLLM, puede integrarse en pipelines de CI/CD para revisión de parches, generación de tests o explicación de diffs, beneficiándose de la cuantización FP8 para servir con menor huella de VRAM.
- Diagnóstico de incidentes con SQL: el modelo fue entrenado con el dataset Tenet-Incident-SQL-RLVR y supera 6 de 6 pruebas de SQL de solo lectura en el benchmark del autor, lo que lo hace adecuado para asistentes de guardia que consultan bases de datos en modo lectura.
- Asistente de razonamiento matemático: con 74,8 % en MATH-500 y 92,19 % de precisión en GSM8K, es utilizable para tutoría de problemas de varios pasos y verificación de cálculos intermedios.
- Agente de múltiples pasos con herramientas: la combinación de tool calling y modo think permite construir agentes que planifican, invocan APIs y sintetizan resultados, con la ventaja de que el razonamiento es inspeccionable.
- Despliegue local en estaciones de trabajo: la cuantización CKA-Q4_K_M (4,896 bpw) permite ejecutar el modelo de 32B en GPUs de consumo alto o en Mac con memoria unificada, manteniendo según el autor el 100 % de integridad del razonamiento.
- Filtrado y normalización de texto en pipelines de datos: el modo unslop y el cumplimiento estricto de instrucciones lo hacen útil para reescritura controlada, extracción estructurada y limpieza de corpus.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), ejecutados con vLLM en el arnés Tenet OpenEvals:

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,844732 |
| IFEval | Instruction-level Strict Accuracy | 0,888489 |
| MATH-500 | Accuracy | 0,748 |
| GSM8K | Strict Match (CoT) | 0,809704 |
| GSM8K | Accuracy | 0,921911 |
| GSM8K | Flexible Extract (CoT) | 0,921911 |
| GPQA Diamond | Accuracy (zero-shot) | 0,40404 |
| MMLU-Pro | Accuracy | 0,654762 |

El autor reporta además métricas internas del protocolo Arena House: 100 HP (24 de 24 artefactos válidos), 100 % de integridad del razonamiento think, 100 % de unslop y 6 de 6 en SQL de solo lectura para BF16/FP8, F16 GGUF y CKA-Q4_K_M. La única puerta no superada (9 de 10) es la clasificación de artefactos con imatrix superpuesto sobre CKA-Q4_K_M, con 97,92 HP y 23 de 24 semillas.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 65 GB solo para pesos, más caché KV; requiere GPUs de 80 GB (A100, H100) o multi-GPU.
- VRAM estimada en FP8 E4M3: aproximadamente 33 GB para pesos; cabe en una A100 40 GB, L40S 48 GB o H100.
- VRAM estimada en GGUF Q4_K_M: aproximadamente 20 GB para pesos; cabe en RTX 4090 (24 GB), RTX 5090, A6000 y en Mac con 24 GB o más de memoria unificada.
- VRAM estimada en GGUF Q8_0: aproximadamente 35 GB; requiere A100 40 GB o dos GPUs de consumo.
- GPUs recomendadas: H100 o A100 80 GB para BF16; L40S o A100 40 GB para FP8; RTX 4090 o RTX 5090 para Q4_K_M y Q5_K_M.
- Cabe en GPU de consumo: sí, en RTX 4090/5090 con Q4_K_M o IQ4_XS, y en GPUs de 16 GB solo con cuantizaciones más agresivas no listadas en la información disponible.
- Opciones de despliegue: vLLM (recomendado para FP8 y BF16), llama.cpp, Ollama (`ollama run hf.co/mr-andrey-isachenko/Tenet-Qwen3-32B-Abliterated-Unslop-v2-GGUF:Q4_K_M`), LM Studio y TGI (la librería declarada es transformers y el tag incluye text-generation-inference).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-32B-Qwen3-Unslop-v2 | 32,76 B denso | no disponible | Apache 2.0 | Safetensors, GGUF | Ajuste GRPO sobre Qwen3-32B con cuantización CKA; benchmarks solo del autor |
| Qwen/Qwen3-32B (base) | 32,76 B denso | no disponible en esta ficha | Apache 2.0 | Safetensors, GGUF | Modelo original; referencia directa de comparación |
| Qwen3-30B-A3B | 30,5 B totales / 3,3 B activos | no disponible en esta ficha | Apache 2.0 | Safetensors, GGUF | Alternativa MoE con menor coste de inferencia por token |
| Gemma-2-27B | 27 B denso | no disponible en esta ficha | Gemma license | Safetensors, GGUF | Alternativa densa de tamaño similar con licencia más restrictiva |

No se dispone de comparaciones directas publicadas entre Tenet-32B-Qwen3-Unslop-v2 y estos modelos en los mismos arneses de evaluación; los datos de benchmarks del modelo son únicamente los declarados por su autor.

## Limitaciones y advertencias

- Todos los benchmarks proceden del autor y están marcados como no verificados; no hay evaluación independiente publicada.
- El benchmark principal (Arena House) es interno y diseñado por el mismo autor del modelo, por lo que su valor comparativo es limitado.
- El rendimiento en GPQA Diamond (40,4 %) y MMLU-Pro (65,5 %) es moderado para un 32B y sugiere cautela en tareas de conocimiento científico avanzado.
- Los idiomas soportados declarados son solo inglés, chino y ruso; el rendimiento en castellano no está documentado y probablemente sea inferior.
- La longitud de contexto no se especifica en la información disponible; el ejemplo de llama.cpp usa 16 384 tokens, que no debe asumirse como máximo.
- Riesgo de alucinación no cuantificado; el modo de razonamiento explícito no elimina la posibilidad de cadenas plausibles pero incorrectas.
- El autor advierte de que los cuantizadores automáticos de terceros degradan el subespacio Lancet y la ortogonalidad CKA; recomienda usar exclusivamente los GGUF oficiales del repositorio complementario.
- La receta de cuantización Q4_K_M con imatrix superpuesto falla una de las 24 semillas del protocolo interno (clasificación de artefactos), por lo que el autor recomienda Q4_K_M puro o BF16/FP8.
- Proyecto mantenido por una sola persona; no hay garantías de soporte, mantenimiento a largo plazo ni auditoría de seguridad.
- Aunque la licencia es Apache 2.0, conviene revisar los términos heredados de Qwen3-32B antes de un uso comercial a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-32B-Qwen3-Unslop-v2
- Repositorio GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3-32B-Abliterated-Unslop-v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Notebook de Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
- Perfil del laboratorio: https://huggingface.co/tenet-lab
- DOI del proyecto: https://doi.org/10.5281/zenodo.24845085
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
