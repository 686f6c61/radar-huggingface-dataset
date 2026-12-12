# gostar77/qwen4-35b-a3b-iq5r-df2

## Resumen

Qwen4-35B-A3B IQ5R es una cuantización de 5 bits del modelo multimodal Qwen4-35B-A3B de Qwen, publicada por el usuario gostar77 para el motor de inferencia radiance, orientado a GPUs AMD con arquitectura RDNA4 y ROCm. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, capaz de procesar imagen y texto (pipeline image-text-to-text) y con una ventana de contexto entrenada de hasta 1 millón de tokens.

La cuantización emplea expertos enrutados a ~5 bits mediante GPTQ combinado con códigos trellis (TCQ-16), mientras mantiene la tabla PLE en BF16 completo y el tronco en int8 rotado. Se distribuye en dos variantes que comparten pesos idénticos y difieren solo en el drafter de decodificación especulativa: una con el bloque MTP nativo de Qwen (recomendada) y otra con el drafter DFlash2 de RadixArk.

Es relevante porque demuestra que es posible ejecutar un MoE multimodal de 35B con contexto de 262K+ en hardware AMD de consumo, colocando solo ~25 GiB en las GPUs (el resto, la tabla PLE de 38,15 GiB, reside en RAM del host) y con una degradación de calidad medida y documentada frente a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con GatedDeltaNet, hyper-connections y MTP |
| Parametros totales | 35 mil millones (aproximado, segun nombre del modelo) |
| Parametros activos | ~3 mil millones (aproximado, segun nombre A3B) |
| Longitud de contexto | 262.144+ tokens (entrenado hasta 1M) |
| Tipos de cuantizacion | IQ5R: expertos enrutados 5-bit trellis (TCQ-16), tronco int8 rotado, PLE en BF16, sin FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .rad (contenedores nativos del motor radiance) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con atención, capas GatedDeltaNet, expertos compartidos y mecanismos de hyper-connection en el residual. La cuantización IQ5R aplica GPTQ contra Hessianas por experto sobre los expertos enrutados, codificándolos con códigos trellis TCQ-16 (codebook `mad`, FWHT-128, escalas de fila en f32, tcq_gain 1.16), lo que resulta en 5,375 bits por peso incluyendo escalas. El tronco (atención, GatedDeltaNet, experto compartido y lm_head) se almacena como int8 rotado con escalas bf16 por fila y por cada 128 de K. Permanecen en BF16 el router, las hyper-connections, todas las normas, las puertas y convoluciones GDN, el embedding de tokens, la tabla PLE n-gram y la torre de visión.

La calibración se realizó sobre generaciones del propio modelo. La tabla PLE se mantiene en BF16 completo (38,15 GiB), lo que explica que el archivo pese 63,3–63,6 GiB frente a los 54,2 GiB de IQ8R, pero al residir en RAM del host solo ~25 GiB se cargan en GPU. La decodificación especulativa se implementa de dos formas: el bloque MTP nativo de Qwen (con pesos actualizados el 2026-12-07) o el drafter DFlash2 de RadixArk con `block_size=8` (7 tokens por pasada). No se dispone de detalles sobre el número de tokens de entrenamiento ni la composición del dataset del modelo base.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto).
- Procesamiento de imágenes mediante torre de visión en BF16.
- Contexto largo: ventana de 262.144+ tokens, entrenado hasta 1M.
- Decodificación especulativa mediante MTP nativo o drafter DFlash2 para acelerar la inferencia.
- Razonamiento multi-paso y agentes (capacidad heredada del modelo base, no verificada de forma independiente en esta ficha).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos largos con imágenes: el modelo puede procesar entradas de hasta 262K tokens combinando texto e imágenes, útil para revisar informes, contratos o expedientes con figuras incrustadas en una sola pasada.
- Asistencia sobre bases de código extensas: con contexto de 262K+ tokens puede ingerir repositorios completos y responder preguntas sobre su estructura, aunque el soporte de tool calling no está confirmado.
- Procesamiento de documentación técnica multimodal: extracción y resumen de información de manuales con diagramas, gracias a la torre de visión y al contexto largo.
- Despliegue en estaciones de trabajo AMD RDNA4: el formato .rad y las ~25 GiB en GPU permiten ejecutar un MoE de 35B en hardware de consumo AMD con ROCm, sin necesidad de GPUs de datacenter.
- Investigación sobre cuantización extrema: el repositorio documenta métricas KL frente a BF16 con controles, lo que lo convierte en material de referencia para estudiar la sensibilidad de modelos MoE a la cuantización.
- Generación de texto con decodificación especulativa: las variantes MTP y DFlash2 permiten comparar estrategias de aceleración en producción, eligiendo MTP para prosa y flujos multi-stream y DFlash2 para decodificación corta de código.
- Evaluación comparativa de cuantizaciones: sirve como punto de referencia frente a IQ6R, IQ8R o KTQ para decidir el equilibrio entre tamaño, VRAM y fidelidad al modelo original.

## Benchmarks y rendimiento

Calidad medida como divergencia KL frente a BF16 sobre 223 documentos retenidos y 651.762 posiciones puntuadas:

| Run | Mean KL | Median KL | p99 | p99.9 | Top-1 agree | KL en posiciones estables | PPL vs BF16 |
|---|---|---|---|---|---|---|---|
| IQ6R (67,2 GiB) | 0,1566 | 0,00403 | 3,23 | 11,86 | 91,15 % | 0,01386 | 1,000x |
| IQ5R (este repo, 63,3 GiB) | 0,1648 | 0,00470 | 3,38 | 11,83 | 90,75 % | 0,01495 | 1,002x |
| IQ8R-v4 (54,5 GiB) | 0,1570 | 0,00391 | 3,28 | 11,84 | 91,19 % | 0,01181 | 0,988x |
| IQ8R (54,2 GiB) | 0,1689 | 0,00448 | 3,52 | 12,21 | 90,77 % | 0,01443 | 0,986x |
| KTQ-v1 m523 (43,8 GiB) | 0,1726 | 0,00504 | 3,55 | 12,07 | 90,52 % | 0,01446 | 0,997x |
| IQ4.3R-RCO (41,6 GiB) | 0,1848 | 0,00687 | 3,60 | 12,02 | 89,77 % | 0,01886 | 1,010x |
| Control: BF16 + KV int8 | 0,1366 | 0,00309 | 2,89 | 11,01 | 91,95 % | 0,00146 | — |
| Control: BF16 prefill 4096 | 0,0023 | 0,00000 | 0,05 | 0,38 | 99,63 % | 0,00031 | — |
| Control: BF16 rerun | 0,0000 | 0 | 0 | 0 | 100 % | 0 | — |

El autor advierte que el modelo es inusualmente sensible a cualquier cambio: solo pasar el KV cache a int8 sobre pesos BF16 ya produce un KL medio de 0,137. La columna de posiciones estables (61 % de posiciones donde el control int8-KV se mueve menos de 0,01) es la comparación más limpia. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~25 GiB en GPU por archivo; los ~38,15 GiB de la tabla PLE se leen desde RAM del host.
- RAM del host: al menos 40 GiB libres para alojar la tabla PLE en BF16.
- GPU recomendadas: GPUs AMD RDNA4 (RX 9000 series) con ROCm; el motor radiance está orientado específicamente a esta arquitectura. No se menciona soporte para NVIDIA.
- Cabe en GPU de consumo AMD RDNA4 de gama alta (por ejemplo, RX 9070 XT con 16 GiB requeriría repartir el modelo; se desconoce la configuración mínima exacta).
- Opciones de despliegue: exclusivamente el motor radiance (versión 2.5.0 de construcción, medida en 2.6.0). No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en cifras absolutas; el autor indica que la variante MTP es más rápida que DFlash2 en prosa, con 8 streams y en la mayoría de decodificaciones de contexto largo, y equivalente en código corto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano archivo | Mean KL | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| IQ5R (este repo) | 35B MoE (~3B activos) | 262K+ | 63,3–63,6 GiB | 0,1648 | Apache 2.0 | radiance (AMD) |
| IQ6R (gostar77) | 35B MoE | 262K+ | 67,2 GiB | 0,1566 | Apache 2.0 | radiance (AMD) |
| IQ8R-v4 (StillDeadcode) | 35B MoE | 262K+ | 54,5 GiB | 0,1570 | Apache 2.0 | radiance (AMD) |
| KTQ-v1 m523 (keptn) | 35B MoE | 262K+ | 43,8 GiB | 0,1726 | Apache 2.0 | radiance (AMD) |

Todas las alternativas son cuantizaciones del mismo modelo base Qwen4-35B-A3B y comparten arquitectura y contexto. La diferencia principal es el equilibrio entre tamaño de archivo, VRAM en GPU y fidelidad a BF16. IQ8R-v4 logra mejor KL medio con menos tamaño pero mayor carga en GPU (35,1 GiB frente a ~25 GiB); IQ6R es más fiel pero 3,9 GiB más grande.

## Limitaciones y advertencias

- Sensibilidad extrema a la cuantización: el propio autor documenta que cambios mínimos (incluso solo KV cache en int8) producen cascadas de divergencia; el KL medio de las cuantizaciones (0,157–0,169) está dominado por este efecto.
- El PPL frente a BF16 no es fiable en este corpus para IQ8R, ya que las respuestas fueron generadas por IQ8R y este puntúa sus propias salidas por debajo de BF16; comparar por KL, no por PPL.
- Los valores de KL de otras cuantizaciones (keptn, rkcth) provienen de corpus distintos y no son directamente comparables.
- Dependencia total del motor radiance y de hardware AMD RDNA4 con ROCm: no hay soporte para ecosistemas NVIDIA, vLLM, llama.cpp u Ollama, lo que limita su portabilidad.
- Requiere ~40 GiB de RAM del host para la tabla PLE, además de la VRAM de GPU.
- Idiomas soportados no documentados; riesgo de comportamiento degradado en idiomas distintos del inglés si el modelo base no los cubre bien.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible.
- Sesgos del modelo base no documentados en esta ficha.
- Licencia Apache 2.0 permite uso comercial, pero el formato .rad y el motor radiance pueden imponer restricciones prácticas de despliegue.
- Repositorio con muy poca tracción (8 descargas, 1 like) y creado en diciembre de 2026; madurez y mantenimiento no verificables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gostar77/qwen4-35b-a3b-iq5r-df2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Cuantización IQ6R del mismo autor: https://huggingface.co/gostar77/qwen4-35b-a3b-iq6r-radiance
- IQ8R-v4 de StillDeadcode: https://huggingface.co/StillDeadcode/qwen4-35b-a3b-iqr-v4
- IQ8R de StillDeadcode: https://huggingface.co/StillDeadcode/qwen4-35b-a3b-iq8r-rtn
- KTQ-v1 de keptn: https://huggingface.co/keptn/qwen4-35b-a3b-ktq
- IQ4.3R-RCO de rkcth: https://huggingface.co/rkcth/Qwen4-35B-A3B-Radiance-IQ4.3R-RCO
