# alonewolf001/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-UD-GGUF es una variante de baja tasa de rechazo (abliterated, también etiquetada como uncensored) del modelo Qwen4-35B-A3B, distribuida en formato GGUF por el usuario alonewolf001. El modelo base cuantizado del que deriva es unsloth/Qwen4-35B-A3B-GGUF, y esta versión se obtiene mediante modificación precisa de un subconjunto de pesos (tensor transplant) con el objetivo de reducir los rechazos sin destruir la capacidad original, manteniendo tamaños de fichero idénticos a los tiers equivalentes de Unsloth.

El nombre indica una arquitectura de mezcla de expertos (MoE) de 35B de parámetros totales con 3B activos, orientada a razonamiento y contexto largo, y con capacidad image-text-to-text según el pipeline declarado. La distribución se organiza en 12 tiers de cuantización dinámica, además de una LoRA P3, y la recomendación del autor es empezar por UD-Q4_K_M. Su interés radica en que permite ejecutar localmente un MoE grande con cuantización dinámica y comportamiento menos restrictivo, útil para red-teaming y evaluación de seguridad.

El repositorio tiene un tamaño de 338,8 GB, coherente con la suma de los 12 tiers GGUF. La licencia declarada es apache-2.0. Los datos de parámetros, contexto exacto y benchmarks no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, según las etiquetas del repositorio; detalles internos no disponibles |
| Parametros totales | 35B (según la denominación del modelo; recuento no verificado) |
| Parametros activos | 3B (según la denominación del modelo; recuento no verificado) |
| Longitud de contexto | Etiquetado como "long-context"; valor numérico no disponible |
| Tipos de cuantizacion | GGUF dinámico (UD) en 12 tiers; tier recomendado: UD-Q4_K_M; también LoRA P3 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (librería gguf, pensado para llama.cpp) |

## Arquitectura y entrenamiento

La información disponible indica que se trata de un modelo MoE de la familia Qwen4, con 35B de parámetros totales y 3B activos según su denominación, y capacidad image-text-to-text según el pipeline declarado. El proceso de abliteration consiste en modificar de forma selectiva un subconjunto de pesos para reducir los rechazos, conservando el mayor rendimiento posible del modelo original. Los ficheros resultantes tienen exactamente el mismo tamaño que los tiers equivalentes de Unsloth, lo que sugiere que la modificación se aplica sobre la misma estructura de cuantización dinámica.

No se dispone de datos sobre número de tokens de entrenamiento, composición del corpus, ni sobre si hubo RLHF, DPO u otras etapas de alineamiento. Tampoco se detallan innovaciones técnicas concretas como decodificación especulativa o atención lineal. El modelo deriva de unsloth/Qwen4-35B-A3B-GGUF, que a su vez es una cuantización del modelo Qwen4-35B-A3B.

## Capacidades

- Generación de texto con soporte de razonamiento (etiqueta "reasoning").
- Procesamiento de contexto largo (etiqueta "long-context"; longitud exacta no disponible).
- Capacidad multimodal image-text-to-text según el pipeline declarado.
- Comportamiento de baja tasa de rechazo (abliterated/uncensored), orientado a red-teaming y evaluación de seguridad.
- Compatibilidad con llama.cpp para inferencia local en CPU y GPU.
- Cuantización dinámica (UD) con 12 tiers para ajustar calidad y tamaño.
- Soporte de idiomas inglés y chino.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad confirmada, más allá de la etiqueta "reasoning".

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo está pensado explícitamente para este propósito; su tasa de rechazo reducida permite explorar respuestas que los modelos alineados bloquean, útil en auditorías de seguridad y pruebas de robustez.
- Investigación sobre alineamiento y abliteration: permite comparar el comportamiento y la capacidad residual frente al modelo base alineado, midiendo el coste de eliminar los rechazos.
- Inferencia local en equipos de consumo: al ser GGUF con tiers dinámicos, se puede ejecutar en llama.cpp en CPU o GPU doméstica eligiendo el tier adecuado a la VRAM disponible.
- Procesamiento de documentos extensos: la etiqueta de contexto largo permite tareas de resumen y extracción sobre documentos largos, aunque el valor exacto de contexto no se ha publicado.
- Despliegue bilingüe inglés/chino: útil para aplicaciones o análisis en esos dos idiomas.
- Tareas multimodal image-text-to-text: según el pipeline declarado, puede emplearse en pipelines de descripción o comprensión de imágenes, aunque faltan detalles de rendimiento.
- Experimentación con cuantización dinámica: los 12 tiers permiten estudiar el compromiso entre tamaño, memoria y calidad en un MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con cifras exactas; depende del tier GGUF elegido, con el recomendado UD-Q4_K_M y los 12 tiers dinámicos disponibles.
- GPU recomendadas: no disponible en la información proporcionada.
- Capacidad en GPU de consumo: no confirmado; el formato GGUF con tiers dinámicos está orientado a inferencia local, pero no hay datos de VRAM por tier.
- Opciones de despliegue: llama.cpp (etiqueta "llama-cpp"); el resto de motores (vLLM, Ollama, TGI) no están confirmados en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-UD-GGUF (este) | 35B totales / 3B activos | No disponible | No disponible | apache-2.0 | GGUF, 12 tiers |
| unsloth/Qwen4-35B-A3B-GGUF (base cuantizado) | No disponible | No disponible | No disponible | No disponible | GGUF |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF (variante citada en la model card) | No disponible | No disponible | No disponible | No disponible | GGUF |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa numérica con alternativas.

## Limitaciones y advertencias

- La abliteración reduce los mecanismos de rechazo, lo que implica que el modelo puede generar contenido sensible o inapropiado; está orientado a red-teaming y no a producción sin filtros adicionales.
- La modificación de pesos (tensor transplant) puede degradar capacidades en mayor o menor medida que el modelo alineado original; no hay benchmarks que cuantifiquen esa degradación.
- Riesgo de alucinación: no evaluado ni documentado en la información disponible.
- Idiomas limitados a inglés y chino; el soporte de castellano no está confirmado.
- Longitud exacta de contexto no publicada, lo que dificulta planificar despliegues que dependan de ventanas grandes.
- Recuento de parámetros no verificado según la propia plataforma; no debe inferirse el tamaño de pesos ni la VRAM a partir de la denominación.
- Uso comercial: la licencia apache-2.0 lo permite, pero el comportamiento sin filtros de seguridad puede suponer riesgos de cumplimiento en aplicaciones orientadas al público.

## Enlaces

- Modelo: https://huggingface.co/alonewolf001/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Variante SC117 citada en la model card: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Versión GSQ: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Versión Strata: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Versión Basalt: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Versión Swift: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
