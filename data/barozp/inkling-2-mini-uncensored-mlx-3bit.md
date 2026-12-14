# barozp/Inkling-2-Mini-Uncensored-MLX-3bit

## Resumen

Inkling-2-Mini-Uncensored-MLX-3bit es una cuantización en 3 bits de precisión mixta para MLX del modelo OpenUncensored/Inkling-2-Mini-Uncensored, que a su vez es la variante abliterada (sin rechazos) del Inkling 2 Mini de Thinking Machines Lab. La conversión la firma el usuario barozp y está pensada para Macs con Apple Silicon y 24 GB de memoria unificada, reduciendo el peso de 20 GB a 14,65 GB.

El modelo conserva la arquitectura completa del original: un MoE de 26,4B parámetros totales con 3,4B activos, núcleo con capas repetidas (looped transformer), torre de visión y un cabezal drafter DSpark para decodificación especulativa. La cuantización emplea GPTQ con act-order recalibrado sobre los pesos abliterados, atención a 8 bits y proyecciones expertas selectivas a 3 y 4 bits, con un promedio de 4,26 bits por peso cuantizado.

Su relevancia radica en que permite ejecutar localmente en hardware de consumo un modelo multimodal (image-text-to-text) de gran tamaño con pérdida de calidad prácticamente nula: las diferencias en benchmarks frente al checkpoint fuente quedan dentro de un error estándar. Es, además, una de las pocas builds MLX publicadas para la variante sin censura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con looped transformer, torre de visión y drafter DSpark (decodificación especulativa) |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B |
| Longitud de contexto | no disponible (se han probado prompts de hasta 31.543 tokens con recuperación 3/3) |
| Tipos de cuantizacion | 3-bit y 4-bit GPTQ con act-order en expertos, 8-bit en atención, 5-bit embedding, 6-bit output head, NVFP4 original en down projections de capas 0-19; media de 4,26 bits por peso cuantizado |
| Idiomas soportados | en (inglés; la calibración incluyó mezcla con turco) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 3-bit mixed-precision |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de 26,4B parámetros totales con 3,4B activos por token. Su rasgo distintivo es un núcleo de 12 capas (6-17) que se ejecutan tres veces por token, lo que justifica el tratamiento diferenciado en la cuantización: esas capas reciben 4 bits en las proyecciones gate/up de los expertos, mientras que las capas 0-5 y 18-23 las mantienen a 3 bits. La atención (q, k, v, r, gate, o, sink) y las convoluciones cortas se conservan a 8 bits, y la torre de visión, routers, controladores de bucle y normas mantienen la precisión del checkpoint fuente. El modelo incorpora además un cabezal drafter DSpark para decodificación especulativa, disponible en un pack hermano (MTPLX).

La conversión se realizó directamente desde el checkpoint abliterado tal como se distribuye (expertos en NVFP4/MXFP8, resto en BF16), sin copia intermedia en BF16 ni paso por GGUF. La calibración GPTQ se hizo sobre una mezcla de chat, código, turco y texto general. La validación por teacher forcing sobre 24.576 tokens de texto crudo (wikitext-2 y Python) y 12 conversaciones con plantilla de chat reporta una divergencia KL media de 0,0130 en texto crudo y 0,0686 en chat, con una perplejidad de 3,664 frente a 3,642 del fuente.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat.
- Razonamiento y respuesta a preguntas de conocimiento general (MMLU ~0,79).
- Generación de código (validado con prompts de Python y JavaScript).
- Comprensión de imágenes: el pipeline es image-text-to-text e incluye torre de visión.
- Recuperación de información en contexto largo (needle retrieval 3/3 con prompts de 7.931 y 31.543 tokens).
- Multilingüe limitado: inglés como idioma principal; se ha probado turco en la calibración y en pruebas de velocidad.
- Sin rechazos: la abliteración elimina el comportamiento de negativa del modelo original.
- Compatible con decodificación especulativa mediante el drafter DSpark (pack MTPLX separado).

## Casos de uso

- Asistente conversacional local en Mac: con 14,65 GB de pesos y 16,6 GB de pico en prompts largos, cabe en un Mac de 24 GB de memoria unificada y permite conversaciones multi-turno sin conexión.
- Generación de código en el editor: a ~38 tok/s en M5 Pro, es viable para autocompletado y explicación de funciones Python o JavaScript en flujos de desarrollo locales.
- Análisis de documentos e imágenes: al ser image-text-to-text, puede procesar capturas, diagramas o páginas escaneadas junto con instrucciones textuales.
- Procesamiento de contextos largos: la recuperación 3/3 en prompts de más de 31.000 tokens lo hace apto para resumir o consultar documentación extensa y contratos.
- Investigación sobre alineación y seguridad: la variante abliterada permite estudiar el comportamiento sin rechazos y comparar con el original censurado (misma receta disponible en barozp/Inkling-2-Mini-MLX-3bit).
- Prototipado de agentes multimodales en local: combinado con el drafter DSpark del pack MTPLX, sirve para experimentar con decodificación especulativa sin depender de la nube.
- Evaluación de técnicas de cuantización: el informe de divergencia KL y benchmarks por tarea lo convierte en referencia para comparar recetas GPTQ de precisión mixta.

## Benchmarks y rendimiento

Resultados con `lm-evaluation-harness` 0.4.13, 0-shot, loglikelihood, plantilla de chat desactivada. MMLU con las primeras 50 preguntas por materia (2.847), ARC-Challenge completo (1.172), Winogrande completo (1.267), HellaSwag primeras 1.000.

| Tarea | Metrica | Fuente (20 GB) | Este repo (14,65 GB) | Delta | ± stderr |
|---|---|---:|---:|---:|---:|
| mmlu | acc | 0,7856 | 0,7891 | +0,0035 | 0,0073 |
| arc_challenge | acc_norm | 0,6911 | 0,6954 | +0,0043 | 0,0134 |
| winogrande | acc | 0,7127 | 0,7103 | -0,0024 | 0,0127 |
| hellaswag | acc_norm | 0,6480 | 0,6420 | -0,0060 | 0,0152 |
| media | | 0,7094 | 0,7092 | -0,0002 | |

Fidelidad por teacher forcing: KL media 0,0130 (texto crudo) y 0,0686 (chat); acuerdo top-1 del 96,19% y 91,37%; perplejidad 3,664 frente a 3,642. El Inkling 2 Mini oficial (sin abliterar) promedia 0,7200 en el mismo protocolo. En la comparativa de la receta equivalente para el modelo oficial, la build de 3 bits (0,7164) empata con mlx-community/Inkling-2-Mini-4bit (0,7136).

Velocidad en Apple M5 Pro, 24 GB, mlx 0.32.4, decodificación greedy: media de 38,3 tok/s en generación, prefill de 957 tok/s con `--prefill-step-size 512`. Carga en 3 s; 14,6 GB tras cargar, 14,8 GB de pico en prompts cortos y 16,6 GB con un prompt de 3.779 tokens.

## Requisitos de hardware

- Memoria: 14,6 GB tras cargar; 14,8 GB de pico en prompts cortos y 16,6 GB con prompts de ~3.800 tokens. Recomendado Mac con 24 GB de memoria unificada o más.
- GPU: exclusivamente Apple Silicon (MLX). No está pensado para CUDA; la validación de calidad se hizo con el backend MLX CUDA sobre A100 80GB, pero la distribución es para Mac.
- GPU de consumo: encaja en Macs de 24 GB (M-series); no aplica a GPUs NVIDIA de consumo por el formato MLX.
- Despliegue: `mlx-lm` (se requiere la PR #2086 para esta versión), con `--prefill-step-size 512` obligatorio en Macs de 24 GB para evitar quedarse sin memoria Metal con prompts largos.
- Latencia y throughput: ~38 tok/s de generación y 957 tok/s de prefill en M5 Pro de 24 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (media benchmark) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (3-bit MLX, abliterado) | 26,4B totales / 3,4B activos | no disponible | 0,7092 | apache-2.0 | MLX, 14,65 GB |
| Fuente OpenUncensored/Inkling-2-Mini-Uncensored | 26,4B / 3,4B | no disponible | 0,7094 | apache-2.0 | NVFP4/MXFP8, ~20 GB |
| Inkling 2 Mini oficial | 26,4B / 3,4B | no disponible | 0,7200 | apache-2.0 | original |
| mlx-community/Inkling-2-Mini-4bit | 26,4B / 3,4B | no disponible | 0,7136 (receta oficial) | apache-2.0 | MLX, 17,3 GB |

## Limitaciones y advertencias

- Modelo abliterado: elimina el comportamiento de rechazo y responderá a solicitudes que el original rechazaría. No hay filtrado de contenido más allá de lo codificado en los pesos; el uso es responsabilidad del desplegador y debe respetar la legislación local.
- Idiomas: la model card solo declara inglés; el rendimiento en castellano no está documentado y no debería asumirse.
- Alucinación: no se han publicado evaluaciones específicas de veracidad; como todo LLM, puede generar contenido plausible pero falso.
- Longitud de contexto: no se especifica oficialmente; las pruebas de recuperación llegan a 31.543 tokens, pero no hay garantía más allá de esa cifra.
- Formato: los pesos son MLX, lo que limita el despliegue a Apple Silicon; no hay GGUF en la cadena de conversión.
- Memoria: en Macs de 24 GB es imprescindible usar `--prefill-step-size 512`; con el valor por defecto (2048) se agota la memoria Metal con prompts largos.
- Licencia apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del proceso de abliteración.
- Dependencia de software: requiere una versión concreta de `mlx-lm` (PR #2086), lo que puede complicar la reproducibilidad en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/barozp/Inkling-2-Mini-Uncensored-MLX-3bit
- Modelo base abliterado: https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Pack MTPLX con drafter DSpark: https://huggingface.co/barozp/Inkling-2-Mini-Uncensored-MTPLX-3bit
- Build equivalente del modelo oficial: https://huggingface.co/barozp/Inkling-2-Mini-MLX-3bit
- Cuantización MLX de 4 bits de la comunidad: https://huggingface.co/mlx-community/Inkling-2-Mini-4bit
