# barozp/Inkling-2-Mini-MLX-3bit

## Resumen

Inkling-2-Mini-MLX-3bit es una conversión cuantizada a 3 bits en formato MLX del modelo thinkingmachines/Inkling-2-Mini, desarrollado por Thinking Machines Lab. Se trata de un modelo de arquitectura MoE con transformer "looped" (las capas 6-17 se ejecutan tres veces por token) orientado a generación de código, agentes y procesamiento de imágenes. Esta versión, publicada por el usuario barozp, reduce el checkpoint original de ~20 GB a 14,65 GB manteniendo una calidad estadísticamente equivalente según los benchmarks del autor.

La relevancia de esta ficha radica en que el checkpoint original ya viene comprimido (expertos en NVFP4/MXFP8), por lo que las conversiones a 4 bits convencionales apenas reducen el tamaño. Esta build va más allá requantizando los propios expertos con una receta mixta que combina GPTQ con act-order, atención a 8 bits y proyecciones down de los expertos preservadas en su NVFP4 original. El resultado es un modelo que cabe en Macs de 24 GB con margen para contexto, algo que las builds de 4 bits (16-17 GB) no lograban con holgura.

El modelo cuenta con 20.867.891.200 parámetros totales, licencia Apache 2.0, y está pensado para inferencia en Apple Silicon mediante mlx-lm. No se dispone de información sobre parámetros activos, longitud de contexto nativa ni idiomas soportados en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con transformer looped (capas 6-17 ejecutadas 3 veces por token) |
| Parametros totales | 20.867.891.200 (~20,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se validó recuperación tipo needle con prompts de 31.543 tokens) |
| Tipos de cuantizacion | 3-bit y 4-bit mixtos con GPTQ act-order; atención 8-bit; embedding 5-bit; head 6-bit; expertos down en NVFP4 original. Media de 4,26 bits por peso cuantizado |
| Idiomas soportados | no disponible (calibración incluyó inglés, código Python y turco) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, librería mlx-lm) |

## Arquitectura y entrenamiento

El modelo base es un MoE con arquitectura de transformer "looped": las 12 capas centrales (6-17) se ejecutan tres veces por token, lo que amplifica el impacto de sus errores de cuantización y motivó que en esta conversión reciban 4 bits en lugar de 3. Los expertos enrutados constituyen el 77% de los pesos y en el checkpoint original vienen en NVFP4 (capas 0-19) y MXFP8 (capas 20-23). Incorpora además una torre de visión, routers y controladores de bucle.

La conversión de barozp se realizó directamente desde el checkpoint oficial sin copia intermedia en BF16 ni cadena GGUF. La receta emplea GPTQ con act-order sobre 28 matrices de expertos, con 256 × 2048 tokens de calibración (50% UltraChat con plantilla de chat, 20% stdlib de Python, 15% Wikipedia en turco y el resto mezcla general). Las proyecciones down de los expertos en capas 0-19 se conservan byte a byte en su NVFP4 original, eliminando error añadido en esa porción. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto conversacional y explicaciones de dominio general.
- Generación de código (se validó con prompts de funciones Python y listas de consejos JavaScript).
- Procesamiento de imágenes mediante torre de visión (el modelo base se describe como orientado a "coding, agents and images").
- Capacidades multilingües parciales: se incluyó turco en la calibración y se probó con preguntas en ese idioma.
- Recuperación de información en contexto largo (needle retrieval exitoso con prompts de 7.931 y 31.543 tokens).
- Soporte de decodificación especulativa mediante un pack hermano con cabeza draft DSpark (repo MTPLX).
- No se documenta explícitamente soporte de tool calling ni de agentes multi-paso en la información disponible, aunque el modelo base se posiciona para agentes.

## Casos de uso

- Asistencia de código en local sobre Mac: el modelo puede generar funciones y snippets en Python o JavaScript directamente en Apple Silicon con ~38 tok/s, adecuado para entornos de desarrollo sin GPU dedicada.
- Prototipado de agentes en portátil: con 14,65 GB de huella y contexto validado hasta 31K tokens, permite probar flujos de agente multi-turno en una máquina de 24 GB sin depender de la nube.
- Análisis de documentos largos con recuperación: la prueba needle 3/3 a 31.543 tokens sugiere utilidad para resúmenes y Q&A sobre contratos, informes o código extenso.
- Chat multilingüe con soporte de turco: útil para equipos o productos que requieran conversación en turco junto a inglés, aunque la cobertura idiomática no está documentada formalmente.
- Inferencia privada y offline: al ejecutarse localmente con mlx-lm, es apto para escenarios con requisitos de confidencialidad donde no se puede enviar datos a APIs externas.
- Evaluación comparativa de cuantizaciones: sirve como referencia para estudiar el impacto de recetas mixtas GPTQ en modelos MoE con capas looped, gracias a las métricas de KLD y benchmarks publicadas.
- Generación asistida en pipelines de CI para documentación: con 956 tok/s de prefill en M5 Pro, puede procesar prompts largos (READMEs, changelogs) y producir borradores de forma interactiva.

## Benchmarks y rendimiento

Resultados publicados por el autor con lm-evaluation-harness 0.4.13, 0-shot, loglikelihood, plantilla de chat desactivada. MMLU con 2.847 preguntas, ARC-Challenge completo, Winogrande completo, HellaSwag con 1.000 ejemplos.

| Tarea | Métrica | Fuente (20 GB) | Este repo (14,65 GB) | Delta | ± stderr |
|---|---|---:|---:|---:|---:|
| mmlu | acc | 0,7954 | 0,7940 | -0,0014 | 0,0072 |
| arc_challenge | acc_norm | 0,6971 | 0,6911 | -0,0060 | 0,0135 |
| winogrande | acc | 0,7253 | 0,7245 | -0,0008 | 0,0126 |
| hellaswag | acc_norm | 0,6620 | 0,6560 | -0,0060 | 0,0150 |
| **media** | | **0,7200** | **0,7164** | **-0,0036** | |

Fidelidad frente a la fuente: KLD media de 0,0125 en texto crudo (24.576 tokens de wikitext-2 y Python) y 0,0729 en conversaciones con plantilla de chat (12.288 tokens de UltraChat). Concordancia top-1 del 96,36% en texto crudo y 91,17% en chat. Perplejidad 3,595 (fuente) frente a 3,623 (este repo).

Rendimiento en Apple M5 Pro de 24 GB con mlx 0.32.4: 38,2 tok/s de media en generación, 956 tok/s de prefill con prompt de 3.779 tokens. Carga en 4 s, 14,6 GB tras cargar, pico de 16,6 GB con prompt largo.

## Requisitos de hardware

- VRAM/unified memory estimada: 14,6 GB tras la carga, 14,8 GB de pico en prompts cortos y 16,6 GB con prompt de 3.779 tokens.
- Cabe en Apple Silicon con 24 GB de memoria unificada (validado en M5 Pro); previsiblemente también en M4 Pro/Max y M3 Max con 24 GB o más.
- No es un formato para GPU NVIDIA/AMD: requiere MLX, por lo que el despliegue es específico de macOS en Apple Silicon.
- Despliegue mediante mlx-lm (versión con PR #2086 para el soporte requerido). No compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Recomendación del autor: usar `--prefill-step-size 512` en Macs de 24 GB; con el valor por defecto de 2048 se agota la memoria Metal en prompts largos.
- Throughput medido: ~38 tok/s de generación, 956 tok/s de prefill en M5 Pro.
- Existe un pack hermano MTPLX con cabeza draft DSpark para decodificación especulativa que puede mejorar la latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño en disco | Contexto | Media benchmark | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| barozp/Inkling-2-Mini-MLX-3bit (este) | ~20,9 B | 14,65 GB | no disponible | 0,7164 | Apache 2.0 | MLX |
| thinkingmachines/Inkling-2-Mini (fuente) | ~20,9 B | ~20 GB | no disponible | 0,7200 | Apache 2.0 | Checkpoint original |
| mlx-community/Inkling-2-Mini-4bit | ~20,9 B | 17,3 GB | no disponible | 0,7136 | Apache 2.0 | MLX |
| barozp/Inkling-2-Mini-MTPLX-3bit | ~20,9 B | no disponible | no disponible | no disponible | Apache 2.0 | MLX con draft head |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de información sobre alternativas de otros desarrolladores en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización a 3 bits introduce degradación medible: KLD de 0,0729 en conversaciones con plantilla de chat, notablemente superior al 0,0125 en texto crudo, lo que sugiere mayor desviación en modo chat.
- La concordancia top-1 en chat cae al 91,17%, frente al 96,36% en texto crudo: esperable cierta divergencia en respuestas conversacionales frente al modelo original.
- Solo funciona en Apple Silicon con MLX; no es portable a ecosistemas CUDA, ROCm ni CPU convencional.
- En Macs de 24 GB es imprescindible ajustar `--prefill-step-size` a 512; de lo contrario se produce fallo de memoria Metal con prompts largos.
- La longitud de contexto nativa no está documentada; las pruebas needle solo confirman recuperación hasta ~31.500 tokens, no el máximo soportado.
- Los idiomas soportados no están especificados; la inclusión de turco en calibración no garantiza calidad uniforme en ese idioma.
- No se documenta explícitamente soporte de tool calling ni de razonamiento multi-paso, pese al posicionamiento del modelo base para agentes.
- Riesgo de alucinación inherente a modelos de este tamaño; no se han publicado evaluaciones específicas de factualidad.
- Sesgos conocidos no documentados; el dataset de calibración (UltraChat, stdlib, Wikipedia turca) puede introducir sesgos de dominio.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los datos de calibración empleados.
- El autor advierte de que la receta `mixed_3_4` estándar de mlx-lm produce KLD de 0,065; usar recetas genéricas de cuantización a 3 bits degradará más la calidad que esta build específica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/barozp/Inkling-2-Mini-MLX-3bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Pack MTPLX con cabeza draft DSpark: https://huggingface.co/barozp/Inkling-2-Mini-MTPLX-3bit
- Build sin censura: https://huggingface.co/barozp/Inkling-2-Mini-Uncensored-MLX-3bit
- Build de referencia 4-bit de mlx-community: https://huggingface.co/mlx-community/Inkling-2-Mini-4bit
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- PR #2086 de mlx-lm (requerido para el rendimiento reportado): https://github.com/ml-explore/mlx-lm/pull/2086
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
