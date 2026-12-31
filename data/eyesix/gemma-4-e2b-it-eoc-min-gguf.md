# Eyesix/gemma-4-E2B-it-eoc-min-GGUF

## Resumen

`Eyesix/gemma-4-E2B-it-eoc-min-GGUF` es una cuantización GGUF de baja precisión (2,24 bits por peso) del modelo instructivo `google/gemma-4-E2B-it` de Google, publicada por el usuario Eyesix el 28 de diciembre de 2026. Forma parte de la serie EoC-Min, cuyo objetivo explícito es reducir el peso en memoria al mínimo viable manteniendo generación coherente en hardware local restringido.

El repositorio contiene un único fichero `gemma-4-E2B-it-eoc-min.gguf` de 1,30 GB (1.301,4 MB), lo que supone una reducción del 86,0 % frente a los 16 bits en BF16 del modelo base. Los pesos completos del modelo base, según los metadatos del Hub, suman 4.647.450.147 parámetros. La cuantización se ha construido a partir de la conversión BF16 GGUF de Unsloth y de su matriz de importancia, con asignación mixta de precisión por capa y pesos de importancia personalizados para los embeddings.

Es relevante ahora porque permite ejecutar un modelo de casi 4,65 mil millones de parámetros en equipos con poca memoria (peak RSS de 1,57 GB con contexto de 4K) manteniendo capacidades de instrucción, razonamiento matemático básico y tool calling, con licencia Apache-2.0 en los metadatos del repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo base es `google/gemma-4-E2B-it`; no se detalla en la información proporcionada) |
| Parámetros totales | 4.647.450.147 (metadatos del Hub) |
| Parámetros activos | No disponible |
| Longitud de contexto | Hasta 32K verificados en Needle-in-a-Haystack (la ventana máxima no se indica explícitamente) |
| Tipos de cuantización | GGUF con asignación mixta por capa; 2,240 bits por peso en el fichero publicado |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (metadatos); el autor indica que deriva de la Gemma 4 License |
| Formato de pesos | GGUF (`gemma-4-E2B-it-eoc-min.gguf`, 1,30 GB) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base en la documentación proporcionada, más allá de su naturaleza de modelo conversacional para generación de texto y de los parámetros totales de 4.647.450.147. Tampoco se publican datos de entrenamiento (tokens, composición del dataset, RLHF, DPO) ni innovaciones técnicas del modelo original.

Lo que sí se documenta es el proceso de cuantización: el autor parte de los pesos BF16 de `google/gemma-4-E2B-it`, utiliza la conversión GGUF de Unsloth (`unsloth/gemma-4-E2B-it-GGUF`) y su matriz de importancia de calibración, amplía esa matriz con pesos de importancia propios para los embeddings y aplica una asignación per-layer de precisión mixta hasta alcanzar 2,240 bpw. El resultado es un fichero que ocupa el 14 % del tamaño de la versión en 16 bits y que el autor evalúa en modo determinista (temperatura 0, `llama-server`, `-fa on`, caché KV `q8_0`) sobre un Apple M4 Mac mini de 16 GiB de memoria unificada.

## Capacidades

- Generación de texto conversacional multi-turno (etiqueta `conversational` en el Hub).
- Razonamiento y conocimiento general: MMLU 49,65 % y ARC-Challenge 65,96 % en la build cuantizada.
- Razonamiento matemático: GSM8K 65,33 % con 150 ítems evaluados.
- Generación de código: HumanEval pass@1 de 43,90 % sobre el conjunto completo de 164 problemas.
- Seguimiento de instrucciones: IFEval 71,67 % estricto y 74,17 % laxo (120 ítems); 79,10 % / 81,36 % a nivel de restricción (177 restricciones).
- Recuperación en contexto largo: Needle-in-a-Haystack del 100 % (9/9) entre 4K y 32K con caché KV `q8_0`.
- Modo cadena de pensamiento: MMLU-Pro pasa de 22,50 % en modo directo a 28,57 % con CoT.
- Compatibilidad con endpoints (`endpoints_compatible`) y despliegue en llama.cpp y Ollama.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo de razonamiento explícito con etiquetas think: no disponibles.
- Idiomas: no disponibles.

## Casos de uso

- Asistentes locales en portátiles y mini-PC: con un fichero de 1,30 GB y un peak RSS de 1,57 GB a 4K de contexto, el modelo se ejecuta en equipos sin GPU dedicada o con memoria unificada de 8-16 GB, lo que permite asistentes conversacionales offline que no dependen de la nube.
- Generación de código en entornos con recursos limitados: con un HumanEval pass@1 del 43,90 %, es utilizable para autocompletado y generación de funciones auxiliares en editores o scripts de desarrollo, encajando en un plugin local de bajo consumo (carga del modelo en 0,83 s).
- Automatización de tareas con seguimiento de instrucciones: los resultados de IFEval (71,67 % estricto, 79,10 % a nivel de restricción) lo hacen apto para pipelines que exigen formato de salida controlado, como resúmenes estructurados o extracción de campos.
- Procesamiento de documentos largos en local: el 100 % en Needle-in-a-Haystack hasta 32K con caché KV `q8_0` permite sumarización y búsqueda de información en contratos, informes o logs dentro de la ventana de contexto, con un peak RSS de 1,72 GB a 32K.
- Servicio multiusuario en un solo equipo: con 4 streams agregados a 94,14 tok/s en 4K de contexto, puede atender a varios usuarios concurrentes en un Mac mini o un servidor pequeño, por ejemplo en un chat interno de equipo.
- Prototipado y evaluación comparativa de cuantizaciones: al incluir en la misma ficha resultados de benchmarks y métricas de throughput, sirve como referencia para medir la degradación introducida por cuantizaciones agresivas frente a la build equilibrada `gemma-4-E2B-it-eoc-GGUF`.
- Educación y experimentación con IA open source: el modelo cabe en un equipo de estudiante y permite montar prácticas de inferencia local, ajuste de prompts y evaluación de calidad con herramientas estándar (llama.cpp, Ollama).

## Benchmarks y rendimiento

Evaluación determinista (`temperature = 0`, `llama-server`, `-fa on`, caché KV `q8_0`) en un Apple M4 Mac mini de 16 GiB de memoria unificada:

| Benchmark | Split / protocolo | Resultado | IC 95 % (Wilson) |
|---|---|---|---|
| MMLU | 570 ítems estratificados (10 por asignatura) | 49,65 % (283/570) | 45,6 % – 53,7 % |
| ARC-Challenge | Conjunto de test completo (1.172 ítems) | 65,96 % (773/1.172) | 63,2 % – 68,6 % |
| TruthfulQA MC1 | Conjunto de test completo (817 ítems) | 51,90 % (424/817) | 48,5 % – 55,3 % |
| MMLU-Pro (Direct) | 280 ítems estratificados (20 por categoría) | 22,50 % (63/280) | 18,0 % – 27,7 % |
| MMLU-Pro (CoT) | 84 ítems estratificados (6 por categoría) | 28,57 % (24/84) | 20,0 % – 39,0 % |
| GSM8K | 150 ítems | 65,33 % (98/150) | 57,4 % – 72,5 % |
| HumanEval | Conjunto completo (164 ítems, pass@1) | 43,90 % (72/164) | 36,5 % – 51,5 % |
| IFEval | 120 ítems (prompt strict / loose) | 71,67 % / 74,17 % | 63,0 % – 79,0 % (strict) |
| IFEval (Instruction) | 177 restricciones (strict / loose) | 79,10 % / 81,36 % | No disponible |
| Needle-in-a-Haystack | Aguja única, 4K–32K (KV `q8_0`) | 100,0 % (9/9) | No disponible |

Métricas de rendimiento y memoria en Apple M4 de 16 GiB de memoria unificada:

| Métrica | Medición |
|---|---|
| Bits efectivos por peso | 2,240 bpw (86,0 % menor que BF16) |
| Decodificación monostream (contexto 4K) | 54,48 tok/s |
| Prefill de prompt (contexto 4K) | 316,50 tok/s |
| Decodificación agregada con 4 streams (contexto 4K) | 94,14 tok/s |
| Peak RSS (4K / NIAH 32K con KV `q8_0`) | 1,57 GB / 1,72 GB |
| Tiempo de carga del modelo | 0,83 s |

No se proporcionan resultados del modelo base sin cuantizar, por lo que no es posible cuantificar la pérdida exacta atribuible a la cuantización.

## Requisitos de hardware

- VRAM/memoria estimada: el fichero pesa 1,30 GB y requiere entre 1,57 GB (contexto 4K) y 1,72 GB (32K) de RSS en el M4 medido; en GPU dedicada hay que añadir la caché KV según la longitud de contexto y el backend.
- GPU recomendadas: no se documentan pruebas en GPU dedicada; el autor recomienda `-ngl 99`, es decir, descargar todas las capas en GPU si hay una disponible.
- Cabe en GPU de consumo: sí, con margen amplio; cualquier GPU con 2-3 GB de VRAM disponible (por ejemplo, GTX 1650 de 4 GB o superiores) puede albergarlo, dado el tamaño del fichero.
- También cabe en equipos sin GPU, como demuestra la medición sobre Apple M4 con memoria unificada.
- Opciones de despliegue: llama.cpp (`llama-cli` y `llama-server`) y Ollama (`ollama run hf.co/Eyesix/gemma-4-E2B-it-eoc-min-GGUF`). Compatible con endpoints. No se documentan vLLM ni TGI para este formato.
- Latencia y throughput: 54,48 tok/s en decodificación monostream a 4K, 316,50 tok/s de prefill y 94,14 tok/s agregados con 4 streams, todo con caché KV `q8_0` y `-fa on` en Apple M4 de 16 GiB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Eyesix/gemma-4-E2B-it-eoc-min-GGUF` | 4.647.450.147 totales; 2,240 bpw | Hasta 32K verificados en NIAH | MMLU 49,65 %; ARC-Challenge 65,96 %; GSM8K 65,33 %; HumanEval 43,90 % | Apache-2.0 (metadatos) | GGUF en Hugging Face, 1.746 descargas |
| `Eyesix/gemma-4-E2B-it-eoc-GGUF` (build equilibrada de la serie) | Mismo modelo base | No disponible | No disponible en la información proporcionada | Apache-2.0 | GGUF en Hugging Face |
| `unsloth/gemma-4-E2B-it-GGUF` (fuente de calibración) | Mismo modelo base | No disponible | No disponible en la información proporcionada | No disponible | GGUF en Hugging Face |
| `google/gemma-4-E2B-it` (modelo base) | Mismo modelo; BF16 (16 bits) | No disponible | No disponible en la información proporcionada | Gemma 4 License / Apache-2.0 | Pesos en Hugging Face |

No se han encontrado en la información proporcionada otros modelos de la misma categoría (cuantizaciones ultraligeras de 4-5 B parámetros) con datos comparables.

## Limitaciones y advertencias

- La cuantización a 2,240 bits por peso implica una pérdida de calidad frente al modelo base BF16; el propio autor la describe como la versión de menor huella de la serie y remite a la build `eoc-GGUF` para el equilibrio por defecto.
- Los resultados de MMLU-Pro (22,50 % directo, 28,57 % con CoT) indican un rendimiento bajo en razonamiento complejo de nivel universitario; no es adecuado para tareas que exijan razonamiento avanzado.
- TruthfulQA MC1 del 51,90 % y MMLU del 49,65 % implican un riesgo apreciable de respuestas incorrectas y de alucinación en conocimiento factual; conviene validar las salidas en aplicaciones sensibles.
- Algunas evaluaciones se hicieron sobre subconjuntos reducidos (MMLU-Pro con 84 o 280 ítems, GSM8K con 150, MMLU con 570), con intervalos de confianza amplios que limitan la precisión de las cifras.
- No se detallan los idiomas soportados; no hay garantía documentada de rendimiento en castellano.
- Licencia: los metadatos del Hub indican Apache-2.0, pero el autor afirma que deriva de Google `google/gemma-4-E2B-it` y se redistribuye bajo la Gemma 4 License. Es necesario consultar los términos de la Gemma 4 License antes de uso comercial.
- No se documenta soporte de tool calling, visión ni audio, aunque el modelo base pueda ofrecerlos; el comportamiento tras la cuantización agresiva no está verificado en esas áreas.
- Las mediciones de throughput y memoria corresponden exclusivamente a un Apple M4 con memoria unificada y caché KV `q8_0`; en otras plataformas pueden variar.
- El repositorio tiene pocas métricas de adopción (1.746 descargas, 1 like) y fue publicado el 28 de diciembre de 2026, por lo que no ha pasado una validación prolongada por la comunidad.
- El contexto máximo real del modelo base no se explicita; el NIAH solo verifica 32K.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Eyesix/gemma-4-E2B-it-eoc-min-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Build equilibrada de la serie: https://huggingface.co/Eyesix/gemma-4-E2B-it-eoc-GGUF
- Conversión BF16 GGUF de Unsloth: https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
