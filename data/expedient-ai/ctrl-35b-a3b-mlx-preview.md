# expedient-ai/CTRL-35B-A3B-MLX-Preview

## Resumen

CTRL-35B-A3B es un modelo de lenguaje y visión de tipo mezcla de expertos (MoE) desarrollado por expedient-ai, derivado mediante post-entrenamiento de Qwen4-35B-A3B. Su especialidad es responder preguntas sobre historia documentada a partir del registro fechado, es decir, está orientado a tareas de conocimiento histórico con trazabilidad temporal. Cuenta con 35B parámetros nominales (55.964.571.376 parámetros reales según los safetensors) y 3B parámetros activos por token, lo que permite un coste de inferencia muy inferior al de un modelo denso de su tamaño.

La versión aquí descrita es la variante MLX cuantizada en 4 bits mixtos, pensada para ejecutarse en Apple Silicon. El modelo base completo está en BF16 y esta build concreta es una preview de la época 1 (epoch 1), conservada como referencia; la versión de lanzamiento se publicará por separado. Emplea una arquitectura `qwen4_moe` con atención estándar y atención lineal, y declara una ventana de contexto de 1M tokens, lo que la sitúa en la categoría de contexto largo.

La relevancia de esta ficha radica en que documenta una build MLX de un modelo MoE multimodal con contexto de un millón de tokens, un formato poco común en el ecosistema Apple Silicon, y en que advierte de que la arquitectura Qwen4 MoE aún no está en una versión estable de mlx-lm. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se han publicado resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (mezcla de expertos, transformer con atención y atención lineal) |
| Parametros totales | 55.964.571.376 (nominal 35B; ~56B reales) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1M tokens (declarado en la model card) |
| Tipos de cuantizacion | 4-bit affine (expertos enrutados y tabla n-gram de 20B) y 8-bit affine (atención, atención lineal, experto compartido, router, embeddings y cabeza de salida), grupo 64; torre de visión en BF16; media de 4,79 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería MLX); existen variantes GGUF, MLX 8-bit y NPU Q4_0 en repositorios separados |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos basada en la arquitectura Qwen4-35B-A3B, con 35B parámetros nominales y 3B activos por token. Combina capas de atención con capas de atención lineal, e incorpora un experto compartido junto a expertos enrutados y un router. Un elemento singular es la presencia de una tabla n-gram de 20B parámetros (denominada "engram" en la model card), que en esta build MLX se cuantiza a 4 bits junto con los expertos enrutados. La torre de visión se mantiene en BF16, lo que confirma su naturaleza image-text-to-text.

El post-entrenamiento se realizó sobre Qwen4-35B-A3B para especializarlo en preguntas sobre historia documentada a partir del registro fechado. La model card cita como fuentes de datos Arete y Propaganda_Eval, de Nous Research, y menciona que los resultados, datos y método completos están en la model card del modelo base. No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO. Esta build concreta es la época 1 de una preview y se convirtió con el pull request ml-explore/mlx-lm#2141, que añade el soporte de `qwen4_moe` a mlx-lm.

## Capacidades

- Generación de texto y razonamiento: la validación reportada muestra que el modelo inicia correctamente un desarrollo por propiedad distributiva al preguntarle por 17 × 23.
- Comprensión de imágenes: pipeline image-text-to-text, con torre de visión en BF16.
- Conocimiento histórico documentado: especialización declarada en preguntas sobre historia a partir del registro fechado.
- Contexto largo: ventana declarada de 1M tokens, adecuada para documentos extensos y conversaciones multi-turno prolongadas.
- Mezcla de expertos con 3B parámetros activos: inferencia más barata que un denso equivalente.
- Modo thinking: la model card indica parámetros de muestreo distintos con thinking activado (1.0 / 0.95 / 20) y desactivado (0.7 / 0.8 / 20), lo que implica soporte de etiquetas think.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Audio: no disponible.

## Casos de uso

- Consulta de archivo histórico: el modelo puede responder preguntas sobre hechos documentados y fechados, apoyándose en su especialización en el registro histórico y en su contexto de 1M tokens para ingerir cronologías y fuentes completas en una sola pasada.
- Análisis de documentos extensos en Apple Silicon: gracias a la cuantización 4-bit mixta y a los 3B parámetros activos, es viable procesar corpus largos en un Mac con memoria unificada suficiente, sin depender de GPU dedicada.
- Asistente de investigación con imágenes: al ser image-text-to-text, puede recibir facsímiles, mapas o fotografías de documentos y combinarlos con texto en la misma consulta.
- Prototipado local de asistentes conversacionales de contexto largo: la ventana de 1M tokens permite mantener historiales de conversación muy extensos sin truncamiento, útil para demos y pruebas de concepto en escritorio.
- Verificación de afirmaciones históricas: el modelo puede contrastar una afirmación con un conjunto de fuentes fechadas incluidas en el contexto, señalando discrepancias temporales.
- Evaluación de sesgo y propaganda: dado que se entrenó con Propaganda_Eval, puede emplearse para experimentos de detección de encuadres propagandísticos en textos históricos.
- Despliegue en pipelines de conversión de formato: al existir variantes GGUF, MLX 8-bit y NPU Q4_0, sirve como banco de pruebas para comparar calidades de cuantización antes de elegir un formato de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única validación reportada es cualitativa: con MLX 0.32.5 y mlx-lm del pull request #2141 sobre backend CPU en Linux, el modelo generó texto correcto en una prueba de 48 tokens con un pico de memoria de 33,7 GB. La velocidad en Apple Silicon y la precisión en contexto largo aún no se han medido para esta build.

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 33,6 GB y la prueba reportada alcanzó un pico de 33,7 GB de memoria; se necesita al menos esa cantidad de memoria unificada o VRAM.
- GPU recomendadas: no disponible para GPU dedicadas; esta build está orientada a Apple Silicon mediante MLX.
- ¿Cabe en GPU de consumo? No hay datos para GPU de consumo; en Apple Silicon requiere equipos con memoria unificada de 36 GB o más (por ejemplo, configuraciones de 48 GB o 64 GB para dejar margen al contexto).
- Opciones de despliegue: mlx-lm (requiere el pull request #2141 o una versión posterior que incluya `qwen4_moe`); para otros entornos existen las variantes GGUF (llama.cpp) y NPU Q4_0 del mismo modelo.
- Latencia y throughput: no disponibles; la model card indica explícitamente que la velocidad en Apple Silicon está por medir.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CTRL-35B-A3B (esta build MLX 4-bit) | ~56B reales (35B nominales) | 3B | 1M | Apache-2.0 | Hugging Face, preview época 1 |
| Qwen4-35B-A3B (modelo base) | 35B nominales | 3B | no disponible | Apache-2.0 (heredada) | Hugging Face |
| CTRL-35B-A3B BF16 | ~56B reales | 3B | 1M | Apache-2.0 | Hugging Face |
| CTRL-35B-A3B GGUF | ~56B reales | 3B | 1M | Apache-2.0 | Hugging Face (BF16 a 1-bit) |

No se dispone de datos de rendimiento comparado con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es una preview de la época 1: puede contener defectos de entrenamiento corregidos en la versión de lanzamiento, que se publicará por separado.
- La arquitectura `qwen4_moe` no está en una versión estable de mlx-lm; hasta que se fusione el pull request #2141, es necesario instalar desde esa rama.
- La velocidad en Apple Silicon y la precisión en contexto largo no se han medido; no hay garantías de rendimiento en producción.
- No se han publicado benchmarks, por lo que no es posible comparar su calidad de forma objetiva.
- El modelo está especializado en historia documentada; su comportamiento fuera de ese dominio no está caracterizado.
- Riesgo de alucinación: no se documentan medidas de mitigación específicas en la información disponible.
- Sesgos conocidos: no disponibles; el uso de Propaganda_Eval sugiere un foco en encuadres ideológicos, pero no se detallan resultados.
- Idiomas soportados: no disponibles, lo que impide confirmar cobertura multilingüe.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de los datos de terceros (Arete, Propaganda_Eval) citados en los agradecimientos.
- El repositorio registra 0 descargas y 0 likes, sin comunidad de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX-Preview
- Modelo base (BF16): https://huggingface.co/expedient-ai/CTRL-35B-A3B-Preview
- Variante GGUF: https://huggingface.co/expedient-ai/CTRL-35B-A3B-GGUF-Preview
- Variante MLX 8-bit: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX-8bit-Preview
- Variante NPU Q4_0: https://huggingface.co/expedient-ai/CTRL-35B-A3B-NPU-Preview
- Colección CTRL: https://huggingface.co/expedient-ai
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pull request de mlx-lm con soporte qwen4_moe: https://github.com/ml-explore/mlx-lm/pull/2141
