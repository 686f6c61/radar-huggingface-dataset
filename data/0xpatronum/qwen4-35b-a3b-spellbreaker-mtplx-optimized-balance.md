# 0xPatronum/Qwen4-35B-A3B-Spellbreaker-MTPLX-Optimized-Balance

## Resumen

Qwen4-35B-A3B-Spellbreaker-MTPLX-Optimized-Balance es un paquete de pesos cuantizados en formato MLX, publicado por 0xPatronum, que empaqueta el modelo comunitario benthecarman/Qwen4-35B-A3B-uncensored ("Spellbreaker") para su ejecución en Apple Silicon mediante el runtime MTPLX. Se trata de un modelo de arquitectura MoE (Mixture of Experts) de la familia Qwen4, con 35.000 millones de parámetros totales y 3.000 millones activos por token, derivado de una versión "uncensored" a la que se han eliminado los mecanismos de rechazo.

El paquete aplica una receta de cuantización mixta bautizada como `qwen4-optimized-balance`: cuerpo principal en 6 bits afín (grupo 64), tensores editados por Spellbreaker en 8 bits, cabeza MTP en 8 bits y tabla n-gram PLE en 4 bits. Además, incorpora un block drafter DFlash2 de RadixArk para decodificación especulativa sin pérdida, lo que eleva el throughput en Apple Silicon hasta unos 84 tok/s en contextos de 7K a 64K con caché KV en 8 bits.

Su relevancia radica en que demuestra el ecosistema de cuantización y optimización para Apple Silicon alrededor de modelos MoE grandes, con una receta reproducible (MTPLX Forge) y con decodificación especulativa verificada por el modelo principal. Es un artefacto de inferencia, no un modelo entrenado desde cero: hereda las capacidades del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer con atención lineal (GDN) y atención completa; Qwen4 MoE |
| Parametros totales | 35B (según denominación del modelo; recuento sin verificar) |
| Parametros activos | 3B (según denominación A3B) |
| Longitud de contexto | No disponible (la model card menciona pruebas hasta 64K) |
| Tipos de cuantizacion | 6-bit afín grupo 64 (cuerpo), 8-bit (tensores Spellbreaker, cabeza MTP), 4-bit (tabla n-gram PLE) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors |
| Tamano en disco | ~45 GB |
| Memoria recomendada | 64 GB |
| Libreria | mlx |
| Pipeline | image-text-to-text |
| Modelo base | benthecarman/Qwen4-35B-A3B-uncensored |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE de la familia Qwen4 con 35B parámetros totales y 3B activos, que combina capas de atención completa con capas de atención lineal (denominadas GDN en la documentación del paquete). El paquete de 0xPatronum no entrena el modelo: aplica una receta de cuantización mixta construida con MTPLX Forge (`qwen4-optimized-balance`, receta JSON personalizada; según el autor no existe un nivel Balance oficial de Qwen4).

La innovación principal es la integración de un block drafter DFlash2 de RadixArk en el directorio `block_drafter/`, que permite decodificación especulativa sin pérdida: el modelo principal verifica cada token propuesto. La cuantización es selectiva: el cuerpo queda en 6 bits, pero los tensores que Spellbreaker editó (proyecciones q/k/v/o de atención completa y `in_proj_qkv`/`out_proj` de atención lineal) se mantienen en 8 bits, y la cabeza MTP también en 8 bits, mientras que la tabla n-gram PLE baja a 4 bits. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), lo que implica capacidades de visión.
- Razonamiento y generación de código heredados del modelo base Qwen4.
- Decodificación especulativa con verificación por el modelo principal (sin pérdida de calidad).
- Ejecución optimizada en Apple Silicon mediante MLX y MTPLX.
- Comportamiento sin rechazos ("uncensored"): el modelo no aplica filtros de seguridad por defecto.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el paquete está diseñado para ejecutarse con `mtplx serve` en equipos con 64 GB de memoria unificada, ofreciendo entre 77 y 84 tok/s con especulación activada, lo que lo hace viable para asistentes interactivos locales sin GPU dedicada.
- Asistente conversacional de contexto largo: con caché KV en 8 bits y rendimiento estable entre 7K y 64K tokens, es adecuado para sesiones de chat prolongadas o análisis de documentos extensos en local.
- Procesamiento de imagen y texto: al declarar pipeline `image-text-to-text`, puede emplearse en tareas de descripción de imágenes, extracción de información de capturas o documentos escaneados, siempre que el modelo base lo soporte.
- Investigación sobre cuantización mixta: la receta (6/8/4 bits por tipo de tensor) sirve como referencia reproducible para estudiar el impacto de la precisión selectiva en modelos MoE.
- Evaluación de decodificación especulativa: el block drafter DFlash2 incluido permite medir ganancias de throughput con verificación exacta, útil para benchmarking de técnicas de aceleración en Apple Silicon.
- Desarrollo de aplicaciones sin restricciones de contenido: para casos donde se requiere un modelo sin rechazos (por ejemplo, investigación sobre seguridad o generación creativa sin filtros), con la responsabilidad legal que ello implica.
- Despliegue en pipelines de generación aumentada por recuperación (RAG): el contexto largo y el throughput sostenido permiten alimentar el modelo con múltiples fragmentos recuperados en una sola pasada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento proporcionados son de velocidad de inferencia en Apple Silicon con MTPLX 3.0.0 y `--speculation auto`:

| Escenario | Velocidad |
|---|---|
| Prompts cortos (con especulación) | ~77 tok/s |
| Contexto 7K–64K, KV cache 8-bit (con especulación) | ~84 tok/s |
| Decodificación sin especulación | ~50 tok/s |

## Requisitos de hardware

- Memoria recomendada por el autor: 64 GB (memoria unificada en Apple Silicon).
- Tamaño en disco: ~45 GB.
- Plataforma objetivo: Apple Silicon (MLX); no está pensado para GPU NVIDIA.
- Cabe en Mac con 64 GB o más de memoria unificada (por ejemplo, Mac Studio o MacBook Pro de gama alta); no cabe en configuraciones de 16 o 32 GB.
- Despliegue: runtime MTPLX (`mtplx serve --model ./Spellbreaker-Balance --speculation auto --kv-quant q8`); descarga con `hf download`.
- Throughput estimado: 77–84 tok/s con especulación; ~50 tok/s sin ella.
- VRAM/GPU dedicada: no disponible (el paquete es específico de Apple Silicon).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Spellbreaker-MTPLX-Optimized-Balance | 35B totales / 3B activos | No disponible (probado hasta 64K) | MLX safetensors, 6/8/4 bits | Apache-2.0 | Incluye drafter DFlash2; ~45 GB |
| Qwen4-35B-A3B-Spellbreaker-MTPLX-Optimized-Speed | 35B totales / 3B activos | No disponible | MLX safetensors | Apache-2.0 | Variante orientada a velocidad del mismo autor |
| Qwen4-35B-A3B-Spellbreaker-MTPLX-Optimized-Quality | 35B totales / 3B activos | No disponible | MLX safetensors | Apache-2.0 | Variante orientada a calidad del mismo autor |
| benthecarman/Qwen4-35B-A3B-uncensored | 35B totales / 3B activos | No disponible | No disponible | No disponible | Modelo base sin cuantizar del paquete |

No se dispone de datos de benchmarks ni de especificaciones detalladas de las variantes Speed y Quality más allá de su nombre y enlace.

## Limitaciones y advertencias

- El modelo tiene los rechazos eliminados ("uncensored"): puede generar contenido dañino o inapropiado; el usuario es responsable de su uso, según advierte el autor.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones que lo cuantifiquen.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingüe.
- Longitud de contexto oficial no disponible; el autor solo reporta pruebas de rendimiento hasta 64K.
- El recuento de parámetros (35B/3B) no está verificado y no debe inferirse el tamaño de pesos o VRAM a partir de él; el dato fiable es el tamaño en disco (~45 GB).
- Es un artefacto de cuantización para Apple Silicon: no es portable a GPU NVIDIA ni a otros runtimes sin reconversión.
- La decodificación especulativa depende del block drafter DFlash2 incluido; sin él, el rendimiento cae a ~50 tok/s.
- La licencia Apache-2.0 se hereda de Qwen4-35B-A3B y del release Spellbreaker; conviene verificar las condiciones del modelo base antes de uso comercial.
- El modelo base es una modificación comunitaria ("uncensored") de Qwen4: no es un release oficial del equipo Qwen.

## Enlaces

- Hugging Face: https://huggingface.co/0xPatronum/Qwen4-35B-A3B-Spellbreaker-MTPLX-Optimized-Balance
- Modelo base: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Variante Speed: https://huggingface.co/0xPatronum/Qwen4-35B-A3B-Spellbreaker-MTPLX-Optimized-Speed
- Variante Quality: https://huggingface.co/0xPatronum/Qwen4-35B-A3B-Spellbreaker-MTPLX-Optimized-Quality
- Block drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio MTPLX: https://github.com/youssofal/MTPLX
