# bottlecapai/ThinkingCap-Qwen4-35B-A3B-NVFP4

## Resumen

ThinkingCap-Qwen4-35B-A3B-NVFP4 es la versión cuantizada en NVFP4 del modelo ThinkingCap-Qwen4-35B-A3B, desarrollado por BottleCap AI como un finetune del Qwen4-35B-A3B del equipo Qwen (2026). El objetivo del modelo base es razonar empleando menos tokens que el modelo original, y esta versión cuantizada preserva ese comportamiento reduciendo el peso en disco de 113,7 GB (bf16) a 45,7 GB, sin degradación medible en precisión según las pruebas publicadas por el autor.

Se trata de un modelo de arquitectura MoE (mezcla de expertos) con capacidades multimodales de imagen-texto a texto, orientado a tareas de razonamiento, código y uso de herramientas. La cuantización emplea el formato NVFP4 de NVIDIA (valores de 4 bits E2M1 con escala FP8 por cada 16 pesos y una escala FP32 por proyección de experto), almacenado en el formato `nvfp4-pack-quantized` de compressed-tensors, con activaciones en bf16 (weight-only, NVFP4A16).

La relevancia de esta ficha radica en que demuestra que la cuantización agresiva a 4 bits en los expertos enrutados de un MoE puede mantener la precisión de razonamiento y visión dentro de intervalos de confianza que incluyen cero, lo que abarata notablemente el despliegue en hardware Blackwell (B300, RTX PRO 6000).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atención lineal, torre de visión y cabeza MTP; derivado de Qwen4-35B-A3B |
| Parametros totales | 56.823.261.843 (según safetensors del repo) |
| Parametros activos | no disponible (el nombre indica 35B-A3B, pero el dato exacto de activos no se detalla en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits E2M1, weight-only NVFP4A16) en expertos enrutados; FP8 (E4M3) en tabla de embeddings n-gram; bf16 en atención, expertos compartidos, router, torre de visión, embeddings y lm_head |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, `nvfp4-pack-quantized`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con atención lineal, una torre de visión para entrada multimodal y una cabeza MTP (multi-token prediction). Incluye además una tabla de embeddings n-gram de gran tamaño (41,0 GB en bf16, 20,5 GB en FP8) que forma parte de la arquitectura y que se cuantiza a FP8 en esta versión. Los expertos enrutados se almacenan en NVFP4 con una escala FP8 por cada 16 pesos y una escala FP32 por proyección de experto; las proyecciones gate y up de cada experto comparten una única escala FP32 porque vLLM las ejecuta como una sola multiplicación de matrices.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La innovación técnica destacable de esta versión es la cuantización selectiva: solo los expertos enrutados y la tabla n-gram se cuantizan, mientras que atención, expertos compartidos, router, torre de visión y lm_head permanecen en bf16, lo que preserva la calidad de representación en las partes más sensibles. El autor publica verificaciones de publicación que incluyen comprobación de dtype y forma de cada tensor, dequantización dentro del límite de error respecto a bf16, y SHA-256 idéntico entre ficheros locales y subidos.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento ("thinking mode"), con esfuerzos de razonamiento configurables (`low`, `high`, `xhigh`).
- Razonamiento eficiente en tokens: el finetune está diseñado para razonar con menos tokens que el modelo base.
- Comprensión de imágenes (pipeline image-text-to-text) mediante torre de visión en bf16.
- Generación de código y resolución de tareas de ingeniería de software (evaluado en SWE-bench Pro y Terminal-Bench 2.1).
- Uso de herramientas y function calling (evaluado en tau2-bench).
- Razonamiento matemático y científico (evaluado en GPQA-Diamond).
- Capacidades multilingües: no disponible en la información proporcionada.
- Compatible con endpoints y con vLLM.

## Casos de uso

- Razonamiento científico asistido: el modelo puede responder preguntas de nivel posgrado en física, química y biología (GPQA-Diamond) manteniendo precisión tras la cuantización NVFP4, adecuado para asistentes de investigación que requieren respuestas razonadas con pocos tokens.
- Agentes de ingeniería de software: integrado en pipelines de CI/CD para resolver issues y parchear código (evaluado en SWE-bench Pro), con soporte de tool calling y esfuerzo de razonamiento ajustable según la complejidad de la tarea.
- Automatización de terminal y operaciones: uso en Terminal-Bench 2.1 para tareas de línea de comandos multi-paso, donde el modelo planifica y ejecuta comandos con razonamiento de bajo esfuerzo en tareas rutinarias.
- Atención al cliente multimodal: al aceptar imagen y texto, puede procesar capturas de pantalla o documentos escaneados junto con consultas de texto, con contexto multi-turno (longitud exacta no disponible).
- Análisis de imágenes y documentos: evaluación en RealWorldQA y ERQA indica capacidad para responder preguntas sobre imágenes del mundo real, útil en verificación visual y moderación de contenido.
- Despliegue en producción con hardware Blackwell: al ocupar 45,7 GB en NVFP4 (23,8 GB sin tabla n-gram, torre de visión y cabeza MTP), permite servir el modelo en GPUs B300 o RTX PRO 6000 con menor huella de memoria que la versión bf16.
- Asistentes con uso de herramientas y APIs: evaluado en tau2-bench, adecuado para agentes que llaman a funciones externas en flujos de atención al cliente o gestión de tareas.

## Benchmarks y rendimiento

Resultados publicados por el autor comparando NVFP4 frente a bf16, con esfuerzo de razonamiento `low`, servido con vLLM en 2 × B300 (tensor parallel 2):

| Benchmark | Preguntas × semillas | Precisión bf16 | Precisión NVFP4 | Cambio (puntos, IC 95%) | Longitud de salida vs bf16 |
|---|---|---|---|---|---|
| GPQA-Diamond | 198 × 8 | 78,35% | 78,85% | +0,5 [−1,5, +2,6] | +0,6% |
| RealWorldQA | 765 × 8 | 81,67% | 81,73% | +0,1 [−0,6, +0,7] | −0,2% |
| ERQA | 400 × 16 | 61,91% | 61,92% | +0,0 [−1,2, +1,2] | −5,7% |

El autor indica que ningún intervalo de confianza excluye el cero, por lo que no se detecta cambio de precisión atribuible a la cuantización. Adicionalmente se publica un estudio de divergencia KL entre la distribución de siguiente token del modelo bf16 y la de los pesos NVFP4 sobre las propias salidas del modelo, con valores de KL entre 0,0085 y 0,0514 nats según benchmark y esfuerzo, y acuerdos de ranking del token principal entre 92,8% y 98,4%.

## Requisitos de hardware

- VRAM estimada: el checkpoint completo ocupa 45,7 GB en disco; sin la tabla n-gram, la torre de visión y la cabeza MTP, 23,8 GB. La VRAM de inferencia debe sumar la caché KV y las activaciones en bf16, no cuantificadas.
- GPU probadas por el autor: NVIDIA B300 y RTX PRO 6000 (Blackwell), con vLLM y tensor parallel 2 en las evaluaciones.
- Compatibilidad consumer: el formato NVFP4 requiere hardware Blackwell para aprovechar la cuantización; no se indica soporte en GPUs consumer anteriores en la información disponible.
- Opciones de despliegue: vLLM (probado), transformers (librería declarada) y formato compressed-tensors. El autor menciona ficheros GGUF en un repo separado (ThinkingCap-Qwen4-35B-A3B-GGUF) para despliegue alternativo.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-NVFP4 (este) | 56,8B totales | no disponible | Apache 2.0 | NVFP4 (compressed-tensors) | Cuantizado a 4 bits en expertos, 45,7 GB |
| ThinkingCap-Qwen4-35B-A3B (bf16) | 56,8B totales | no disponible | Apache 2.0 | bf16 safetensors | Referencia sin cuantizar, 113,7 GB |
| Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | Modelo base del que deriva el finetune |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al derivar de Qwen4 y de un finetune, hereda los sesgos del modelo base, no evaluados aquí.
- Riesgo de alucinación: no cuantificado en la información disponible; el modelo base es de razonamiento y puede generar contenido plausible pero incorrecto, especialmente en modo de bajo esfuerzo.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no se detallan en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4 y del finetune original antes de producción.
- Requisito de hardware: el formato NVFP4 está pensado para GPUs Blackwell; en hardware anterior puede no haber kernels optimizados y el rendimiento puede degradarse.
- La tabla n-gram (20,5 GB en FP8) es una parte considerable del checkpoint y debe tenerse en cuenta en el dimensionamiento de memoria.
- Los benchmarks publicados son del propio autor y con esfuerzo `low`; no hay validación independiente en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-NVFP4
- Modelo base (finetune): https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Ficheros GGUF del autor: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-GGUF
- Web de BottleCap AI: https://www.bottlecapai.com/
- Blog de NVIDIA sobre NVFP4: https://developer.nvidia.com/blog/introducing-nvfp4-for-efficient-and-accurate-low-precision-inference/
- Repositorio compressed-tensors: https://github.com/neuralmagic/compressed-tensors
