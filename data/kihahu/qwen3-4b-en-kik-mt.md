# kihahu/qwen3-4b-en-kik-mt

## Resumen

`kihahu/qwen3-4b-en-kik-mt` es un adaptador LoRA de rango alto (`r=64`, `alpha=128`) entrenado sobre el modelo base `Qwen/Qwen3-4B` para traduccion automatica unidireccional de ingles a kikuyu (gikuyu), una lengua bantu de Kenia con escasa representacion en los modelos multilingues actuales. Lo desarrolla Samuel Kihahu (`kihahu`) y se distribuye como adaptador PEFT en formato safetensors bajo licencia Apache-2.0, con un tamano de repositorio de aproximadamente 0,5 GB.

El modelo resuelve un problema concreto: la traduccion de calidad hacia kikuyu con fidelidad diacritica (`ĩ`, `ũ`), un aspecto critico que los modelos genericos y los sistemas NMT dedicados como NLLB-200 suelen descuidar en texto conversacional moderno. El adaptador cubre tanto prosa literaria clasica como temas tecnicos y conversacionales contemporaneos de Kenia.

Su relevancia actual radica en que supera a `facebook/nllb-200-distilled-600M` en el conjunto de test retenido de 4.299 pares (20,18 BLEU frente a 7,06) y obtiene 38,67 chrF en FLORES-200 `eng_Latn -> kik_Latn` bajo el prompt oficial de AfroBench, por encima de modelos frontera como Gemini-1.5-Pro-002 y GPT-4o en esa tarea. Ademas, se entrena con `enable_thinking=False`, de modo que traduce en una sola pasada sin sobrecoste de etiquetas think.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B) con adaptador LoRA (`r=64`, `alpha=128`, `dropout=0.05`) |
| Parametros totales | 4B (modelo base `Qwen/Qwen3-4B`); adaptador LoRA de rango 64 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (adaptador en safetensors; el modelo base puede cuantizarse con las opciones habituales de Qwen3-4B) |
| Idiomas soportados | Ingles (`en`) y kikuyu (`ki`); traduccion unidireccional `en -> ki` |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-4B`, un transformer decoder-only de 4.000 millones de parametros. El entrenamiento emplea LoRA con rango 64, `alpha=128` y `dropout=0.05`, con mascara de perdida solo sobre tokens del asistente y `enable_thinking=False`, lo que produce traducciones directas en una unica pasada sin generar etiquetas think.

El corpus paralelo de entrenamiento consta de 72.385 pares libres de fuga: 42.418 pares conversacionales y tecnicos modernos de Kenya procedentes de African Next Voices (`MCAA1-MSU/anv_data_ke` / `Anv-ke/kikuyu`) y 29.967 pares literarios clasicos de `KnoxDevelopers/english_kikuyu_sentence_pair_dataset`. Se reservaron 3.337 pares de validacion y 4.299 pares de test, deduplicados frente al conjunto de entrenamiento. El checkpoint publicado corresponde a `v1`, `checkpoint-epoch-2`.

## Capacidades

- Traduccion automatica unidireccional de ingles a kikuyu (gikuyu) con fidelidad diacritica alta (`ĩ`, `ũ`).
- Cobertura de registros: prosa literaria clasica y texto conversacional/tecnico moderno de Kenia.
- Traduccion directa en una sola pasada, sin etiquetas think ni razonamiento intermedio (`enable_thinking=False`).
- Cumplimiento de la ley de Dahl (Dahl's Law) en la morfologia kikuyu: 99,84% de limpieza en el conjunto de test.
- No se declara soporte de tool calling, function calling, agentes, vision ni audio en la informacion proporcionada.
- Capacidad multilingue limitada a los pares `en` y `ki`; la direccion inversa `ki -> en` no esta optimizada (18,73 chrF en FLORES frente a 23,63 del modelo base).

## Casos de uso

- Traduccion de documentacion tecnica y materiales de software al kikuyu: el adaptador mantiene terminologia moderna de Kenya gracias a los 42.418 pares conversacionales/tecnicos de African Next Voices, lo que permite localizar guias de usuario y contenidos de producto con diacriticos correctos.
- Localizacion de contenido editorial y literario: los 29.967 pares literarios clasicos permiten traducir prosa con registro formal y respetar la ortografia diacritica exigida en publicaciones impresas.
- Subtitulado y doblaje asistido: combinado con el modelo complementario `kihahu/qwen3-tts-1.7b-kikuyu` (TTS zero-shot a 24 kHz), forma un pipeline completo de traduccion y sintesis de voz para kikuyu.
- Atencion ciudadana y servicios publicos en Kenya: traduccion de avisos administrativos, formularios y comunicaciones oficiales al kikuyu con fidelidad ortografica superior al 99,9%, requisito para uso institucional.
- Evaluacion y anotacion linguistica: generacion de traducciones de referencia para corpus de kikuyu o comparacion de variantes dialectales, dado el rendimiento en FLORES-200 (38,67 chrF) y SIB-200.
- Clasificacion de temas en kikuyu (NLU): el adaptador mejora la comprension zero-shot de SIB-200 (de 22,55 a 26,85 wF1 en media de 5 prompts), util para enrutado de consultas o analisis de contenido en kikuyu.
- Investigacion sobre lenguas africanas de bajos recursos: punto de partida reproducible (Apache-2.0, codigo y benchmarks registrados) para experimentos de adaptacion LoRA en lenguas bantu.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente).

Conjunto de test retenido completo (`N = 4.299` pares, sin solapamiento con entrenamiento):

| Modelo | Licencia | BLEU | chrF++ | Cobertura diacritica (`ĩ`/`ũ`) | Dahl's Law |
|---|---|---|---|---|---|
| `Qwen/Qwen3-4B` (zero-shot) | Apache-2.0 | 0,50 | 11,33 | 3,37% | 99,93% |
| `facebook/nllb-200-distilled-600M` | CC-BY-NC-4.0 | 7,06 | 25,45 | 52,73% | 99,84% |
| `kihahu/qwen3-4b-en-kik-mt` (v1) | Apache-2.0 | 20,18 | 47,38 | 99,98% | 99,84% |

Evaluacion externa AfroBench FLORES-200 (`eng_Latn -> kik_Latn`, devtest, `N = 1.012`, 0% solapamiento):

| Modelo | Parametros | FLORES chrF | FLORES BLEU | SIB-200 mejor wF1 (media 5 prompts) |
|---|---|---|---|---|
| Gemini-1.5-Pro-002 | Frontera | 29,78 | — | 74,51 |
| Gemma-2-27B-IT | 27B | 27,59 | — | 56,25 |
| GPT-4o | Frontera | 23,01 | — | 75,49 |
| Llama-3.1-70B-Instruct | 70B | 20,48 | — | 50,24 |
| AfroLlama-V1 | 8B | 13,83 | — | 41,41 |
| `facebook/nllb-200-distilled-600M` | 0,6B | 37,39 | 10,15 | — |
| `Qwen/Qwen3-4B` (zero-shot) | 4B | 12,17 | 0,79 | 39,96 (22,55) |
| `kihahu/qwen3-4b-en-kik-mt` (prompt_3 oficial) | 4B | 38,67 | 10,70 | 40,68 (26,85) |

Con el prompt nativo de traduccion del autor, el adaptador alcanza 38,77 chrF y 10,82 BLEU en FLORES-200.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-4B en BF16 ocupa aproximadamente 8 GB de pesos; con cuantizacion de 4 bits, alrededor de 2,5-3 GB. El adaptador LoRA anade una cantidad marginal de memoria (repositorio de 0,5 GB).
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con lotes grandes; RTX 4090 o RTX 3090 para inferencia en BF16 de baja latencia.
- Compatibilidad con GPU de consumo: cabe en GPUs de 8-12 GB en cuantizacion de 4 bits (RTX 3060 Ti, RTX 4060 Ti, RTX 4070) y en 16-24 GB en BF16.
- Opciones de despliegue: vLLM o TGI con soporte de adaptadores LoRA; llama.cpp y Ollama requieren fusionar el adaptador en el modelo base (merge) antes de convertir a GGUF. La libreria declarada es PEFT.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al entrenarse con `enable_thinking=False`, la generacion es de una sola pasada y sin tokens de razonamiento, lo que reduce la latencia frente a configuraciones con modo thinking activado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FLORES `en->kik` chrF | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kihahu/qwen3-4b-en-kik-mt` | 4B (LoRA) | No disponible | 38,67 | Apache-2.0 | Hugging Face (PEFT) |
| `facebook/nllb-200-distilled-600M` | 0,6B | No disponible | 37,39 | CC-BY-NC-4.0 (uso comercial restringido) | Hugging Face |
| `Qwen/Qwen3-4B` (zero-shot) | 4B | No disponible | 12,17 | Apache-2.0 | Hugging Face |
| `AfroLlama-V1` | 8B | No disponible | 13,83 | No disponible | AfroBench |
| `Gemma-2-27B-IT` | 27B | No disponible | 27,59 | No disponible | AfroBench |

## Limitaciones y advertencias

- Traduccion unidireccional: el adaptador solo esta optimizado para `en -> ki`; en la direccion inversa `ki -> en` rinde peor que el modelo base (18,73 chrF frente a 23,63 en FLORES-200).
- Riesgo de alucinacion en entradas fuera de dominio: aunque los benchmarks son altos en los conjuntos evaluados, no hay datos sobre comportamiento en textos tecnicos especializados ni en variantes dialectales del kikuyu.
- Sesgos: el corpus se compone de fuentes especificas (African Next Voices y un dataset literario); el modelo puede reflejar sesgos de esas fuentes y no cubrir de forma uniforme todo el kikuyu hablado en Kenya.
- Licencia Apache-2.0 en el adaptador, pero el uso debe respetar tambien la licencia del modelo base `Qwen/Qwen3-4B`; el modelo de comparacion NLLB-600M tiene licencia CC-BY-NC-4.0, no apta para uso comercial.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false`).
- La evaluacion SIB-200 con `n=1` en la comprobacion ciega del TTS complementario y el tamano reducido de algunos conjuntos externos limitan la generalizacion de las cifras.
- No hay informacion sobre longitud de contexto efectiva tras el ajuste LoRA ni sobre rendimiento con entradas muy largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kihahu/qwen3-4b-en-kik-mt
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Preprint (Zenodo): https://zenodo.org/records/25572146
- Codigo y benchmarks registrados: https://github.com/kihahu/kikuyu-tts
- Modelo TTS complementario: https://huggingface.co/kihahu/qwen3-tts-1.7b-kikuyu
- Dataset African Next Voices: https://huggingface.co/datasets/MCAA1-MSU/anv_data_ke
- Dataset KnoxDevelopers: https://huggingface.co/datasets/KnoxDevelopers/english_kikuyu_sentence_pair_dataset
- FLORES-200: https://huggingface.co/datasets/Muennighoff/flores200
