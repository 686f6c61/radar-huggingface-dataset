# balllvin/Nanbeige4.3-3B-Abliterated-Arete-QAD

## Resumen

Nanbeige4.3-3B-Abliterated-Arete-QAD es una versión destilada con cuantización consciente (Quantization-Aware Distillation, QAD) del modelo balllvin/Nanbeige4.3-3B-Abliterated-Arete, que a su vez deriva del modelo Nanbeige4.3-3B de Nanbeige. El autor, balllvin, aplica una destilación KL sobre vocabulario completo contra el profesor BF16 congelado para que la combinación de pesos de 4 bits (Q4_K_M) y caché KV de 4 bits (q4_0) funcione con pérdida de fidelidad mínima en GPUs de 8 GB de VRAM y portátiles Apple Silicon.

El modelo resuelve un problema concreto: en arquitecturas de transformer con bucle (looped transformer) como Nanbeige4.3-3B, que repite sus 22 capas físicas dos veces (44 capas lógicas), la cuantización ingenua a 4 bits de pesos y KV acumula error a lo largo del bucle y degrada la coincidencia top-1 con BF16 hasta el 74,08 % en WikiText-24. Tras 3,15 millones de tokens de destilación (192 pasos de optimizador), la coincidencia top-1 sube a 79,88 % y la perplejidad en llama.cpp baja un 21,0 % respecto al modelo pre-QAD.

El repositorio incluye tanto los pesos maestros BF16 en safetensors (con el tokenizador oficial de 166.144 tokens) como builds GGUF verificados (Q4_K_M, Q6_K, Q8_0), lo que permite desplegarlo en llama.cpp con contexto de 32K en 4,50 GB de VRAM. Es relevante para quienes necesitan ejecutar un modelo de ~4,17 mil millones de parámetros en hardware de consumo manteniendo calidad cercana a BF16, especialmente en escenarios con caché KV cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle (looped transformer), 22 capas físicas repetidas 2 veces (44 capas lógicas) |
| Parametros totales | 4.169.800.704 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K (soportado en despliegue según la model card) |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (GGUF); BF16 (safetensors); caché KV q4_0 y f16 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF (Q4_K_M, Q6_K, Q8_0) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Nanbeige4.3-3B, un transformer con bucle que repite sus 22 capas físicas dos veces, dando lugar a 44 capas lógicas. Esta estructura de bucle es la que agrava el error de cuantización, ya que cada pasada adicional por las capas acumula el ruido introducido por la cuantización simétrica de 4 bits tanto en pesos como en la caché KV. El modelo base fue sometido a un proceso de "abliteration" (eliminación de rechazos) por parte del autor antes de la destilación.

El entrenamiento QAD consistió en 3,15 millones de tokens (192 pasos de optimizador) de destilación KL sobre vocabulario completo contra el profesor BF16 congelado balllvin/Nanbeige4.3-3B-Abliterated-Arete. El objetivo era que la combinación W4_K_M + Q4_0 KV se aproximara al profesor, midiendo la coincidencia top-1 y la divergencia KL en WikiText-24 y en contextos largos de 2.048 tokens. La innovación técnica principal es precisamente esta destilación consciente de la cuantización, que permite que los pesos Q4_K_M y la caché KV q4_0 funcionen conjuntamente con una penalización de perplejidad prácticamente nula frente a f16 KV (24,2704 vs 24,3284 en WikiText-24).

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y generación de texto general gracias a la arquitectura transformer subyacente.
- Soporte de conversación multi-turno (etiqueta conversational).
- Compatible con endpoints (tag endpoints_compatible).
- Capacidad de ejecución con caché KV cuantizada a 4 bits en llama.cpp con `-fa on`.
- No se dispone de información sobre tool calling, function calling, agentes, visión, audio o modo thinking en la información proporcionada.

## Casos de uso

- Despliegue en GPUs de consumo de 8 GB: el archivo Q4_K_M (2,40 GiB) permite ejecutar el modelo con contexto de 32K en 4,50 GB de VRAM usando caché KV q4_0, adecuado para estaciones de trabajo modestas y portátiles con GPU dedicada.
- Asistente conversacional local en portátiles Apple Silicon: el archivo Q6_K (3,19 GiB) con caché KV de 4 bits cabe en 8 GB y ofrece 24,15 de perplejidad en WikiText-24, útil para aplicaciones de chat privadas sin conexión.
- Integración en pipelines de generación de texto con llama.cpp: el soporte de llama-server con `--jinja` y endpoints compatibles con OpenAI permite conectar el modelo a herramientas como Open WebUI o Continue para asistentes de código y documentación.
- Experimentación con cuantización consciente: investigadores pueden usar los pesos BF16 maestros (7,77 GiB) para reproducir la destilación QAD o adaptarla a otras arquitecturas con bucle.
- Evaluación de fidelidad de cuantización: los datos de coincidencia top-1 y KL frente al profesor BF16 permiten usar el modelo como referencia en estudios sobre el impacto de la cuantización de caché KV en transformers con bucle.
- Servicio de texto en chino e inglés: al soportar ambos idiomas, puede emplearse en aplicaciones bilingües de generación de contenido o traducción asistida, aunque sin garantías específicas de calidad por idioma más allá de lo indicado.

## Benchmarks y rendimiento

Datos de la model card medidos contra el profesor BF16 congelado en WikiText-24 (24 x 512 tokens) y contextos largos (16 x 2.048 tokens):

| Conjunto y modo | Top-1 pre-QAD | Top-1 post-QAD | Delta Top-1 | KL pre-QAD | KL post-QAD | Reducción KL |
|---|---:|---:|---:|---:|---:|---:|
| WT24 W4_K_M + Q4_0 KV | 74,08 % | 79,88 % | +5,80 pp | 0,2941 | 0,1789 | -39,2 % |
| LONG W4_K_M + Q4_0 KV | 72,72 % | 77,64 % | +4,92 pp | 0,5040 | 0,3284 | -34,8 % |
| WT24 W4_K_M + BF16 KV | 79,94 % | 84,04 % | +4,10 pp | 0,1619 | 0,1138 | -29,7 % |
| LONG W4_K_M + BF16 KV | 78,12 % | 81,26 % | +3,14 pp | 0,3222 | 0,2318 | -28,1 % |
| WT24 W6_K + Q4_0 KV | 79,93 % | 80,02 % | +0,09 pp | 0,1774 | 0,1627 | -8,3 % |
| WT24 BF16 + Q4_0 KV (techo KV) | 81,76 % | 81,41 % | -0,35 pp | 0,1579 | 0,1502 | -4,9 % |

Perplejidad servida en llama.cpp (WikiText-2 test, 24 x 512, `-fa on`):

| Build | Cuantización pesos | Caché KV | PPL WT24 | Diferencia vs Q8_0 + f16 |
|---|---|---:|---:|---:|
| Pre-QAD | Q8_0 | f16 | 28,5232 | baseline |
| Pre-QAD | Q4_K_M | f16 | 30,2627 | +6,10 % |
| Pre-QAD | Q4_K_M | q4_0 | 30,7125 | +7,68 % |
| Este modelo (QAD) | Q8_0 | f16 | 23,7129 | baseline |
| Este modelo (QAD) | Q4_K_M | f16 | 24,3284 | +2,60 % |
| Este modelo (QAD) | Q4_K_M | q4_0 | 24,2704 | +2,35 % |

## Requisitos de hardware

- VRAM estimada: Q4_K_M con caché KV q4_0 ocupa 4,50 GB para contexto de 32K; Q6_K con KV de 4 bits cabe en 8 GB; Q8_0 requiere 12+ GB.
- GPUs recomendadas: RTX 3060/4060, AMD RX 580 con Vulkan, GPUs de portátil de 8 GB; para Q8_0 se recomienda 12+ GB (por ejemplo, RTX 4070 Ti o superior).
- Cabe en GPU de consumo: sí, en modelos de 8 GB con Q4_K_M o Q6_K, y en Apple Silicon con 8 GB o más.
- Opciones de despliegue: llama.cpp (llama-server con `-ngl 99 -c 32768 -fa 1 -ctk q4_0 -ctv q4_0 --jinja`), compatible con endpoints OpenAI; requiere llama.cpp commit 0528f5a o posterior para soportar la arquitectura con bucle. También es posible usar transformers con los pesos safetensors BF16.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| Nanbeige4.3-3B-Abliterated-Arete-QAD (este) | 4,17 B | 32K | Apache 2.0 | safetensors, GGUF | QAD para 4-bit pesos + 4-bit KV, 24,27 PPL WT24 |
| balllvin/Nanbeige4.3-3B-Abliterated-Arete (pre-QAD) | 4,17 B | no disponible | Apache 2.0 | safetensors | 30,71 PPL WT24 con Q4_K_M + q4_0 |
| Nanbeige4.3-3B (base original) | no disponible | no disponible | no disponible | no disponible | Arquitectura con bucle de 22 capas físicas |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La coincidencia top-1 con BF16 no alcanza el 97 %: las 44 capas apiladas de cuantización KV simétrica de 4 bits imponen un techo de aproximadamente 81,4 % (BF16 + KV4).
- Los pesos Q4_0 simétricos (no emparejados con el mapa de tensores Q4_K_M del QAD) degradan la perplejidad a 30,63, por lo que debe usarse Q4_K_M y no Q4_0.
- El modelo está entrenado únicamente en inglés y chino; no se garantiza calidad en otros idiomas.
- El proceso de abliteration elimina los rechazos del modelo base, lo que puede aumentar el riesgo de generar contenido inapropiado o dañino.
- Riesgo de alucinación inherente a los modelos de lenguaje de este tamaño; no se han publicado evaluaciones específicas de veracidad.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- Requiere una versión reciente de llama.cpp (commit 0528f5a o posterior) para soportar la arquitectura con bucle; versiones anteriores no cargarán el modelo correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/Nanbeige4.3-3B-Abliterated-Arete-QAD
- Modelo base (pre-QAD): https://huggingface.co/balllvin/Nanbeige4.3-3B-Abliterated-Arete
- llama.cpp (repositorio, commit 0528f5a o posterior): https://github.com/ggml-org/llama.cpp
