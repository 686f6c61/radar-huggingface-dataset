# Lernex/Metis-1.7-Logos-Research-Preview-NVFP4

## Resumen

Metis-1.7 Logos Research Preview NVFP4 es una cuantización en NVFP4 del modelo Metis-1.7 Logos Research Preview, desarrollado por Lernex. Se trata de un modelo de generación de texto con arquitectura híbrida que combina mezcla de expertos (MoE) y capas Mamba, diseñado específicamente para tareas de razonamiento. La versión NVFP4 reduce el peso de los pesos de 24,59 GB en BF16 a 8,65 GB, lo que permite ejecutar el modelo en una GPU de 12 GB de VRAM manteniendo el 98,9% del rendimiento medio en siete tareas respecto a la versión BF16.

El modelo cuenta con 7.647.570.944 parámetros totales según los datos reales de los safetensors, y declara una ventana de contexto nominal de 1.048.576 tokens. Sin embargo, la propia model card advierte de un bug de entrenamiento en las capas CSA de la atención que limita la coherencia real a unos 4.096 tokens: más allá de esa longitud, el modelo pierde el hilo de lo dicho anteriormente. Es, por tanto, una versión de investigación ("Research Preview") no apta para producción con contextos largos.

La relevancia actual del modelo radica en su empaquetado para despliegue eficiente: incluye soporte para Dromos, vLLM, SGLang y Transformers, y mantiene una memoria n-gram de 11,56 GB que se aloja fuera de la GPU (en RAM o SSD). La licencia es Apache 2.0, lo que facilita su uso comercial, aunque las limitaciones técnicas del preview deben tenerse muy en cuenta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: mezcla de expertos (MoE) con capas Mamba |
| Parámetros totales | 7.647.570.944 |
| Parámetros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens nominales; coherencia real ~4.096 tokens por bug en capas CSA |
| Tipos de cuantización | NVFP4 (8,65 GB); existen versiones BF16 (24,59 GB) y FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (custom_code) |

## Arquitectura y entrenamiento

La arquitectura es híbrida: combina capas de mezcla de expertos (MoE) con capas Mamba, una elección que busca eficiencia en el procesamiento secuencial frente a los transformers densos tradicionales. El modelo base es Lernex/Metis-1.7-Logos-Research-Preview, y esta variante es una cuantización NVFP4 del mismo, orientada a reducir el consumo de memoria. La model card menciona capas CSA (probablemente un mecanismo de atención con compresión o selección de contexto) que sufrieron un bug de entrenamiento: no pueden atender más allá de ~4.096 tokens, lo que explica la discrepancia entre la ventana nominal y la coherencia efectiva.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card tampoco detalla innovaciones como decodificación especulativa o atención lineal más allá de la mención a Mamba y CSA. La cuantización NVFP4 conserva el 98,9% del rendimiento medio en siete tareas respecto a BF16, y la memoria n-gram de 11,56 GB se mantiene sin cambios, alojada fuera de la GPU.

## Capacidades

- Generación de texto y razonamiento: el modelo está etiquetado como "reasoning" y orientado a tareas de razonamiento multi-paso.
- Mezcla de expertos: arquitectura MoE que activa solo una parte de los parámetros por token (número de parámetros activos no disponible).
- Capas Mamba: procesamiento secuencial eficiente para secuencias, aunque limitado por el bug de contexto.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente; la etiqueta "reasoning" sugiere capacidades en esta línea, pero sin datos concretos.
- Capacidades multilingües: no disponible.
- Capacidades especiales: memoria n-gram de 11,56 GB externa a la GPU; modo de pensamiento (thinking) no confirmado; visión y audio no disponibles.
- Despliegue: compatible con Dromos, vLLM, SGLang y Transformers.

## Casos de uso

- Razonamiento de corta longitud: el modelo puede resolver problemas de lógica o matemáticas cuya cadena de pensamiento no supere los ~4.096 tokens, aprovechando su arquitectura MoE+Mamba para un throughput eficiente en una GPU de 12 GB.
- Despliegue en hardware de gama media: gracias a los 8,65 GB de pesos NVFP4, cabe en GPUs consumer de 12 GB (por ejemplo, RTX 3060 12 GB, RTX 4070), lo que permite prototipado local de aplicaciones de razonamiento sin infraestructura de datacenter.
- Investigación en arquitecturas híbridas: útil para estudiar el comportamiento de modelos MoE+Mamba y el impacto de la cuantización NVFP4 en el rendimiento, comparando con las versiones BF16 y FP8.
- Generación de texto conversacional de turnos cortos: para chatbots o asistentes donde cada interacción se mantiene por debajo del límite de coherencia de 4.096 tokens, el modelo puede generar respuestas contextualizadas.
- Integración en pipelines con vLLM o SGLang: para servir el modelo en entornos de inferencia de alto rendimiento, aprovechando el soporte nativo y la memoria n-gram externa en RAM o SSD.
- Evaluación comparativa de cuantizaciones: como referencia para medir la pérdida de calidad del NVFP4 frente a BF16 (98,9% de retención en siete tareas) en cargas de razonamiento.

## Benchmarks y rendimiento

La model card reporta que la versión NVFP4 conserva el 98,9% del promedio de siete tareas de la versión BF16, pero no se detallan los nombres de las tareas ni los valores absolutos en la información disponible.

| Métrica | Valor |
|---|---|
| Retención media vs BF16 (7 tareas) | 98,9% |
| Tamaño de pesos BF16 | 24,59 GB |
| Tamaño de pesos NVFP4 | 8,65 GB |
| Memoria n-gram | 11,56 GB (fuera de GPU) |

No se han publicado resultados de benchmarks detallados (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 8,65 GB de pesos NVFP4, más overhead de activaciones y caché; cabe en GPUs de 12 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090, A100, H100 (estas últimas para mayor throughput y margen de memoria).
- Cabe en GPU consumer: sí, en modelos con 12 GB o más de VRAM.
- Memoria adicional: 11,56 GB de memoria n-gram que debe residir en RAM o SSD, no en la GPU.
- Opciones de despliegue: Dromos, vLLM, SGLang, Transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Metis-1.7 Logos Research Preview NVFP4 | 7,65 B | 1.048.576 nominales; ~4.096 efectivos | Apache 2.0 | Hugging Face |
| Metis-1.7 Logos Research Preview (BF16) | 7,65 B | 1.048.576 nominales; ~4.096 efectivos | Apache 2.0 | Hugging Face |
| Metis-1.7 Logos Research Preview (FP8) | 7,65 B | 1.048.576 nominales; ~4.096 efectivos | Apache 2.0 | Hugging Face |

No se dispone de información sobre modelos comparables de otros desarrolladores en la documentación proporcionada.

## Limitaciones y advertencias

- Bug de contexto: las capas CSA de la atención no pueden ver más allá de ~4.096 tokens, por lo que el modelo pierde coherencia en prompts, conversaciones o cadenas de pensamiento que superen esa longitud. La ventana nominal de 1.048.576 tokens no es utilizable en la práctica.
- Estado de investigación: es un "Research Preview", no una versión estable para producción.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; como todo modelo generativo, existe riesgo, agravado por la pérdida de contexto.
- Limitaciones de idioma: no se especifican los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las limitaciones técnicas del preview desaconsejan su uso en producción sin validación.
- Memoria n-gram externa: requiere 11,56 GB adicionales en RAM o SSD, lo que debe planificarse en el despliegue.
- Sin datos de benchmarks detallados ni de parámetros activos, lo que dificulta la evaluación comparativa.

## Enlaces

- Hugging Face: https://huggingface.co/Lernex/Metis-1.7-Logos-Research-Preview-NVFP4
- Modelo base BF16: https://huggingface.co/Lernex/Metis-1.7-Logos-Research-Preview
- Versión FP8: https://huggingface.co/Lernex/Metis-1.7-Logos-Research-Preview-FP8
- Versión Base: https://huggingface.co/Lernex/Metis-1.7-Logos-Base
- Colección Metis-1.7: https://huggingface.co/collections/Lernex/metis-17-logos-research-preview-6b09f7f008e24bb8c284fb80
- Informe técnico: https://huggingface.co/Lernex/Metis-1.7-Logos-Research-Preview/blob/main/Metis-1.7-technical-report.pdf
- Repositorio Dromos: https://github.com/lernex/dromos
- Web de Lernex: https://lernex.com
- X (Twitter): https://x.com/Lernex_ai
