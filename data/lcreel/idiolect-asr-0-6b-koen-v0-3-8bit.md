# lCREEl/idiolect-asr-0.6b-koen-v0.3-8bit

## Resumen

Idiolect-ASR 0.6B (Ko-En Single-Pass Refinement) es un modelo de reconocimiento automatico del habla (ASR) afinado a partir de `mlx-community/Qwen3-ASR-0.6B-bf16`, la version en formato MLX del modelo Qwen3-ASR de 0.6B parametros. Lo desarrolla el usuario lCREEl y su proposito es integrar en una sola pasada de ASR la refinacion que normalmente se delegaria a un LLM posterior: eliminacion de muletillas y tartamudeos en coreano e ingles, gestion de code-switching coreano-ingles y sesgo de vocabulario mediante contexto `vocab=`.

La propuesta tecnica es interesante porque elimina un paso de post-procesado: en lugar de transcribir y luego pasar el texto por un LLM para limpiar disfluencias, el propio modelo ASR devuelve ya una transcripcion limpia. Ademas, admite un `mode=structured` opcional que formatea la salida en vinetas o intenciones mediante un `system_prompt`, lo que lo acerca a un dictado inteligente.

El modelo se distribuye cuantizado a 8 bits para inferencia local rapida en Apple Silicon mediante la libreria `mlx-audio`. El repositorio ocupa 1.0 GB y contiene 782.426.112 parametros reales en safetensors. Es un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, orientado a dictado local en dispositivos Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ASR basado en Qwen3-ASR (no se detalla la variante interna) |
| Parametros totales | 782.426.112 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); el modelo base esta en bf16 |
| Idiomas soportados | Coreano e ingles (con code-switching Ko-En) |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX, 8 bits) |

## Arquitectura y entrenamiento

El modelo parte de `mlx-community/Qwen3-ASR-0.6B-bf16`, una conversion a MLX del ASR Qwen3 de 0.6B. Sobre esa base se aplica un ajuste fino supervisado (SFT) cuyo objetivo es absorber la refinacion de dictado directamente en la salida del ASR. La model card no detalla la arquitectura interna (numero de capas, dimension oculta, mecanismo de atencion ni encoder de audio), por lo que esos datos no estan disponibles.

El entrenamiento se centra en tres frentes: eliminacion de muletillas y tartamudeos en coreano e ingles, manejo de code-switching coreano-ingles con sesgo de vocabulario via `vocab=`, y soporte opcional de salida estructurada mediante `system_prompt` con `mode=structured`. La model card reporta un benchmark held-out comparando la linea base (baseline) con el modelo tras SFT, con metricas de error de transcripcion limpia (`avg_clean_err`), tasa de muletillas (`filler_rate`), latencia media en milisegundos y acierto de vocabulario no visto (`unseen_vocab_hit`). No se especifica el volumen de datos de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla en coreano e ingles, incluyendo code-switching entre ambos idiomas en una misma locucion.
- Eliminacion de muletillas y tartamudeos en la propia salida ASR (single-pass refinement), sin necesidad de un LLM de post-procesado.
- Sesgo de vocabulario mediante contexto `vocab=`, util para terminos tecnicos, nombres propios o jerga.
- Modo `structured` opcional que formatea la salida en vinetas o intenciones a partir de un `system_prompt`.
- Inferencia local en Apple Silicon mediante MLX a 8 bits.
- No se documentan capacidades de vision, audio mas alla del ASR, tool calling ni razonamiento multi-paso.

## Casos de uso

- Dictado local en macOS: el modelo transcribe voz a texto en Apple Silicon sin conexion, con latencias medias de 190-310 ms por segmento segun el benchmark, adecuado para escribir correos o notas por voz.
- Reuniones bilingues coreano-ingles: el manejo de code-switching permite transcribir conversaciones donde los hablantes alternan idiomas sin segmentar manualmente por idioma.
- Limpieza de transcripciones de entrevistas: al eliminar muletillas en la propia salida, reduce el trabajo de edicion posterior en entrevistas o podcasts en coreano e ingles.
- Sesgo de vocabulario en dominios tecnicos: el parametro `vocab=` permite inyectar terminos especificos (nombres de productos, acronimos) para mejorar el acierto en vocabulario no visto, que en el benchmark sube hasta 90-100 % en algunos conjuntos tras el SFT.
- Generacion de actas estructuradas: con `mode=structured` y un `system_prompt`, la salida puede formatearse en vinetas o intenciones, util para resumenes de reunion o extraccion de tareas.
- Prototipado de asistentes de voz en local: la cuantizacion a 8 bits y el formato MLX facilitan desplegar un ASR privado en un portatil Apple sin enviar audio a la nube.
- Investigacion en ASR: sirve como punto de partida para estudiar refinacion single-pass frente a pipelines ASR + LLM.

## Benchmarks y rendimiento

Resultados held-out reportados en la model card (linea base frente a SFT):

| Conjunto | Metrica | Baseline | SFT |
|---|---|---|---|
| disfluency_en | avg_clean_err | 0.1457 | 0.0561 |
| disfluency_en | filler_rate | 0.55 | 0.0 |
| ko_itn_eval | avg_clean_err | 0.4103 | 0.3702 |
| ko_liaison_repair_eval | avg_clean_err | 0.4466 | 0.4659 |
| ko_noisy_fast_eval | avg_clean_err | 0.8915 | 0.4664 |
| ko_noisy_fast_eval | unseen_vocab_hit | 0/4 (0.0 %) | 2/4 (50.0 %) |
| koen_unseen_multi | avg_clean_err | 0.4454 | 0.0861 |
| koen_unseen_multi | unseen_vocab_hit | 2/5 (40.0 %) | 5/5 (100.0 %) |
| koen_unseen_vocab_en | avg_clean_err | 0.4551 | 0.1231 |
| koen_unseen_vocab_en | unseen_vocab_hit | 3/10 (30.0 %) | 8/10 (80.0 %) |
| koen_unseen_vocab_ko | avg_clean_err | 0.4204 | 0.0048 |
| koen_unseen_vocab_ko | unseen_vocab_hit | 6/10 (60.0 %) | 9/10 (90.0 %) |
| ksponspeech_ko | avg_clean_err | 0.274 | 0.1675 |
| zeroth_ko_anchor | avg_clean_err | 0.0295 | 0.0327 |

Latencia media (`avg_ms`) en SFT: entre 193.6 ms (ko_itn_eval) y 308.6 ms (zeroth_ko_anchor). El unico conjunto donde el SFT empeora ligeramente es `ko_liaison_repair_eval` (0.4466 frente a 0.4466 de baseline, practicamente identico) y `zeroth_ko_anchor` (0.0327 frente a 0.0295). No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de 782 M de parametros en 8 bits, el peso ronda 1 GB; la inferencia cabe holgadamente en memoria unificada de Apple Silicon.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el formato MLX. No se documenta soporte CUDA.
- Cabe en GPU consumer: si, en cualquier Mac con Apple Silicon; en GPU NVIDIA no se indica soporte nativo por la libreria `mlx-audio`.
- Opciones de despliegue: `mlx-audio` (libreria declarada). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencias medias de 193.6-308.6 ms por segmento en el benchmark SFT; no se reporta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Idiolect-ASR 0.6B (este) | 782 M | no disponible | Coreano, ingles | no disponible | MLX safetensors 8 bits |
| Qwen3-ASR-0.6B (base) | 0.6 B | no disponible | no disponible | no disponible | bf16 / MLX |
| Whisper large-v3 | 1.55 B | 30 s de audio | Multilingue | MIT (habitual) | safetensors, GGUF |
| Whisper small | 244 M | 30 s de audio | Multilingue | MIT (habitual) | safetensors, GGUF |

La comparativa con Whisper es orientativa: Whisper es un ASR multilingue generico sin refinacion single-pass ni sesgo de vocabulario integrado, mientras que Idiolect-ASR esta especializado en coreano-ingles y en limpieza de disfluencias. No se dispone de datos de benchmarks cruzados entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de nicho con cero descargas y cero likes; no hay validacion externa de la comunidad.
- La licencia no esta disponible, lo que impide confirmar si se permite uso comercial.
- El ajuste fino empeora ligeramente en `ko_liaison_repair_eval` y en `zeroth_ko_anchor` respecto a la linea base, lo que sugiere posibles regresiones en algunos dominios coreanos.
- El conjunto `ko_noisy_fast_eval` sigue con error alto tras el SFT (0.4664), por lo que el habla rapida y ruidosa sigue siendo un punto debil.
- Solo soporta coreano e ingles; no se documentan otros idiomas.
- Depende de MLX y Apple Silicon; no hay soporte documentado para CUDA ni para backends de servidor.
- Riesgo de alucinacion inherente a los modelos de lenguaje que subyacen al ASR, especialmente con audio ruidoso o vocabulario fuera de dominio.
- No se detallan sesgos conocidos ni la composicion del dataset de entrenamiento.
- El modo `structured` depende de un `system_prompt` y puede producir formatos inconsistentes si el prompt no esta bien definido.

## Enlaces

- Hugging Face: https://huggingface.co/lCREEl/idiolect-asr-0.6b-koen-v0.3-8bit
- Modelo base: https://huggingface.co/mlx-community/Qwen3-ASR-0.6B-bf16
- Libreria mlx-audio: no disponible en la informacion proporcionada
- Paper, blog o demo: no disponible en la informacion proporcionada
