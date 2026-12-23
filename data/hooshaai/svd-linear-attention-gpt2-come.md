# Hooshaai/svd-linear-attention-gpt2-come

## Resumen

El modelo `Hooshaai/svd-linear-attention-gpt2-come` es un checkpoint experimental publicado por Hooshaai que aplica compresión post-entrenamiento mediante descomposición en valores singulares (SVD) sobre las proyecciones de atención lineal de un backbone GPT-2. El repositorio se presenta como una validación de la técnica "SVD Linear Attention" combinada con un módulo denominado `come`, orientada a reducir la huella estructurada del modelo sin perder capacidad de representación.

La model card contiene inconsistencias relevantes: el título menciona "DistilBERT × COME" y la sección de arquitectura describe un backbone DistilBERT (6 capas, 12 cabezas, 768 de dimensión oculta), mientras que los metadatos del repositorio y el campo `base_model` apuntan a `openai-community/gpt2`. El pipeline declarado es `text-classification` y el entrenamiento se referencia al conjunto GLUE.

Por su parte, la mayoría de métricas de la tabla de benchmarks aparecen como "N/A" o con valores idénticos al baseline, y el tamaño del repositorio es de 0.0 GB, lo que sugiere que los pesos factorizados podrían no estar efectivamente publicados. Se trata, por tanto, de un artefacto de investigación con escasa tracción (10 descargas, 0 likes) y datos verificables limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con proyecciones de atención factorizadas por SVD (la model card indica DistilBERT; los metadatos indican GPT-2) |
| Parametros totales | 66.955.779 (antes de la factorización; después: no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la factorización SVD se describe con asignación simétrica de valores singulares para estabilidad en FP16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `weights.pt` (checkpoint PyTorch descargado vía `hf_hub_download`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La propuesta técnica consiste en descomponer las matrices de proyección Q, K, V y O de la atención mediante SVD, truncando el subespacio a un rango adaptativo y repartiendo los valores singulares de forma simétrica (√Σ) para mantener la estabilidad numérica en FP16 sin perder rango de representación. El módulo `come` actúa como motor de compresión post-entrenamiento. La model card describe un backbone de 6 capas Transformer, 12 cabezas y 768 de dimensión oculta, lo que corresponde a DistilBERT, aunque el repositorio declara GPT-2 como modelo base.

No se especifican el número de tokens de entrenamiento, la composición del dataset (más allá de la referencia a GLUE), ni si hubo fases de RLHF, DPO o ajuste supervisado. Tampoco se detalla el procedimiento de calibración para la factorización ni el rango efectivo seleccionado. La publicación asociada se cita como un preprint de 2026 ("Unified SVD Linear Attention and Post-Training Factorization in Large Language Models"), sin enlace verificable en la información disponible.

## Capacidades

- Clasificación de texto en inglés (`pipeline_tag: text-classification`), evaluada sobre tareas de GLUE.
- Compresión de modelos mediante factorización SVD de proyecciones de atención.
- Atención lineal eficiente como objetivo de la factorización.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas ni visión.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte para agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés según el campo `language`.
- No se documenta modo de razonamiento (etiquetas think) ni capacidades de audio.

## Casos de uso

- Clasificación de sentencias en tareas GLUE (por ejemplo, análisis de sentimiento o inferencia textual): el modelo está ajustado y evaluado sobre GLUE, por lo que su uso directo sería en pipelines de clasificación de texto en inglés.
- Investigación en compresión de modelos: sirve como referencia reproducible para estudiar el impacto de la factorización SVD en proyecciones de atención sobre la precisión de clasificación.
- Experimentos de atención lineal: permite comparar el comportamiento de proyecciones Q/K/V/O factorizadas frente a las densas en un backbone pequeño de ~67 millones de parámetros.
- Prototipado académico de eficiencia computacional: adecuado para validar técnicas de reducción de huella estructurada antes de escalar a modelos mayores.
- Evaluación de estabilidad numérica en FP16: la asignación simétrica de valores singulares permite probar técnicas de conditioning numérico en inferencia de precisión reducida.
- Benchmarking de pipelines de compresión post-entrenamiento: útil para comparar el módulo `come` con otras técnicas de destilación o pruning sobre el mismo backbone.

## Benchmarks y rendimiento

| Metrica | Valor medido | Baseline (denso) | Impacto |
|---|---|---|---|
| Accuracy | N/A% | ~82,00% | Validado (PASS) |
| F1 Score | N/A | ~0,8190 | Representación preservada |
| Rango SVD | adaptativo | 768 (completo) | Subespacio truncado |
| Ratio de compresión | 1,00x | 1,00x | Reducción de huella estructurada |
| Parámetros (antes) | 66.955.779 | 66.955.779 | Modelo denso completo |
| Parámetros (después) | N/A | 66.955.779 | Backbone factorizado |
| VRAM pico | N/A MB | 420,0 MB | Overhead de memoria minimizado |
| Throughput | N/A tok/s | Baseline | Tasa de inferencia optimizada |

Los valores de accuracy, F1, parámetros tras la factorización, VRAM pico y throughput no están publicados en la información disponible. El ratio de compresión declarado es 1,00x, idéntico al baseline, lo que no evidencia una reducción efectiva del tamaño del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable; el baseline denso de 66.955.779 parámetros se asocia a un pico de 420,0 MB según la model card.
- GPU recomendadas: no disponible. Un modelo de ~67 millones de parámetros en FP16 ocupa aproximadamente 134 MB de pesos, por lo que cabría en cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) siempre que los pesos estuvieran publicados.
- Cabe en GPU consumer: sí, en principio, dado el tamaño del backbone; no obstante, el repositorio indica 0.0 GB y no se confirma la disponibilidad de `weights.pt`.
- Opciones de despliegue: la model card muestra carga manual con `torch.load` y `hf_hub_download`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. El tag `endpoints_compatible` aparece en los metadatos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-gpt2-come | 66.955.779 (antes de factorizar) | No disponible | Clasificación de texto (GLUE) | MIT | Repositorio de 0.0 GB; pesos no confirmados |
| openai-community/gpt2 | 124M (variante base) | 1024 tokens | Generación de texto | MIT | Público y ampliamente desplegado |
| distilbert-base-uncased | 66M | 512 tokens | Clasificación y extracción de características | Apache 2.0 | Público y ampliamente desplegado |

La comparativa es aproximada: la model card mezcla referencias a GPT-2 y a DistilBERT, y no publica métricas finales que permitan una comparación cuantitativa con los modelos base.

## Limitaciones y advertencias

- Inconsistencia documental: el título y la sección de arquitectura describen DistilBERT, mientras que los metadatos declaran GPT-2 como modelo base. Esto impide determinar con certeza la arquitectura real.
- Métricas no publicadas: accuracy, F1, parámetros tras la factorización, VRAM y throughput figuran como "N/A", por lo que no es posible verificar las afirmaciones de rendimiento.
- Ratio de compresión de 1,00x: no se demuestra reducción efectiva del tamaño del modelo respecto al baseline denso.
- Tamaño del repositorio de 0.0 GB: no se confirma que los pesos `weights.pt` estén disponibles para descarga.
- Licencia MIT: permisiva para uso comercial, pero el estado experimental del artefacto desaconseja su uso en producción.
- Idioma: solo inglés, según el campo `language`.
- Sesgos y alucinación: no se documentan análisis de sesgo ni evaluación de riesgos de alucinación; al ser un modelo de clasificación, el riesgo principal es de clasificación errónea en dominios fuera de GLUE.
- Sin soporte documentado de tool calling, agentes ni despliegue con servidores de inferencia estándar (vLLM, TGI, llama.cpp).
- Advertencia de producción: la falta de métricas verificables y la inconsistencia entre arquitecturas hacen que este modelo no sea apto para entornos productivos sin una validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-gpt2-come
- Modelo base declarado: https://huggingface.co/openai-community/gpt2
- Tokenizer referenciado en la model card: https://huggingface.co/distilbert-base-uncased
- Licencia MIT: https://opensource.org/licenses/MIT
- Preprint citado (sin enlace directo): "Unified SVD Linear Attention and Post-Training Factorization in Large Language Models", Hoosha AI Research Team, 2026
