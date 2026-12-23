# dannybastos/Muse-Glimmer-1.5-30B-IQ4R-S-V4-DFlash2-Radiance

## Resumen

Muse Glimmer 1.5 30B IQ4R-S-V4 DFlash2 Radiance es una conversión cuantizada a 4 bits del modelo multimodal Muse-Glimmer-1.5-30B de Meta, empaquetada en un único contenedor `.rad` para el motor de inferencia Radiance. La conversión la firma el usuario dannybastos y no es una publicación oficial de Meta. El contenedor integra el tronco de 29,6B parámetros densos, el codificador visual ViT-G/14, un drafter especulativo DFlash2 y una caché KV en int8, todo dentro de un archivo de 16,60 GiB.

El objetivo de esta ficha es ofrecer una alternativa de despliegue que quepa en una sola GPU de 32 GB (Radeon AI PRO R9700, arquitectura gfx1201) sin renunciar a la torre de visión ni a la decodificación especulativa. El modelo base es un transformer denso de 52 capas con atención deslizante en 39 de ellas y ventana completa en 13, con más de 1M de tokens de contexto y soporte de esfuerzo de razonamiento configurable. La cuantización emplea códigos trellis rotados con transformada FWHT de 128 elementos, lo que permite mantener un pie de 4 bits con mejor compromiso calidad/bits que un int4 convencional.

La relevancia de esta conversión radica en que demuestra que un modelo multimodal de ~30B con contexto de más de un millón de tokens puede ejecutarse en hardware de consumo profesional AMD, con mejoras medibles de throughput (hasta +16% frente a una conversión 4-bit estándar con cabeza BF16) y con la torre de visión descargada a RAM del host para no consumir VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (tronco + ViT-G/14) con drafter especulativo DFlash2 |
| Parametros totales | 29,6B (tronco) + ~2,8B (drafter) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1M+ tokens (13 capas de atención completa, 39 con ventana deslizante de 2.048) |
| Tipos de cuantizacion | IQ4R-S-V4 (4-bit trellis rotado FWHT-128), cabeza int8, torre de visión int8, drafter U3/U2 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con USAGE_POLICY.md adicional) |
| Formato de pesos | `.rad` (contenedor Radiance, 16,60 GiB) |

## Arquitectura y entrenamiento

El tronco es un transformer denso de 52 capas con 32 cabezas de consulta y 2 cabezas KV (GQA 16:1), dimensión de cabeza 128, dimensión oculta 6.656, FFN de 19.968 y vocabulario de 202.048 tokens. De las 52 capas, 39 usan atención deslizante con ventana de 2.048 tokens y 13 usan atención completa, lo que permite escalar el contexto más allá de 1M de tokens sin un coste cuadrático en todas las capas. El modelo base incluye un codificador visual ViT-G/14 para entrada de imagen y texto, y expone niveles de esfuerzo de razonamiento (`low`, `medium`, `high`, `xhigh`).

La conversión cuantiza el tronco con códigos trellis rotados: atención en U4 y MLP en U3, con `tcq=16`, `tcq_code=mad` y `transform=fwht128`, servidos por los kernels trellis del plugin `museglimmer`. La cabeza de salida (`output.weight`) se cuantiza a int8 con grupo 128 y escala bf16, eliminando 1,45 GiB de pesos y reduciendo lecturas por paso de verificación. La torre de visión, su adaptador y la proyección pasan a int8 (escalas bf16 por fila y 128 de K), manteniendo el stem, la tabla posicional, las normas y los sesgos en BF16. El drafter DFlash2 (~2,8B, 5 capas, bloque de 16) se cuantiza con lineales U3 y cabeza de borrador U2. La caché KV usa int8 y las 13 capas de atención completa consumen 6,60 KiB por token, mientras las 39 capas SWA permanecen en la ventana de 2.048.

## Capacidades

- Generación de texto multimodal (`image-text-to-text`) con torre de visión ViT-G/14 integrada.
- Razonamiento con esfuerzo configurable en cuatro niveles (`low`, `medium`, `high`, `xhigh`).
- Contexto largo de más de 1M de tokens gracias a la combinación de atención deslizante y atención completa.
- Decodificación especulativa con drafter DFlash2 de bloques de 16 y ventana adaptativa.
- Cuantización con códigos trellis rotados FWHT de 128 para mejor compromiso calidad/bits que int4 estándar.
- Soporte de inferencia sobre GPU AMD gfx1201 (Radeon AI PRO R9700) mediante el plugin `museglimmer` de Radiance.
- Caché KV en int8 con dimensionamiento consciente de capas SWA.
- Plantilla de chat `muse15.jinja` incluida y horneada en el contenedor.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos largos con imágenes: el modelo puede procesar más de 1M de tokens de contexto junto con entradas visuales, adecuado para revisión de informes extensos con figuras o capturas incrustadas.
- Asistentes de código en local sobre hardware AMD: con 16,60 GiB de pesos y cabeza int8, cabe en una Radeon AI PRO R9700 de 32 GB y permite integrar un asistente de programación sin depender de la nube.
- Procesamiento de imágenes en pipelines de visión por computador: la torre ViT-G/14 en int8 con colocación en RAM del host permite usar el modelo para tareas de descripción, extracción de información visual o VQA sin consumir VRAM adicional.
- Razonamiento de alta precisión con esfuerzo configurable: los niveles `high` y `xhigh` permiten usar el mismo modelo para tareas de matemáticas o lógica compleja cuando se necesita más profundidad de cómputo.
- Despliegue con decodificación especulativa en producción: el drafter DFlash2 con ventana adaptativa y acoplamiento activo alcanza 85–87 tok/s medidos con semilla 42, útil para aplicaciones interactivas con requisitos de latencia estrictos.
- Evaluación de cuantizaciones en investigación: el contenedor incluye la receta exacta (`muse15-iq4r-s-v4-i8head.recipe`) y el script de conversión, lo que facilita reproducir y comparar variantes de cuantización trellis frente a int4 convencional.
- Servicio de chat multimodal con contexto largo en un solo nodo: la caché KV int8 de 6,60 KiB/token en las capas de atención completa permite sostener conversaciones de cientos de miles de tokens en una única GPU de 32 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento medidos son de throughput de inferencia:

| Escenario | Configuración | Throughput |
|---|---|---|
| Prompt de código de 600 tokens, semilla fija | Cabeza BF16 (referencia) | 91 tok/s |
| Prompt de código de 600 tokens, semilla fija | Cabeza int8 | 102–106 tok/s (+12–16%) |
| Semilla 42 | Acoplamiento + 15 tokens especulativos + ventana adaptativa, cabeza BF16 | 85–87 tok/s |
| Semilla 42 | Sin acoplamiento | 79,5 tok/s |
| Semilla 42 | Ventana fija de 15 | Aceptación colapsa a ~12% |

## Requisitos de hardware

- VRAM estimada: 16,60 GiB de pesos en el contenedor `.rad`; con caché KV int8 a 6,60 KiB/token en las 13 capas de atención completa, una GPU de 32 GB deja espacio para 2,1M tokens de caché KV.
- GPU recomendada: Radeon AI PRO R9700 (gfx1201) de 32 GB, que es el objetivo de diseño del contenedor.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada; el contenedor está orientado a gfx1201 y no se documenta compatibilidad con otras arquitecturas.
- Opciones de despliegue: motor Radiance ≥ 2.12.1 con el plugin `museglimmer`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Colocación de la torre de visión: opción `vision-tower-placement: ram` mantiene la torre en RAM del host (1,65 GiB fijados) y libera VRAM para pesos y KV.
- Latencia y throughput: 85–87 tok/s con drafter acoplado y ventana adaptativa; 102–106 tok/s con cabeza int8 en prompt de código de 600 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Motor |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (base BF16) | 29,6B + 2,8B drafter | 1M+ | BF16 | Apache 2.0 | Radiance |
| Muse-Glimmer-1.5-30B-U5-DFlash2-Radiance (Tangenius) | 29,6B + 2,8B drafter | 1M+ | 5-bit | Apache 2.0 | Radiance |
| Esta conversión (IQ4R-S-V4) | 29,6B + 2,8B drafter | 1M+ | 4-bit trellis + int8 cabeza/visión | Apache 2.0 | Radiance ≥ 2.12.1 |

La conversión de Tangenius usa 5 bits para el mismo modelo base, por lo que ocupa más espacio en disco y VRAM pero conserva más precisión. La conversión de dannybastos reduce el pie a 4 bits con códigos trellis rotados y añade cabeza int8 y torre de visión int8, lo que permite caber en 32 GB con margen para 2,1M tokens de KV.

## Limitaciones y advertencias

- No es una publicación oficial de Meta: es una conversión independiente de dannybastos y cualquier problema de calidad debe atribuirse a la cuantización, no al modelo base.
- La cuantización a 4 bits introduce pérdida de precisión frente al BF16 original, aunque el esquema trellis mitiga parte del impacto.
- La plantilla de chat `muse15.jinja` está adaptada de la conversión de Tangenius porque la plantilla original de Meta no parsea en Radiance 2.10.1; puede haber diferencias de comportamiento respecto al modelo base.
- El contenedor está orientado a GPU AMD gfx1201; no se documenta compatibilidad con CUDA ni con otros motores de inferencia.
- La ventana fija de 15 tokens especulativos colapsa la aceptación a ~12%, por lo que el drafter requiere ventana adaptativa y acoplamiento activo para rendir.
- El tamaño del bloque del drafter exige que `n + 1` sea potencia de dos, limitando las opciones a 7 o 15 tokens especulativos.
- La licencia Apache 2.0 se acompaña de un `USAGE_POLICY.md` adicional del modelo base que debe revisarse antes de uso comercial.
- No se documentan idiomas soportados ni sesgos conocidos en la información disponible.
- El riesgo de alucinación no está cuantificado en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dannybastos/Muse-Glimmer-1.5-30B-IQ4R-S-V4-DFlash2-Radiance
- Modelo base BF16: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Política de uso: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Conversión de referencia (5-bit, Tangenius): https://huggingface.co/Tangenius/Muse-Glimmer-1.5-30B-U5-DFlash2-Radiance
