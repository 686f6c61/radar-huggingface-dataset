# hletrd/Qwen4-35B-A3B-Uncensored-NVFP4

## Resumen

Qwen4-35B-A3B-Uncensored-NVFP4 es una cuantización en NVFP4 de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) multimodal de Alibaba (familia Qwen) redistribuido por el usuario hletrd en Hugging Face. El modelo original tiene aproximadamente 35.000 millones de parámetros totales con alrededor de 3.000 millones de parámetros activos por token, lo que permite una inferencia mucho más barata que un modelo denso del mismo tamaño.

Esta versión concreta aplica dos transformaciones sobre el modelo base: una cuantización FP4 realizada con NVIDIA ModelOpt (formato NVFP4) y un proceso de "abliteración" o "uncensoring" que elimina los mecanismos de rechazo del modelo, de modo que responde a peticiones que el modelo original declinaría. El resultado es un checkpoint en safetensors de 46,9 GB que se carga con la librería transformers y admite el pipeline image-text-to-text.

Su relevancia radica en que combina tres tendencias del ecosistema open source: la cuantización de baja precisión (FP4) para reducir requisitos de memoria, el formato multimodal image-text-to-text y la eliminación de filtros de seguridad, un patrón cada vez más habitual entre usuarios que necesitan modelos sin restricciones de contenido para investigación o aplicaciones de nicho. El acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, tipo qwen4_moe (transformer con capa de visión) |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado por el autor de la ficha) |
| Parametros activos | 3B (según nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 de NVIDIA, generada con ModelOpt); etiquetado también como 8-bit en los tags |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) dentro de un transformer, con expertos especializados que se activan de forma selectiva (3B parámetros activos de 35B totales) y un componente de visión que habilita la entrada de imágenes junto con texto, tal como indica el pipeline image-text-to-text. Los detalles concretos del preentrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

Sobre esa base, hletrd aplica dos modificaciones. Primera, una cuantización NVFP4 mediante NVIDIA ModelOpt, que reduce el peso a 4 bits por parámetro en algunos tensores clave y comprime el repositorio a 46,9 GB. Segunda, la abliteración ("uncensoring"), una técnica de edición de pesos (típicamente ortogonalización o proyección de las direcciones de rechazo) que suprime el comportamiento de negativa del modelo sin reentrenarlo. No se documentan innovaciones técnicas adicionales ni datos de entrenamiento específicos de esta versión en la información disponible.

## Capacidades

- Generación de texto en conversaciones multi-turno.
- Comprensión de imágenes (image-text-to-text): descripción, análisis visual y respuesta a preguntas sobre imágenes.
- Razonamiento y matemáticas (asumido por tratarse de la familia Qwen4, aunque no hay benchmarks en la información disponible).
- Generación de código (asumido por tratarse de la familia Qwen4).
- Soporte de tool calling / function calling (no confirmado en la información disponible).
- Capacidades de agente y razonamiento multi-paso (no confirmado en la información disponible).
- Multilingüe (idiomas no disponibles).
- Comportamiento "sin censura": responde a peticiones que el modelo base rechazaría, gracias a la abliteración.
- Inferencia eficiente gracias a la cuantización NVFP4 y a la activación selectiva de expertos.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo sirve como referencia de "modelo abliterado" para comparar el comportamiento de modelos con y sin filtros de rechazo en tareas de red-teaming y evaluación de alineación.
- Generación de contenido creativo sin restricciones: escritura de ficción con temáticas adultas o controvertidas donde el modelo base aplicaría negativas, gracias a la eliminación de los mecanismos de censura.
- Aplicaciones de nicho con datos sensibles legítimos: análisis médico, jurídico o de seguridad que el modelo base podría rechazar por precaución; aquí el modelo puede procesar el contenido sin bloqueos.
- Análisis de imágenes con comentario abierto: uso del pipeline image-text-to-text para describir escenas o ilustraciones con libertad de matiz, aprovechando el componente multimodal.
- Pipelines de agentes en local: el formato NVFP4 y la arquitectura MoE permiten desplegar el modelo en una o dos GPU con transformers y añadir capas propias de moderación si se requiere control.
- Evaluación comparativa de cuantizaciones: sirve como checkpoint de referencia para medir el impacto de NVFP4 frente a FP8, INT4 o BF16 en la familia Qwen4-35B-A3B.
- Prototipado de asistentes conversacionales multiescena: el contexto multimodal permite construir demos que alternan texto e imagen en entornos cerrados de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 46,9 GB en safetensors, por lo que la carga del modelo requiere aproximadamente 47 GB de VRAM o de memoria combinada; con KV-cache y contexto largo la demanda aumenta.
- GPU recomendadas: NVIDIA H100 (80 GB) o A100 (80 GB) para inferencia cómoda en una sola tarjeta; configuraciones multi-GPU (2x 48 GB, 2x 4090 con offload) también son viables.
- Cabe en GPU de consumo: no en una sola GPU de consumo (la VRAM necesaria de ~47 GB supera los 24 GB de una RTX 4090 o 32 GB de una RTX 5090), pero sí con dos o más GPUs de consumo mediante quantización adicional o paralelismo de tensor.
- Opciones de despliegue: transformers (librería declarada en el repositorio); NVFP4 se ejecuta de forma nativa en GPUs NVIDIA Blackwell (B200, RTX 50) y requiere soporte de ModelOpt/TensorRT-LLM o vLLM. No hay GGUF en el repositorio, por lo que llama.cpp y Ollama necesitarían conversión previa. TGI no tiene soporte confirmado de NVFP4 en la información disponible.
- Latencia y throughput estimados: no disponibles (no se publican medidas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Cuantizacion |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B / 3B activos | no disponible | Apache 2.0 | Abierto | BF16 y derivadas |
| Qwen4-35B-A3B-Uncensored-NVFP4 | 35B / 3B activos | no disponible | Apache 2.0 | Gated (requiere aceptar condiciones) | NVFP4 |
| Otros derivados abliterados de Qwen4 | no disponible | no disponible | Variable | Variable | Variable |

La principal diferencia frente al base es la cuantización NVFP4 (menor huella de memoria) y la eliminación de filtros de censura. No se dispone de datos de rendimiento comparados en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina los rechazos de seguridad, por lo que el modelo puede generar contenido dañino, ilegal o inapropiado; no es apto para producción orientada al público sin moderación externa.
- Riesgo de alucinación asumido para modelos de su tamaño y cuantización, agravado por la precisión FP4.
- La cuantización FP4 introduce degradación de calidad frente a BF16; no hay datos publicados del impacto en esta versión concreta.
- Los idiomas soportados no están documentados.
- Contexto máximo no disponible.
- Licencia Apache 2.0 permite uso comercial, pero el acceso al checkpoint está restringido y requiere aceptar condiciones en Hugging Face.
- El autor hletrd no es el desarrollador original; no hay garantías de soporte, mantenimiento ni auditoría de pesos.
- El recuento de parámetros no está verificado en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
