# namuguru/namu-ginkgo-410m-skew

## Resumen

Namu-ginkgo-410m-skew es un modelo de lenguaje de tipo Llama con 402 millones de parámetros (402.168.832 exactos según los pesos en safetensors), publicado por el usuario namuguru en Hugging Face. Por sus etiquetas (tensorboard, pretraining, training-dynamics, checkpoints) y por el nombre del dataset asociado (namuguru/canopy), se trata de un modelo de investigación centrado en el estudio de la dinámica de entrenamiento más que en un modelo listo para producción. El sufijo "skew" sugiere una variante experimental orientada a analizar sesgos o asimetrías durante el preentrenamiento.

El modelo está entrenado únicamente en inglés y se distribuye con licencia "other" bajo acceso restringido (gated), lo que exige aceptar condiciones en Hugging Face antes de descargarlo. El repositorio ocupa 1.625,2 GB, un tamaño desproporcionado para 402 millones de parámetros, lo que indica que contiene múltiples checkpoints intermedios y artefactos de TensorBoard además de los pesos finales. Esta característica refuerza su naturaleza de recurso para investigación de trayectorias de entrenamiento.

No se dispone de información pública sobre arquitectura detallada, longitud de contexto, composición del dataset ni resultados de evaluación. La ficha se limita a los datos verificables del repositorio y marca explícitamente como "no disponible" todo aquello que no ha sido publicado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only, según tag del repo) |
| Parámetros totales | 402.168.832 |
| Parámetros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors (también artefactos TensorBoard) |

## Arquitectura y entrenamiento

El modelo se etiqueta como Llama, lo que implica una arquitectura transformer decoder-only estándar con atención causal. Con 402 millones de parámetros encaja en la familia de modelos pequeños tipo GPT-2 medium/large o Llama de escala reducida, adecuados para experimentación en hardware de consumo. No se ha publicado información sobre número de capas, dimensión oculta, cabezas de atención ni vocabulario.

Las etiquetas "pretraining", "training-dynamics" y "checkpoints", junto con la integración de TensorBoard y el dataset namuguru/canopy, indican que el propósito del repositorio es documentar el proceso de preentrenamiento: probablemente incluye múltiples checkpoints intermedios y métricas de entrenamiento para estudiar cómo evoluciona el modelo. No hay datos públicos sobre número de tokens, composición del corpus, uso de RLHF/DPO ni innovaciones técnicas concretas.

## Capacidades

- Generación de texto en inglés a escala de 402M de parámetros.
- Modelo base de preentrenamiento: no se documenta ajuste por instrucciones ni alineamiento.
- No hay evidencia publicada de soporte de tool calling ni function calling.
- No hay evidencia publicada de capacidades de agente o razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés según el tag de idioma.
- Valor principal como recurso de investigación: checkpoints y trazas de entrenamiento para estudiar dinámica de preentrenamiento y sesgos ("skew").

## Casos de uso

- Investigación de dinámica de entrenamiento: analizar la evolución de checkpoints intermedios y métricas de TensorBoard para estudiar convergencia, estabilidad y formación de representaciones en modelos pequeños.
- Estudio de sesgos y asimetrías: el sufijo "skew" sugiere que el modelo está pensado para examinar cómo se distribuyen sesgos en las distintas fases del preentrenamiento.
- Reproducibilidad de experimentos: servir como referencia de un pipeline de preentrenamiento documentado con dataset (canopy) y checkpoints, útil para comparar recetas de entrenamiento.
- Fine-tuning educativo: al ser un modelo de 402M, puede ajustarse en una única GPU de consumo para experimentos docentes de ajuste supervisado o LoRA.
- Baseline en investigación de eficiencia: comparar técnicas de cuantización, poda o destilación sobre un modelo pequeño con pesos safetensors verificables.
- Análisis de datos de preentrenamiento: estudiar la relación entre la composición del dataset canopy y el comportamiento del modelo resultante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,8 GB solo para pesos (402M × 2 bytes); en fp32, unos 1,6 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,4 GB; en 4 bits, en torno a 0,2 GB (estimaciones teóricas, no verificadas para este modelo).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también cabe en CPU para inferencia lenta.
- Cabe holgadamente en GPU de consumo; el cuello de botella es el tamaño del repositorio (1.625 GB) por los checkpoints, no la inferencia.
- Opciones de despliegue: transformers con safetensors; conversión a GGUF para llama.cpp u Ollama sería viable, aunque no está documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| namu-ginkgo-410m-skew | 402M | no disponible | other (gated) | Restringida |
| GPT-2 medium | 355M | 1.024 tokens | MIT | Abierta |
| Pythia-410M | 410M | 2.048 tokens | Apache 2.0 | Abierta |
| TinyLlama-1.1B | 1,1B | 2.048 tokens | Apache 2.0 | Abierta |

La comparación con Pythia-410M es la más directa por tamaño y por su orientación a investigación de dinámica de entrenamiento; sin embargo, Pythia ofrece licencia permisiva, checkpoints públicos documentados y evaluación estándar, mientras que namu-ginkgo-410m-skew carece de datos publicados de rendimiento y requiere acceso aprobado.

## Limitaciones y advertencias

- Modelo base sin alineamiento: no debe usarse directamente en producción orientada a usuario sin ajuste posterior.
- Riesgo elevado de alucinación y de generar contenido sesgado, propio de un modelo de 402M sin RLHF.
- Solo inglés: no se garantiza calidad en castellano ni en otros idiomas.
- Licencia "other" con acceso restringido: es imprescindible revisar los términos antes de cualquier uso comercial; no se garantiza permiso de uso comercial.
- Repositorio de 1.625 GB: la descarga incluye presumiblemente múltiples checkpoints y logs, lo que complica el despliegue y el almacenamiento.
- Ausencia total de benchmarks publicados: no hay evidencia de calidad frente a alternativas del mismo tamaño.
- Fecha de creación futura (2026) en los metadatos: conviene verificar la autenticidad y el estado del repositorio antes de confiar en él.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/namu-ginkgo-410m-skew
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy
- Perfil del autor: https://huggingface.co/namuguru
