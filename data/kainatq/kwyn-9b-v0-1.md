# kainatq/KWYN-9B-v0.1

## Resumen

KWYN-9B-v0.1-m1 es un merge de pesos por el método TIES de dos checkpoints de 9B de la familia Qwen3.5, publicado por el usuario kainatq en Hugging Face. No es un modelo entrenado ni ajustado: es una combinación aritmética de los pesos de `Qwen/Qwen3.5-9B` (modelo ancla, denotado A) y `xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic` (denotado R), ambos bajo licencia Apache 2.0. El resultado es un checkpoint intermedio concebido como base para un futuro ajuste supervisado (SFT) que daría lugar al modelo final `KWYN-9B-v0.1`, todavía inexistente.

La relevancia de esta ficha es sobre todo documental: el autor declara explícitamente que el artefacto ha fallado su evaluación de etapa y que no puede desempeñar el papel para el que fue construido. Una revisión anterior del repositorio se generó con `density=0.2`, lo que dejó aproximadamente el 78-80 % de cada tensor a cero, incluidos los tensores unidimensionales de normalización y compuertas, y producía "ensalada de tokens" en las pruebas. La revisión actual corrige el defecto con `density=1.0` (sin poda) y una comprobación de coherencia del 2026-11-22 devolvió texto fluido en 3 de 3 prompts fijados, con EOS en 2 de ellos.

Arquitectura `Qwen3_5ForConditionalGeneration` con 9.653.104.368 parámetros totales, 32 capas y dimensión oculta 4096, en BF16 y cuatro shards safetensors (17,98 GiB). El pipeline declarado es image-text-to-text, aunque el tokenizador heredado no incluye los tokens especiales de audio/TTS del padre R.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer denso, 32 capas, hidden 4096) |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se publican builds cuantizados de -m1) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16, 4 shards, 17,98 GiB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3.5 con 32 capas y dimensión oculta 4096, empaquetado como `Qwen3_5ForConditionalGeneration`. No ha sido entrenado: se trata de un merge TIES (trim, elect sign, disjoint merge) con pesos `[0.5, 0.5]` entre los dos padres, densidad 1.0 (sin poda) y modo de conjunto de tensores `strict`, ya que ambos progenitores portan exactamente los mismos 775 nombres de tensor. Se fusionaron los 775 tensores, incluidos los 15 tensores `mtp.*`, con `dropped_tensors = {}` y verificación completa; el proceso tardó 649 segundos.

No hay datos de entrenamiento nuevos, ni preferencias, ni adaptadores: es una media ponderada de dos checkpoints existentes. El tokenizador se hereda del padre A con `vocab_size` 248.070; los 7 tokens especiales de cola del padre R (ids 248.070-248.076, relacionados con audio y TTS) no se escribieron en este artefacto y quedan sin asignar. La innovación técnica destacable es precisamente la corrección del defecto de densidad: la revisión previa con `density=0.2` anulaba la mayor parte de cada tensor y rompía la coherencia; la actual re-fusiona sin poda.

## Capacidades

- Generación de texto conversacional: la comprobación de coherencia del 2026-11-22 produjo salida fluida y solo en alfabeto latino en 3 de 3 prompts fijados.
- Herencia de las capacidades del padre A (Qwen3.5-9B), que incluyen razonamiento, código y matemáticas según los benchmarks del vendor, aunque no se han medido en este merge.
- Herencia del comportamiento "uncensored" del padre R, con implicaciones de seguridad distintas a las del Qwen original.
- Soporte declarado de image-text-to-text a nivel de pipeline, si bien no se documenta en la model card ninguna evaluación multimodal de este artefacto.
- Tool calling y function calling: no disponible (no evaluado en -m1).
- Agentes y razonamiento multi-paso: no disponible (no evaluado en -m1).
- Capacidades multilingües: no disponible.
- Modo thinking, visión, audio: no disponible; los tokens de audio/TTS del padre R no existen en este tokenizador.

## Casos de uso

- Punto de comparación en experimentos de merge: sirve para contrastar recetas posteriores (`-m2`, `-m3`, variantes de árbol) frente a esta fusión TIES con densidad 1.0, dado que el autor lo declara explícitamente como referencia comparativa.
- Investigación sobre el efecto de la densidad en TIES: permite reproducir el fallo con `density=0.2` frente a la corrección con `density=1.0` y estudiar cómo la poda de tensores unidimensionales destruye la coherencia del modelo.
- Estudio de la fusión de tensores MTP: al haberse fusionado los 15 tensores `mtp.*` en lugar de copiarlos del ancla, es un caso útil para analizar el impacto de esa decisión en la decodificación especulativa.
- Auditoría de seguridad de derivados "uncensored": útil para medir cómo se propaga el comportamiento sin censura del padre R tras una media de pesos al 50 %, con la advertencia de que hay que re-testear y no asumir.
- Reproducción de pipelines de merge: el repositorio incluye `m1_merge_report.json` con método, pesos, densidad, revisiones de los padres, mapeo shard-tensor y verificación, lo que facilita replicar el procedimiento con otras parejas de checkpoints.
- Docencia y divulgación sobre model merging: ejemplo realista de cómo un artefacto intermedio puede fallar su evaluación de etapa y por qué conviene verificar la coherencia antes de publicar.
- Base para SFT: uso previsto originalmente, pero bloqueado según el propio autor porque el merge no superó la evaluación de etapa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este merge. El autor indica que la etapa P3 del plan no se ha ejecutado contra el artefacto y que no existen resultados de HumanEval, MBPP, GSM8K, GPQA, planificación ni uso de herramientas para `-m1`.

Los únicos números citados en la model card pertenecen a los padres y no deben atribuirse a este modelo:

| Modelo | Benchmark | Valor |
|---|---|---|
| Qwen/Qwen3.5-9B (padre A) | GPQA | 81,7 |
| Qwen/Qwen3.5-9B (padre A) | LiveCodeBench v6 | 65,6 |
| Qwen/Qwen3.5-9B (padre A) | MMLU-Pro | 82,5 |
| DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic (padre R) | GSM8K | 94,5 |
| DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic (padre R) | MMLU-Pro (media) | 90,53 |
| KWYN-9B-v0.1-m1 (este merge) | — | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 19-20 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB para contexto moderado.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con contexto corto; para contextos largos conviene A100/H100.
- GPU de consumo: cabe en RTX 4090 y en GPUs de 24 GB en BF16 con margen ajustado; en GPUs de 16 GB haría falta cuantización, que no está publicada para este artefacto.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama o TGI no están documentados ni validados para `-m1`, y la ausencia de builds GGUF limita las alternativas ligeras.
- Latencia y throughput: no disponible; el autor no publica mediciones de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks propios | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KWYN-9B-v0.1-m1 | 9.653.104.368 | no disponible | no disponibles (falló evaluación de etapa) | apache-2.0 | publicados pesos safetensors BF16 |
| Qwen/Qwen3.5-9B (padre A) | ~9B | no disponible | GPQA 81,7; LiveCodeBench v6 65,6; MMLU-Pro 82,5 | apache-2.0 | pesos publicados |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic (padre R) | ~9B | no disponible | GSM8K 94,5; MMLU-Pro 90,53 | apache-2.0 | pesos publicados |
| KWYN-9B-v0.1 (modelo final) | no disponible | no disponible | no disponible | apache-2.0 (prevista, heredada) | no existe todavía |

La comparación relevante es contra sus propios padres: el merge no aporta pesos nuevos más allá de la combinación TIES y no tiene métricas propias que permitan situarlo por encima o por debajo de ellos.

## Limitaciones y advertencias

- Modelo fallido en su evaluación de etapa: el autor declara que el artefacto no puede servir como base para el SFT previsto y que la etapa P3 no se ha ejecutado contra él.
- No está entrenado ni ajustado por instrucciones: es una media de pesos, sin datos nuevos, sin optimización de preferencias y sin adaptador.
- No está benchmarkeado: cualquier afirmación de que mejora a `Qwen/Qwen3.5-9B` es una medida no realizada.
- Historial de defecto grave: la revisión anterior con `density=0.2` dejaba el 78-80 % de cada tensor a cero y producía tokens mezclados sin EOS; aunque la revisión actual lo corrige, conviene verificar los bytes servidos antes de usarlos.
- Hereda las limitaciones de ambos padres, incluido el comportamiento "uncensored" de R; la seguridad no es la del Qwen original y debe re-testearse, no asumirse.
- Tokenizador incompleto respecto al padre R: los ids 248.070-248.076 están sin asignar, por lo que cualquier flujo que dependa de tokens de audio/TTS fallará.
- Los tensores MTP se fusionaron en lugar de copiarse del ancla, lo que puede afectar a la decodificación especulativa.
- No hay builds cuantizados publicados (GGUF, AWQ, GPTQ), lo que restringe el despliegue en hardware de consumo ajustado.
- Riesgo de alucinación, sesgos conocidos y limitaciones de contexto o idioma: no disponibles, al no haberse evaluado el artefacto.
- Licencia Apache 2.0 heredada de los padres, sin restricciones adicionales documentadas para uso comercial; aun así, el estado de fallo del merge desaconseja su uso en producción.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/kainatq/KWYN-9B-v0.1
- Padre A (Qwen3.5-9B): https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del padre A: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Padre R (DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic): https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Informe de merge del autor: `m1_merge_report.json` en el repositorio del modelo
- Plan de merges del autor: `full-plan.md` en el repositorio del modelo
