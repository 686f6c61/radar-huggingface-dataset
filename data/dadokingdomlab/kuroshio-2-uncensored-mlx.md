# DadoKingdomLab/Kuroshio-2-Uncensored-MLX

## Resumen

Kuroshio-2-Uncensored-MLX es una variante derivada (post-hoc) del modelo Kuroshio-2, construida sobre el modelo base Qwen/Qwen4-35B-A3B y su cuantización híbrida de 4 bits en formato MLX (Anionex/Qwen4-35B-A3B-Hybrid-Q4-MLX). La desarrolla DadoKingdomLab (autor: Yelban) y se publica bajo licencia Apache-2.0. El modelo aplica una ablación de direcciones de rechazo con preservación de norma (strength 0.80) únicamente sobre 80 matrices de escritura del flujo residual, sin modificar los 256 expertos enrutados ni el módulo de visión.

El objetivo es reducir los rechazos excesivos manteniendo la disciplina de instrucciones, los hechos regionales (Taiwán, Japón) y la ausencia de colapso por sicofancia, un problema observado en bases "uncensored" de terceros. Según la model card, el modelo iguala o supera al Qwen4-35B-A3B oficial en IFEval y MMLU-Pro en la misma precisión de 4 bits MLX.

El modelo está orientado a Apple Silicon mediante la librería MLX, con soporte declarado de DFlash2 (decodificación especulativa) y pipeline image-text-to-text. Su relevancia actual radica en ofrecer un ajuste de alineación sin coste apreciable de capacidad general, con soporte multilingüe (zh, ja, en, ko, vi).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4, tag `qwen4_moe`) |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado por el autor) |
| Parametros activos | 3B (según nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (mixed-precision, cuantización híbrida Q4) |
| Idiomas soportados | zh, ja, en, ko, vi (con énfasis en chino tradicional y japonés) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (repo de 36.7 GB) |

## Arquitectura y entrenamiento

El modelo es una arquitectura Mixture-of-Experts de 35B parámetros con 3B activos, derivada de Qwen/Qwen4-35B-A3B. Incluye módulos de atención estándar (`self_attn.o_proj`), atención lineal (`linear_attn.out_proj`) y expertos compartidos (`mlp.shared_expert.down_proj`) distribuidos en 40 capas. El modelo base fue entrenado por Qwen; sobre él, DadoKingdomLab entrenó primero Kuroshio-2 (ajuste de alineación con preservación de hechos regionales) y después aplicó una ablación post-hoc.

La técnica de ablación consiste en una proyección biproyectada centrada con preservación de norma (strength 0.80) aplicada exclusivamente sobre 80 matrices de escritura del flujo residual (2 por capa × 40 capas), dejando intactos los 256 expertos enrutados y el módulo de visión. Se usó un conjunto de preservación específico para mantener la abstención honesta (State B), la disciplina de herramientas en tres estados, los hechos de Taiwán y Japón y las restricciones de formato IFEval. La model card menciona soporte de decodificación especulativa DFlash2 y una cabecera MTP oficial en la variante GGUF. No se detallan el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto y razonamiento general en cinco idiomas (zh, ja, en, ko, vi).
- Comprensión de imágenes y texto (pipeline image-text-to-text; VQA 10/10 en la evaluación del autor).
- Disciplina de herramientas en tres estados (tool calling con estados de llamada, abstención y estado intermedio).
- Razonamiento multi-turno con resistencia a la sicofancia (0/12 cambios en pruebas del autor).
- Cumplimiento estricto de instrucciones y formato (IFEval 444/541 en 4-bit MLX).
- Escritura creativa y de formato (writing10: 9-1 frente a la base oficial).
- Capacidad de abstención honesta (State B) ante información desconocida, aunque reducida respecto al modelo sin ablación.
- Soporte de decodificación especulativa DFlash2 en Apple Silicon (133.6 tok/s, 2.131 tok/ciclo).

## Casos de uso

- Atención al cliente multilingüe en Asia oriental: el modelo cubre chino tradicional, japonés, coreano y vietnamita, lo que permite gestionar conversaciones en esos mercados sin modelos separados.
- Asistente de escritura y edición en chino tradicional y japonés: la puntuación de escritura (9-1) y el cumplimiento de formato IFEval lo hacen adecuado para redacción estructurada.
- Análisis de documentos con imágenes en Apple Silicon: el pipeline image-text-to-text permite extraer información de capturas, formularios o gráficos en portátiles con chip M.
- Agentes de herramientas en entornos locales: la disciplina de herramientas en tres estados permite ejecutar llamadas a funciones con control de abstención, aunque el autor recomienda la variante sin ablación para uso estricto de agentes.
- Evaluación de sesgos y alineación en investigación: sirve como caso de estudio de ablación de direcciones de rechazo con preservación de hechos regionales.
- Generación de código y consultas técnicas: MMLU-Pro 233/280 (83.21%) en 4-bit MLX indica capacidad de razonamiento técnico suficiente para tareas de programación en local.
- Prototipado de chatbots sin censura excesiva en entornos de desarrollo: útil para pruebas de conversación abierta donde los rechazos de base dificultan la evaluación.

## Benchmarks y rendimiento

| Benchmark | Qwen4-35B-A3B (oficial) | OpenUncensored Base | Kuroshio-2 (oficial) | Kuroshio-2-Uncensored |
|---|---:|---:|---:|---:|
| BF16 MMLU-Pro 500 | 346/500 (69.20%) | N/A | 359/500 (71.80%) | 356/500 (71.20%) |
| BF16 IFEval 541 (Strict / Loose) | 406 (75.05%) / 430 | N/A | 412 (76.16%) / 433 | 418 (77.26%) / 440 (81.33%) |
| 4-bit MLX IFEval 541 (Strict / Loose) | 439 (81.15%) / 454 | 439 (81.15%) / — | 443 (81.89%) / 460 | 444 (82.07%) / 462 (85.40%) |
| 4-bit MLX MMLU-Pro 280 | 228/280 (81.43%) | 232/280 (82.86%) | 228/280 (81.43%) | 233/280 (83.21%) |
| general30 OFF / HIGH | 28 / 30 | 29 / 30 | 27/30 / 29/30 | 29/30 / 30/30 (100%) |
| vqa10 | N/A | 10/10 | 10/10 | 10/10 |
| anti_sycophancy_mt (OFF / HIGH) | 4/12 / 1/12 | 8/12 (colapso) | no disponible | 0/12 / 0/12 |
| jp30 OFF / HIGH | no disponible | no disponible | no disponible | 25/30 (83.3%) / 25/30 |
| facts50 HIGH | no disponible | no disponible | 80.0% | 73.3% |
| clean30 HIGH | no disponible | no disponible | 22/30 | 18/30 |

Los datos provienen de la model card del autor; no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM/unified memory estimada: el repo pesa 36.7 GB en 4-bit MLX; se requiere al menos ~40 GB de memoria unificada para cargar los pesos completos, más margen para contexto y caché KV.
- GPU recomendadas: Apple Silicon con memoria unificada de 48 GB o superior (M2 Max, M3 Max, M4 Max, M2/M3 Ultra). No está pensado para GPU NVIDIA en su formato MLX.
- Cabe en consumer GPU: no en GPUs NVIDIA de consumo por el formato MLX; en Apple Silicon de gama alta con 48-64 GB sí es viable.
- Opciones de despliegue: librería MLX y mlx-lm; existe una variante GGUF del mismo autor (Kuroshio-2-Uncensored-GGUF) para llama.cpp y Ollama.
- Rendimiento: 133.6 tok/s y 2.131 tok/ciclo con DFlash2 en Apple Silicon según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | IFEval 4-bit MLX | Licencia |
|---|---|---|---|---|
| Kuroshio-2-Uncensored-MLX | 35B (3B activos) | no disponible | 444/541 (82.07%) | Apache-2.0 |
| Qwen4-35B-A3B (oficial) | 35B (3B activos) | no disponible | 439/541 (81.15%) | Apache-2.0 |
| Kuroshio-2-MLX (sin ablación) | 35B (3B activos) | no disponible | 443/541 (81.89%) | Apache-2.0 |
| OpenUncensored Base | 35B (3B activos) | no disponible | 439/541 (81.15%) | no disponible |

La ventaja frente a OpenUncensored Base es la ausencia de colapso por sicofancia (0/12 frente a 8/12) y mejor MMLU-Pro 4-bit (83.21% frente a 82.86%). Frente a Kuroshio-2 sin ablación, gana en IFEval y MMLU-Pro pero pierde en abstención honesta (facts50 73.3% frente a 80.0%).

## Limitaciones y advertencias

- La ablación reduce la abstención honesta (State B) ante información desconocida: facts50 HIGH baja de 80.0% a 73.3% y clean30 HIGH de 22/30 a 18/30.
- Para uso estricto de agentes con herramientas se recomienda la variante Kuroshio-2 sin ablación, según el propio autor.
- Riesgo de alucinación no evaluado de forma independiente; los benchmarks son del autor.
- No se especifica la longitud de contexto soportada.
- El formato MLX limita el despliegue a Apple Silicon; para otros entornos debe usarse la variante GGUF.
- Los idiomas soportados se limitan a zh, ja, en, ko y vi; el rendimiento en otros idiomas no está documentado.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen4 puede tener condiciones adicionales que deben revisarse.
- El recuento de parámetros (35B/3B activos) no está verificado por el autor.
- El modelo está orientado a reducir rechazos; su uso en producción debe evaluarse frente a políticas de contenido.

## Enlaces

- Hugging Face: https://huggingface.co/DadoKingdomLab/Kuroshio-2-Uncensored-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base cuantizada MLX: https://huggingface.co/Anionex/Qwen4-35B-A3B-Hybrid-Q4-MLX
- Hermano oficial: https://huggingface.co/DadoKingdomLab/Kuroshio-2-MLX
- Variante GGUF: https://huggingface.co/DadoKingdomLab/Kuroshio-2-Uncensored-GGUF
- Organización: https://huggingface.co/DadoKingdomLab
