# GrillingWithJorge/Qwen3.6-35B-A3B-oQ4h-mtp

## Resumen

Qwen3.6-35B-A3B-oQ4h-mtp es una cuantización mixta del modelo Qwen3.6-35B-A3B, un transformer de tipo MoE (mixture of experts) desarrollado por Alibaba Qwen, redistribuido por el usuario GrillingWithJorge mediante la herramienta oQ (oMLX v0.8.4). El checkpoint está pensado para ejecutarse en hardware Apple Silicon a través de la librería MLX y conserva el cabezal MTP (multi-token prediction) del modelo original, lo que permite decodificación especulativa nativa.

El nombre indica una arquitectura MoE con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, aunque el repositorio solo almacena 7.496 millones de pesos lógicos tras la cuantización selectiva. La distribución de precisión es heterogénea: capas en 4 bits afín (grupo 64), 8 bits afín (grupos 64 y 128), BF16 y un 61,9% del peso lógico almacenado en U32, lo que da una media efectiva de 23,618 bits por peso y un tamaño de 22,1 GB.

Es relevante porque demuestra una estrategia de cuantización mixta que preserva componentes sensibles (posiblemente embeddings, capas de normalización o expertos críticos) en alta precisión mientras comprime el resto, manteniendo el cabezal MTP para acelerar la inferencia. No obstante, se trata de un artefacto de terceros sin model card completa: no se documentan licencia, idiomas, benchmarks ni detalles de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen3_5_moe`) con cabezal MTP |
| Parametros totales | 35B nominales (modelo base); 7.496B pesos logicos almacenados en el checkpoint cuantizado |
| Parametros activos | ~3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: afín 4-bit grupo 64, afín 8-bit grupos 64 y 128, BF16, U32 (media 23,618 bits/peso) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), 22,1 GB en repo |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) etiquetado como `qwen3_5_moe`, con 35.000 millones de parámetros totales y unos 3.000 millones activos por token. Incluye un cabezal de predicción multi-token (MTP) que en el checkpoint cuantizado ocupa 0,845B pesos lógicos y 0,503 GB de almacenamiento, y un codificador visual de 0,447B pesos lógicos (0,893 GB), lo que confirma que el modelo base es multimodal. El componente de lenguaje concentra 6,204B pesos lógicos en 20,733 GB.

La cuantización aplicada por oQ (oMLX v0.8.4) es de precisión mixta: un 10,7% de los pesos lógicos queda en 4 bits afín (grupo 64), un 14,0% en 8 bits afín (grupo 64) y un 0,04% en 8 bits afín (grupo 128), mientras que un 13,4% se mantiene en BF16 y un 61,9% en U32. Esta distribución sugiere que las matrices de mayor sensibilidad (posiblemente proyecciones de atención, normalizaciones o capas de enrutamiento de expertos) se preservan en alta precisión. No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto y razonamiento en el modelo base Qwen3.6, si bien no hay documentación específica en este repositorio.
- Procesamiento multimodal de imagen a texto, dado que el checkpoint incluye un módulo de visión de 0,447B pesos lógicos.
- Predicción multi-token (MTP) para decodificación especulativa, con un cabezal dedicado de 0,845B pesos lógicos.
- Ejecución nativa en Apple Silicon mediante MLX.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y el tamaño de 22,1 GB permiten cargar el modelo en equipos con 32 GB o 64 GB de memoria unificada, útil para prototipado sin GPU dedicada.
- Procesamiento de documentos con imágenes: el módulo de visión integrado permite extraer texto y describir figuras en pipelines de digitalización ejecutados en local.
- Generación asistida con decodificación especulativa: el cabezal MTP permite acelerar la generación en MLX cuando el runtime lo soporta, reduciendo la latencia por token en tareas de chat.
- Experimentación con cuantización mixta: sirve como referencia para investigadores que quieran evaluar el impacto de preservar ciertas capas en BF16/U32 frente a una cuantización uniforme de 4 bits.
- Asistente de código en local: si el modelo base hereda las capacidades de Qwen3.6, podría integrarse en editores con backend MLX, aunque no hay benchmarks que lo confirmen.
- Evaluación comparativa de artefactos comunitarios: útil para medir la degradación de calidad de una cuantización oQ frente al checkpoint original en tareas de razonamiento y visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~22,1 GB solo para pesos; con overhead de KV cache y activaciones, se recomienda un mínimo de 32 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con 32 GB o más (M1/M2/M3/M4 Pro, Max o Ultra). No es compatible de forma nativa con CUDA sin conversión previa.
- Cabe en GPU de consumo: sí, en Apple Silicon de gama alta; no en GPUs NVIDIA de 24 GB sin reconvertir el formato.
- Opciones de despliegue: MLX (mlx-lm, mlx-vlm para el componente visual), oMLX. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-oQ4h-mtp (este) | 35B MoE (~3B activos) | no disponible | no disponible | MLX safetensors | Cuantización mixta comunitaria con MTP |
| Qwen3.6-35B-A3B (original) | 35B MoE (~3B activos) | no disponible | no disponible | safetensors | Checkpoint de referencia de Alibaba Qwen |
| Otras cuantizaciones 4-bit del mismo base | 35B MoE (~3B activos) | no disponible | no disponible | GGUF / MLX | Menor precisión media, sin MTP preservado en algunos casos |

## Limitaciones y advertencias

- Artefacto de terceros: no es un lanzamiento oficial de Alibaba Qwen y no cuenta con model card completa ni validación por parte del autor original.
- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; hay que remitirse a la licencia del modelo base Qwen3.6-35B-A3B.
- Idiomas y contexto no documentados: no se especifican la ventana de contexto efectiva ni la cobertura lingüística.
- Riesgo de degradación por cuantización: aunque la estrategia mixta preserva capas sensibles, no hay benchmarks que cuantifiquen la pérdida de calidad frente al BF16 original.
- Riesgo de alucinación: inherente a los modelos generativos; sin evaluación específica en este checkpoint.
- Compatibilidad limitada: el formato MLX restringe el despliegue a ecosistema Apple; requiere conversión para GPUs NVIDIA o AMD.
- Advertencia de actualización: el autor indica que se re-cuantizó con oMLX v0.8.4 el 2026-11-27, por lo que copias anteriores pueden diferir.
- Sin métricas de producción: no hay datos de latencia, throughput ni estabilidad en cargas concurrentes.

## Enlaces

- Hugging Face: https://huggingface.co/GrillingWithJorge/Qwen3.6-35B-A3B-oQ4h-mtp
- Herramienta oQ (oMLX): https://github.com/jundot/omlx
- Modelo base Qwen3.6-35B-A3B: no disponible en la información proporcionada
- Paper o blog del modelo base: no disponible
- Demo: no disponible
