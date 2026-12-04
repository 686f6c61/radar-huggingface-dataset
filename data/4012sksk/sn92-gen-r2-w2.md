# 4012sksk/sn92-gen-r2-w2

## Resumen

sn92-gen-r2-w2 es un ajuste fino (finetune) del modelo MachinePulseAI/karpo-decision-31B, publicado por el usuario 4012sksk en Hugging Face. Se distribuye en formato safetensors con un total de 31.273.088.876 parámetros (aproximadamente 31,3 mil millones), lo que lo sitúa en la categoría de modelos de gran tamaño orientados a tareas de razonamiento y decisión heredadas del modelo base. El repositorio ocupa 62,6 GB y se publicó el 29 de noviembre de 2026.

La información pública disponible es muy limitada: no se especifica el pipeline, los idiomas soportados ni los detalles del proceso de entrenamiento. La model card no aporta datos sobre arquitectura interna, composición del dataset de ajuste ni metodología (RLHF, DPO, SFT). El tag `gemma4` sugiere una posible relación con la familia Gemma de Google, aunque no se confirma en la información proporcionada.

El acceso es restringido (gated): requiere aceptar condiciones en Hugging Face antes de poder descargar los pesos. La licencia declarada es Apache 2.0. Con solo 17 descargas y 0 likes en el momento de la consulta, se trata de un modelo de nicho, probablemente experimental, sin validación comunitaria significativa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (tag `gemma4` sugiere familia Gemma, sin confirmar) |
| Parámetros totales | 31.273.088.876 (~31,3 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | MachinePulseAI/karpo-decision-31B |
| Tipo de ajuste | finetune |
| Tamaño del repositorio | 62,6 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo en la documentación proporcionada. El tag `gemma4` apunta a una posible base de la familia Gemma, pero no se confirma ni se detalla la variante. El modelo es un finetune de MachinePulseAI/karpo-decision-31B, cuyo nombre sugiere un enfoque hacia tareas de decisión, aunque no se aportan detalles sobre el dataset de ajuste, el número de tokens utilizados ni la metodología (SFT, RLHF, DPO u otras).

Tampoco se documentan innovaciones técnicas como decodificación especulativa, atención lineal o arquitecturas híbridas. El tamaño del repositorio (62,6 GB) es coherente con pesos en precisión BF16/FP16 para ~31,3 B de parámetros, sin que se indique si existen versiones cuantizadas publicadas.

## Capacidades

- Generación de texto: capacidad esperada por herencia del modelo base, sin confirmación explícita en la model card.
- Razonamiento y toma de decisiones: el nombre del modelo base (`karpo-decision-31B`) sugiere orientación a tareas de decisión, sin detalles disponibles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

No se han publicado listados de capacidades verificadas en la información disponible.

## Casos de uso

Dado que no se documentan capacidades específicas ni benchmarks, los casos de uso son hipotéticos y deben validarse empíricamente antes de cualquier despliegue en producción:

- Evaluación comparativa de finetunes: usar el modelo como referencia en experimentos que comparen ajustes sobre MachinePulseAI/karpo-decision-31B, aprovechando que comparte base y licencia permisiva.
- Investigación sobre ajuste fino: analizar el efecto del finetune sobre el comportamiento del modelo base en tareas de decisión, midiendo desviaciones respecto al original.
- Prototipado interno de asistentes de decisión: desplegar en entornos controlados para probar si el ajuste mejora tareas de clasificación o recomendación, siempre con validación previa.
- Generación de texto asistida en dominios acotados: integrar en pipelines internos donde la licencia Apache 2.0 facilita el uso sin restricciones comerciales, tras verificar calidad.
- Base para nuevos finetunes: al ser un checkpoint intermedio, puede servir como punto de partida para ajustes adicionales con datasets propios.
- Experimentación académica: estudiar la dinámica de finetunes de gran tamaño (~31 B) con acceso restringido y licencia abierta, comparando con el modelo base.

En todos los casos, la ausencia de benchmarks y de documentación obliga a realizar una evaluación propia antes de considerar el modelo para cualquier uso real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 62,6 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 80 GB para contexto corto.
- VRAM estimada en cuantización INT8: ~31-35 GB.
- VRAM estimada en cuantización INT4: ~16-20 GB (sin confirmar disponibilidad de GGUF/AWQ/GPTQ).
- GPU recomendadas: A100 80 GB, H100 80 GB, o múltiples GPU consumer (por ejemplo, 2× RTX 4090 de 24 GB) para precisión completa.
- GPU consumer: no cabe en una sola RTX 4090 (24 GB) en BF16; sí podría caber en INT4 si se publican cuantizaciones, lo cual no está confirmado.
- Opciones de despliegue: vLLM, TGI o transformers para pesos safetensors; llama.cpp/Ollama solo si se generan cuantizaciones GGUF (no disponibles en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| sn92-gen-r2-w2 | ~31,3 B | no disponible | Apache 2.0 | Gated | Finetune de karpo-decision-31B, sin benchmarks |
| MachinePulseAI/karpo-decision-31B | ~31 B (según base) | no disponible | no disponible | no disponible | Modelo base del que deriva |
| Gemma 2 27B (referencia de familia) | 27 B | 8K | Gemma license | Abierto | Alternativa de tamaño similar si se confirma la familia |
| Qwen2.5 32B (referencia de tamaño) | 32,5 B | 128K | Apache 2.0 | Abierto | Alternativa consolidada con benchmarks públicos |

La comparativa con Gemma 2 27B y Qwen2.5 32B es orientativa por rango de parámetros; no se dispone de datos que permitan comparar rendimiento real con sn92-gen-r2-w2.

## Limitaciones y advertencias

- Ausencia total de benchmarks y de model card detallada: imposible estimar calidad o idoneidad sin evaluación propia.
- Riesgo elevado de alucinación y comportamientos no documentados, al desconocerse el dataset de ajuste y la metodología.
- Sesgos desconocidos: no se documenta composición de datos ni filtros aplicados.
- Idiomas soportados no declarados: no se garantiza un rendimiento multilingüe.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y la automatización de despliegues.
- Licencia Apache 2.0 declarada, pero conviene verificar que el modelo base MachinePulseAI/karpo-decision-31B no imponga restricciones adicionales que prevalezcan.
- Sin validación comunitaria (17 descargas, 0 likes): no hay evidencia de uso en producción ni informes independientes.
- Tamaño de ~31 B implica requisitos de hardware elevados; no apto para entornos con GPU consumer única en precisión completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/4012sksk/sn92-gen-r2-w2
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
