# hletrd/gemma-4-26B-A4B-it-Uncensored-NVFP4

## Resumen

`hletrd/gemma-4-26B-A4B-it-Uncensored-NVFP4` es una variante cuantizada a NVFP4 (FP4 de 4 bits con escalado de bloque) y con las salvaguardas eliminadas mediante abliteration del modelo multimodal `google/gemma-4-26B-A4B-it` de Google. Mantiene la arquitectura MoE del original, con 26 000 millones de parámetros totales y 4 000 millones activos por token (de ahí la denominación "A4B"), y conserva su condición de modelo image-text-to-text capaz de procesar imágenes y texto de entrada.

El modelo está pensado para despliegues en hardware Blackwell o en entornos con soporte de `compressed-tensors` y `modelopt`, donde la cuantización FP4 permite reducir el tamaño del repositorio a 18,8 GB y acelerar la inferencia. El ajuste "uncensored/abliterated" elimina la direccionalidad de rechazo del modelo base, lo que cambia las respuestas en temas sensibles pero no garantiza ni la corrección factual ni la seguridad del contenido generado.

Es relevante ahora porque combina tres elementos poco habituales en un único checkpoint: un MoE multimodal grande y eficiente en activaciones, una cuantización de 4 bits nativa para GPUs de nueva generación y una licencia Apache-2.0 que facilita el uso comercial, aunque el acceso al repositorio está restringido y requiere aceptar las condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text); modelo base google/gemma-4-26B-A4B-it |
| Parametros totales | 26B (según nombre del modelo y agrupador A4B); recuento sin verificar |
| Parametros activos | 4B (según nombre A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 de 4 bits con escalado de bloque, vía compressed-tensors/modelopt); también etiquetado como 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repository 18.8 GB), librería transformers |
| Pipeline | image-text-to-text |
| Modo de acceso | Restringido (gated) |
| Referencia | arxiv:2607.02770 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `google/gemma-4-26B-A4B-it`: un transformer multimodal con mezcla de expertos (MoE), 26B de parámetros totales y 4B activos por token, capaz de aceptar entradas de imagen y texto y generar texto. El nombre y las etiquetas del repositorio indican una variante de la familia Gemma 4, pero no se proporcionan detalles sobre número de capas,ratio de atención, configuración de expertos, ni ventana de contexto máxima.

No hay información sobre la composición del dataset de entrenamiento (tokens, proporción de texto/código/multimodal), ni sobre si se aplicaron RLHF, DPO u otros métodos de alineación. El ajuste del modelo se caracteriza por dos transformaciones respecto al base: una abliteration para eliminar el comportamiento de rechazo (uncensored/abliterated, según tags) y una cuantización NVFP4 mediante `compressed-tensors` y `modelopt`. No se documentan detalles técnicos del proceso de abliteration ni del calibrado de cuantización.

## Capacidades

- Generación de texto en el pipeline `image-text-to-text` (entrada multimodal).
- Procesamiento de imágenes junto con texto (descripción, razonamiento sobre imágenes, preguntas visuales).
- Generación de código y razonamiento de propósito general, heredados del base Gemma 4.
- Soporte de conversación multi-turno (tag `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible`).
- Comportamiento abliterated: reduce el rechazo en peticiones que el base rechazaría.
- No hay evidencia en la información disponible de soporte de tool calling, function calling, agentes, modo thinking, audio o capacidades multilingües específicas.

## Casos de uso

- Procesamiento de documentos escaneados: usar el pipeline image-text-to-text para extraer texto, estructurar campos y resumir contenido de facturas, formularios o informes en un solo paso multimodal.
- Asistente de análisis de imágenes en producción: clasificar, describir o responder preguntas sobre capturas, gráficos o fotografías en aplicaciones de atención al usuario, aprovechando la eficiencia de activación de 4B por token.
- Investigación de seguridad y red-teaming: evaluar el impacto de la abliteration comparando respuestas con el base gemma-4-26B-A4B-it en tareas sensibles y medir tasas de rechazo y alucinación.
- Desarrollo de chatbots sin filtros para dominios creativos: escritura de ficción, guiones o juego de rol donde los usuarios esperan respuestas menos restrictivas, desplegando con vLLM o SGLang con soporte de FP4.
- Prototipado de asistentes visuales en entornos Blackwell: evaluar la ganancia de throughput y reducción de memoria de NVFP4 frente a cuantizaciones 8-bit o BF16 en el mismo MoE.
- Generación de código con contexto visual: interpretar diagramas, esquemas de arquitectura o capturas de errores y producir código o correcciones en un flujo de desarrollo asistido.
- Inferencia en clústeres de GPUs de nueva generación: servir el modelo en endpoints compatibles (por ejemplo, vLLM con compressed-tensors) para reducir el coste por token gracias a los 4B activos y los pesos de 4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 18,8 GB en formato NVFP4, por lo que cargar los pesos requiere aproximadamente 20 GB de VRAM, más overhead de KV cache y buffers de activación; el tamaño exacto depende de la longitud de contexto, que no está disponible.
- No cabe en GPUs consumer convencionales de 16 GB (RTX 4090 24 GB podría cargar los pesos, pero el margen para KV cache con contexto largo es muy ajustado).
- GPUs recomendadas: NVIDIA Blackwell (B200, GB200) para ejecución nativa FP4; también H100/H200 o A100 80 GB con kernels compatibles, aunque NVFP4 está optimizado para Blackwell.
- Opciones de despliegue: transformers con `compressed-tensors`/`modelopt`; vLLM o SGLang si soportan NVFP4 en la versión desplegada; llama.cpp/Ollama no son compatibles de forma nativa con NVFP4.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerá de la GPU, el runtime y el contexto.
- Advertencia: el acceso al repositorio es restringido (gated), por lo que hay que aceptar condiciones en Hugging Face antes de descargar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hletrd/gemma-4-26B-A4B-it-Uncensored-NVFP4 | 26B totales / 4B activos | no disponible | Apache-2.0 | Hugging Face, gated | Cuantización NVFP4 y abliteration |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos | no disponible | Licencia Gemma (según modelo base) | Hugging Face | Base alineado y sin cuantización FP4 |
| Otras variantes GGUF de gemma-4-26B-A4B | 26B totales / 4B activos | no disponible | Según autor | Hugging Face | Cuantización para consumer GPU con llama.cpp |

No se han proporcionado resultados de benchmarks ni modelos comparables adicionales en la información disponible; la tabla se limita a lo deducible del modelo base y las etiquetas del repositorio.

## Limitaciones y advertencias

- La abliteration elimina salvaguardas: el modelo puede generar contenido sensible, ilegal o dañino que el base rechazaría. No hay garantía de cumplimiento normativo en producción.
- Riesgo de alucinación inherente a los modelos generativos, mayor tras la abliteration si se compromete la calidad de las respuestas.
- La cuantización a FP4 puede degradar la precisión frente a BF16, especialmente en tareas de código, mates y razonamiento multimodal; no hay benchmarks que cuantifiquen el impacto.
- La longitud de contexto no está disponible, lo que impide dimensionar la KV cache y evaluar tareas de contexto largo.
- No se documentan idiomas soportados ni calidad multilingüe.
- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face y puede haber restricciones de redistribución.
- Aunque la licencia declarada es Apache-2.0, el modelo deriva de `google/gemma-4-26B-A4B-it`, por lo que deben revisarse los términos del base y cualquier obligación adicional aplicable.
- Requiere runtime con soporte de `compressed-tensors`/`modelopt` y, preferiblemente, GPU Blackwell; en hardware anterior el soporte NVFP4 puede estar limitado o ser emulado con penalización de rendimiento.
- Los parámetros "26B" y "A4B" proceden del nombre del modelo y no de un recuento verificado en el repo (18,8 GB).

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Paper referenciado: arxiv:2607.02770 (https://arxiv.org/abs/2607.02770)
