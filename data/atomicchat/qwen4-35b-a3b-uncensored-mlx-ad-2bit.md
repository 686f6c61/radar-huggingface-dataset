# AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-2bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-AD-2bit es una cuantización de 2 bits en formato MLX del modelo Qwen4-35B-A3B, publicada por AtomicChat. Se trata de una variante "uncensored" obtenida mediante edición de abliteración sobre el modelo base de Alibaba (Qwen), orientada a eliminar los mecanismos de rechazo de respuestas, y posteriormente cuantizada con una estrategia mixta de precisión para poder ejecutarse en hardware Apple Silicon.

El modelo conserva la arquitectura MoE (mezcla de expertos) del Qwen4-35B-A3B original, con un total de 55.964.637.075 parámetros en los pesos publicados (el nombre "35B-A3B" hace referencia a los parámetros activos por token del modelo base, mientras que el recuento total de safetensors incluye todos los expertos enrutados). La cuantización AD-2bit aplica pesos afines de 2 bits en grupos de 64 a los expertos enrutados y a las tablas de n-gramas, mantiene 8 bits en el resto de módulos de lenguaje elegibles y deja la torre de visión en BF16.

Su relevancia radica en que permite ejecutar un modelo multimodal de gran tamaño con un consumo de memoria muy reducido en equipos con Apple Silicon, a costa de una degradación medible de calidad (KLD medio de 0,81326 y top-1 del 67,27 % frente al profesor BF16). El repositorio ocupa 20,4 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), multimodal imagen-texto; pesos en MLX |
| Parametros totales | 55.964.637.075 (recuento real de safetensors) |
| Parametros activos | 3B (según la nomenclatura A3B del modelo base; no verificado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AD-2bit: 2 bits afines en grupos de 64 para expertos enrutados y tablas de n-gramas; 8 bits en otros módulos de lenguaje elegibles; BF16 en la torre de visión |
| Idiomas soportados | no disponible (la edición de rechazo se valida en EN/RU según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx, mlx-vlm) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) que combina procesamiento de texto e imagen (pipeline image-text-to-text), con un total de aproximadamente 56 mil millones de parámetros y unos 3 mil millones activos por token según la nomenclatura del nombre. La torre de visión procesa imágenes y el modelo genera texto condicionado por ellas; los detalles concretos de la arquitectura interna, el número de tokens de entrenamiento y la composición del dataset no están disponibles en la información proporcionada.

Sobre esa base, AtomicChat aplica dos transformaciones. Primero, una edición de abliteración con escala 1.8 validada en inglés y ruso, que modifica los pesos para suprimir el comportamiento de rechazo de respuestas. Segundo, una cuantización MLX con esquema mixto: los expertos enrutados y las tablas de n-gramas usan pesos afines de 2 bits en grupos de 64, el resto de módulos de lenguaje elegibles se mantienen en 8 bits y la torre de visión permanece en BF16. La publicación se valida mediante carga estricta, comprobaciones aritméticas y una prueba de humo con imagen en color. No se documenta en la información disponible si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto conversacional e instruccional en formato chat.
- Procesamiento de imágenes y texto (image-text-to-text): descripción, razonamiento visual y respuesta a preguntas sobre imágenes.
- Razonamiento de múltiples pasos y conversaciones multi-turno.
- Capacidades multilingües: la edición de rechazo se valida en inglés y ruso; el conjunto de idiomas del modelo base no está disponible.
- Comportamiento "uncensored": la abliteración reduce los rechazos a solicitudes que el modelo base declinaría.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el esquema de 2 bits y el tamaño de repositorio de 20,4 GB permiten cargar el modelo en equipos con memoria unificada de gama alta, algo inviable con los pesos BF16 del modelo base.
- Análisis de imágenes en local: la torre de visión en BF16 permite tareas de descripción y respuesta sobre imágenes sin enviar datos a servicios externos, útil en entornos con requisitos de privacidad.
- Prototipado de asistentes conversacionales multimodales: el modelo acepta entrada de imagen y texto en un único pipeline, lo que simplifica la construcción de demos de chat con soporte visual.
- Investigación sobre abliteración y cuantización extrema: sirve para estudiar el impacto de la cuantización a 2 bits en modelos MoE midiendo la divergencia (KLD) frente al profesor BF16.
- Generación de contenido creativo sin restricciones de rechazo: escenarios de escritura donde el modelo base tiende a declinar, con la advertencia de que la calidad está degradada respecto al BF16.
- Evaluación de pipelines MLX y mlx-vlm: útil como banco de pruebas para validar versiones de mlx, transformers y mlx-vlm en un modelo multimodal grande cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta métricas de fidelidad frente al profesor BF16:

| Metrica | Valor |
|---|---|
| KLD medio (vs. profesor BF16) | 0,81326 |
| Top-1 agreement | 67,27 % sobre 6.144 posiciones |
| Posiciones evaluadas | 6.144 |

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 20,4 GB, por lo que se necesita al menos esa cantidad de memoria unificada más el espacio para el contexto y los buffers de activación; en la práctica, se recomienda un mínimo de 24-32 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (MLX). No está pensado para GPU NVIDIA ni CUDA.
- GPU recomendadas: chips Apple M-series con memoria unificada amplia (M2 Pro/Max/Ultra, M3 Max/Ultra, M4 Max y superiores); no se especifican modelos concretos en la información disponible.
- ¿Cabe en GPU de consumo? No en el sentido convencional (NVIDIA/AMD); sí en equipos Mac con memoria unificada suficiente.
- Opciones de despliegue: mlx y mlx-vlm (comando `mlx_vlm.generate`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son compatibles con este formato.
- Versiones requeridas: mlx 0.32.5, transformers 5.17.0 y mlx-vlm desde el commit bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-2bit | 55,96B totales / 3B activos | no disponible | 2 bits MLX (mixta) | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen4-35B-A3B (base) | 35B A3B (según nomenclatura) | no disponible | BF16 original | no disponible | Hugging Face |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | mismo modelo base | no disponible | GGUF (sin especificar) | Apache 2.0 | Hugging Face |

La comparativa con otras alternativas de la misma categoría (modelos MoE multimodales de ~35B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Degradación de calidad medible: KLD medio de 0,81326 y top-1 del 67,27 % frente al profesor BF16; la cuantización a 2 bits en los expertos introduce errores notables en la distribución de salida.
- La abliteración elimina mecanismos de rechazo, lo que implica un mayor riesgo de generar contenido dañino, sesgado o inapropiado sin salvaguardas; no es adecuado para aplicaciones de cara al público sin moderación externa.
- Riesgo de alucinación inherente al modelo base y potencialmente agravado por la cuantización extrema.
- Idiomas soportados no documentados; la validación de la edición de rechazo solo cubre EN/RU.
- Longitud de contexto no disponible; no se puede garantizar el comportamiento en contextos largos.
- Exclusivo de MLX: no se puede desplegar en ecosistemas CUDA ni con herramientas estándar como vLLM, TGI o llama.cpp.
- Dependencia de versiones concretas de mlx, transformers y mlx-vlm; cambios de versión pueden romper la carga.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo modificado.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-2bit
- Versión GGUF del mismo autor: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
