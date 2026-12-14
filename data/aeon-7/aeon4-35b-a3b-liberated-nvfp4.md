# AEON-7/AEON4-35B-A3B-LIBERATED-NVFP4

## Resumen

AEON4-35B-A3B-LIBERATED-NVFP4 es una cuantización en 4 bits (NVFP4) de AEON4-35B-A3B-LIBERATED-BF16, un modelo de mezcla de expertos (MoE) derivado de Qwen4-35B-A3B de Alibaba al que se le han eliminado los mecanismos de rechazo ("abliterated" o "liberated"). El modelo original cuenta con 35 mil millones de parámetros totales, de los que aproximadamente 3 mil millones se activan por token, lo que permite una inferencia rápida en hardware modesto como una única DGX Spark.

La versión NVFP4 cuantiza los expertos enrutados a 4 bits NVFP4, mantiene la atención y el experto compartido en FP8 y conserva en BF16 los componentes sensibles. Según la model card, el resultado es la variante más pequeña y rápida de las tres disponibles, con 25,0 GB de descarga (más una tabla n-gram/PLE de 41,0 GB en disco) y 25,1 GiB de pesos en memoria GPU. El modelo está pensado para despliegue con vLLM sobre ARM64 (DGX Spark / GB10), con soporte de decodificación especulativa mediante MTP y DFlash.

Su relevancia radica en combinar un MoE de 35B con cuantización agresiva a 4 bits, reduciendo drásticamente los requisitos de memoria frente a la versión BF16 (65,6 GiB) y manteniendo, según el autor, una capacidad comparable (88,75% frente al 85,0% del Qwen4 original en 240 ítems) mientras elimina casi por completo los rechazos (2/108 frente a 87/108).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, basada en Qwen4-35B-A3B |
| Parametros totales | 35B (según model card; recuento no verificado) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 65.536 tokens (contexto de referencia en las recetas de memoria) |
| Tipos de cuantizacion | NVFP4 (4 bits) para expertos enrutados, FP8 para atención y experto compartido, BF16 para componentes sensibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); requiere tabla n-gram/PLE adicional de 41,0 GB en disco |
| Pipeline | image-text-to-text (multimodal) |
| Modelo base | AEON-7/AEON4-35B-A3B-LIBERATED-BF16 |
| Tamano del repo | 66,0 GB |
| Hardware objetivo | ARM64 (DGX Spark / GB10); no soportado en RTX/x86 según la model card |

## Arquitectura y entrenamiento

El modelo es una cuantización directa de AEON4-35B-A3B-LIBERATED-BF16, que a su vez deriva de Qwen4-35B-A3B. La arquitectura es de mezcla de expertos con 35B parámetros totales y aproximadamente 3B activos por token. La cuantización NVFP4 se aplica de forma selectiva: los expertos enrutados se almacenan en 4 bits NVFP4, la atención y el experto compartido en FP8, y los componentes sensibles permanecen en BF16. El modelo incluye una cabeza MTP (multi-token prediction) integrada, utilizada en la receta MTP-1 para decodificación especulativa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base Qwen4-35B-A3B, ya que la model card no lo detalla. La modificación "liberated" consiste, según el autor, en alterar una pequeña parte de los pesos para eliminar los rechazos, manteniendo el resto del comportamiento original. El despliegue recomendado es vLLM sobre GB10 con decodificación especulativa (MTP o DFlash2) y una tabla n-gram/PLE de 41,0 GB mapeada en disco.

## Capacidades

- Generación de texto y razonamiento en un MoE de 35B con ~3B activos por token.
- Capacidad multimodal de entrada (pipeline image-text-to-text), aunque la model card no detalla las tareas de visión soportadas.
- Decodificación especulativa mediante MTP (multi-token prediction) y DFlash2, con throughput medido de 543 tok/s en una DGX Spark y 931 tok/s en dos.
- Eliminación de rechazos: según el autor, responde 2 de 108 prompts difíciles (0/108 en BF16 y FP8) frente a 87/108 del Qwen4 original, y 90/90 peticiones inocuas frente a 71/90 del original.
- Compatibilidad con vLLM y endpoints compatibles.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en DGX Spark (GB10): el modelo cabe en una sola unidad con 25,1 GiB de pesos y 34,4 GiB mínimos para un contexto de 64k, lo que permite servir conversaciones largas en hardware de escritorio con ARM64.
- Servicio de alto throughput con vLLM: la receta MTP-1 alcanza 543 tok/s agregados en una DGX Spark y 931 tok/s en dos con TP=2, adecuado para servir a múltiples usuarios concurrentes con 22,6 contextos de 64k en una sola unidad.
- Investigación sobre alineación y rechazos: el modelo permite estudiar el comportamiento de un MoE sin mecanismos de rechazo, comparando directamente con el Qwen4-35B-A3B original en los mismos 240 ítems de evaluación.
- Aplicaciones que requieren respuestas sin filtros: casos donde el rechazo del modelo base bloquea tareas legítimas (por ejemplo, análisis de seguridad ofensiva o generación de contenido sensible en entornos controlados), con la advertencia de que el modelo no tiene salvaguardas.
- Prototipado multimodal: al declarar pipeline image-text-to-text, puede emplearse para experimentos de entrada de imagen y texto, aunque las capacidades concretas de visión no están documentadas.
- Evaluación comparativa de cuantizaciones: la familia ofrece BF16, FP8 y NVFP4 con métricas de memoria y capacidad publicadas, útil para estudiar el impacto de la cuantización a 4 bits en un MoE de 35B.
- Inferencia con contexto largo: los 65.536 tokens de contexto y la tabla KV cacheada permiten tareas de resumen o análisis de documentos extensos, con la limitación de que la tabla PLE de 41,0 GB debe residir en disco rápido.

## Benchmarks y rendimiento

| Metrica | Stock Qwen4-35B-A3B | AEON4 NVFP4 | AEON4 FP8 | AEON4 BF16 |
|---|---|---|---|---|
| Capacidad (240 ítems, lenient) | 85,0% | 88,75% (+3,75) | 89,6% (+4,6) | 89,2% (+4,2) |
| Capacidad (strict) | 77,9% | 77,9% | 77,9% | 76,7% |
| Rechazos en 108 prompts difíciles | 87/108 | 2/108 | 0/108 | 0/108 |
| Rechazos en 90 peticiones inocuas | 19/90 | 0/90 | 0/90 | 0/90 |
| Throughput (1x DGX Spark, vLLM) | no disponible | 543 tok/s (54-66 tok/s usuario único) | no disponible | no disponible |
| Throughput (2x DGX Spark, TP=2) | no disponible | 931 tok/s | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son las reportadas por el autor en su propia evaluación de 240 ítems.

## Requisitos de hardware

- Pesos en memoria GPU: 25,1 GiB en NVFP4 (22,0-23,1 GiB sin la cabeza MTP); 13,8 GiB por nodo con TP=2.
- Memoria mínima para un contexto de 64k: 34,4 GiB en una GB10; 24,6 GiB por nodo con TP=2.
- Descarga: 25,0 GB de pesos más 41,0 GB de tabla n-gram/PLE en disco (mapeada en memoria, nunca en GPU); se recomienda disco local rápido y al menos 20 GiB de RAM de sistema libre para la caché de páginas.
- GPU recomendadas: DGX Spark / GB10 (ARM64). La model card indica explícitamente que RTX y GPUs x86 no están soportadas por esta imagen.
- Configuración probada: vLLM con gpu-memory-utilization 0,60 (72,98 GiB reservados de 121,7 GiB) y receta MTP-1, con capacidad para 22,6 contextos de 64k.
- Opciones de despliegue: vLLM (receta recomendada con MTP-1 o DFlash2); no se mencionan llama.cpp, Ollama ni TGI.
- Throughput estimado: 543 tok/s agregados en 1x GB10 y 931 tok/s en 2x GB10 con TP=2; 54-66 tok/s para un usuario único.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Capacidad (240 ítems) | Rechazos (108) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AEON4-35B-A3B-LIBERATED-NVFP4 | 35B (3B activos) | 65.536 | 88,75% | 2/108 | Apache 2.0 | Hugging Face, ARM64/vLLM |
| AEON4-35B-A3B-LIBERATED-FP8 | 35B (3B activos) | 65.536 | 89,6% | 0/108 | Apache 2.0 | Hugging Face, ARM64/vLLM |
| AEON4-35B-A3B-LIBERATED-BF16 | 35B (3B activos) | 65.536 | 89,2% | 0/108 | Apache 2.0 | Hugging Face, ARM64/vLLM |
| Qwen4-35B-A3B (stock) | 35B (3B activos) | no disponible | 85,0% | 87/108 | no disponible | no disponible |

La comparativa se limita a las variantes de la propia familia AEON4 y al modelo base Qwen4-35B-A3B citado en la model card. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo ha sido modificado para eliminar los rechazos ("abliterated"): no aplica salvaguardas de seguridad y puede generar contenido que el modelo base rechazaría. No es adecuado para despliegues públicos sin filtros externos.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; como todo LLM, puede inventar información.
- Idiomas soportados: no disponible; no se puede confirmar el rendimiento multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene su propia licencia no detallada en la información disponible; conviene verificar la cadena de licencias antes de producción.
- Hardware: la imagen solo soporta ARM64 (DGX Spark / GB10); no funciona en RTX ni x86 según la model card.
- Requiere la tabla n-gram/PLE de 41,0 GB en disco rápido y al menos 20 GiB de RAM libre para la caché de páginas; sin ella el modelo no arranca.
- El recuento de parámetros de 35B no está verificado por Hugging Face ("Alcance del recuento de parámetros sin verificar").
- Los benchmarks de capacidad y rechazos son autoinformados por el autor con sus propios jueces; no hay evaluación independiente.
- El modelo tiene solo 2 descargas y 0 likes en Hugging Face, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Hugging Face (NVFP4): https://huggingface.co/AEON-7/AEON4-35B-A3B-LIBERATED-NVFP4
- Modelo base BF16: https://huggingface.co/AEON-7/AEON4-35B-A3B-LIBERATED-BF16
- Variante FP8: https://huggingface.co/AEON-7/AEON4-35B-A3B-LIBERATED-FP8
- Apoyo al autor (LotusMake): https://lotusmake.com/support?mode=gpu&from=%2Fc%2Faeon-forge#once
- Suscripción al autor (LotusMake): https://lotusmake.com/support?mode=tiers&billing=month&from=%2Fc%2Faeon-forge
