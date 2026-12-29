# BrianReborn/Qwen4-35B-A3B-SC117-abliterated-v3.5-NVFP4

## Resumen

Qwen4-35B-A3B-SC117-abliterated-v3.5-NVFP4 es una conversión a formato NVFP4 de un fine-tune "abliterated" del modelo Qwen4-35B-A3B de Unsloth, publicada por el usuario BrianReborn. La nomenclatura "35B-A3B" indica una arquitectura Mixture of Experts (MoE) con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token, aunque el autor no detalla la arquitectura en la model card. El modelo deriva de la GGUF dinámica de Unsloth (Unsloth Dynamic v3.5) y del checkpoint abliterated de SC117.

El propósito de la "abliteration" es eliminar o reducir los mecanismos de rechazo (safety/alignment) del modelo base mediante la modificación de pesos, de ahí que se etiquete como "abliterated". La versión NVFP4 es un formato cuantizado de precisión baja (4 bits en punto flotante con escala de bloque), orientado a la inferencia en GPUs con soporte nativo de NVFP4 (arquitecturas NVIDIA Blackwell).

Es relevante ahora porque combina tres tendencias actuales: cuantización NVFP4 de última generación, modelos MoE eficientes de 35B totales y variantes sin alineamiento de seguridad. No obstante, **el propio autor advierte que la subida está en curso y que el repositorio no contiene todavía el checkpoint completo**, por lo que no es utilizable en producción en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), inferida por la nomenclatura "35B-A3B" |
| Parametros totales | 35.000 millones (aproximado, segun nomenclatura) |
| Parametros activos | 3.000 millones (aproximado, segun nomenclatura) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, float4 con escala de bloque) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con cuantizacion NVFP4 |

## Arquitectura y entrenamiento

El modelo base declarado es `unsloth/Qwen4-35B-A3B-GGUF` (revisión `61e125a455b30ec3f2c024c3dc241c12587fad19`), una variante de la familia Qwen4 de 35B con arquitectura MoE y 3B activos. La model card no ofrece detalles sobre la arquitectura de atención, número de expertos, capa de enrutamiento ni sobre el dataset de preentrenamiento o post-entrenamiento (RLHF/DPO). El creador de la variante "abliterated" es SC117, cuyo repositorio de referencia es `SC117/Qwen4-35B-A3B-abliterated-UD-GGUF`. La etiqueta "UD" corresponde a "Unsloth Dynamic", un esquema de cuantización GGUF selectiva que asigna menor precisión a las capas menos sensibles.

La transformación "abliterated" consiste en identificar las direcciones en el espacio de activaciones asociadas a comportamientos de rechazo y proyectarlas fuera de los pesos y activaciones, reduciendo la tendencia del modelo a negarse a responder a instrucciones sensibles. El proceso no conlleva un entrenamiento adicional con datos; es una edición de pesos. La conversión final a NVFP4 no introduce entrenamiento, solo cuantización numérica de los pesos.

## Capacidades

- Generación de texto y razonamiento en una familia de modelos MoE, heredadas del base.
- Capacidad de razonamiento multi-paso inferida por la familia Qwen, aunque no confirmada en la card.
- Tool calling / function calling: no documentado en la card.
- Modo thinking / etiquetas think: no documentado en la card.
- Multilingüismo: no documentado.
- Reducción de mecanismos de rechazo por la edición "abliterated".
- Capacidades de visión o audio: no documentado.
- No hay confirmación de comportamiento específico para agentes o uso de herramientas.

## Casos de uso

- Experimentación con cuantización NVFP4: evaluación de la calidad y latencia de la conversión en GPUs Blackwell para comparar con la versión GGUF original.
- Investigación sobre "abliteration": estudio del efecto de la proyección de direcciones de rechazo sobre la calidad general y el comportamiento del modelo.
- Investigación de seguridad y red-team: análisis de cómo el modelo se comporta sin alineamiento, siempre que se cumplan restricciones éticas y legales.
- Prototipado de asistentes conversacionales con el modelo base MoE 35B-A3B en entornos de desarrollo con cadena de herramientas abiertas.
- Evaluación comparativa de técnicas de cuantización (NVFP4 vs GGUF Q4_K_M, Q5_K_M, Q8_0) para guiar decisiones de despliegue.
- Base para fine-tuning posterior (LoRA/QLoRA) en dominios específicos, siempre que la conversión NVFP4 sea compatible con la librería objetivo.
- No se recomienda su uso en producción mientras la subida no esté completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: para un MoE de 35B totales y 3B activos en NVFP4, la memoria de pesos ronda los 18-22 GB, más overhead de KV cache y activaciones. No es una cifra confirmada por el autor.
- GPU recomendadas: GPUs NVIDIA con soporte nativo NVFP4 (serie Blackwell, B200/GB200, RTX 50). En GPUs anteriores (Ampere, Ada), NVFP4 requiere emulación y puede no estar soportado.
- Cabe en consumer GPU: posible en RTX 4090 (24 GB) solo si el soporte NVFP4 está disponible en la librería y hay margen para el contexto; no confirmado. En RTX 50 con ≥24 GB es más viable.
- Opciones de despliegue: no documentadas. La librería declarada es safetensors, por lo que vLLM, TensorRT-LLM, SGLang o llama.cpp (si soportan NVFP4) son candidatos razonables. Ninguno confirmado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-SC117-abliterated-v3.5-NVFP4 | 35B totales / 3B activos (aprox.) | No disponible | Apache 2.0 | Subida incompleta |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos (aprox.) | No disponible | No especificada | Disponible (GGUF) |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos (aprox.) | No disponible | No especificada | Disponible (GGUF) |

## Limitaciones y advertencias

- Subida incompleta: el autor advierte que la conversión no ha terminado y que el repositorio no contiene todavía el checkpoint completo. No debe usarse en producción.
- La variante "abliterated" ha sido editada para reducir mecanismos de seguridad; puede emitir contenido sensible o inapropiado y debe manejarse con medidas de mitigación adicionales.
- No hay información sobre sesgos, idioma, datos de entrenamiento ni evaluación de calidad tras la cuantización NVFP4.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento del modelo sin alineamiento puede incumplir políticas de uso de plataformas.
- Riesgo de alucinación no evaluado.
- Sin documentación de contexto ni de compatibilidad de despliegue; la integración con vLLM, Ollama o llama.cpp debe validarse experimentalmente.
- El formato NVFP4 puede no ser compatible con herramientas y kernels actuales, lo que limita su portabilidad.
- Repositorio con 0 descargas y 0 likes en el momento de la redacción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BrianReborn/Qwen4-35B-A3B-SC117-abliterated-v3.5-NVFP4
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Variante abliterated de referencia: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
