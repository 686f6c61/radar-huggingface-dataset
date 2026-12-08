# epsarabamoun/baseline-K2-Horizon-3.7B

## Resumen

K2-Horizon-3.7B baseline es un checkpoint publicado por el usuario `epsarabamoun` cuyo propósito es servir como referencia fija (baseline) para la evaluación de un adaptador de "corrigibility" sobre el modelo original IFM/K2-Horizon-3.7B. No se trata de un modelo entrenado desde cero por este autor, sino de una réplica exacta de los pesos del modelo fuente, fijada a una revisión concreta (`364e884e27fad049a325b9246902a28d25f2da11`) para garantizar la reproducibilidad de los experimentos.

El modelo base pertenece a la familia K2-Horizon, emplea la arquitectura propietaria `k2_horizon` (registrada mediante `custom_code` en Transformers) y está orientado a generación de texto conversacional. Los pesos en safetensors suman 5.058.255.360 parámetros, aunque el nombre comercial del repositorio indica "3.7B", lo que sugiere que el recuento incluye capas adicionales (posiblemente embeddings o cabezas auxiliares) o que la nomenclatura hace referencia a parámetros activos o efectivos.

La relevancia de este repositorio es metodológica: permite a investigadores reproducir exactamente las condiciones de un experimento de alineación (concretamente, un adaptador de corrigibility) usando BF16 y una plantilla de chat con el modo "thinking" desactivado en ambas ramas del estudio. La licencia Apache 2.0 facilita su reutilización, aunque la información pública sobre arquitectura, datos de entrenamiento y rendimiento es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | k2_horizon (custom_code, transformer propietario; detalles no disponibles) |
| Parametros totales | 5.058.255.360 (segun safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor recomienda BF16 para evaluacion) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 10.1 GB) |

## Arquitectura y entrenamiento

La arquitectura se declara como `k2_horizon`, un tipo personalizado que requiere `trust_remote_code` para cargarse en Transformers. No se dispone de información pública sobre el número de capas, dimensión oculta, mecanismo de atención, uso de MoE u otras variantes estructurales. El recuento de 5.058 millones de parámetros frente a la denominación "3.7B" del nombre del modelo es un dato a tener en cuenta al planificar el despliegue.

Respecto al entrenamiento, la model card no documenta el número de tokens, la composición del dataset ni si se aplicaron fases de RLHF, DPO o similares. Lo único que se explicita es la existencia de un modo "thinking" (etiquetas think) que el autor del baseline recomienda desactivar mediante la plantilla de chat adecuada para que ambas ramas del experimento sean comparables. El repositorio conserva los pesos, la configuración y el tokenizer originales del publicador fuente.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`).
- Modo "thinking" opcional mediante etiquetas think, que debe desactivarse para la evaluación del baseline.
- Soporte de plantilla de chat documentada en el repositorio del adaptador público asociado.
- Capacidades de tool calling, agentes, visión, audio o multilingüismo: no disponibles en la información proporcionada.
- Razonamiento multi-paso: no confirmado en la documentación disponible.

## Casos de uso

- Evaluación reproducible de adaptadores de alineación: el checkpoint fijado a una revisión concreta permite comparar el comportamiento del adaptador de corrigibility contra una referencia estable, eliminando la variabilidad introducida por actualizaciones del modelo fuente.
- Investigación en seguridad y alineación: sirve como brazo de control en experimentos que miden cambios de comportamiento (por ejemplo, resistencia a instrucciones maliciosas) atribuibles al adaptador y no al modelo base.
- Reproducción de experimentos académicos: al conservar pesos, configuración y tokenizer originales, facilita la replicación de resultados por terceros con BF16 y la misma plantilla de chat.
- Benchmarking interno de pipelines de inferencia: útil para validar latencia y calidad de despliegues con `custom_code` antes de integrar el adaptador en producción.
- Docencia y formación: ejemplo práctico de cómo fijar un baseline versionado en Hugging Face para estudios controlados de ajuste fino.
- Auditoría de modelos: punto de partida para analizar diferencias de comportamiento entre un modelo base y su versión adaptada en tareas conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 10,1 GB solo para pesos (5.058 M parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica se recomienda al menos 16-24 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: en torno a 5-6 GB de pesos; en 4 bits, en torno a 2,5-3 GB, aunque la compatibilidad con `k2_horizon` y `custom_code` no está garantizada.
- GPU recomendadas: A100 (40/80 GB) o H100 para evaluación en BF16 con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) como opción consumer viable en BF16 con contexto limitado.
- Despliegue: Transformers con `trust_remote_code=True` es la vía documentada; vLLM, llama.cpp, Ollama o TGI no están confirmados para esta arquitectura personalizada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| K2-Horizon-3.7B baseline (este) | 5.058 M | no disponible | Apache 2.0 | Hugging Face |
| IFM/K2-Horizon-3.7B (fuente) | no disponible | no disponible | Apache 2.0 (segun fuente) | Hugging Face |
| Alternativas de ~3-5B tipo Llama/Qwen | ~3-5B | 8K-128K | variables | amplia |

No se dispone de datos de rendimiento comparativo para establecer una comparación cuantitativa con modelos de la misma categoría.

## Limitaciones y advertencias

- La información pública es mínima: no hay datos de entrenamiento, idiomas, contexto ni benchmarks, lo que dificulta evaluar su idoneidad para producción.
- El nombre "3.7B" no coincide con los 5.058 M parámetros reales; conviene verificar el recuento antes de dimensionar hardware.
- Requiere `trust_remote_code=True` por la arquitectura `k2_horizon`, lo que implica ejecutar código del publicador y revisarlo antes de usarlo en entornos sensibles.
- Riesgo de alucinación y sesgos: no documentados, pero esperables en cualquier modelo generativo sin información de alineación publicada.
- El modo "thinking" debe desactivarse explícitamente para reproducir el experimento; usarlo por defecto altera la comparabilidad.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de documentación sobre el modelo fuente limita las garantías de calidad.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/epsarabamoun/baseline-K2-Horizon-3.7B
- Modelo fuente: https://huggingface.co/IFM/K2-Horizon-3.7B/tree/364e884e27fad049a325b9246902a28d25f2da11
- Model card original: UPSTREAM_README.md (referenciado en el repositorio)
- Licencia: LICENSE (Apache 2.0, incluida en el repositorio)
