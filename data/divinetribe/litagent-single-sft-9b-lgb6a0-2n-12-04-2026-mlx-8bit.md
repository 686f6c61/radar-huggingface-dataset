# divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-8bit

## Resumen

LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-8bit es una conversión a formato MLX y cuantización de 8 bits del modelo `allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026`, publicado por el usuario `divinetribe`. Se trata de un modelo multimodal de tipo image-text-to-text basado en la arquitectura `Qwen3_5ForConditionalGeneration` (familia `qwen3_5`), con 9,7 mil millones de parámetros y una torre de visión que se mantiene intacta en la conversión. El objetivo de esta variante es permitir la inferencia local en Macs con Apple Silicon mediante `mlx-vlm` o LM Studio, reduciendo el peso a la mitad respecto a bf16 sin pérdida apreciable de calidad.

La cuantización es de 8 bits con tamaño de grupo 64, lo que produce un repositorio de 10,4 GB repartido en dos shards y 1260 tensores. El autor reporta pruebas en un MacBook Pro con chip M5 y 128 GB de memoria unificada, con velocidades de 58,5 tokens/s en texto y 58,3 tokens/s con imagen, y un pico de memoria de 11,4 GB. Es relevante ahora porque ofrece una vía práctica de ejecutar un modelo multimodal de casi 10B en hardware de consumo de Apple, algo que hasta hace poco requería GPUs dedicadas de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (qwen3_5), multimodal con torre de visión |
| Parametros totales | 9,7B (según model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits, group size 64 (MLX) |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base de allenai) |
| Formato de pesos | safetensors (MLX), 1260 tensores en 2 shards, 10,4 GB |

## Arquitectura y entrenamiento

El modelo es una conversión MLX del checkpoint `allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026`, que a su vez se basa en la arquitectura `Qwen3_5ForConditionalGeneration`. Esta arquitectura combina un decoder de lenguaje de tipo transformer con una torre de visión para tareas de image-text-to-text. La conversión se realizó con `mlx 0.32.5`, `mlx-vlm 0.8.4`, `mlx-lm 0.32.3.dev26+g3c5fda5c2`, `transformers 5.24.1` y `huggingface_hub 1.33.0`, manteniendo la torre de visión sin cuantizar de forma agresiva para preservar las capacidades multimodales.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. El sufijo "SFT" del nombre sugiere un ajuste supervisado (supervised fine-tuning), pero no se detallan los datos ni el procedimiento. La innovación técnica destacable de esta publicación concreta es la cuantización de 8 bits con group size 64, que según el autor es "near-lossless" y reduce el tamaño a la mitad respecto a bf16.

## Capacidades

- Generación de texto conversacional (pipeline `conversational`).
- Comprensión de imágenes y respuesta a preguntas sobre ellas (image-text-to-text).
- Razonamiento aritmético básico: el autor reporta que responde correctamente a "17 times 23" con "391".
- Descripción de imágenes: identifica formas, colores y texto en una imagen de prueba.
- Modo solo texto: funciona con `num_images=0` y sin argumento `image`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, audio): no disponible.

## Casos de uso

- Asistente local en Mac para preguntas sobre imágenes: un desarrollador puede cargar el modelo con `mlx-vlm` y consultar capturas de pantalla, diagramas o fotos sin enviar datos a la nube, aprovechando que la torre de visión se mantiene intacta.
- Automatización de documentación técnica: el modelo puede describir diagramas de arquitectura o capturas de interfaces para generar borradores de documentación, con 10,4 GB de peso que caben en un Mac de 24 GB.
- Prototipado de aplicaciones multimodales en Apple Silicon: sirve como base para experimentar con pipelines image-text-to-text en LM Studio (motor MLX) antes de escalar a producción.
- Verificación de cálculos sencillos en flujos de trabajo: el modelo resuelve operaciones aritméticas básicas como la multiplicación reportada, útil para asistentes de escritorio que validan cifras rápidas.
- Clasificación y descripción de imágenes en lotes pequeños: con 58,3 tokens/s en modo visión, es viable procesar decenas de imágenes en local para tareas de etiquetado o descripción.
- Evaluación comparativa de cuantizaciones: al existir una versión GGUF del mismo modelo base, este repo permite comparar calidad y velocidad entre MLX 8-bit y GGUF en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta pruebas cualitativas (una multiplicación y una descripción de imagen) y métricas de velocidad: 58,5 tokens/s en texto y 58,3 tokens/s con imagen en un MacBook Pro M5 de 128 GB, con pico de memoria de 11,4 GB.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el autor indica un mínimo de 24 GB de memoria unificada en Mac con Apple Silicon (M1 o superior); el pico medido en pruebas fue de 11,4 GB.
- GPU recomendadas: Apple Silicon M1 o posterior con 24 GB o más de memoria unificada; el autor probó en un M5 con 128 GB.
- ¿Cabe en GPU de consumo? Sí, en Macs Apple Silicon de 24 GB o más. Para Windows, Linux, Nvidia o AMD el autor remite a la build GGUF del mismo modelo.
- Opciones de despliegue: `mlx-vlm` (Python) y LM Studio con motor MLX en Mac; en otras plataformas, la versión GGUF.
- Latencia y throughput: 58,5 tokens/s (texto) y 58,3 tokens/s (con imagen) en M5 de 128 GB, decodificación greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/LitAgent-Single-SFT-9B-...-MLX-8bit | 9,7B | no disponible | MLX safetensors 8-bit | other | Hugging Face (174 descargas) |
| allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026 | 9,7B | no disponible | safetensors (bf16 presumiblemente) | other | Hugging Face (modelo base) |
| divinetribe/LitAgent-Single-SFT-9B-...-GGUF | 9,7B | no disponible | GGUF | other | Hugging Face (build para Windows/Linux/Nvidia/AMD) |

No se dispone de datos de rendimiento comparativo entre estas variantes ni de modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos del modelo base ni de la conversión.
- Riesgo de alucinación: no evaluado en la información disponible; las pruebas del autor son anecdóticas (una multiplicación y una descripción de imagen).
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados.
- Restricciones de licencia: la licencia es `other`, heredada del modelo base de allenai; no se detallan los términos, por lo que debe revisarse la licencia del modelo base antes de cualquier uso comercial.
- Caveat para producción: esta es una conversión comunitaria de cuantización, no un modelo oficial de allenai; el autor reporta una prueba de visión con un error menor (leyó "MX42" en lugar de "MLX 42"), lo que sugiere que la cuantización 8-bit puede introducir imprecisiones en OCR.
- El modelo está orientado exclusivamente a Apple Silicon con MLX; para otras plataformas debe usarse la build GGUF.
- El repositorio tiene 0 likes y 174 descargas, con validación limitada por parte de la comunidad.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-8bit
- Modelo base: https://huggingface.co/allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026
- Build GGUF: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Repositorio GitHub del autor: https://github.com/nicedreamzapp/claude-code-local
- Perfil GitHub del autor: https://github.com/nicedreamzapp
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
