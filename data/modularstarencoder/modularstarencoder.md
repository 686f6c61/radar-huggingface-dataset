# modularStarEncoder/ModularStarEncoder

## Resumen

ModularStarEncoder (MoSE) es un codificador de código abierto de 1.104 millones de parámetros desarrollado por el equipo modularStarEncoder, diseñado para representar fragmentos de código fuente y realizar tareas de recuperación (text-to-code y code-to-code). Su arquitectura es un transformer bidireccional de 36 bloques con atención GQA, cinco salidas condicionadas (exits) a distintas profundidades y una cabeza de modelado de lenguaje enmascarado compartida, además de una cabeza de clasificación in-context para determinar si dos fragmentos provienen del mismo repositorio.

El modelo se preentrenó sobre The Stack v2 durante 245.000 pasos (aproximadamente 1 billón de tokens) en 512 GPU NVIDIA Ampere del supercomputador Leonardo, con un coste total de 450.000 horas de GPU. Su relevancia radica en que ofrece representaciones multi-capa (capas 4, 9, 18, 27 y 36) que permiten exportar checkpoints más pequeños y especializados para búsqueda de código, con una ventana de contexto de 2.048 tokens y licencia BigCode OpenRAIL-M.

Este checkpoint base no incluye las cabezas de proyección de recuperación; para tareas de búsqueda se debe usar la variante fine-tuned o sus exportaciones reducidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional con GQA (16 cabezas de consulta / 4 de clave-valor) |
| Parametros totales | 1.104.091.214 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos almacenados en BF16) |
| Idiomas soportados | No disponible (entrenado sobre código de The Stack v2) |
| Licencia | bigcode-openrail-m |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo consta de 36 bloques transformer con anchura oculta de 1.024, anchura intermedia de 12.288, 16 cabezas de consulta y 4 de clave-valor, atención bidireccional con GQA y RoPE con theta de 999999,4420358813. Los pesos se almacenan en BF16. La innovación principal es la presencia de cinco exits condicionados en las capas 4, 9, 18, 27 y 36, que comparten un decodificador de modelado de lenguaje enmascarado (vocabulario de 49.156 tokens) y producen tanto logits de predicción de tokens como logits de clasificación de relación secuencial (`seq_relationship_logits`). La pérdida suma los objetivos disponibles ponderados en los cinco exits.

El preentrenamiento se realizó durante 245.000 pasos con un tamaño de lote de 3,99 millones de tokens, procesando aproximadamente 1 billón de tokens de The Stack v2. Los objetivos fueron la predicción de tokens enmascarados y la determinación de si dos fragmentos de código provienen del mismo repositorio. El entrenamiento y el ajuste fino se llevaron a cabo en 512 GPU NVIDIA Ampere del supercomputador Leonardo, con 450.000 horas de GPU en total. La tokenización usa PAD 49152, SEP 49153, CLS 49154 y MASK 49155; cada fragmento debe comenzar con `<sep>` y terminar con `<cls>`, y el límite de 2.048 tokens incluye los delimitadores.

## Capacidades

- Representación de código fuente mediante estados ocultos de tokens (dimensión 1.024) y estados intermedios en las capas 4, 9, 18, 27 y 36.
- Modelado de lenguaje enmascarado (predicción de tokens enmascarados) con cinco salidas condicionadas.
- Clasificación in-context para determinar si dos fragmentos de código pertenecen al mismo repositorio.
- Extracción de características (`feature-extraction`) para pipelines de recuperación tras el ajuste fino.
- Soporte de atención bidireccional con GQA y atención SDPA o eager (esta última para inspeccionar pesos de atención).
- No soporta tool calling, agentes, visión ni audio (es un codificador, no un modelo generativo de instrucciones).
- Capacidades multilingües de código no documentadas explícitamente; depende de la cobertura de The Stack v2.

## Casos de uso

- Búsqueda de código a partir de texto (text-to-code): usando el checkpoint fine-tuned o sus exportaciones, se generan embeddings de consultas en lenguaje natural y de fragmentos de código para recuperar implementaciones relevantes en un índice vectorial.
- Búsqueda de código a código (code-to-code): localizar fragmentos funcionalmente equivalentes o duplicados en un repositorio grande mediante similitud de embeddings entre capas seleccionadas.
- Detección de duplicación y clonado de código: la cabeza de clasificación in-context permite entrenar o evaluar un clasificador que determine si dos fragmentos provienen del mismo repositorio, útil en auditorías de licencias y análisis de procedencia.
- Indexación de repositorios para asistentes de desarrollo: generar embeddings por función o archivo para alimentar sistemas de recomendación de código en IDE y revisiones de pull requests.
- Análisis estático asistido: usar los estados ocultos de capas intermedias (por ejemplo, la capa 18) como características para clasificadores de calidad, detección de vulnerabilidades o etiquetado de lenguajes.
- Modelado de lenguaje enmascarado sobre código: completar operadores o identificadores enmascarados en tareas de evaluación interna o investigación sobre representaciones de código.
- Exportación de modelos ligeros: los checkpoints de 4, 9, 18 y 27 capas (163M a 803M parámetros) permiten desplegar recuperación de código en entornos con recursos limitados manteniendo parte de la calidad del modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,2 GB solo para pesos (1.104 millones de parámetros), más activaciones y estados ocultos; con `output_hidden_states=True` el consumo aumenta por almacenar estados intermedios.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para inferencia en BF16; para lotes grandes o entrenamiento se recomiendan A100, H100 o GPU Ampere similares (el entrenamiento original usó 512 GPU Ampere).
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4070, RTX 4090 o superiores; también es viable en CPU para inferencia puntual.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y `attn_implementation="sdpa"` (o `"eager"` para inspeccionar atención). No se documentan soportes específicos para vLLM, llama.cpp u Ollama; al ser un codificador con código personalizado, el despliegue estándar es vía Transformers.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ModularStarEncoder | 1.104M | 2.048 | Codificador de código / recuperación | bigcode-openrail-m | Hugging Face |
| ModularStarEncoder-finetuned | 1.062M | 2.048 | Recuperación (5 vectores) | bigcode-openrail-m | Hugging Face |
| ModularStarEncoder-finetuned-18 | 553M | 2.048 | Recuperación (1 vector, capa 18) | bigcode-openrail-m | Hugging Face |

No se dispone de datos de benchmarks ni de comparativas con otros codificadores de código en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint base no incluye cabezas de proyección de recuperación; no es apto por sí solo para text-to-code o code-to-code sin el checkpoint fine-tuned.
- Ventana de contexto limitada a 2.048 tokens, insuficiente para archivos o funciones muy extensas sin truncado.
- Requiere `trust_remote_code=True` y revisión del código y la configuración antes de habilitarlo, lo que implica riesgos de seguridad en entornos de producción.
- La tokenización es específica de este checkpoint (PAD 49152, SEP 49153, CLS 49154, MASK 49155); los checkpoints de recuperación usan un mapeo distinto y los inputs cacheados con el tokenizador anterior deben retokenizarse.
- Licencia BigCode OpenRAIL-M: impone restricciones de uso (uso responsable) y obligaciones de atribución; revisar el acuerdo antes de uso comercial.
- No es un modelo generativo de instrucciones: no soporta chat, tool calling ni agentes.
- Idiomas y cobertura de lenguajes de programación no documentados explícitamente; el rendimiento depende de la distribución de The Stack v2.
- Riesgo de sesgos heredados del dataset de código fuente (predominio de ciertos lenguajes y estilos de repositorios públicos).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/modularStarEncoder/ModularStarEncoder
- Checkpoint fine-tuned: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned
- Exportación de 4 capas: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned-4
- Exportación de 9 capas: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned-9
- Exportación de 18 capas: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned-18
- Exportación de 27 capas: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned-27
- Código del modelo: https://huggingface.co/modularStarEncoder/ModularStarEncoder/blob/main/modularStarEncoder.py
- Configuración: https://huggingface.co/modularStarEncoder/ModularStarEncoder/blob/main/config.py
- Paper AAAI 2026: https://doi.org/10.1609/aaai.v40i37.40348
- Versión arXiv: https://arxiv.org/abs/2503.03008
- Paper del supercomputador Leonardo: https://arxiv.org/abs/2307.16885
- Dataset The Stack v2: https://huggingface.co/datasets/bigcode/the-stack-v2-train-full-ids
- Checkpoint fuente: https://huggingface.co/modularStarEncoder/ModularStarEncoder/tree/55b8daf50908a6ec60e77534e8579b2d13837c58
