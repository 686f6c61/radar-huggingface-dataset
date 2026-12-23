# divinetribe/Qwen4-35B-A3B-FP8-MLX-mxfp8

## Resumen

Qwen4-35B-A3B FP8-MLX-mxfp8 es una cuantización en 8 bits con microscaling (mxfp8) del modelo Qwen4-35B-A3B de Qwen, empaquetada en formato MLX para ejecutarse en Apple Silicon. La ha publicado el usuario divinetribe a partir de los pesos oficiales FP8 de Qwen (no de bf16), conservando la precisión de la release original y manteniendo las capacidades de visión del modelo base. El modelo sigue la arquitectura MoE de Qwen4, con 35B parámetros totales y 3B activos por token, y soporta entrada de imagen y texto.

Su relevancia radica en que permite ejecutar un modelo de 35B parámetros en local sobre Macs con memoria unificada, sin depender de la nube. El autor reporta que esta build quedó primera en su test comparativo de 16 tareas empresariales sobre un Mac M5 de 128 GB, con un 94,30 % de acierto, 99,22 % en código y 7,5/10 en redacción, por delante de otras cuantizaciones de 8 bits y 6 bits del mismo modelo. El repositorio acumula 1.724 descargas y 2 likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), librería MLX (mlx-vlm), tipo qwen4_moe |
| Parametros totales | 35B (según nombre del modelo y base Qwen/Qwen4-35B-A3B) |
| Parametros activos | 3B (según nombre del modelo, patrón A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | mxfp8 (8 bits con microscaling), derivada de los pesos FP8 oficiales de Qwen |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repo | 58,2 GB |
| Pipeline | image-text-to-text (visión + texto) |
| Libreria | mlx (mlx-vlm 0.8.2 o superior) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con 35B parámetros totales y 3B activos por token, lo que reduce el coste de inferencia frente a un denso de tamaño equivalente. Esta build no reentrena el modelo: parte de los pesos oficiales en FP8 publicados por Qwen y los convierte a MLX mxfp8, un formato de 8 bits con escalado microscópico por bloque que mantiene la fidelidad respecto a la release original mejor que las cuantizaciones comunitarias que parten de bf16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO. El autor destaca que la conversión se hizo directamente desde FP8 a mxfp8 y que se conserva el soporte de visión del modelo original. La librería mlx-vlm 0.8.2 o superior es necesaria para el soporte de qwen4_moe.

## Capacidades

- Generación de texto en inglés con razonamiento y redacción.
- Generación y verificación de código: el autor reporta un 99,22 % en tareas de código en su suite de pruebas.
- Capacidades de visión: pipeline image-text-to-text, admite entrada de imagen y texto.
- Razonamiento multi-paso y tareas de agente local (el autor lo usa como modelo diario en sus Macs, integrado en su proyecto claude-code-local).
- Ejecución completamente local en Apple Silicon, sin conexión a la nube.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.
- Modo de pensamiento (thinking): no disponible en la información proporcionada.

## Casos de uso

- Asistente de código local en Mac: el modelo puede generar y revisar código desde la terminal o un IDE sin enviar datos a la nube, aprovechando su 99,22 % en tareas de código y su integración con mlx-vlm.
- Automatización de tareas empresariales en local: el autor lo validó en 16 tareas empresariales (comprobaciones de código y redacción evaluada) con un 94,30 % de acierto, por lo que es adecuado para flujos de trabajo repetitivos que requieran privacidad.
- Análisis de imágenes y documentos con texto: al soportar image-text-to-text, puede describir capturas, extraer información de imágenes o responder preguntas sobre ellas en local.
- Redacción de respuestas a clientes: el ejemplo de la model card es una respuesta amable a un cliente que pregunta cuándo se envía su pedido; el modelo obtiene 7,5/10 en redacción en la suite del autor.
- Agentes locales de múltiples pasos: integrado en el proyecto claude-code-local del autor, puede encadenar acciones sobre el sistema de archivos o herramientas locales sin salir del Mac.
- Prototipado de pipelines de visión en investigación: permite probar modelos MoE multimodales de 35B en un portátil Apple Silicon sin infraestructura GPU, con un pico de memoria de 61 GB.
- Evaluación comparativa de cuantizaciones: sirve como referencia de calidad para comparar builds mxfp8 frente a 8-bit group size 32, 6-bit y 4-bit en el mismo hardware.

## Benchmarks y rendimiento

El autor publica resultados de su propia suite de 16 tareas empresariales (comprobaciones de código y redacción evaluada) ejecutada en un Mac M5 de 128 GB con memoria unificada, mismos prompts y ajustes:

| Puesto | Modelo | Final | Código | Redacción (0-10) | Tiempo | Memoria pico |
|---|---|---|---|---|---|---|
| 1 | Esta build (Qwen4 FP8 oficial → MLX mxfp8) | 94,30 % | 99,22 % | 7,5 | 39,0 min | 61,0 GB |
| 2 | Qwen4 8-bit (group size 32) | 91,41 % | 97,35 % | 7,0 | 36,8 min | 67,1 GB |
| 3 | Qwen4 8-bit con MTP | 91,36 % | 97,20 % | 7,0 | 34,0 min | 64,6 GB |
| 4 | Qwen4 6-bit | 89,47 % | 96,72 % | 6,4 | 36,3 min | 48,6 GB |
| 5 | DaisyRose-27B bf16 | 86,66 % | 97,16 % | 5,2 | 275,1 min | 59,1 GB |
| 6 | Qwen4 uncensored 8-bit | 85,66 % | 92,66 % | 6,8 | 44,8 min | 67,6 GB |
| 7 | Inkling 2 Mini | 84,78 % | 95,94 % | 4,9 | 81,8 min | 32,6 GB |
| 8 | Qwen4 4-bit | 80,72 % | 88,62 % | 6,1 | 63,0 min | 35,6 GB |

Rendimiento medido: aproximadamente 43,7 tokens/s en decodificación y unos 2.050 tokens/s en procesamiento de prompt. No hay benchmarks estándar (MMLU, HumanEval, GSM8K) publicados en la información disponible.

## Requisitos de hardware

- Memoria unificada: requiere un Mac con 96 GB o más; el pico medido fue de 61 GB y no cabe en un Mac de 64 GB.
- GPU: Apple Silicon (M5 de 128 GB en las pruebas del autor); no está pensado para GPUs NVIDIA.
- Cabe en GPU de consumo: no aplica en el sentido habitual; en Apple Silicon requiere configuraciones de 96 GB o superiores.
- Despliegue: mlx-vlm 0.8.2 o superior, con `python -m mlx_vlm.generate --model divinetribe/Qwen4-35B-A3B-FP8-MLX-mxfp8 --trust-remote-code`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 43,7 tokens/s de decodificación y ~2.050 tokens/s de prompt processing en el M5 de 128 GB.
- Tamaño del repo: 58,2 GB en disco.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (suite del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (Qwen4-35B-A3B FP8 → MLX mxfp8) | 35B totales / 3B activos | no disponible | 94,30 % | Apache 2.0 | Hugging Face (divinetribe) |
| Qwen4 8-bit (group size 32) | 35B totales / 3B activos | no disponible | 91,41 % | Apache 2.0 (base) | builds comunitarias |
| Qwen4 6-bit | 35B totales / 3B activos | no disponible | 89,47 % | Apache 2.0 (base) | builds comunitarias |
| Qwen4 4-bit | 35B totales / 3B activos | no disponible | 80,72 % | Apache 2.0 (base) | builds comunitarias |
| DaisyRose-27B bf16 | 27B (denso, según nombre) | no disponible | 86,66 % | no disponible | Hugging Face |
| Inkling 2 Mini | no disponible | no disponible | 84,78 % | no disponible | Hugging Face |

La ventaja de esta build frente a las cuantizaciones comunitarias de Qwen4 es que parte de los pesos FP8 oficiales y mantiene mxfp8, lo que se traduce en 2,9 puntos porcentuales más que la build 8-bit group size 32 y 13,6 puntos más que la 4-bit, con un pico de memoria menor que las builds de 8 bits (61,0 GB frente a 67,1 GB).

## Limitaciones y advertencias

- Solo soporta inglés según los metadatos; no se declaran otros idiomas.
- La longitud de contexto no está documentada en la información disponible.
- Requiere Mac con 96 GB o más de memoria unificada; no funciona en Macs de 64 GB ni en GPUs NVIDIA.
- Depende de mlx-vlm 0.8.2 o superior para el soporte de qwen4_moe; versiones anteriores no cargarán el modelo.
- Los benchmarks publicados son una suite propia del autor (16 tareas empresariales), no benchmarks estándar revisados por pares; deben interpretarse con cautela.
- Al ser una cuantización de 8 bits, puede haber degradación menor frente al modelo base en tareas de precisión extrema, aunque el autor reporta fidelidad alta al FP8 oficial.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay datos específicos de mitigación en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del modelo base Qwen/Qwen4-35B-A3B.
- El autor indica que la build se probó con `--trust-remote-code`, lo que implica ejecutar código del repositorio; revisar antes en entornos de producción.
- No se dispone de información sobre sesgos conocidos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/Qwen4-35B-A3B-FP8-MLX-mxfp8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Repositorio GitHub del autor: https://github.com/nicedreamzapp/claude-code-local
- Código de la suite de pruebas: https://github.com/nicedreamzapp/agent12/tree/main/suites/business
- Vídeo de la comparativa: https://youtu.be/1SsXcPZ0HgQ
- Artículo completo: https://nicedreamzwholesale.com/2026/12/10/best-local-llm-128gb-mac-qwen4-vs-inkling-2-mini-vs-daisyrose/
