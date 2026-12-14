# AntWarrior2325/mt_slm_ctx_compress-3b-120k-dec

## Resumen

`mt_slm_ctx_compress-3b-120k-dec` es un ajuste fino del modelo `ibm-granite/granite-4.0-h-micro` de IBM, publicado por el usuario AntWarrior2325 en Hugging Face. El modelo está especializado en una tarea concreta de compresión de contexto, definida dentro de la arena `ctx_compress-3b-120k-dec` de Microtensor (subred 129 de Bittensor). No se trata de un modelo de propósito general, sino de un derivado orientado a un benchmark y una tarea específicos.

Arquitectónicamente mantiene la estructura del modelo base: un transformer híbrido de la familia Granite 4.0, que combina capas de atención con capas Mamba. El ajuste se realizó mediante LoRA supervisado sobre las proyecciones de atención y Mamba, en seis etapas con warm-start desde el modelo base, y el adaptador final se fusionó en los pesos. El resultado son aproximadamente 3.190 millones de parámetros en bfloat16.

Su relevancia es limitada fuera del ecosistema Microtensor: se publica bajo una licencia de sometimiento a la arena, con muy pocas descargas y sin documentación de benchmarks. Resulta útil como referencia para quienes participan en esa competición o quieren estudiar técnicas de compresión de contexto sobre un modelo híbrido pequeño, pero no como modelo listo para producción general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (atención + Mamba), familia Granite 4.0 (`granitemoehybrid`) |
| Parámetros totales | 3.191.396.096 (~3,19 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (el nombre de la tarea indica 120k, sin confirmación en la model card) |
| Tipos de cuantización | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponibles |
| Licencia | `microtensor-submission` (términos en microtensor.cloud/terms); modelo base Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, bfloat16) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura, configuración y tokenizador del base `ibm-granite/granite-4.0-h-micro`. La etiqueta `granitemoehybrid` sugiere una arquitectura híbrida de la familia Granite 4.0, que combina mecanismos de atención con capas Mamba; no obstante, la model card no detalla la proporción de capas ni la configuración exacta. Los pesos se distribuyen en un repositorio de 12,8 GB en bfloat16.

El entrenamiento consistió en un ajuste fino supervisado con LoRA sobre las proyecciones de atención y Mamba, realizado en seis etapas con warm-start desde el modelo base; el adaptador final se fusionó en los pesos base. Los datos empleados incluyen el dataset público de la arena, las entradas de la Ronda 1 publicadas por la subred tras cerrar esa ronda, y sesiones sintéticas generadas por el autor. El repositorio incluye artefactos de trazabilidad: `training/recipe.json` (modelo base, método, etapas y ajustes de la etapa final), `training/data/sources.json` (fuentes y licencias) y `training/runs/202f51069ad5/metrics.jsonl` (log de la etapa final). No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Compresión de contexto: tarea principal para la que fue ajustado, dentro de la arena `ctx_compress-3b-120k-dec`.
- Generación de texto: heredada del modelo base Granite 4.0, aunque no se documentan evaluaciones específicas tras el ajuste.
- Razonamiento y código: capacidades del base presumiblemente conservadas, sin verificación publicada.
- Tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles; la model card no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no documentadas.

## Casos de uso

- Participación en la arena Microtensor: el modelo está diseñado para la tarea `ctx_compress-3b-120k-dec` de la subred 129 de Bittensor, por lo que su uso natural es competir o evaluar en ese entorno.
- Investigación en compresión de contexto: sirve como punto de partida para estudiar cómo un ajuste LoRA sobre un modelo híbrido atención-Mamba afecta a tareas de condensación de contexto largo.
- Reproducción de experimentos: los artefactos de entrenamiento incluidos (`recipe.json`, `sources.json`, `metrics.jsonl`) permiten replicar o auditar el proceso de ajuste.
- Base para ajustes posteriores: al mantener la arquitectura y el tokenizador del base, puede reutilizarse como punto de partida para otras tareas de la misma familia.
- Evaluación comparativa de modelos pequeños: útil para contrastar el comportamiento de un híbrido de ~3 B frente a transformers puros en tareas de contexto largo.
- Docencia y experimentación con LoRA: el enfoque de seis etapas con warm-start y fusión de adaptador es un ejemplo práctico de pipeline de ajuste supervisado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los ~3,19 B parámetros ocupan aproximadamente 6,4 GB solo en pesos; con overhead de activaciones y caché KV, se recomienda al menos 10-12 GB de VRAM para contexto moderado.
- GPU recomendadas: A100, H100 o L40S para despliegue con contexto largo; RTX 4090 (24 GB) para inferencia en bfloat16 con margen.
- GPU de consumo: cabe en tarjetas de 12-16 GB si se cuantiza a 8 bits o 4 bits (aunque no se publican pesos cuantizados oficiales).
- Opciones de despliegue: vLLM o TGI para servir en bfloat16; llama.cpp u Ollama requerirían conversión a GGUF, no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `mt_slm_ctx_compress-3b-120k-dec` | ~3,19 B | no disponible (tarea de 120k) | microtensor-submission | Hugging Face, 25 descargas |
| `ibm-granite/granite-4.0-h-micro` (base) | ~3 B (micro) | no disponible en la información | Apache 2.0 | Hugging Face, ampliamente usado |
| Alternativas de ~3 B de propósito general | ~3 B | variable | variable | no disponible en la información |

La comparación directa con otros modelos de la misma categoría no puede completarse porque no se han publicado métricas de rendimiento del modelo ajustado. El referente más cercano es su propio modelo base, del que hereda arquitectura y tokenizador, pero con licencia más restrictiva.

## Limitaciones y advertencias

- Licencia restrictiva: `microtensor-submission` remite a los términos de Microtensor; el uso comercial puede estar limitado y debe revisarse en microtensor.cloud/terms. El modelo base es Apache 2.0, pero el derivado no.
- Especialización estrecha: ajustado para una tarea concreta de compresión de contexto; su comportamiento en tareas generales no está verificado y puede degradarse respecto al base.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad, lo que impide evaluar su rendimiento frente a alternativas.
- Idiomas no declarados: se desconoce el soporte multilingüe real tras el ajuste.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Sesgos: no documentados; los datos de entrenamiento incluyen sesiones sintéticas y datos de la arena, cuya composición no se detalla.
- Contexto: aunque el nombre de la tarea menciona 120k, no se confirma la longitud de contexto efectiva del modelo ajustado.
- Madurez: 25 descargas y 0 likes indican un modelo muy reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AntWarrior2325/mt_slm_ctx_compress-3b-120k-dec
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Términos de licencia Microtensor: https://www.microtensor.cloud/terms
- Dataset de la tarea: https://huggingface.co/datasets/microtensor-io/ctx-compress-3b-120k
