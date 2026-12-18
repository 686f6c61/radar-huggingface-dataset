# grokked-it/Mistral-5-Nano-95B-A7B-Preview-GGUF

## Resumen

Mistral 5 Nano 95B-A7B Preview es un modelo de lenguaje multimodal de tipo Mixture of Experts (MoE) desarrollado por Mistral AI, distribuido en esta ficha como cuantizaciones GGUF no oficiales creadas por el usuario grokked-it. El modelo combina 98.492.739.727 parámetros totales con aproximadamente 7.000 millones activos por token (de ahí la denominación A7B), lo que permite una inferencia eficiente pese al tamaño total del modelo. Su arquitectura híbrida incluye solo 8 capas de atención de 72 totales, con una única cabeza KV de 256 dimensiones, lo que reduce drásticamente el coste de la caché KV en contextos largos.

El modelo está diseñado para tareas de imagen-texto-a-texto (pipeline `image-text-to-text`), razonamiento y conversación, e incluye un modo de razonamiento configurable mediante `reasoning_effort`. La relevancia de esta ficha radica en que ofrece builds GGUF listos para llama.cpp, incluyendo una versión casi sin pérdida (MXFP4-Q8_0) y una versión más comprimida (IQ3_M) con matriz de importancia, lo que facilita su despliegue en hardware de consumo o estaciones de trabajo con memoria unificada.

La licencia es la Mistral 5 Ecosystem Open-Weight License, una licencia MIT modificada con restricciones para servicios "Model as a Service" y para grupos con ingresos superiores a 1.000 millones de dólares en 12 meses.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) híbrida con atención y SSM; 72 capas, 8 con atención (1 cabeza KV de 256 dimensiones) |
| Parámetros totales | 98.492.739.727 (~98,5B) |
| Parámetros activos | ~7B (denominación A7B) |
| Longitud de contexto | 131.072 tokens (configurado en las pruebas) |
| Tipos de cuantización | MXFP4-Q8_0 (expertos en MXFP4, resto Q8_0), IQ3_M (expertos IQ3_S, atención/SSM/shared-expert Q8_0, FFN denso Q4_K), mmproj F16 para visión |
| Idiomas soportados | No disponible (la calibración de imatrix usó prompts en 24 idiomas) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (MIT modificada con restricciones) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un Mixture of Experts con 98,5B parámetros totales y ~7B activos, organizado en 72 capas de las cuales solo 8 emplean atención, cada una con una única cabeza KV de 256 dimensiones. El resto de capas utiliza mecanismos SSM (State Space Model), lo que explica que 128k de contexto solo consuman aproximadamente 1,5 GB de caché KV. Los 512 expertos enrutados concentran cerca del 98% de los pesos y Mistral ya los distribuye en formato MXFP4 (4,25 bits), lo que reduce el coste de almacenamiento desde el origen.

Las cuantizaciones GGUF se generaron con `convert_hf_to_gguf.py --mistral-format`, seguido de una matriz de importancia (`llama-imatrix`) calculada sobre 219 fragmentos de 512 tokens (~110k tokens de calibración) que incluían respuestas generadas por el propio modelo en 24 idiomas, código, matemáticas, extracción JSON, tool calls y documentación de llama.cpp. La versión IQ3_M requantiza los expertos de MXFP4 a IQ3_S (3,44 bits), acumulando la pérdida de ambas etapas. El modelo base incluye MTP (Multi-Token Prediction) integrado, aunque en las pruebas en Mac fue más lento con `--spec-type draft-mtp`.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat que acepta `reasoning_effort` con valores `low`, `high` (por defecto) o `max`.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) mediante el codificador de visión y proyector en `mmproj-Mistral-5-Nano-95B-A7B-F16.gguf`.
- Razonamiento de múltiples pasos con modo de esfuerzo configurable.
- Soporte de tool calling / function calling (mencionado en la calibración de imatrix).
- Capacidades multilingües (la calibración cubrió 24 idiomas).
- Extracción estructurada de datos (JSON) y matemáticas.
- Contexto largo de hasta 131.072 tokens con bajo consumo de KV cache.
- Decodificación especulativa mediante MTP integrado (soporte en llama.cpp, con rendimiento variable según hardware).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo (hasta 131k tokens) gracias a su reducida caché KV (~1,5 GB para 128k), lo que permite mantener historiales extensos sin agotar memoria.
- Análisis de documentos con imágenes: al soportar entrada imagen-texto, puede procesar capturas, diagramas o documentos escaneados junto con texto para extracción de información estructurada en JSON.
- Generación de código asistida: con tool calling y modo de razonamiento configurable, puede integrarse en pipelines de CI/CD o asistentes de IDE para revisión y generación de código.
- Despliegue en estaciones de trabajo con memoria unificada: la versión IQ3_M (45,1 GB) cabe en equipos como un MacBook Pro M1 Max de 64 GB, permitiendo inferencia local con 25 tok/s en contexto corto.
- Razonamiento matemático y resolución de problemas: el modo `reasoning_effort=max` permite activar cadenas de razonamiento más profundas para tareas de matemáticas y lógica.
- Extracción de información multilingüe: la calibración en 24 idiomas sugiere capacidad multilingüe útil para procesar y estructurar documentos en varios idiomas.
- Investigación sobre cuantización MoE: los dos builds (MXFP4-Q8_0 e IQ3_M) permiten comparar el impacto de la cuantización de expertos enrutados en calidad y rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor indica explícitamente que no se ha ejecutado comparación de perplejidad ni de benchmarks entre los dos ficheros.

Mediciones de rendimiento en MacBook Pro M1 Max, 64 GB (Metal), con límite GPU elevado a 56 GiB, contexto 131072, un slot y sin codificador de visión cargado:

| Métrica | MXFP4-Q8_0 | IQ3_M |
|---|---|---|
| Decode, contexto corto | 23,5 tok/s | 25,0 tok/s |
| Decode a 116k tokens | 13-15 tok/s | No medido |
| Prefill | 110-160 tok/s | ~160 tok/s a 15k |
| Memoria libre con modelo cargado | ~7% | ~24% |

Se verificó la recuperación de una aguja (needle) situada a dos tercios de un prompt de 116k tokens con el fichero MXFP4-Q8_0.

## Requisitos de hardware

- VRAM/memoria estimada: MXFP4-Q8_0 ocupa 55,2 GB; IQ3_M ocupa 45,1 GB; el proyector de visión F16 suma 3,3 GB adicionales. La caché KV para 128k de contexto consume ~1,5 GB.
- GPU recomendadas: no hay datos específicos para CUDA en la información disponible; las pruebas se realizaron en Apple Silicon (M1 Max, Metal). El autor sugiere probar MTP en CUDA, donde el PR de llama.cpp reporta aceleración.
- Cabe en GPU de consumo: no en GPUs de consumo típicas (24 GB o menos) por el tamaño de los ficheros; requiere memoria unificada o multi-GPU de gama alta.
- Opciones de despliegue: llama.cpp (requiere build de master posterior a 2026-12-17, PR #35028; probado con commit `28c8a81`), `llama-server` con `--mmproj`, `-ngl 99`, `-c 131072`, `--jinja`.
- Latencia y throughput: 23,5-25,0 tok/s en decode a contexto corto y 110-160 tok/s en prefill en M1 Max 64 GB; decode a 116k tokens: 13-15 tok/s.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas con modelos alternativos en la información proporcionada. Alternativas de la misma categoría (MoE multimodal con cuantizaciones GGUF) podrían incluir otros modelos Mistral MoE o modelos como Qwen MoE, pero no hay datos verificables en la información disponible para establecer una comparación rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mistral 5 Nano 95B-A7B Preview (GGUF) | 98,5B totales / ~7B activos | 131.072 | Mistral 5 Ecosystem Open-Weight License | GGUF en este repo; pesos oficiales en mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Alternativas | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Conversión no oficial: estos ficheros GGUF son una conversión no afiliada a Mistral AI; no hay garantía de soporte oficial.
- Requiere llama.cpp de master posterior a 2026-12-17 (PR #35028); ninguna release etiquetada soporta esta arquitectura a fecha de 2026-12-18.
- La versión IQ3_M acumula la pérdida de la cuantización original MXFP4 más la requantización a IQ3_S (3,44 bits); no se ha medido la degradación de calidad frente a MXFP4-Q8_0.
- Algunos tensores de expertos raramente enrutados tuvieron cobertura parcial en la matriz de importancia (99,2-99,8%).
- MTP integrado resultó más lento en Mac (19,4 y 13,8 tok/s con 3 tokens draft; 23,0 y 18,6 con 1, frente a 23,5 sin MTP); el rendimiento en CUDA no está verificado en esta ficha.
- La plantilla de chat rechaza valores de `reasoning_effort` distintos de `low`, `high` o `max` (por ejemplo `medium`) con un error 400.
- Restricciones de licencia: se requiere licencia comercial separada de Mistral si se opera un negocio "Model as a Service" o si los ingresos del grupo superan 1.000 millones de USD en 12 meses.
- Riesgo de alucinación y sesgos: no hay información específica en la documentación disponible; como modelo de lenguaje, es susceptible a alucinaciones, especialmente en contextos largos.
- Idiomas soportados no documentados oficialmente; la calibración cubrió 24 idiomas, pero no hay lista publicada.
- No se han publicado benchmarks de calidad, por lo que la evaluación rigurosa en producción queda pendiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/grokked-it/Mistral-5-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- PR de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/35028
- Licencia: LICENSE.md en el repositorio
