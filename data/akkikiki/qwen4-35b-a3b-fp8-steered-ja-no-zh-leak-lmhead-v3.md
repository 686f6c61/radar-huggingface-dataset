# akkikiki/Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v3

## Resumen

Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v3 es una edición de pesos sin entrenamiento (training-free weight editing) del modelo Qwen/Qwen4-35B-A3B-FP8, publicada por el usuario akkikiki en Hugging Face. El objetivo concreto del autor es corregir un fallo documentado del modelo base: cuando Qwen4-35B-A3B-FP8 responde en japonés, tiende a mezclar caracteres y vocabulario chinos dentro de la frase (fugas zh→ja). Según la model card, en el modelo base el 37,2 % de las respuestas en japonés contienen caracteres Han que no existen en japonés (fuera de JIS X 0213) y el 57,8 % contienen algún chino según un juez LLM.

La intervención consiste en una edición quirúrgica de la capa de salida (`lm_head`) y de una capa de atención tardía, sin fine-tuning ni LoRA. El modelo mantiene la arquitectura, los pesos y el comportamiento del base salvo en esa dirección concreta, y se carga y ejecuta exactamente igual que el original. La relevancia es doble: por un lado, demuestra que técnicas de steering sobre pesos pueden corregir sesgos lingüísticos específicos con coste computacional nulo en inferencia; por otro, ofrece una variante FP8 lista para producción que preserva el rendimiento en chino e inglés.

El modelo está pensado para desarrolladores que despliegan Qwen4-35B-A3B en entornos con usuarios japoneses y necesitan respuestas limpias en japonés sin renunciar a las capacidades multilingües del base. La versión v3 es la tercera iteración del autor y la que mejores resultados reporta en las métricas de fuga de chino, a costa de una ligera pérdida de precisión factual (86,5 % frente a 88,0 % del base en BF16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | no disponible (el nombre indica A3B, ~3B activos, pero no se confirma en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (pesos publicados en FP8); el autor referencia también una variante BF16 |
| Idiomas soportados | ja, zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B-FP8 (revisión `4d35041f`), un transformer con mezcla de expertos (MoE) y capacidades multimodales de imagen-texto. Sobre esa base no se realiza ningún entrenamiento: la modificación es una edición de pesos aplicada a la capa de salida `lm_head` y a una capa de atención tardía, diseñada para suprimir la probabilidad de tokens chinos cuando el contexto de generación es japonés, sin alterar la distribución en contextos chinos o ingleses.

El autor reporta métricas de control que respaldan la selectividad de la edición: el cambio de NLL (negative log-likelihood) en respuestas inglesas de referencia es +0.000 respecto al modelo sin editar, y en japonés limpio es +0.019 (ligeramente peor que v2, que lograba -0.004). Es decir, la edición no degrada la perplejidad en inglés y apenas toca la del japonés correcto. No se documentan en la información disponible ni el número de tokens de entrenamiento (no aplica, al no haber entrenamiento) ni la composición del dataset original del modelo base.

## Capacidades

- Generación de texto y razonamiento en japonés, chino e inglés, con modo de pensamiento (thinking) controlable mediante etiquetas think.
- Respuestas en japonés sin fugas de chino: la métrica principal baja del 57,8 % (base FP8) al 9,9 % (v3 FP8) según juez LLM.
- Preservación del chino: el 97,5 % de los prompts en chino se responden en chino en v3 FP8 (frente al 97,5 % del base), y la precisión en chino intencionado sube al 75,9 %.
- Capacidades multimodales de imagen-texto heredadas del base (pipeline image-text-to-text).
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Razonamiento multi-paso y agentes: el modo thinking está presente; no se detallan capacidades de agente en la model card.
- Multilingüismo limitado a ja, zh, en según los tags; el autor mide también aparición de coreano y español/portugués como fugas no deseadas en respuestas japonesas.

## Casos de uso

- Atención al cliente en japonés: el modelo evita mezclar caracteres chinos en respuestas a usuarios japoneses, un fallo que en el base aparece en más de la mitad de las respuestas y que resulta especialmente visible en soporte de marca.
- Generación de contenido editorial en japonés: redacción de artículos, fichas de producto o newsletters donde la presencia de términos chinos (说法, 现在的, 特别) rompería la calidad percibida; v3 reduce la tasa de respuestas con chino al 9,9 %.
- Traducción y localización ja↔zh↔en: al mantener el rendimiento en chino (97,5 % de respuestas en chino correctas) y no degradar el inglés (ΔNLL +0.000), sirve para pipelines de localización multilingüe sin necesidad de dos modelos separados.
- Asistentes conversacionales multi-turno para el mercado japonés: el modelo conserva el modo thinking y la capacidad de generar respuestas largas (1.024 tokens nuevos en la evaluación), adecuado para diálogos con contexto amplio.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, puede extraer y resumir información de capturas, formularios o PDFs escaneados en japonés sin contaminación de chino en la salida.
- Evaluación y benchmarking interno de modelos: sirve como referencia de hasta dónde llega el steering sobre pesos frente a un SFT con LoRA (el baseline SFT logra 2,0 % de fuga pero hunde la precisión factual al 39,5 % y produce un 15 % de respuestas degeneradas).
- Despliegue en producción con FP8: al publicarse en FP8, reduce el coste de memoria frente a BF16 manteniendo las métricas de fuga (9,9 % frente a 9,2 % en BF16), lo que facilita servir el modelo en infraestructura con VRAM limitada.

## Benchmarks y rendimiento

Resultados reportados por el autor con el mismo harness (temperatura 0,8, top_p 0,95, 1.024 tokens nuevos, thinking effort low, semillas 7 y 8):

| Metrica | Qwen4-35B-A3B-FP8 (base) | v3 FP8 | v3 BF16 | SFT-only baseline (LoRA, FP8) |
|---|---|---|---|---|
| Respuestas japonesas con algún chino (juez LLM), ↓ | 57,8 % | 9,9 % | 9,2 % | 2,0 % |
| Respuestas japonesas con caracteres chinos no-JIS, ↓ | 37,2 % | 0,5 % | 1,1 % | 2,0 % |
| Solo chino con caracteres compartidos (sin no-JIS), ↓ | 21,1 % | 9,3 % | 8,1 % | 0,0 % |
| Precisión factual en 100 preguntas, ↑ | 84,5 % | 84,0 % | 86,5 % | 39,5 % (70,5 % sin thinking) |
| Prompts en chino respondidos en chino, ↑ | 97,5 % / 99,4 % | 97,5 % / 98,8 % | 100,0 % / 100,0 % | — / 98,8 % |
| Chino intencionado correcto, ↑ | 72,2 % | 75,9 % | 75,9 % | 57,4 % |
| Cambio de NLL en inglés, ↓ | — | +0.000 | +0.000 | +0.39 |
| Cambio de NLL en japonés limpio, ↓ | — | +0.019 | +0.021 | — |
| Etiquetas think cerradas / terminadas en 1.024 tokens / degeneradas | 91,5 % / 87,5 % / 0,0 % | 91,0 % / 85,0 % / 1,0 % | 92,5 % / 85,5 % / 1,0 % | 49,5 % / 84,5 % / 15 % |

En prompts held-out (no usados para construir la edición):

| Metrica | Base FP8 | v3 FP8 | v3 BF16 |
|---|---|---|---|
| Preguntas de entidades japonesas held-out (50×2), ↓ | 54,1 % | 11,5 % | 11,6 % |
| Tareas generales en japonés held-out (50×2), ↓ | 83,0 % | 22,9 % | 21,6 % |
| Prompts en inglés con "answer in Japanese" (80×2), ↓ | 74,8 % | 19,1 % | 19,1 % |

Fugas de otros idiomas en respuestas japonesas (BF16, semillas 7 y 8, tope 10.240 tokens): inglés 46,0 % en v3 frente a 56,3 % en el base; coreano 3,0 % frente a 2,5 %; español/portugués no disponible en el fragmento proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: con 56.823.261.843 parámetros en FP8, el peso de los pesos ronda los 57 GB, por lo que se necesita al menos una GPU de 80 GB (A100 80GB, H100 80GB) para cargar el modelo completo sin offloading.
- El repo ocupa 60,2 GB, coherente con pesos FP8 más metadatos.
- En GPUs de consumo (RTX 4090 24 GB, RTX 5090 32 GB) no cabe en FP8 sin cuantización adicional o offloading a CPU/VRAM; sería necesario un GGUF de menor precisión (no publicado en la información disponible).
- Opciones de despliegue: transformers (librería declarada), endpoints_compatible según tags. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información proporcionada, aunque al ser un modelo transformers estándar debería ser compatible con vLLM y TGI; verificar antes de producción.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Fuga de chino en japonés (FP8) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8 (base) | 56,8B totales | no disponible | 57,8 % | apache-2.0 | Hugging Face |
| Este modelo (v3 FP8) | 56,8B totales | no disponible | 9,9 % | apache-2.0 | Hugging Face |
| SFT-only baseline (LoRA, FP8) | no disponible | no disponible | 2,0 % | no disponible | referencia en la model card |
| v2 FP8 (iteración previa del autor) | 56,8B totales | no disponible | 27,3 % | apache-2.0 | Hugging Face |

El baseline SFT logra menor fuga (2,0 %) pero sacrifica precisión factual (39,5 % frente a 84,0 %) y genera un 15 % de respuestas degeneradas, por lo que no es una alternativa práctica en producción. La comparación con otros modelos de la misma categoría (por ejemplo, variantes Qwen de otros tamaños o modelos japoneses específicos) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La edición no elimina por completo la fuga de chino: v3 FP8 aún muestra chino en el 9,9 % de las respuestas japonesas y en el 22,9 % de las tareas generales held-out.
- Ligera pérdida de precisión factual en BF16 (86,5 % frente a 88,0 % del base) y en FP8 (84,0 % frente a 84,5 %); en FP8 la precisión factual baja respecto al BF16 editado.
- El cambio de NLL en japonés limpio es positivo (+0.019 en FP8, +0.021 en BF16), lo que indica una mínima degradación de la perplejidad en japonés correcto.
- Aparición de otras lenguas no deseadas en respuestas japonesas: inglés en el 46,0 % de los casos, coreano en el 3,0 %.
- El modelo solo declara soporte de ja, zh, en; no se garantiza comportamiento en otros idiomas.
- Riesgo de alucinación inherente al modelo base, no evaluado específicamente en la model card.
- Sesgos del modelo base no documentados en la información disponible.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B-FP8.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; es un artefacto de investigación sin validación comunitaria.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas reportadas son específicas del problema de fuga lingüística.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Versión BF16 equivalente: https://huggingface.co/akkikiki/Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v3
- Versión v2 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v2
- Versión v2 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v2
- Versión v1 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v1
- Versión v1 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v1
- README en japonés: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v3/blob/main/README_ja.md
