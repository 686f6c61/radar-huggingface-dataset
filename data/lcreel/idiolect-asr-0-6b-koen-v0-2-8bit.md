# lCREEl/idiolect-asr-0.6b-koen-v0.2-8bit

## Resumen

Idiolect-ASR 0.6B Ko-En v0.2 es un modelo de reconocimiento automatico del habla (ASR) afinado a partir de `mlx-community/Qwen3-ASR-0.6B-bf16`, la version en formato MLX del modelo Qwen3-ASR de 0.6B parametros de Alibaba. Lo desarrolla el usuario lCREEl y su objetivo es integrar la refinacion de dictado que normalmente se delega a un LLM posterior directamente dentro del propio ASR: elimina muletillas y tartamudeos en coreano e ingles, gestiona cambios de codigo (code-switching) entre ambos idiomas y admite sesgo de vocabulario mediante el parametro `vocab=`.

El modelo se distribuye cuantizado a 8 bits en formato MLX, pensado para inferencia local rapida en Apple Silicon. Su tamano real en safetensors es de 782.426.112 parametros (aproximadamente 0,78B, ligeramente por encima de los 0,6B nominales por el vocabulario y las cabezas del modelo base) y el repositorio ocupa 1,0 GB. Es relevante para quien necesite un pipeline de dictado en coreano-ingles que produzca texto limpio en una sola pasada, sin un segundo modelo de post-procesado.

La model card reporta una mejora sustancial frente al modelo base en las metricas internas de error de transcripcion limpia y de tasa de muletillas, aunque tambien muestra un empeoramiento en la evaluacion estructurada en coreano. No hay informacion sobre licencia, pipeline declarado ni lista formal de idiomas mas alla de las etiquetas de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ASR (derivado de Qwen3-ASR 0.6B), exportado en MLX |
| Parametros totales | 782.426.112 (dato real de safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); el modelo base esta en bf16 |
| Idiomas soportados | coreano e ingles (segun etiquetas y model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX 8-bit) |
| Libreria | mlx-audio |
| Modelo base | mlx-community/Qwen3-ASR-0.6B-bf16 |
| Tamano del repositorio | 1,0 GB |
| Fecha de creacion | 2026-12-06 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-ASR 0.6B, un modelo de reconocimiento del habla basado en transformer que procesa audio y genera transcripcion de texto. Sobre esa base, el autor aplica un ajuste fino supervisado (SFT) orientado a tres tareas: eliminacion de muletillas y tartamudeos en coreano e ingles, manejo de code-switching coreano-ingles con sesgo de vocabulario mediante `vocab=`, y formateo opcional estructurado (vinetas e intencion) activado por `system_prompt` con `mode=structured`.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; solo se indica que es un fine-tune del modelo base. La innovacion principal es conceptual: absorber en el propio ASR la refinacion que habitualmente hace un LLM de dictado, de modo que la salida ya sale limpia en una sola pasada. La exportacion a MLX 8-bit busca inferencia local rapida en Apple Silicon. No se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Transcripcion de voz a texto en coreano e ingles.
- Eliminacion de muletillas y tartamudeos (fillers) en ambos idiomas, con tasa de muletillas reportada de 0,0 en el conjunto SFT.
- Manejo de code-switching coreano-ingles en una misma locucion.
- Sesgo de vocabulario mediante `vocab=` para mejorar el reconocimiento de terminos poco frecuentes o fuera del vocabulario de entrenamiento.
- Formateo estructurado opcional (vinetas e intencion) mediante `system_prompt` y `mode=structured`.
- Inferencia local en Apple Silicon gracias a la exportacion MLX 8-bit.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio mas alla de la propia entrada de voz.

## Casos de uso

- Dictado personal en coreano-ingles: el modelo transcribe y limpia muletillas en una sola pasada, adecuado para notas de voz y documentos dictados en Mac con Apple Silicon.
- Subtitulado y transcripcion de reuniones bilingues: gestiona code-switching coreano-ingles, util en equipos que alternan ambos idiomas en la misma conversacion.
- Post-procesado de entrevistas y podcasts: la eliminacion de tartamudeos reduce el trabajo manual de edicion del texto transcrito.
- Reconocimiento de terminologia especifica: con `vocab=` se puede sesgar el modelo hacia nombres propios, marcas o jerga tecnica que de otro modo fallaria.
- Generacion de actas estructuradas: con `mode=structured` y un `system_prompt` adecuado, la salida puede venir en vinetas o con la intencion identificada, lista para integrarse en un sistema de notas.
- Prototipado local de asistentes de voz: al ejecutarse en MLX sobre Apple Silicon, sirve para iterar rapidamente en entornos de desarrollo sin GPU dedicada.
- Transcripcion de audio en ingles con alta limpieza: el conjunto `disfluency_en` pasa de una tasa de muletillas de 0,55 en el baseline a 0,0 en el modelo afinado.

## Benchmarks y rendimiento

Resultados de la evaluacion interna reportada en la model card (conjuntos held-out; `avg_clean_err` es error de transcripcion limpia, menor es mejor; `filler_rate` es tasa de muletillas):

| Conjunto | Metrica | Baseline | SFT (v0.2) |
|---|---|---|---|
| disfluency_en (n=20) | avg_clean_err | 0,1457 | 0,0366 |
| disfluency_en (n=20) | filler_rate | 0,55 | 0,00 |
| disfluency_en (n=20) | avg_ms | 258,1 | 289,2 |
| ko_structured_eval (n=2) | avg_clean_err | 1,6848 | 2,9546 |
| ko_structured_eval (n=2) | avg_ms | 285,3 | 561,4 |
| koen_unseen_multi (n=5) | avg_clean_err | 0,4454 | 0,0661 |
| koen_unseen_multi (n=5) | unseen_vocab_hit | 2/5 (40,0%) | 5/5 (100,0%) |
| koen_unseen_vocab_en (n=10) | avg_clean_err | 0,4551 | 0,0091 |
| koen_unseen_vocab_en (n=10) | unseen_vocab_hit | 3/10 (30,0%) | 10/10 (100,0%) |
| koen_unseen_vocab_ko (n=10) | avg_clean_err | 0,4204 | 0,0363 |
| koen_unseen_vocab_ko (n=10) | unseen_vocab_hit | 6/10 (60,0%) | 9/10 (90,0%) |
| ksponspeech_ko (n=20) | avg_clean_err | 0,2740 | 0,1712 |
| zeroth_ko_anchor (n=10) | avg_clean_err | 0,0295 | 0,0295 |

Observaciones: la mejora es clara en limpieza de muletillas y en acierto de vocabulario no visto, mientras que en `ko_structured_eval` el error empeora (1,68 a 2,95) y la latencia casi se duplica (285 a 561 ms); el ancla `zeroth_ko_anchor` se mantiene identica. No hay benchmarks publicos estandar (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: al estar cuantizado a 8 bits y con 782,4M parametros, los pesos ocupan aproximadamente 0,8 GB; el repositorio completo es de 1,0 GB. La memoria efectiva depende del runtime de audio y del buffer de entrada.
- Plataforma objetivo: Apple Silicon (MLX), segun la libreria `mlx-audio` y la exportacion 8-bit.
- GPU dedicadas (A100, H100, RTX 4090): no se documenta soporte; el formato MLX esta orientado a Apple Silicon.
- Cabe en equipos consumer Apple Silicon con memoria unificada de 8 GB o superior, dado el reducido tamano del modelo.
- Opciones de despliegue: `mlx-audio` es la via documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: la model card reporta tiempos medios por muestra entre aproximadamente 200 y 335 ms en el baseline y entre 235 y 561 ms en el modelo SFT, medidos en el hardware del autor (no especificado).

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Idiolect-ASR 0.6B Ko-En v0.2 | 782,4M | coreano, ingles | MLX 8-bit | no disponible | Fine-tune con limpieza de muletillas y code-switching |
| Qwen3-ASR 0.6B (base) | ~0,6B | no disponible | bf16 | no disponible | Modelo base sin refinacion de dictado |
| Whisper small / medium | 244M / 769M | multilingue | safetensors, GGUF | MIT (Whisper) | ASR generico sin limpieza integrada de muletillas |

La comparacion con Whisper es orientativa por tamano y categoria (ASR), pero no se dispone de datos de benchmarks comunes en la informacion proporcionada; no se han publicado comparaciones directas.

## Limitaciones y advertencias

- El conjunto de evaluacion estructurada en coreano (`ko_structured_eval`) solo tiene 2 muestras y el error empeora respecto al baseline, por lo que el modo `structured` no esta validado de forma robusta.
- El resto de conjuntos de evaluacion son pequenos (entre 2 y 20 muestras), lo que limita la significacion estadistica de las metricas.
- La latencia aumenta en el modelo afinado respecto al baseline en varios conjuntos (por ejemplo, de 285 a 561 ms en `ko_structured_eval`).
- Solo se declaran coreano e ingles; no hay soporte documentado para otros idiomas.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene verificar la licencia del modelo base Qwen3-ASR antes de produccion.
- Riesgo de alucinacion y de sustitucion de palabras no medido de forma independiente; el sesgo de vocabulario con `vocab=` puede inducir sustituciones erroneas si el termino no aparece.
- Formato MLX 8-bit orientado a Apple Silicon; no hay garantia de funcionamiento en otras plataformas sin reconversion.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: poca validacion por parte de la comunidad.
- No se documentan sesgos conocidos ni composicion del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lCREEl/idiolect-asr-0.6b-koen-v0.2-8bit
- Modelo base: https://huggingface.co/mlx-community/Qwen3-ASR-0.6B-bf16
- Libreria mlx-audio: https://github.com/Blaizzy/mlx-audio
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
