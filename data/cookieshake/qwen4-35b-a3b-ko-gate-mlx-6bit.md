# cookieshake/Qwen4-35B-A3B-KO-Gate-mlx-6bit

## Resumen

Qwen4-35B-A3B-KO-Gate-mlx-6bit es una conversión al formato MLX (Apple Silicon) en cuantización de 6 bits del modelo pbomaster/Qwen4-35B-A3B-KO-Gate, que a su vez es un ajuste del modelo Qwen4 de arquitectura MoE orientado al idioma coreano. El modelo lo publica el usuario cookieshake como artefacto derivado, con licencia Apache 2.0 heredada del modelo base. Su propósito es permitir la ejecución local en hardware Apple (chips M-series) de un modelo de gran tamaño mediante cuantización de 6 bits con grupo de 64, manteniendo calidad de generación en coreano.

La arquitectura es un transformer de mezcla de expertos (MoE) con 55.518.000.128 parámetros totales según los pesos safetensors, de los cuales el nombre del modelo indica 3B activos por token (nomenclatura A3B). El repositorio ocupa 45,2 GB, coherente con la cuantización de 6 bits sobre un modelo de ~55B parámetros. La etiqueta de tipo de modelo es qwen4_moe y requiere mlx-lm en su rama main (con soporte qwen4_exp) para cargarse, ya que el tipo no está registrado en las versiones publicadas de mlx-lm.

Es relevante para desarrolladores que quieran desplegar un MoE grande en Mac con memoria unificada alta (el autor lo verificó en un M1 Max de 64 GB) y que necesiten generación en coreano. No obstante, la información pública es muy escasa: no hay benchmarks, no hay detalles de entrenamiento del modelo base y no hay documentación sobre el ajuste KO-Gate más allá de la model card de conversión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo qwen4_moe, remapeado a qwen4_exp en mlx-lm) |
| Parámetros totales | 55.518.000.128 |
| Parámetros activos | 3B (según nomenclatura A3B del nombre; no confirmado en model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 6 bits, group size 64 (MLX) |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería mlx |
| Tamaño del repositorio | 45,2 GB |
| Modelo base | pbomaster/Qwen4-35B-A3B-KO-Gate |
| Fecha de publicación | 2026-12-07 |

## Arquitectura y entrenamiento

El modelo es una conversión de pesos, no un entrenamiento nuevo: se ha aplicado `mlx_lm.convert -q --q-bits 6 --q-group-size 64` sobre el checkpoint pbomaster/Qwen4-35B-A3B-KO-Gate usando la rama main de mlx-lm. La arquitectura subyacente es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con 55.518 millones de parámetros totales y, según el nombre del modelo, 3 mil millones activos por token. El tipo de modelo declarado, qwen4_moe, no está registrado en las versiones publicadas de mlx-lm, por lo que la carga requiere remapear el tipo a qwen4_exp mediante `MODEL_REMAPPING`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el ajuste KO-Gate empleó RLHF, DPO u otras técnicas de alineación. Tampoco hay detalles sobre innovaciones técnicas específicas (atención lineal, decodificación especulativa, etc.) más allá de lo que implica la familia Qwen4. La cuantización de 6 bits con grupo de 64 es la única transformación documentada en esta ficha.

## Capacidades

- Generación de texto en coreano, verificada por el autor en un M1 Max de 64 GB.
- Razonamiento y generación de código: capacidades heredadas del modelo base Qwen4, no documentadas explícitamente en esta conversión.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al coreano según la etiqueta de idioma; no se documentan otros idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.
- Ejecución local en Apple Silicon mediante MLX.

## Casos de uso

- Generación de texto en coreano en local: el modelo permite producir contenido en coreano directamente en un Mac con memoria unificada suficiente (verificado en M1 Max de 64 GB), sin depender de servicios en la nube.
- Prototipado de aplicaciones NLP en coreano: desarrolladores que necesiten iterar rápidamente sobre un modelo de gran tamaño en su estación de trabajo Apple pueden cargarlo con mlx-lm y probar prompts sin coste de API.
- Investigación sobre cuantización: el artefacto sirve para estudiar el impacto de la cuantización de 6 bits con grupo de 64 en un MoE de ~55B parámetros, comparando con el modelo base sin cuantizar.
- Evaluación de MoE en hardware de consumo: permite medir latencia y uso de memoria de un MoE grande en chips M-series, útil para decidir arquitecturas de despliegue.
- Traducción y adaptación de contenido al coreano: aunque no se documenta explícitamente la capacidad de traducción, el ajuste orientado a coreano puede emplearse para tareas de reescritura y adaptación lingüística, con validación humana.
- Docencia y experimentación con MLX: como ejemplo práctico de conversión y carga de modelos MoE con tipos no registrados en mlx-lm, útil en cursos y talleres sobre inferencia local en Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 45,2 GB en cuantización de 6 bits; se necesita memoria unificada suficiente para cargar los pesos más el overhead de inferencia (el autor lo verificó en un M1 Max de 64 GB).
- GPU recomendadas: chips Apple M-series con memoria unificada alta (M1 Max 64 GB verificado; se recomienda M2/M3/M4 Max o Ultra con 64 GB o más).
- ¿Cabe en GPU de consumo? En GPUs NVIDIA de consumo (RTX 4090 con 24 GB) no cabe en 6 bits; requeriría cuantizaciones más agresivas no publicadas en este repositorio. En Apple Silicon de gama alta sí es viable.
- Opciones de despliegue: mlx-lm (rama main, con remapeo de qwen4_moe a qwen4_exp). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta conversión.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| cookieshake/Qwen4-35B-A3B-KO-Gate-mlx-6bit | 55,5B totales (3B activos según nombre) | no disponible | Apache 2.0 | MLX safetensors 6 bits | Hugging Face |
| pbomaster/Qwen4-35B-A3B-KO-Gate | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Qwen4 (familia original) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no es posible.

## Limitaciones y advertencias

- Solo se documenta soporte para coreano; el rendimiento en otros idiomas no está verificado.
- No hay benchmarks publicados: se desconoce la degradación de calidad introducida por la cuantización de 6 bits frente al modelo base.
- El tipo de modelo qwen4_moe no está registrado en mlx-lm publicado; la carga requiere la rama main y un remapeo manual, lo que añade fragilidad en producción.
- El modelo base es un ajuste de terceros (pbomaster) sobre Qwen4; no hay documentación sobre sus datos de entrenamiento ni sobre posibles sesgos introducidos por el ajuste KO-Gate.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en esta ficha.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base original de Qwen4 antes de un uso comercial.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta: es un artefacto reciente y poco validado por la comunidad.
- No se documentan restricciones de contexto ni longitud máxima de secuencia.

## Enlaces

- https://huggingface.co/cookieshake/Qwen4-35B-A3B-KO-Gate-mlx-6bit
- https://huggingface.co/pbomaster/Qwen4-35B-A3B-KO-Gate
