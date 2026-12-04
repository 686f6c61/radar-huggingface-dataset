# mlx-community/Qwen4-35B-A3B-oQ3e-mtp

## Resumen

Qwen4-35B-A3B-oQ3e-mtp es una cuantización de precisión mixta en formato MLX del modelo Qwen/Qwen4-35B-A3B, un modelo de lenguaje y visión de tipo mixtura de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. El checkpoint original combina 35.000 millones de parámetros en el backbone lingüístico con solo 3.000 millones activados por token, a los que se suman un módulo de embedding n-gram de 20.480 millones de parámetros y una cabeza de predicción multi-token (MTP) de 859 millones. La versión aquí descrita, publicada por la comunidad mlx-community, aplica la cuantización oQ3e de oMLX (v0.8.5) para reducir el peso en disco a 28,7 GiB con un promedio efectivo de 4,344 bits por peso.

El modelo resuelve el problema de desplegar un MoE multimodal de gran tamaño en hardware Apple Silicon mediante cuantización selectiva por capas y una tabla n-gram que puede residir parcialmente en SSD. Es relevante porque mantiene el pipeline image-text-to-text completo (encoder visual incluido) y la cabeza MTP para decodificación especulativa, algo poco habitual en checkpoints cuantizados de 3 bits. La arquitectura del modelo base combina Gated DeltaNet con Qwen Sparse Attention (QSA) y flujos residuales con compuerta (Gated Residual streams).

La licencia Apache 2.0 del modelo fuente se conserva, lo que facilita su uso comercial. El checkpoint requiere Trust Remote Code porque el tokenizador y el renderizado de chat ejecutan código Python incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (Gated DeltaNet + Qwen Sparse Attention + Gated Residual streams) con encoder visual y cabeza MTP |
| Parametros totales | 56.823.261.843 (35.038B backbone + 20.480B n-gram + 0.447B vision + 0.859B MTP) |
| Parametros activos | 3B (backbone lingüístico MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ3e mixta: affine 3/4/5/6/8 bits (grupo 64 y 128), BF16 para escalas, sesgos y tensores residuales; n-gram a 4 bits (grupo 32); media efectiva 3,808 bits/peso en backbone y 4,344 bits/peso en el checkpoint completo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería mlx |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una mixtura de expertos con 35.000 millones de parámetros totales y 3.000 millones activos por token. Su diseño incorpora Gated DeltaNet (una variante de atención lineal con decaimiento) combinada con Qwen Sparse Attention (QSA), además de flujos residuales con compuerta. El checkpoint incluye un encoder visual de 447 millones de parámetros, lo que habilita la modalidad image-text-to-text, y una cabeza de predicción multi-token (MTP) de 859 millones que permite decodificación especulativa. El módulo n-gram de 20.480 millones actúa como tabla de embedding de gran capacidad.

La cuantización oQ3e asigna bits por sensibilidad medida de cada capa y redondea cada grupo con una matriz de importancia (1024 muestras x 512 tokens) y un reajuste ponderado por mínimos cuadrados de escala y sesgo. La tabla n-gram se cuantiza con su propia política a no menos de 4 bits, fuera del presupuesto de bits de los pesos residentes. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento en el backbone lingüístico MoE de 35B/3B activos.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al encoder visual de 447M.
- Decodificación especulativa mediante la cabeza MTP de 859M parámetros.
- Recuperación n-gram a gran escala a través del módulo de embedding de 20.480M, con opción de offload a SSD.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en Apple Silicon: el checkpoint MLX permite ejecutar un MoE multimodal de 35B en Macs con memoria unificada suficiente, usando el modo SSD N-gram Offload para reducir el peso residente a 16,8 GiB.
- Asistentes multimodales en escritorio: el encoder visual integrado permite responder preguntas sobre imágenes y documentos escaneados sin salir del equipo local.
- Generación aumentada por recuperación con n-gramas: la tabla de 20.480M puede servir como memoria de recuperación léxica para tareas de autocompletado o sugerencia de siguiente token en dominios específicos.
- Prototipado de investigación en decodificación especulativa: la cabeza MTP incluida permite experimentar con verificación especulativa y medir ganancias de throughput frente a decodificación autoregresiva estándar.
- Evaluación de cuantización de precisión mixta: útil para estudiar el impacto de asignar 3, 4, 5, 6 y 8 bits por capa en la calidad de un MoE multimodal.
- Inferencia de bajo consumo en portátiles: con 28,7 GiB en disco y 16,8 GiB residentes en modo offload, encaja en equipos con 24-32 GB de memoria unificada para tareas de chat y análisis de imágenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 30,9 GB (28,7 GiB) con la tabla n-gram en memoria; 18,1 GB (16,8 GiB) con SSD N-gram Offload activado. La caché KV y los buffers de ejecución se suman a estas cifras.
- GPU recomendadas: hardware Apple Silicon con memoria unificada (la librería es MLX, no CUDA). No se especifican modelos concretos de chip en la información disponible.
- Cabe en GPU de consumo: sí, en equipos Apple con 32 GB o más de memoria unificada en modo por defecto, o con 24 GB en modo SSD N-gram Offload.
- Opciones de despliegue: oMLX (v0.8.5 o superior), con ajuste SSD N-gram Offload. Requiere Trust Remote Code activado por el tokenizador y el chat template.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ3e-mtp (este) | 56,8B (35B backbone) | 3B | no disponible | Apache 2.0 | safetensors MLX 3-8 bits | Incluye vision, n-gram y MTP |
| Qwen/Qwen4-35B-A3B (base) | 35B backbone | 3B | no disponible | Apache 2.0 | safetensors BF16 | Sin cuantizar, mayor huella |
| Alternativas MLX de la comunidad | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de información sobre otros checkpoints cuantizados comparables ni de resultados de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Requiere Trust Remote Code: el tokenizador y el renderizado de chat ejecutan código Python del repositorio, lo que implica riesgos de seguridad si no se audita.
- Cuantización agresiva: el backbone usa mayoritariamente 3 bits (56,7% de los pesos lógicos), lo que puede degradar la calidad frente al modelo BF16 original, especialmente en tareas de razonamiento complejo.
- Dependencia de MLX: no es desplegable en CUDA ni en GPUs NVIDIA; solo funciona en hardware Apple Silicon.
- La tabla n-gram de 12,8 GB domina el peso en disco; sin offload a SSD, el consumo de memoria es alto para un portátil.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad en la información disponible.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto e idioma: no disponible.
- Uso comercial: permitido bajo Apache 2.0, pero conviene verificar la licencia del modelo base y de cualquier componente de terceros.
- Checkpoint con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria documentada.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ3e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio oMLX: https://github.com/jundot/omlx
- PR de mejora oQe: https://github.com/jundot/omlx/pull/4930
- PR de refinamiento de redondeo oQe: https://github.com/jundot/omlx/pull/5292
