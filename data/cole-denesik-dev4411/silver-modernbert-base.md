# cole-denesik-dev4411/silver-ModernBERT-base

## Resumen

silver-ModernBERT-base es un fork de `answerdotai/ModernBERT-base`, publicado por el usuario `cole-denesik-dev4411` en Hugging Face. Hereda la arquitectura ModernBERT, un transformer encoder de tipo BERT rediseñado con atención de longitud variable por capas, rotary position embeddings (RoPE) y avances de eficiencia propios de la familia Llama, pero aplicados a modelos encoder-only. El modelo base cuenta con 149.655.232 parámetros y está pensado para tareas de comprensión del lenguaje (clasificación, extracción de información, búsqueda semántica), no para generación abierta.

La model card del fork es mínima: declara el modelo base, la revisión de origen (`8949b909ec900327062f0ebf497f51aef5e6f0c8`) y la licencia Apache 2.0. No se documentan cambios respecto al base, datos de entrenamiento adicional, tarea concreta ni procedimiento de cuantización. El repositorio contiene 3.0 GB y publica pesos en safetensors, ONNX y PyTorch, lo que sugiere que se ha subido un artefacto cuantizado o convertido, aunque el tipo concreto de cuantización no está especificado.

Su relevancia es acotada: no presenta métricas propias ni aval de uso en producción. Es útil como referencia para quien quiera inspeccionar un fork de ModernBERT con artefactos ONNX, pero no debe asumirse paridad con el modelo original sin evaluarlo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT) |
| Parámetros totales | 149.655.232 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card del fork (el base ModernBERT admite hasta 8192 tokens) |
| Tipos de cuantización | no especificado; los tags indican `base_model:quantized:answerdotai/ModernBERT-base` |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX y PyTorch |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `answerdotai/ModernBERT-base`: un encoder de 22 capas con dimensiones ocultas de 768, atención bidireccional y alternancia entre atención global y atención local con ventana deslizante. A diferencia de BERT clásico, ModernBERT incorpora RoPE, normalización sin sesgo (RMSNorm) y capas de embedding modernizadas, lo que le permite manejar contextos de hasta 8192 tokens con eficiencia superior a familiares anteriores.

El fork no documenta ningún proceso de entrenamiento adicional, destilación o ajuste fino. La model card se limita a declarar el origen y la revisión exacta del modelo base, sin describir datasets, números de tokens, ni si hubo RLHF/DPO (que en un encoder puro de clasificación no aplicaría del mismo modo que en modelos generativos).

## Capacidades

- Codificación de texto para tareas de comprensión: clasificación de secuencias, etiquetado de tokens (NER, POS), question answering extractivo y similitud semántica.
- Representaciones de contexto largo, apoyándose en la ventana de 8192 tokens del base ModernBERT.
- Generación de embeddings para búsqueda semántica y reranking (requiere añadir una cabeza de tarea no provista en el fork).
- Compatibilidad con inferencia vía ONNX Runtime y con el ecosistema PyTorch/Transformers.
- No dispone de generación de texto autoregresiva, tool calling, capacidades multimodales ni modo "thinking".

## Casos de uso

- Clasificación de documentos largos: el encoder puede procesar contratos o informes de hasta varios miles de tokens en una sola pasada, algo que encoders de 512 tokens no resuelven.
- Extracción de entidades en texto legal o médico: con una cabeza de NER reentrenada sobre las representaciones del modelo, se obtienen etiquetas a nivel de token con contexto amplio.
- Reranking en pipelines RAG: usar las representaciones del modelo (o una cabeza cross-encoder añadida) para reordenar los fragmentos recuperados por un sistema de búsqueda vectorial.
- Búsqueda semántica y clustering de documentos: generar embeddings por documento o por párrafo y emplearlos en índices ANN (FAISS, Qdrant) para agrupación temática.
- Despliegue en entornos con ONNX Runtime: los artefactos ONNX permiten inferencia en CPU con latencia competitiva para servicios de clasificación de bajo coste.
- Evaluación y línea base en investigación: como punto de partida para comparar forks y ajustes finos de ModernBERT sobre tareas específicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: alrededor de 300 MB para los pesos (150 M parámetros x 2 bytes), más activaciones según la longitud de secuencia.
- En int8 el peso ronda los 150 MB; las activaciones dominan la memoria con secuencias largas (hasta 8192 tokens).
- Cabe sin problema en GPU de consumo: RTX 3060, RTX 4090 o inferiores; también funciona en CPU para lotes pequeños.
- Para lotes grandes y secuencias largas, se recomienda GPU tipo A100 o H100 por ancho de banda.
- Opciones de despliegue: ONNX Runtime (artefactos disponibles en el repo), Transformers + PyTorch, TensorRT, y TGI/vLLM con soporte de encoders.
- El repo pesa 3.0 GB, lo que sugiere múltiples formatos del mismo modelo (safetensors, ONNX, PyTorch) más archivos auxiliares.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Observaciones |
|---|---|---|---|---|---|
| silver-ModernBERT-base (este fork) | 149,6 M | no documentado en el fork (base: 8192) | Apache 2.0 | HF, sin descargas ni likes | Sin benchmarks propios ni changelog |
| answerdotai/ModernBERT-base | 149,6 M | 8192 | Apache 2.0 | HF, ampliamente usado | Modelo de referencia con benchmarks publicados |
| answerdotai/ModernBERT-large | ~395 M | 8192 | Apache 2.0 | HF | Mejor rendimiento, más coste de inferencia |
| BAAI/bge-base-en-v1.5 | 109 M | 512 | MIT | HF | Popular para embeddings, contexto mucho más corto |

## Limitaciones y advertencias

- Fork sin documentación: no se indica qué se ha cambiado respecto al base ni por qué. No debe asumirse que los artefactos ONNX y cuantizados mantengan la calidad del original.
- El tag `base_model:quantized` no indica el método de cuantización (GPTQ, AWQ, int8 dinámico, etc.), por lo que el impacto en precisión es desconocido.
- Sin benchmarks ni evaluaciones propias; el único aval es la procedencia del modelo base.
- Al ser un encoder no soporta generación de texto ni instrucciones conversacionales.
- Idiomas no declarados; el base ModernBERT está entrenado principalmente en inglés, por lo que el multilingüismo no está garantizado.
- Riesgo de sesgos heredados del dataset de entrenamiento del modelo base (no documentado aquí).
- Uso comercial permitido por Apache 2.0, pero sin garantía de soporte ni mantenimiento por parte del autor del fork.
- El repositorio no tiene descargas ni likes, señal de que no ha sido validado por la comunidad.
- Para producción se recomienda usar el modelo base original o realizar una evaluación de calidad propia si se opta por este fork.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/cole-denesik-dev4411/silver-ModernBERT-base
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Paper de ModernBERT: no disponible en la información proporcionada
- Repositorio del fork: no disponible
- Demos: no disponible
