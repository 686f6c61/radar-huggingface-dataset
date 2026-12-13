# divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-4bit

## Resumen

LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-4bit es una conversión cuantizada a 4 bits del modelo multimodal `allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026` de AI2 (Allen Institute for AI), publicada por el usuario divinetribe. El resultado es un modelo de imagen-texto-a-texto (image-text-to-text) pensado exclusivamente para ejecutarse en Apple Silicon mediante la librería MLX y mlx-vlm, manteniendo intacta la torre de visión del modelo original.

El modelo parte de la arquitectura Qwen3_5ForConditionalGeneration (familia qwen3_5), con aproximadamente 9.700 millones de parámetros según la model card y 9.409.813.744 parámetros reales contados en los safetensors. La cuantización 4-bit con group size 64 reduce el repositorio a 6,0 GB en dos shards, lo que permite su despliegue en Macs con 16 GB o más de memoria unificada.

Su relevancia actual es práctica: ofrece una vía para ejecutar localmente un modelo de 9B con capacidades de visión y razonamiento en hardware de consumo de Apple, sin depender de GPU dedicadas ni de servicios en la nube. Es una conversión de comunidad, no un modelo entrenado desde cero, y su licencia heredada es `other`, por lo que conviene revisar las condiciones del modelo base antes de usarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (`qwen3_5`), multimodal con torre de visión |
| Parámetros totales | 9.409.813.744 (≈9,7B según model card) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit, group size 64 (MLX) |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base de allenai) |
| Formato de pesos | safetensors (MLX), 1260 tensores en 2 shards, 6,0 GB |
| Modelo base | allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026 |
| Librería | mlx-vlm 0.8.4 (mlx 0.32.5, mlx-lm 0.32.3.dev26, transformers 5.24.1) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, un transformer multimodal de la familia Qwen 3.5 con una torre de visión que se ha conservado intacta durante la conversión a MLX. El modelo procesa entradas conjuntas de imagen y texto y genera texto, por lo que se clasifica como image-text-to-text. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO; la model card de esta conversión no detalla el proceso de entrenamiento del modelo original de allenai.

La innovación técnica de este repositorio es la propia conversión: se ha realizado con mlx 0.32.5, mlx-vlm 0.8.4, mlx-lm 0.32.3.dev26, transformers 5.24.1 y huggingface_hub 1.33.0, aplicando cuantización 4-bit con group size 64. El resultado son 1260 tensores distribuidos en dos shards que suman 6,0 GB, manteniendo la torre de visión funcional. No se documentan técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento aritmético básico: la model card verifica que responde correctamente a "17 × 23" con "391".
- Comprensión de imágenes: descripción de formas, colores y texto presente en una imagen (verificado con una imagen de prueba).
- Entrada multimodal imagen-texto-a-texto mediante mlx-vlm.
- Modo solo texto: funciona con `num_images=0` y sin argumento `image=`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; no se listan idiomas.
- Capacidades especiales (thinking mode, audio): no disponible.

## Casos de uso

- Asistente local de descripción de imágenes en Mac: cargar el modelo con mlx-vlm y pasar una imagen para obtener una descripción en lenguaje natural; adecuado porque conserva la torre de visión y cabe en 16 GB de memoria unificada.
- Automatización de tareas de accesibilidad: generar descripciones de imágenes para lectores de pantalla en flujos locales, sin enviar datos a la nube, gracias al despliegue en Apple Silicon.
- Procesamiento de documentos con capturas o figuras: extraer y describir contenido visual de capturas de pantalla o diagramas en un pipeline de Python con mlx-vlm.
- Prototipado rápido de aplicaciones multimodales: usar la API de `mlx_vlm.generate` para validar ideas de producto en un MacBook antes de invertir en infraestructura GPU.
- Pruebas de razonamiento aritmético y textual en local: el modelo resuelve operaciones sencillas y mantiene conversación, útil para demos y evaluación de calidad en entornos sin conexión.
- Integración en LM Studio sobre Mac: emplear el motor MLX de LM Studio para disponer del modelo en una interfaz de escritorio sin escribir código, según indica la model card.
- Evaluación comparativa de cuantizaciones: usar esta build 4-bit frente a la GGUF del mismo autor para medir calidad y velocidad en distintos entornos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo aporta métricas de velocidad y memoria medidas por el autor en un MacBook Pro M5 de 128 GB con decodificación greedy:

| Métrica | Valor |
|---|---|
| Velocidad (solo texto) | 102,5 tokens/s |
| Velocidad (con imagen) | 101,6 tokens/s |
| Memoria pico | 6,9 GB |
| Prueba aritmética (17 × 23) | correcta (391) |
| Prueba de visión (formas y texto) | correcta (descripción coherente) |

## Requisitos de hardware

- Memoria unificada: 16 GB o más en un Mac Apple Silicon (M1 o posterior), según la model card.
- Memoria pico medida: 6,9 GB durante la inferencia con imagen en un M5 de 128 GB.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4, M5); no está pensado para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en Macs de consumo con 16 GB o más de memoria unificada.
- Opciones de despliegue: mlx-vlm (Python) o LM Studio con motor MLX en Mac. Para Windows, Linux, NVIDIA o AMD, el autor remite a la build GGUF del mismo modelo.
- Latencia y throughput: 102,5 tokens/s en texto y 101,6 tokens/s con imagen, medidos en un M5 de 128 GB con decodificación greedy.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Plataforma |
|---|---|---|---|---|---|
| LitAgent-Single-SFT-9B MLX-4bit (este) | 9,4B | no disponible | 4-bit MLX | other | Apple Silicon |
| LitAgent-Single-SFT-9B (base, allenai) | ≈9,7B | no disponible | completa | other | multiplataforma |
| LitAgent-Single-SFT-9B GGUF (divinetribe) | ≈9,7B | no disponible | GGUF | other | Windows, Linux, NVIDIA, AMD |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de la misma categoría; la comparación se limita a parámetros, formato y plataforma.

## Limitaciones y advertencias

- Es una conversión de comunidad, no un modelo oficial de allenai; la calidad depende del proceso de cuantización 4-bit, que puede degradar ligeramente las respuestas frente al modelo completo.
- La licencia es `other` y se hereda del modelo base; es imprescindible revisar las condiciones de allenai/LitAgent-Single-SFT-9B antes de cualquier uso comercial.
- No se documentan idiomas soportados, por lo que no hay garantías de rendimiento multilingüe.
- No se dispone de información sobre longitud de contexto, sesgos conocidos ni tasas de alucinación.
- El despliegue está limitado a Apple Silicon con mlx-vlm o LM Studio; en otras plataformas hay que usar la build GGUF.
- Las métricas de velocidad y memoria proceden de un único equipo (M5 de 128 GB) y no son extrapolables a Macs con menos memoria.
- No se han publicado resultados de benchmarks estándar, por lo que la evaluación de capacidades se basa en dos pruebas puntuales del autor.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-4bit
- Modelo base en Hugging Face: https://huggingface.co/allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026
- Build GGUF del mismo autor: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Repositorio del autor en GitHub: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
