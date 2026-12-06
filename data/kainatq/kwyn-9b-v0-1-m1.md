# kainatq/KWYN-9B-v0.1-m1

## Resumen

KWYN-9B-v0.1-m1 es un merge de pesos de tipo TIES (trim, elect sign, disjoint merge) construido por el usuario kainatq a partir de dos checkpoints de 9B: Qwen/Qwen3.5-9B como ancla y xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic como segundo progenitor. No es un modelo entrenado ni ajustado: es una combinacion aritmetica de pesos con ponderacion [0.5, 0.5] y densidad 1.0 (sin recorte de tensores), pensada como base intermedia para un futuro proceso de SFT. El autor lo etiqueta explicitamente como "intermediate merge, not the final model".

El artefacto usa la arquitectura Qwen3_5ForConditionalGeneration (hidden 4096, 32 capas, 9.653 millones de parametros totales, 775 tensores en BF16 repartidos en 4 shards de 17,98 GiB). El pipeline declarado es image-text-to-text, aunque el tokenizer heredado del progenitor A tiene un vocab_size de 248.070 y no incluye los 7 tokens especiales de audio/TTS que aporta el progenitor R.

Su relevancia actual es limitada y de caracter experimental: el autor documenta que una revision anterior del repositorio estaba defectuosa (density=0.2 dejaba ~78-80 % de cada tensor a cero) y que esta revision corrige el fallo con density=1.0. Aun asi, el propio autor indica que el merge ha fallado su evaluacion de etapa y que no puede servir como base de SFT tal como esta. Es, por tanto, un punto de comparacion dentro de una linea de trabajo de merges (-m1, -m2, -m3), no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer, hidden 4096, 32 capas) |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos BF16; no hay builds cuantizados) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16, 4 shards, 17,98 GiB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3.5 con 32 capas y dimension oculta de 4096, empaquetado como Qwen3_5ForConditionalGeneration. Incluye 15 tensores `mtp.*` (multi-token prediction) que, a diferencia de lo previsto para merges futuros, se combinaron tambien mediante TIES en lugar de copiarse literalmente del ancla. El conjunto de tensores es estricto: ambos progenitores portan exactamente los mismos 775 nombres, sin tensores descartados (`dropped_tensors = {}`).

No ha habido entrenamiento, RLHF, DPO ni ajuste de ningun tipo. El proceso consiste en un merge TIES con pesos [0.5, 0.5] y densidad 1.0 sobre los 775 tensores, con una duracion de 649 s y un pico de RSS registrado en `m1_merge_report.json`. La revision anterior aplicaba density=0.2 a todos los tensores, lo que anulaba aproximadamente el 78-80 % de cada tensor (incluidos los unidimensionales de normas y gates) y producia salida incoherente con mezcla de alfabetos en 3 de 3 prompts sin emitir EOS. La revision actual, con density=1.0, supero una comprobacion de coherencia el 2026-11-22 con salida fluida en latin en 3 de 3 prompts fijados y EOS en 2 de ellos.

## Capacidades

- Generacion de texto multimodal (pipeline image-text-to-text declarado), aunque sin evaluacion publicada de calidad.
- Razonamiento y codigo: capacidades heredadas de los progenitores, no medidas en este artefacto.
- Soporte de tool calling y function calling: no verificado; el autor senala que no hay resultados de tool-use para -m1.
- Razonamiento multi-paso y uso como agente: no evaluado.
- Capacidades multilingues: no documentadas; la unica comprobacion de coherencia reportada fue de salida en latin.
- Audio/TTS: no soportado. Los 7 tokens especiales de audio de R (ids 248.070-248.076) no se escribieron en este artefacto y esos ids quedan sin asignar.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Punto de comparacion en experimentos de merging: sirve para contrastar recetas TIES (densidad, ponderacion, tratamiento de `mtp.*`) frente a los futuros -m2 y -m3, usando el informe `m1_merge_report.json` como referencia reproducible.
- Verificacion de pipelines de merge: el caso del defecto density=0.2 y su correccion a density=1.0 es un ejemplo util para validar herramientas de merge antes de escalar a checkpoints mayores.
- Analisis de herencia de comportamiento entre progenitores: permite estudiar como se combinan las distribuciones de un modelo alineado (Qwen3.5-9B) y uno "uncensored" (DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic) sin entrenamiento adicional.
- Investigacion sobre seguridad y alineacion: al heredar el comportamiento sin censura de R, es un caso de estudio para medir como un merge de pesos diluye o preserva las barreras de seguridad del modelo original.
- Base para SFT experimental (bloqueada): el uso previsto original era servir de punto de partida para un ajuste supervisado, pero el autor declara que el merge no supera la evaluacion de etapa y no puede cumplir ese rol tal cual.
- Pruebas de coherencia y tokenizer: util para validar que un merge conserva el tokenizer del ancla y detecta discrepancias de vocab_size entre progenitores (248.070 frente a los ids adicionales de R).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este modelo. El autor indica explicitamente que no hay resultados de HumanEval, MBPP, GSM8K, GPQA, planificacion ni tool-use para -m1, y que cualquier afirmacion de mejora sobre Qwen/Qwen3.5-9B esta sin medir.

Las cifras que aparecen en la model card corresponden a los progenitores y no deben atribuirse a este merge:

| Modelo | Benchmark | Resultado |
|---|---|---|
| Qwen/Qwen3.5-9B (progenitor A) | GPQA | 81,7 |
| Qwen/Qwen3.5-9B (progenitor A) | LiveCodeBench v6 | 65,6 |
| Qwen/Qwen3.5-9B (progenitor A) | MMLU-Pro | 82,5 |
| DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic (progenitor R) | GSM8K | 94,5 |
| DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic (progenitor R) | MMLU-Pro (media) | 90,53 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 18-20 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 24 GB para contexto corto.
- Cuantizacion: no hay builds cuantizados publicados desde -m1; habria que generarlos a partir de los safetensors BF16.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 en contexto limitado; para cuantizacion a 8 bits o 4 bits, GPUs consumer de 16-24 GB.
- Cabe en GPU consumer: si, en RTX 4090 o RTX 3090 en BF16 con contexto moderado, y en GPUs de 16 GB si se cuantiza.
- Opciones de despliegue: transformers (libreria declarada); vLLM, TGI, llama.cpp u Ollama requeririan conversion o soporte de la arquitectura Qwen3_5, no confirmado en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| KWYN-9B-v0.1-m1 | 9,65B | no disponible | apache-2.0 | Merge experimental, sin benchmarks | Fallo la evaluacion de etapa segun el autor |
| Qwen/Qwen3.5-9B | ~9B | no disponible | apache-2.0 | Modelo post-entrenado de referencia | GPQA 81,7, LiveCodeBench v6 65,6, MMLU-Pro 82,5 |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic | ~9B | no disponible | apache-2.0 | Derivado sin censura | GSM8K 94,5, MMLU-Pro medio 90,53 |

La comparacion con otras familias de 9B (Llama, Gemma, Mistral) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara que el merge ha fallado su evaluacion de etapa y que no puede servir como base de SFT tal como esta.
- No esta benchmarkeado: no hay resultados de HumanEval, MBPP, GSM8K, GPQA, planificacion ni tool-use; cualquier mejora sobre Qwen3.5-9B es una afirmacion sin medir.
- No esta ajustado por instrucciones: es una media de pesos de dos checkpoints, sin datos nuevos, sin optimizacion de preferencias y sin adaptador.
- Hereda las limitaciones de ambos progenitores, incluido el comportamiento sin censura de R; el comportamiento de seguridad debe revalidarse y no puede asumirse igual al de Qwen original.
- Los tokens especiales de audio/TTS de R no estan asignados; cualquier funcionalidad que dependa de ellos no funciona, y los ids >= 248.070 no deben interpretarse como en R.
- Los 15 tensores `mtp.*` se combinaron mediante TIES en lugar de copiarse del ancla, lo que puede afectar a la decodificacion multi-token prediction.
- No hay builds cuantizados publicados, lo que limita el despliegue en hardware modesto.
- Riesgo de alucinacion y sesgos: no documentados especificamente para este artefacto; se heredan de los progenitores.
- Licencia apache-2.0 heredada de ambos progenitores; el merge no anade pesos propios mas alla de la combinacion TIES.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kainatq/KWYN-9B-v0.1-m1
- Progenitor A: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del progenitor A: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Progenitor R: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Informe de merge: `m1_merge_report.json` en el repositorio del modelo
