# divinetribe/Qwen4-35B-A3B-FP8-MLX-mxfp8

## Resumen

Qwen4-35B-A3B-FP8-MLX-mxfp8 es una conversión a formato MLX de los pesos oficiales FP8 del modelo Qwen4-35B-A3B de Qwen, realizada por el usuario divinetribe (Nice Dreamz). El modelo original es un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, según se deduce de la nomenclatura, y dispone de capacidad de entrada de imagen y texto más generación de texto (pipeline image-text-to-text).

La relevancia de esta conversión reside en que parte directamente de los pesos oficiales FP8 publicados por Qwen y los mantiene en cuantización microscaling de 8 bits (mxfp8) para Apple Silicon, en lugar de partir de pesos bf16 como hacen la mayoría de builds comunitarias para Mac. Según el autor, esta aproximación conserva mejor la calidad del modelo original y le permitió obtener el primer puesto en una batería interna de 16 tareas de negocio (94,30 % de acierto final, 99,22 % en comprobaciones de código), con un pico de memoria de 61 GB y unos 43,7 tokens/s de decodificación en un Mac de 128 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts) sobre transformer, con torre de visión (pipeline image-text-to-text) |
| Parámetros totales | 35 000 millones (según nomenclatura del modelo base Qwen4-35B-A3B; no verificado en la información disponible) |
| Parámetros activos | 3 000 millones (según nomenclatura del modelo base; no verificado en la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | mxfp8 (FP8 microscaling, 8 bits), cuantización derivada de los pesos oficiales FP8 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen/Qwen4-35B-A3B, es un transformer de arquitectura Mixture-of-Experts con 35B de parámetros totales y 3B activos por token, con capacidad de procesamiento conjunto de imagen y texto (image-text-to-text). Qwen lo publicó originalmente en pesos FP8 oficiales, que esta conversión toma como punto de partida y transforma a MLX con cuantización mxfp8, manteniendo el formato de 8 bits microscaling para ejecución en Apple Silicon mediante mlx-vlm.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF, DPO u otras técnicas de alineación. Tampoco se documentan innovaciones técnicas específicas más allá de la propia cuantización mxfp8 y del soporte MoE de qwen4_moe en mlx-vlm (versión 0.8.2 o superior).

## Capacidades

- Generación de texto y razonamiento sobre entradas de texto e imagen (pipeline image-text-to-text).
- Ejecución de comprobaciones de código: en la batería de benchmarks del autor alcanzó un 99,22 % en tareas de verificación de código.
- Redacción y tareas de escritura evaluadas por jueces, con puntuación media de 7,5 sobre 10 en el benchmark interno.
- Capacidades multilingües limitadas al inglés (único idioma declarado en la metadata).
- Despliegue local en Apple Silicon mediante mlx-vlm, con soporte para prompt processing y decodificación acelerada en hardware de Apple.
- No se documentan en la información disponible capacidades explícitas de tool calling, uso de agentes o modo de razonamiento extendido.

## Casos de uso

- Comprobación de código local en Mac: el modelo obtuvo un 99,22 % en tareas de verificación de código en la batería del autor, lo que lo hace adecuado para revisar y validar cambios de código en flujos de trabajo sobre Apple Silicon sin salida a la nube.
- Escritura asistida y generación de contenido de negocio: puntuó 7,5/10 en redacción evaluada por jueces en el benchmark interno, adecuado para borradores de correos, respuestas a clientes y documentación breve en inglés.
- Procesamiento de documentos con imágenes: el pipeline image-text-to-text permite extraer y razonar sobre información contenida en capturas, diagramas y documentos escaneados, combinando el texto y la imagen en una sola pasada.
- Asistente de desarrollo en MacBook de 128 GB: con 43,7 tokens/s de decodificación y 2.050 tokens/s de prompt processing, es viable para sesiones de programación asistida sin conexión a servicios externos.
- Tareas de razonamiento sobre negocio y operaciones locales: las 16 tareas de la batería del autor simulan trabajos reales de negocio (combinación de código y escritura), lo que respalda su uso en automatización de tareas internas en inglés.
- Experimentación en investigación sobre cuantización MLX: sus resultados frente a cuantizaciones 8-bit comunitarias (grupo de 32, con MTP) y 6/4-bit lo hacen útil como referencia para estudiar el impacto de mxfp8 frente a otras cuantizaciones en Apple Silicon.

## Benchmarks y rendimiento

Los datos disponibles proceden de la evaluación propia del autor (ronda 2, 16 tareas de negocio, mismas instrucciones y ajustes, un único Mac M5 de 128 GB). No son benchmarks públicos estandarizados:

| Puesto | Modelo | Final | Código | Escritura (0-10) | Tiempo | Memoria pico |
|---|---|---|---|---|---|---|
| 1 | Este build (Qwen4 FP8 oficial → MLX mxfp8) | 94,30 % | 99,22 % | 7,5 | 39,0 min | 61,0 GB |
| 2 | Qwen4 8-bit (grupo de 32) | 91,41 % | 97,35 % | 7,0 | 36,8 min | 67,1 GB |
| 3 | Qwen4 8-bit con MTP | 91,36 % | 97,20 % | 7,0 | 34,0 min | 64,6 GB |
| 4 | Qwen4 6-bit | 89,47 % | 96,72 % | 6,4 | 36,3 min | 48,6 GB |
| 5 | DaisyRose-27B bf16 | 86,66 % | 97,16 % | 5,2 | 275,1 min | 59,1 GB |
| 6 | Qwen4 uncensored 8-bit | 85,66 % | 92,66 % | 6,8 | 44,8 min | 67,6 GB |
| 7 | Inkling 2 Mini | 84,78 % | 95,94 % | 4,9 | 81,8 min | 32,6 GB |
| 8 | Qwen4 4-bit | 80,72 % | 88,62 % | 6,1 | 63,0 min | 35,6 GB |

Rendimiento de velocidad medido por el autor: aproximadamente 43,7 tokens/s en decodificación y 2.050 tokens/s en prompt processing. 15 de las 16 tareas se superaron de forma perfecta. No se han publicado resultados de benchmarks públicos estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Memoria unificada: el autor indica que requiere un Mac con 96 GB o más; en su prueba alcanzó un pico de 61 GB y no cabe en un Mac de 64 GB.
- GPU recomendadas: Apple Silicon de gama alta con 96 GB o más de memoria unificada (el autor usó un Mac M5 de 128 GB). No aplica a GPU NVIDIA o AMD convencionales.
- Consumer GPU: solo cabe en equipos Apple Silicon de gama alta (MacBook Pro / Mac Studio con 96 GB o más); no está pensado para GPUs de consumo tipo RTX 4090.
- Opciones de despliegue: únicamente mlx-vlm 0.8.2 o superior (con soporte qwen4_moe), con `--trust-remote-code`. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: ~43,7 tokens/s de decodificación y ~2.050 tokens/s de prompt processing (medidas del autor en su Mac M5 de 128 GB).
- Tamaño del repositorio: 58,2 GB.

## Comparativa con modelos similares

No hay modelos comparables documentados en la información disponible más allá de las variantes del propio Qwen4 y de los modelos incluidos en la batería interna del autor:

| Modelo | Cuantización | Final (batería del autor) | Tiempo | Memoria pico | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B FP8 → MLX mxfp8 (este build) | mxfp8 | 94,30 % | 39,0 min | 61,0 GB | Apache 2.0 |
| Qwen4 8-bit (grupo de 32) | 8-bit | 91,41 % | 36,8 min | 67,1 GB | Apache 2.0 (base) |
| Qwen4 6-bit | 6-bit | 89,47 % | 36,3 min | 48,6 GB | Apache 2.0 (base) |
| Qwen4 4-bit | 4-bit | 80,72 % | 63,0 min | 35,6 GB | Apache 2.0 (base) |
| DaisyRose-27B bf16 | bf16 | 86,66 % | 275,1 min | 59,1 GB | No disponible |
| Inkling 2 Mini | No disponible | 84,78 % | 81,8 min | 32,6 GB | No disponible |

## Limitaciones y advertencias

- Los resultados de benchmarks son internos del autor y no han sido reproducidos de forma independiente; deben interpretarse con cautela.
- El modelo solo declara soporte de inglés; no hay evidencia de capacidades multilingües.
- No se documenta la longitud de contexto máxima, lo que impide verificar su comportamiento en tareas de contexto largo.
- Requiere un Mac con 96 GB o más de memoria unificada; en equipos con 64 GB o menos no cabe. No es desplegable en GPUs NVIDIA/AMD ni en servidores Linux convencionales.
- Dependencia de mlx-vlm 0.8.2 o superior con soporte qwen4_moe y del flag `--trust-remote-code`, lo que implica ejecutar código remoto.
- La cuantización a 8 bits introduce pérdidas frente al modelo original; aunque el autor reporta resultados cercanos a FP8, no se ha validado de forma independiente.
- Licencia Apache 2.0, que permite uso comercial, pero no hay información sobre restricciones adicionales del modelo base Qwen4-35B-A3B que convenga revisar.
- Riesgo de alucinación no cuantificado en la información disponible; el modelo nivel de parámetros activos (3B) puede limitar su robustez en tareas de razonamiento complejo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Qwen4-35B-A3B-FP8-MLX-mxfp8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Vídeo del benchmark "race": https://youtu.be/1SsXcPZ0HgQ
- Análisis completo del benchmark: https://nicedreamzwholesale.com/2026/12/10/best-local-llm-128gb-mac-qwen4-vs-inkling-2-mini-vs-daisyrose/
- Código de los tests de negocio: https://github.com/nicedreamzapp/agent12/tree/main/suites/business
- Repositorio principal del autor: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
