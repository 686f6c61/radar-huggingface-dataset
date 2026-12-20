# 1bit-MONSTER/DeepSeek-R1-Distill-Qwen-1.5B-GGUF

## Resumen

Este repositorio es un espejo (re-host) del archivo GGUF `DeepSeek-R1-Distill-Qwen-1.5B-Q4_K_M.gguf` publicado por bartowski, que a su vez cuantiza el modelo `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`, un destilado de razonamiento de DeepSeek-R1 sobre la base Qwen2.5-1.5B. El autor, 1bit-MONSTER, no ha realizado cuantización ni conversión: redistribuye los bytes originales en la revisión `9cc28b17e86fa2415fcb070f8ee5ec27c965aa61` y añade mediciones de rendimiento para su propio motor (1bit engine) sobre hardware Strix Halo.

El modelo base resuelve tareas de razonamiento paso a paso en un tamaño muy reducido (1.777.088.000 parámetros, 1,5B nominales), lo que permite ejecutarlo en GPU de consumo y en equipos con memoria unificada. Su relevancia actual radica en que es una de las opciones más ligeras para razonamiento con etiquetas think y cadena de pensamiento explícita, y este repositorio aporta datos empíricos de rendimiento y de calidad de la cuantización Q4_K_M.

Conviene señalar que el propio autor advierte de que la cuantización Q4_K_M está por debajo de su umbral de calidad (87,3 % de coincidencia top-1 y KLD medio de 0,0446 frente al f16), por lo que recomienda Q8_0 o superior para uso donde la calidad sea crítica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen2.5-1.5B, destilado de DeepSeek-R1); detalles de capas y atención no disponibles en la información proporcionada |
| Parametros totales | 1.777.088.000 (1,5B nominales) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (único archivo incluido); el autor recomienda Q8_0 o superior para calidad |
| Idiomas soportados | no disponibles |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es `DeepSeek-R1-Distill-Qwen-1.5B`, un destilado de DeepSeek-R1 sobre la arquitectura Qwen2.5-1.5B. Se trata de un transformer denso de 1,777 mil millones de parámetros, entrenado mediante destilación de razonamiento a partir de DeepSeek-R1, lo que le dota de cadenas de pensamiento explícitas y etiquetas think. Los detalles concretos de número de tokens de entrenamiento, composición del dataset y si hubo RLHF o DPO no están disponibles en la información proporcionada.

Este repositorio no introduce cambios de arquitectura ni de entrenamiento: es un espejo byte a byte del GGUF Q4_K_M de bartowski. La única aportación técnica propia son las mediciones de rendimiento con el motor 1bit sobre AMD Ryzen AI Max+ 395 (Radeon 8060S), que documentan 7.032 ± 90 tok/s en prefill (pp512) y 176 ± 0,7 tok/s en generación (tg128) con backend HRX y `-ngl 99`. También se reporta una medición anterior con backend Vulkan (1.643 tok/s pp512 y 86,7 tok/s tg128), ya retirado.

## Capacidades

- Generación de texto con razonamiento paso a paso mediante cadena de pensamiento y etiquetas think.
- Razonamiento matemático y resolución de problemas de varios pasos, propio de los destilados de R1.
- Generación de código y asistencia de programación básica.
- Conversación multi-turno (el repositorio está etiquetado como `conversational`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modo de razonamiento con etiquetas think es la base para encadenar pasos.

## Casos de uso

- Asistente de razonamiento en local para equipos con GPU de consumo: el modelo de 1,5B en Q4_K_M ocupa alrededor de 1,1 GB en disco y puede ejecutarse con llama.cpp en portátiles y mini-PC, ofreciendo cadenas de pensamiento explícitas sin depender de la nube.
- Tutoría matemática y resolución de problemas paso a paso: las etiquetas think permiten mostrar el desarrollo intermedio al estudiante, útil en herramientas educativas que necesitan transparencia en el razonamiento.
- Generación y revisión de código en entornos con recursos limitados: integrable en editores o scripts de CI/CD para sugerencias y explicaciones de fragmentos, siempre que no se requiera calidad de un modelo de mayor tamaño.
- Prototipado de agentes con razonamiento multi-paso: su tamaño reducido permite iterar rápidamente en pipelines de agentes con llamadas encadenadas y validar diseños antes de escalar a modelos mayores.
- Clasificación y extracción con justificación: al exponer el razonamiento, es adecuado para tareas donde se necesita auditar por qué el modelo llegó a una etiqueta o extracción concreta.
- Despliegue en hardware con memoria unificada (Strix Halo, Apple Silicon): las mediciones del autor (176 tok/s de generación en Ryzen AI Max+ 395) lo hacen viable para aplicaciones interactivas en local sin GPU dedicada.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas de calidad (87,3 % top-1, KLD 0,0446) que sirven para decidir entre Q4_K_M y Q8_0 en un pipeline de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son las mediciones de inferencia del autor:

| Metrica | Valor | Entorno |
|---|---|---|
| pp512 (prefill) | 7.032 ± 90 tok/s | AMD Ryzen AI Max+ 395, backend HRX, `-ngl 99`, llama-bench `-p 512 -n 128 -r 3` |
| tg128 (generación) | 176 ± 0,7 tok/s | AMD Ryzen AI Max+ 395, backend HRX, `-ngl 99` |
| pp512 (histórico) | 1.643 tok/s | Backend Vulkan (retirado), 2026-09 |
| tg128 (histórico) | 86,7 tok/s | Backend Vulkan (retirado), 2026-09 |
| Calidad Q4_K_M vs f16 | 87,3 % same top-1, KLD medio 0,0446 | 8 × 512 wikitext-2, CPU, `llama-perplexity --kl-divergence` |

## Requisitos de hardware

- VRAM estimada: alrededor de 1,1 GB para el archivo Q4_K_M; con overhead de contexto y KV cache, entre 1,5 y 2,5 GB según longitud de contexto.
- GPU recomendadas: cualquier GPU con 2-3 GB de VRAM libre; funciona en RTX 4090, A100, H100 y GPUs integradas con memoria unificada (Ryzen AI Max+ 395 / Radeon 8060S, Apple Silicon).
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.) y en equipos con 8 GB de RAM en modo CPU.
- Opciones de despliegue: llama.cpp (ruta GGUF), el motor 1bit (`1bit serve -m ... --device hrx`), y en general cualquier runtime compatible con GGUF (Ollama, LM Studio). vLLM y TGI no son la vía natural para un GGUF Q4_K_M.
- Latencia y throughput: 176 tok/s de generación y 7.032 tok/s de prefill medidos en Ryzen AI Max+ 395 con backend HRX; en CPU o GPUs modestas el throughput será considerablemente menor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-1.5B (Q4_K_M, este repo) | 1,777B | no disponible | MIT | GGUF | Espejo de bartowski; calidad Q4_K_M por debajo del umbral del autor (87,3 % top-1) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B (original) | 1,777B | no disponible | MIT | safetensors | Modelo base sin cuantizar; referencia de calidad |
| bartowski/DeepSeek-R1-Distill-Qwen-1.5B-GGUF | 1,777B | no disponible | MIT | GGUF | Fuente original de la cuantización; ofrece Q8_0 y otras variantes recomendadas por el autor |
| DeepSeek-R1-Distill-Qwen-7B | 7B | no disponible | MIT | safetensors / GGUF | Misma familia, mayor calidad a cambio de más VRAM; no disponible en esta búsqueda |

## Limitaciones y advertencias

- Calidad de cuantización: el propio autor advierte de que Q4_K_M mide 87,3 % de coincidencia top-1 frente al f16, por debajo de su umbral del 95 %; para producción con calidad crítica recomienda Q8_0 o superior.
- Riesgo de alucinación: al ser un modelo de 1,5B, la tasa de errores factuales y de razonamiento es mayor que en modelos de mayor tamaño; conviene validar salidas en tareas sensibles.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no están documentados en la información proporcionada, lo que dificulta planificar despliegues multilingües o con ventanas largas.
- Licencia MIT: permisiva para uso comercial, pero heredada del modelo base; conviene revisar también las condiciones del modelo original de DeepSeek y de Qwen.
- Dependencia de un espejo de terceros: el repositorio no cuantiza ni mantiene el modelo; la trazabilidad depende de la revisión fijada de bartowski.
- Motor propietario: las mediciones de rendimiento se han hecho con el motor 1bit y el backend HRX, por lo que no son directamente extrapolables a llama.cpp estándar u otros runtimes.
- Etiquetas think: el modelo genera razonamiento explícito que consume tokens y aumenta la latencia; en aplicaciones interactivas puede requerir control de longitud de la cadena de pensamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/DeepSeek-R1-Distill-Qwen-1.5B-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Cuantización original de bartowski: https://huggingface.co/bartowski/DeepSeek-R1-Distill-Qwen-1.5B-GGUF
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
