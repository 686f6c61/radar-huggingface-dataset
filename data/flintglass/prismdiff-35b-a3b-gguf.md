# flintglass/PrismDiff-35B-A3B-GGUF

## Resumen

PrismDiff-35B-A3B es un modelo de lenguaje especializado en revisión automática de diffs de Git y detección de bugs en pull requests. Lo desarrolla Flintglass Labs y se distribuye bajo licencia Apache-2.0. El modelo parte de una base Qwen3.6-35B-A3B (arquitectura Mixture of Experts con 35.505.251.456 parámetros totales) sobre la que se ha aplicado un ajuste fino orientado a tareas de code review, usando el corpus propietario flintglass/PrismDiff-Hard-Corpus.

La versión documentada aquí es la cuantización GGUF del modelo original en BF16, pensada para inferencia local con llama.cpp, Ollama, LM Studio y Jan. El repositorio incluye tres niveles de cuantización (Q4_K_M, Q5_K_M y Q6_K) que cubren desde 20,22 GB hasta 27,20 GB en disco, lo que permite desplegar el modelo en estaciones de trabajo con GPU de consumo alta o en servidores con una sola GPU profesional.

Su relevancia actual reside en la especialización: frente a modelos generalistas, PrismDiff está entrenado para distinguir cambios benignos de cambios que introducen bugs, con métricas publicadas sobre un conjunto de 500 pares contrafactuales y 1.000 diffs de PR. El modelo solo declara soporte para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), basada en Qwen3.6-35B-A3B |
| Parametros totales | 35.505.251.456 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K (GGUF); modelo base en BF16 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors/BF16 |

## Arquitectura y entrenamiento

El modelo es una variante ajustada del Qwen3.6-35B-A3B, un transformer con arquitectura Mixture of Experts de 35.505.251.456 parámetros totales. El ajuste se realizó mediante LoRA sobre el modelo base, según se deduce de la nota de evaluación de la model card, que indica que las métricas se midieron sobre el modelo LoRA fusionado en BF16. El corpus de entrenamiento es flintglass/PrismDiff-Hard-Corpus, un dataset propio de Flintglass Labs orientado a revisión de diffs y detección de bugs.

La evaluación se realizó sobre PrismDiff-Hard, un conjunto de 500 pares contrafactuales que generan 1.000 diffs de PR, con el objetivo de medir la capacidad del modelo para distinguir cambios correctos de cambios que introducen defectos. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se detalla si el modelo incorpora innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Revisión de diffs de Git y pull requests: análisis de cambios de código para identificar posibles bugs.
- Detección de bugs: clasificación de cambios en ocho categorías de defectos, según la métrica de precisión de categoría de 8 clases.
- Distinción entre cambios benignos y cambios defectuosos: capacidad medida mediante pares contrafactuales.
- Generación de texto conversacional orientada a tareas de revisión de código.
- Integración con herramientas de inferencia local: llama.cpp, Ollama, LM Studio y Jan.
- Compatibilidad con endpoints: la etiqueta endpoints_compatible sugiere despliegue como servicio de inferencia.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Revisión automática de pull requests en CI/CD: el modelo puede analizar el diff de cada PR y emitir una señal de riesgo de bug antes del merge, integrándose en pipelines de GitHub Actions o GitLab CI mediante llama.cpp u Ollama como servicio local.
- Filtrado previo de cambios en equipos grandes: con 1.000 diffs de evaluación y una tasa de falsos positivos en cambios benignos del 2,60% en BF16, puede usarse como primera pasada para priorizar la revisión humana en los PRs con mayor probabilidad de defecto.
- Detección de regresiones en refactorizaciones: los pares contrafactuales del benchmark están diseñados para distinguir cambios semánticamente equivalentes de cambios que alteran comportamiento, lo que encaja con la revisión de refactorizaciones.
- Clasificación de defectos por categoría: la métrica de 8 clases permite etiquetar automáticamente el tipo de bug introducido, útil para enrutar el PR al revisor especialista adecuado.
- Asistente local de code review para desarrolladores: al ejecutarse con Ollama o LM Studio en una estación de trabajo, permite revisar diffs sin enviar código propietario a servicios externos.
- Evaluación de calidad de parches generados por otros modelos: puede usarse como juez o verificador de parches producidos por asistentes de código, comparando el diff propuesto contra el contexto del repositorio.
- Auditoría de cambios en entornos con requisitos de privacidad: la licencia Apache-2.0 y el despliegue local permiten usarlo en organizaciones que no pueden enviar código a APIs de terceros.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre PrismDiff-Hard (n = 500 pares contrafactuales / 1.000 diffs de PR, evaluación en BF16):

| Modelo | Pairwise Acc ↑ | Bug F1 ↑ | Hard-Benign FPR ↓ | Bug Recall ↑ | 8-Class Cat Acc ↑ | Avg Tokens |
|---|---:|---:|---:|---:|---:|---:|
| PrismDiff-35B-A3B (BF16) | 76,20% (+21,80 pts) | 86,75% | 2,60% | 78,60% | 70,00% | 97,2 (-25,7%) |
| Qwen/Qwen3.6-35B-A3B (base sin ajustar) | 54,40% | 77,33% | 30,40% | 82,20% | 64,20% | 130,8 |

La model card indica que las métricas se midieron sobre el modelo LoRA fusionado en BF16 y que las cuantizaciones GGUF solo se probaron con llama-cli (smoke test), sin evaluación completa de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20,22 GB para Q4_K_M, 23,61 GB para Q5_K_M y 27,20 GB para Q6_K, a los que hay que sumar el espacio de contexto y overhead de llama.cpp.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para las cuantizaciones superiores; RTX 4090 (24 GB) puede alojar Q4_K_M y Q5_K_M con contexto moderado.
- GPU de consumo: Q4_K_M (20,22 GB) es la opción más viable en RTX 4090; en GPUs de 16 GB no cabe ninguna de las cuantizaciones publicadas sin offloading a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan; la etiqueta endpoints_compatible sugiere también despliegue como endpoint compatible con OpenAI.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| PrismDiff-35B-A3B | 35.505.251.456 (MoE) | no disponible | Apache-2.0 | Code review y detección de bugs en diffs | GGUF en Hugging Face |
| Qwen/Qwen3.6-35B-A3B (base) | 35B clase MoE | no disponible | según modelo base | Propósito general | Pesos originales |
| Modelos generalistas de code review | no disponible | no disponible | variable | Revisión de código genérica | variable |

La comparación directa disponible en la model card es contra el modelo base sin ajustar, sobre el que PrismDiff mejora 21,80 puntos en precisión por pares, 9,42 puntos en F1 de bugs y reduce la tasa de falsos positivos en cambios benignos del 30,40% al 2,60%. No se dispone de comparación con otros modelos especializados en revisión de diffs.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte para inglés, por lo que su rendimiento en castellano u otros idiomas no está garantizado.
- Sesgos: no se documentan en la información disponible los sesgos del modelo ni los del corpus de entrenamiento.
- Alucinación: no se publican métricas específicas de alucinación; al ser un modelo generativo aplicado a revisión de código, puede señalar bugs inexistentes o pasar por alto defectos reales.
- Falsos positivos: aunque la tasa en cambios benignos es baja (2,60% en BF16), no es nula; en producción conviene combinarlo con revisión humana.
- Cuantizaciones: las versiones GGUF solo se han sometido a smoke test con llama-cli, sin evaluación completa; el rendimiento puede degradarse respecto al BF16.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar las obligaciones de atribución y las condiciones del modelo base Qwen3.6-35B-A3B.
- Contexto: no se especifica la longitud de contexto soportada, lo que dificulta planificar su uso con diffs o repositorios de gran tamaño.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/PrismDiff-35B-A3B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismDiff-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismDiff-Hard-Corpus
- Modelo base de referencia: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
