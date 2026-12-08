# en0002/Qwen4-35B-A3B-ja-clean-GGUF

## Resumen

Qwen4-35B-A3B-ja-clean-GGUF es una cuantización en formato GGUF del modelo base satost112/Qwen4-35B-A3B-ja-clean, publicada por el usuario en0002. El modelo subyacente pertenece a la familia Qwen4 de Alibaba, con una arquitectura de mezcla de expertos (MoE) que combina 35 mil millones de parámetros nominales con 3 mil millones activos por token, según indica el propio nombre del modelo. Esta versión concreta ha sido ajustada o limpiada específicamente para el idioma japonés, de ahí el sufijo "ja-clean".

La relevancia de esta publicación radica en que ofrece el modelo en cuantizaciones Q4_K_M y Q5_K_M listas para su uso con llama.cpp, lo que reduce significativamente los requisitos de memoria frente a los pesos originales en precisión completa. El repositorio tiene un tamaño total de 77,1 GB y, según los metadatos de safetensors del modelo base, los parámetros totales reales ascienden a 56.376.690.560, un dato que no coincide con la denominación "35B" del nombre y que conviene tener en cuenta al planificar el despliegue.

Se trata de un modelo conversacional orientado a generación de texto en japonés, con licencia Apache 2.0, lo que facilita su uso comercial. La información pública disponible es escasa: no se han publicado resultados de benchmarks ni detalles sobre el proceso de entrenamiento o ajuste en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, según etiqueta del autor |
| Parametros totales | 56.376.690.560 (dato real de safetensors); el nombre indica 35B |
| Parametros activos | 3B (según denominación A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M (38,2 GiB / 41,0 GB) y Q4_K_M (33,6 GiB / 36,1 GB) |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo emplea una arquitectura de mezcla de expertos (MoE), con un total nominal de 35 mil millones de parámetros y 3 mil millones activos por token. Sin embargo, los metadatos de safetensors del modelo base registran 56.376.690.560 parámetros totales, una discrepancia que el autor no aclara en la model card. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO.

El proceso documentado por el autor de esta publicación se limita a la cuantización del modelo base satost112/Qwen4-35B-A3B-ja-clean mediante llama.cpp, con verificación de funcionamiento en la versión b13032. No se describe ninguna innovación técnica adicional más allá de la propia cuantización.

## Capacidades

- Generación de texto conversacional en japonés, según la etiqueta "conversational" del repositorio.
- Razonamiento y generación de texto general, heredado de la familia Qwen4 (no verificado en la model card).
- Ejecución local mediante llama.cpp en formato GGUF.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Soporte de tool calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al japonés según los metadatos.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistentes conversacionales en japonés: el modelo puede gestionar diálogos multi-turno en japonés gracias a su ajuste específico para ese idioma, adecuado para aplicaciones de atención al cliente en mercados japoneses.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo con llama.cpp en hardware de gama alta sin necesidad de infraestructura en la nube.
- Prototipado rápido de aplicaciones NLP en japonés: al estar en formato GGUF y con licencia Apache 2.0, se puede integrar en pipelines de desarrollo sin costes de licencia.
- Investigación sobre modelos MoE: la relación entre parámetros totales y activos permite estudiar el comportamiento de arquitecturas de mezcla de expertos en tareas de generación de texto.
- Generación de contenido en japonés: redacción de textos, resúmenes y respuestas contextuales para productos dirigidos al mercado japonés.
- Evaluación comparativa de cuantizaciones: los dos niveles de cuantización publicados permiten medir el impacto de la compresión en la calidad de salida para un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para Q4_K_M: aproximadamente 36,1 GB de peso, más overhead de contexto y KV cache; se recomienda al menos 40-48 GB de VRAM.
- VRAM estimada para Q5_K_M: aproximadamente 41,0 GB de peso; se recomienda al menos 48 GB de VRAM.
- GPU recomendadas: A100 80 GB, H100, o configuraciones multi-GPU con RTX 4090 (24 GB cada una).
- No cabe en una única GPU de consumo como la RTX 4090; requiere al menos dos unidades o el uso de memoria del sistema con llama.cpp.
- Opciones de despliegue: llama.cpp (verificado en b13032), Ollama y otros frontends compatibles con GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-ja-clean-GGUF | 56,4B totales / 3B activos (según nombre) | no disponible | Apache 2.0 | GGUF | Hugging Face |
| Modelo base satost112/Qwen4-35B-A3B-ja-clean | no disponible | no disponible | Apache 2.0 | safetensors (presumible) | Hugging Face |
| Otros modelos Qwen4 de la familia | no disponible | no disponible | Apache 2.0 | varios | Hugging Face |

No se dispone de información suficiente para comparar con alternativas de la misma categoría en términos de rendimiento.

## Limitaciones y advertencias

- La discrepancia entre el nombre "35B" y los 56,4 mil millones de parámetros reales puede provocar errores en la planificación de recursos.
- El modelo está ajustado exclusivamente para japonés; su rendimiento en castellano u otros idiomas no está garantizado.
- No se han publicado benchmarks, por lo que no hay evidencia verificable de calidad.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por la ausencia de documentación sobre el entrenamiento.
- El repositorio no registra descargas ni interacciones, lo que sugiere que no ha sido validado por la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base original.
- El tamaño de los archivos (36-41 GB) limita su despliegue a hardware con suficiente memoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/en0002/Qwen4-35B-A3B-ja-clean-GGUF
- Modelo base: https://huggingface.co/satost112/Qwen4-35B-A3B-ja-clean
