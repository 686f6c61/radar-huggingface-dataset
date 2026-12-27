# alysson-jacobson/amber-ModernBERT-base

## Resumen

`alysson-jacobson/amber-ModernBERT-base` es un fork del modelo encoder `answerdotai/ModernBERT-base`, publicado el 27 de diciembre de 2026 por el usuario alysson-jacobson. La model card es mínima: se limita a declarar el modelo base, la revisión de origen (`8949b909ec900327062f0ebf497f51aef5e6f0c8`) y la licencia Apache 2.0, sin describir qué entrenamiento adicional, destilado o ajuste se ha aplicado.

El modelo base, ModernBERT, es un encoder transformer de la familia BERT con atención de contexto largo (hasta 8.192 tokens), entrenado sobre datos de texto y código mediante técnicas modernas (RoPE, GeGLU, atención alternada local/global). El repositorio pesa 3,0 GB e incluye pesos en safetensors, artefactos ONNX y checkpoints PyTorch, con 149.655.232 parámetros según los metadatos del Hub.

Su relevancia práctica es limitada tal y como está publicado: no tiene descargas ni likes, no declara idiomas ni pipeline, y quien lo vaya a evaluar debería partir del ModernBERT-base original salvo que confirme que este fork aporta una cuantización o exportación específica que le convenga.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-base, atención local/global con RoPE y GeGLU) |
| Parametros totales | 149.655.232 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (heredada de ModernBERT-base) |
| Tipos de cuantizacion | ONNX incluido en el repo; no se detalla qué cuantización |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX y PyTorch |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base `answerdotai/ModernBERT-base`: un encoder tipo transformer bidireccional con codificación posicional rotatoria (RoPE), activación GeGLU, norm en capas y atención alternada entre ventanas locales y capas con atención global para manejar contextos largos. El autor de este fork no documenta cambios en la arquitectura ni en los pesos.

No hay información en la model card sobre el entrenamiento: ni número de tokens, ni composición del dataset, ni si hubo ajuste fino, destilado, cuantización o RLHF. La única referencia es la revisión de origen del modelo base. Se desconoce si este fork diferencia los pesos o solo empaqueta artefactos adicionales (por ejemplo, ONNX).

## Capacidades

- Codificación bidireccional de texto (clase BERT), apta para clasificación, NER, extracción de respuestas y similitud semántica.
- Contexto de hasta 8.192 tokens, pensado para documentos largos.
- Exportación ONNX incluida en el repositorio.
- No se documentan capacidades de generación de texto, razonamiento libre, código, tool calling, agentes ni visión.
- No se documentan capacidades multilingües explícitas (el campo de idiomas está vacío).
- No se documentan modos especiales (thinking mode, audio, etc.).

## Casos de uso

- Clasificación de documentos largos: usar el encoder para etiquetar contratos o informes de varios miles de tokens aprovechando su ventana de 8.192 tokens.
- Extracción de información y NER: identificar entidades en textos técnicos o legales con un encoder ajustado previamente.
- Búsqueda semántica y reranking: generar embeddings para indexación en un motor de búsqueda interna o reranking de resultados de recuperación.
- Moderación automática de contenido: clasificación de piezas de texto en categorías sensibles en pipelines de backend.
- Enrutado de tickets de soporte: clasificación rápida de la categoría de un ticket antes de pasarlo a un LLM generativo, reduciendo coste y latencia.
- Inferencia en CPU/edge vía ONNX: desplegar el artefacto ONNX en servicios ligeros donde no hay GPU disponible.
- Base para fine-tuning específico: partir de los pesos safetensors para ajuste supervisado en dominio (si se confirma que los pesos no degeneraron respecto al base).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en FP32: ~600 MB de memoria de pesos (149,6 M parámetros × 4 bytes), más activaciones; ejecuta cómodamente en GPUs consumer como RTX 3060/4060 o superiores.
- Inferencia en FP16/BF16: ~300 MB de pesos; cabe en cualquier GPU consumer moderna (GTX 1650, RTX 3050 en adelante).
- ONNX en CPU: ejecución viable en CPU para lotes pequeños con baja latencia (no hay cifras publicadas).
- Despliegue: Transformers, ONNX Runtime, vLLM (para tareas encoder con soporte a pools), TensorRT, TGI y cualquier framework que consuma safetensors o ONNX.
- No se disponen datos de latencia ni throughput medidos para este fork en concreto.
- El tamaño del repo (3,0 GB) indica que contiene múltiples artefactos (ONNX y pesos), por lo que conviene descargar solo los ficheros necesarios.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| alysson-jacobson/amber-ModernBERT-base (este fork) | 149,6 M | 8.192 | Apache 2.0 | HF, 0 descargas |
| answerdotai/ModernBERT-base | ~149 M | 8.192 | Apache 2.0 | HF, amplia adopción |
| google-bert/bert-base-uncased | 110 M | 512 | Apache 2.0 | HF, referencia histórica |
| microsoft/deberta-v3-base | ~184 M | 512 | MIT | HF |

El fork no aporta datos de rendimiento propios que lo hagan preferible al ModernBERT-base de `answerdotai`. Su interés potencial está en la inclusión de ONNX y en que reproduce una revisión concreta del modelo base.

## Limitaciones y advertencias

- La model card no documenta qué cambia respecto al modelo base: no se puede asumir que el comportamiento sea idéntico al ModernBERT-base original.
- Sin descargas ni likes: no hay evidencia de validación por la comunidad.
- Campos críticos vacíos (idiomas, pipeline, benchmarks) complican la evaluación rigurosa.
- Al ser un encoder, no es un modelo generativo: no sirve para chat, agentes o generación libre.
- Licencia Apache 2.0 permite uso comercial con atribución y avisos de licencia, pero conviene revisar obligaciones relativas a los pesos fuente.
- Riesgo de sesgos heredado del corpus de entrenamiento del modelo base, no auditado en este fork.
- Riesgo de alucinación no aplica en el mismo sentido que en modelos generativos, pero sí de clasificaciones erróneas en dominios alejados del entrenamiento.
- Se recomienda verificar la integridad de los pesos y artefactos ONNX antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alysson-jacobson/amber-ModernBERT-base
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Revisión de origen declarada: `8949b909ec900327062f0ebf497f51aef5e6f0c8` (referida en la model card)
