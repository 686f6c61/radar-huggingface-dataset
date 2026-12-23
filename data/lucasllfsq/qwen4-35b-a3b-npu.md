# lucasllfsQ/Qwen4-35B-A3B-NPU

## Resumen

Qwen4-35B-A3B-NPU es una requantización del modelo Qwen4-35B-A3B (arquitectura MoE con 35 000 millones de parámetros totales y aproximadamente 3000 millones activos, según el propio nombre del repositorio) publicada por el usuario lucasllfsQ en Hugging Face. El objetivo no es mejorar el modelo original, sino adaptar sus pesos a los tipos de cuantización que la NPU del Snapdragon X Elite (HTP v73) ejecuta con rapidez mediante GenieX v0.12.2: q2_k, q3_k, q4_k, q4_0 e iq4_nl.

El punto de partida es el GGUF Q8_0 de `unsloth/Qwen4-35B-A3B-GGUF`, sobre el que se aplica una asignación de precisión por tensor guiada por imatrix (400 bloques de 512 tokens con datos de agente, herramientas, código, matemáticas, portugués e inglés). Las variantes denominadas "núcleo q4_k" fijan q4_k en atención, SSM, hiper-conexiones, experto compartido, cabeza y embedding, y reparten el presupuesto restante entre los expertos. El repositorio ocupa 83,3 GB e incluye únicamente las variantes de 13,5 GiB; las de 11,5 y 12,5 GiB se midieron y se borraron para liberar espacio.

La relevancia es práctica: permite ejecutar un modelo MoE de 35B en un portátil con 16 GB de RAM usando la NPU, con una degradación controlada medida en KLD frente al Q8_0 original. La versión recomendada por el autor es la de 13,5 GiB con núcleo q4_k, con KLD medio de 0,2014 y PPL de 4,533 frente a 4,341 del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con componentes SSM e hiper-conexiones (según la model card) |
| Parametros totales | 35B (según el nombre del repositorio) |
| Parametros activos | A3B, aproximadamente 3B (según el nombre del repositorio) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q2_k, q3_k, q4_k, q4_0, iq4_nl (los que ejecuta la NPU HTP v73) |
| Idiomas soportados | no disponible (el dataset de calibración incluye portugués e inglés) |
| Licencia | no disponible |
| Formato de pesos | GGUF (shards de 2 ficheros) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un MoE de 35B parámetros totales con unos 3B activos por token. La model card menciona explícitamente capas de atención, capas SSM, hiper-conexiones, un experto compartido, cabeza de salida y embedding como componentes diferenciados a la hora de asignar precisión. No se proporcionan detalles sobre el número de capas, dimensión oculta, número de expertos ni longitud de contexto.

El entrenamiento del modelo base no se describe en la información disponible. Lo que sí se documenta es el proceso de requantización: se parte del Q8_0 de unsloth, se construye una imatrix con 400 bloques de 512 tokens cubriendo agente/herramientas, código, matemáticas, portugués e inglés, y se usa `llama-quantize --target-size` para elegir el tipo de cuantización por tensor. La innovación técnica es la estrategia "núcleo q4_k": proteger con q4_k los tensores por los que pasa toda la información (atención, SSM, hiper-conexiones, experto compartido, cabeza y embedding) y dejar que los expertos absorban el resto del presupuesto de bits. Según las mediciones del autor, esta estrategia reduce el KLD medio de 0,4057 a 0,2359 en el objetivo de 12,5 GiB y de 0,3214 a 0,2014 en el de 13,5 GiB.

## Capacidades

- Generación de texto y razonamiento en el modelo base Qwen4-35B-A3B (capacidades heredadas, no verificadas en esta ficha).
- Soporte de agente y uso de herramientas: el dataset de calibración incluye datos de agente y herramientas, lo que sugiere que el modelo base está orientado a ese uso.
- Generación de código y matemáticas: presentes en el dataset de calibración.
- Multilingüe parcial: el dataset de calibración cubre portugués e inglés; no hay lista oficial de idiomas.
- Ejecución en NPU Snapdragon X Elite mediante GenieX v0.12.2 y llama.dll en modo `LLAMA_LAZY_MODE=on`.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistente local en portátil con Snapdragon X Elite: el modelo se ejecuta en la NPU con 13,5 GiB de pesos y aproximadamente 15,7 GB de RAM, lo que permite tener un asistente conversacional sin conexión en un equipo de 16 GB.
- Automatización de agentes con herramientas en local: el dataset de calibración incluye datos de agente y herramientas, y el formato GGUF es compatible con llama.cpp, por lo que se puede integrar en flujos de function calling ejecutados en el propio portátil.
- Generación de código asistida sin nube: para entornos con requisitos de privacidad, el modelo puede servir como autocompletado o chat de código en local, aceptando la degradación de calidad respecto al Q8_0 (KLD medio 0,20 en la versión recomendada).
- Procesamiento de texto en portugués e inglés: el ajuste por imatrix incluye ambos idiomas, lo que lo hace adecuado para tareas de resumen, traducción o redacción en esos idiomas en equipos de bajos recursos.
- Evaluación de cuantizaciones en NPU: el repositorio documenta KLD, PPL y coincidencia top-1 por variante, por lo que sirve como referencia para decidir qué presupuesto de bits usar en HTP v73.
- Despliegue en entornos educativos o de investigación con hardware limitado: al caber en 16 GB de RAM, permite experimentar con un MoE de 35B sin GPU dedicada.
- Prototipado de pipelines de inferencia con llama.cpp y GenieX: útil para validar integraciones antes de pasar a un modelo de mayor precisión o a hardware con GPU.

## Benchmarks y rendimiento

La model card incluye métricas de degradación por cuantización (KLD y PPL frente al Q8_0 original, PPL base 4,341; PPL del Q8_0 de referencia 4,3515). No hay benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Versión | Archivo (GB) | RAM portátil (GB) | Expertos | Bits/peso expertos | NPU ms/token (est.) | tok/s (est.) | KLD medio | KLD p99 | Top-1 igual (%) | PPL(Q) | Veredicto |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 11,5 GiB (borrada) | 12,35 | 13,56 | q2_k 89% · q3_k 11% | 2,713 | 58,8 | 17,0 | 1,032 | 6,791 | 67,78 | 9,127 | flojo |
| 12,5 GiB (borrada) | 13,42 | 14,64 | q2_k 66% · q3_k 30% · q4_k 4% | 2,947 | 56,9 | 17,6 | 0,4057 | 4,271 | 77,92 | 5,23 | flojo |
| 12,5 GiB (núcleo q4_k) | 13,4 | 14,61 | q2_k 74% · q3_k 26% | 2,835 | 58,0 | 17,2 | 0,2359 | 2,925 | 82,86 | 4,61 | aceptable |
| 13,5 GiB (borrada) | 14,5 | 15,71 | q3_k 48% · q2_k 43% · q4_k 9% | 3,183 | 56,2 | 17,8 | 0,3214 | 3,634 | 81,02 | 4,918 | flojo |
| 13,5 GiB (núcleo q4_k) | 14,47 | 15,69 | q2_k 50% · q3_k 43% · q4_k 7% | 3,102 | 57,4 | 17,4 | 0,2014 | 2,393 | 84,22 | 4,533 | aceptable |

Las velocidades son estimaciones a partir de mediciones del HTP v73 por tipo de cuantización, no medidas en dispositivo real. El KLD se calculó contra el Q8_0 original en 32 bloques de 512 tokens.

## Requisitos de hardware

- VRAM/RAM estimada: entre 13,56 GB y 15,71 GB de RAM de portátil según la variante; la recomendada (13,5 GiB núcleo q4_k) requiere aproximadamente 15,69 GB.
- GPU recomendadas: no aplica directamente; el modelo está pensado para la NPU HTP v73 del Snapdragon X Elite. En GPU, al ser GGUF, podría ejecutarse con llama.cpp, pero no hay datos de rendimiento.
- ¿Cabe en GPU de consumo? No hay mediciones; con 13,5 GiB de pesos, cabría en GPUs de 16 GB o más (por ejemplo, RTX 4080/4090) si se usa llama.cpp, aunque no está verificado.
- Opciones de despliegue: GenieX v0.12.2 con llama.dll en modo `LLAMA_LAZY_MODE=on`; compatible con llama.cpp por el formato GGUF.
- Latencia y throughput estimados: 57,4 ms/token y 17,4 tok/s para la versión recomendada, según estimaciones del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NPU (13,5 GiB núcleo q4_k) | 35B totales / ~3B activos | no disponible | KLD medio 0,2014 vs Q8_0; 17,4 tok/s est. en NPU | no disponible | Hugging Face (lucasllfsQ) |
| unsloth/Qwen4-35B-A3B-GGUF (Q8_0) | 35B totales / ~3B activos | no disponible | Referencia de calidad (PPL 4,3515) | no disponible | Hugging Face (unsloth) |
| Qwen4-35B-A3B-NPU 12,5 GiB núcleo q4_k | 35B totales / ~3B activos | no disponible | KLD medio 0,2359; 17,2 tok/s est. | no disponible | Hugging Face (lucasllfsQ) |

No se dispone de datos de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: incluso la versión recomendada tiene KLD p99 de 2,393 y solo un 84,22 % de coincidencia top-1 con el Q8_0 original.
- Las variantes de 11,5 y 12,5 GiB sin núcleo q4_k fueron descartadas por el autor como "flojas"; no deben usarse en producción.
- Las velocidades son estimaciones por tipo de cuantización, no mediciones reales en dispositivo.
- No se especifica la licencia del modelo ni del repositorio, lo que impide confirmar si el uso comercial está permitido.
- No hay lista oficial de idiomas soportados; el ajuste por imatrix solo cubre portugués e inglés.
- No se documenta la longitud de contexto, lo que limita el diseño de aplicaciones que dependan de ventanas largas.
- El uso requiere hardware específico (Snapdragon X Elite con HTP v73) y GenieX v0.12.2; fuera de ese entorno el rendimiento no está garantizado.
- El procedimiento de uso implica descargar un segundo shard de unsloth y renombrarlo, lo que añade pasos manuales y riesgo de error de configuración.
- No hay datos de sesgos ni de alucinación específicos de esta requantización.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lucasllfsQ/Qwen4-35B-A3B-NPU
- Modelo base GGUF de referencia: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
