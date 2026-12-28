# kihahu/qwen3-4b-en-kik-mt

## Resumen

`kihahu/qwen3-4b-en-kik-mt` es un adaptador LoRA de alto rango (`r=64`, `alpha=128`) entrenado en precisión BF16 sobre el modelo base `Qwen/Qwen3-4B` para traducción automática de inglés a kikuyu (gĩkũyũ), una lengua bantú hablada en Kenia. Lo desarrolla Samuel Kihahu (`kihahu`), y su objetivo es cubrir un hueco claro: los modelos multilingües generalistas rinden de forma muy pobre en kikuyu, y las alternativas especializadas de código abierto de tamaño reducido (como NLLB-200 distilled de 600M) quedan muy por detrás en calidad de traducción.

El adaptador se publica como pesos PEFT en formato safetensors, con un tamaño de repositorio de 0,5 GB, y se apoya en el modelo base de 4B parámetros de la familia Qwen3. Su rasgo diferencial es la consistencia en el uso de diacríticos vocálicos del kikuyu (`ĩ`, `ũ`), presentes en el 99,98 % de las frases generadas en el conjunto de test interno, frente al 3,37 % del modelo base sin ajuste.

Es relevante ahora porque demuestra que un ajuste fino ligero y bien documentado sobre un modelo abierto de 4B puede superar a sistemas fronterizos históricos en una lengua africana de bajos recursos, con auditorías de contaminación publicadas y benchmarks reproducibles. La contrapartida principal es la licencia: los pesos `v1` heredan `CC-BY-NC-4.0` por incluir datos de entrenamiento no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (`r=64`, `alpha=128`, BF16) sobre `Qwen/Qwen3-4B` |
| Parametros totales | 4B (modelo base); el adaptador LoRA se distribuye como pesos PEFT adicionales |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (`en`) y kikuyu (`ki`) |
| Licencia | CC-BY-NC-4.0 (los pesos `v1`; el codigo de entrenamiento e inferencia es Apache-2.0) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA, libreria `peft`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de alto rango (`r=64`, `alpha=128`) entrenado en BF16 sobre el transformer decoder-only `Qwen/Qwen3-4B`. El checkpoint publicado corresponde a `checkpoint-epoch-2`. El repositorio ocupa 0,5 GB, coherente con un adaptador de estas dimensiones sobre un modelo de 4B.

El corpus de ajuste combina 29.967 pares de `KnoxDevelopers/english_kikuyu_sentence_pair_dataset` (licencia CC-BY-NC-4.0) y 42.418 pares de African Next Voices (licencia CC-BY-4.0), es decir, unos 72.385 pares en total. El autor publica una auditoría de descontaminación en JSON que reporta 0 solapamientos exactos y 0 solapamientos normalizados en kikuyu frente al test interno, 7 solapamientos normalizados en inglés (0,16 %) y entre 16 y 23 near-duplicates de 5-gramas (0,37-0,54 %). Frente a FLORES-200 devtest y SIB-200 la auditoría declara 0 solapamientos exactos, normalizados y de 5-gramas con Jaccard ≥ 0,7, aunque los datos de preentrenamiento del modelo base Qwen3-4B no son públicos.

No se detalla en la información disponible si hubo RLHF, DPO u otras etapas de alineación posteriores al ajuste supervisado, ni el número total de tokens de entrenamiento o la composición exacta del dataset de African Next Voices.

## Capacidades

- Traducción automática de inglés a kikuyu (gĩkũyũ) con uso consistente de diacríticos vocálicos (`ĩ`, `ũ`).
- Generación de texto en kikuyu con presencia de diacríticos en el 99,98 % de las frases del test interno y 99,9 % en FLORES-200.
- Cumplimiento de la ley de Dahl en el 99,84 % de las salidas evaluadas en el test interno.
- Clasificación de temas en kikuyu (evaluada en SIB-200, 7 clases), con exactitud del 40,20 % en el mejor prompt y 27,06 % de media.
- Capacidades heredadas del modelo base Qwen3-4B (razonamiento, generación de código, matemáticas): no verificadas ni documentadas específicamente para este adaptador en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés y kikuyu según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Traducción de documentación oficial y administrativa al kikuyu: el adaptador produce salidas con diacríticos consistentes (99,98 % de frases con `ĩ`/`ũ`), lo que resulta adecuado para materiales educativos, avisos sanitarios o formularios públicos dirigidos a hablantes de kikuyu en Kenia.
- Localización de contenidos web y aplicaciones: con 4B parámetros y un adaptador de 0,5 GB, puede desplegarse junto al modelo base para traducir cadenas de interfaz y artículos de ayuda en pipelines de localización continua.
- Investigación en procesamiento de lenguas africanas de bajos recursos: el modelo sirve como línea base reproducible para experimentos de MT inglés-kikuyu, con benchmarks publicados en test interno (4.299 pares) y FLORES-200 (1.012 frases).
- Evaluación comparativa de sistemas de MT: al publicar BLEU, chrF++ y métricas específicas (presencia de diacríticos, ley de Dahl), permite contrastar sistemas fronterizos y modelos abiertos en kikuyu con metodología documentada.
- Generación de subtítulos y transcripciones traducidas: combinado con el modelo TTS complementario `kihahu/qwen3-tts-1.7b-kikuyu`, puede formar parte de una cadena de texto a voz en kikuyu para contenidos informativos o educativos.
- Clasificación temática de textos en kikuyu: las evaluaciones en SIB-200 (7 clases) indican que el modelo puede emplearse para etiquetado de noticias o documentos por tema, aunque con exactitud moderada (40,20 % en el mejor prompt).
- Prototipado de asistentes bilingües inglés-kikuyu: al estar construido sobre Qwen3-4B, puede integrarse en aplicaciones conversacionales donde la traducción al kikuyu sea una habilidad entre otras, siempre que se respete la restricción no comercial de la licencia.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) en el test interno de 4.299 pares inglés-kikuyu:

| Modelo | BLEU (IC 95 %) | chrF++ (IC 95 %) | Presencia de diacríticos (≥1 ĩ/ũ) | Ley de Dahl limpia |
|---|---|---|---|---|
| `Qwen/Qwen3-4B` (zero-shot) | 0,50 [0,40; 0,60] | 11,33 [11,15; 11,51] | 3,37 % | 99,93 % |
| `facebook/nllb-200-distilled-600M` | 7,06 [6,59; 7,56] | 25,45 [24,89; 25,99] | 52,73 % | 99,84 % |
| `kihahu/qwen3-4b-en-kik-mt` (v1) | 20,18 [19,49; 20,93] | 47,38 [46,91; 47,89] | 99,98 % | 99,84 % |

Resultados en AfroBench FLORES-200 (`eng_Latn` → `kik_Latn`, devtest, N=1.012, prompt oficial `prompt_3`) y SIB-200 (N=204):

| Modelo | Parametros | FLORES chrF | FLORES BLEU | Presencia de diacríticos | SIB-200 Acc (mejor / media) | SIB-200 Acc normalizada por bytes (mejor / media) |
|---|---|---|---|---|---|---|
| `Gemini-1.5-Pro-002` (AfroBench histórico) | Frontera | 29,78 | — | — | 74,51 / — | — |
| `Gemma-2-27B-IT` (AfroBench histórico) | 27B | 27,59 | — | — | 56,25 / — | — |
| `GPT-4o (2024-08-06)` (AfroBench histórico) | Frontera | 23,01 | — | — | 75,49 / — | — |
| `Llama-3.1-70B-Instruct` (AfroBench histórico) | 70B | 20,48 | — | — | 50,24 / — | — |
| `AfroLlama-V1` (AfroBench histórico) | 8B | 13,83 | — | — | 41,41 / — | — |
| `facebook/nllb-200-distilled-600M` (evaluación local) | 0,6B | 37,39 [36,54; 38,17] | 10,15 | 99,6 % | — | — |
| `Qwen/Qwen3-4B` (zero-shot) | 4B | 12,17 [11,68; 12,56] | 0,79 | 0,0 % | 37,25 / 26,76 | 37,25 / 28,92 |
| `kihahu/qwen3-4b-en-kik-mt` (v1, `prompt_3`) | 4B | 38,67 [37,95; 39,45] | 10,70 | 99,9 % | 40,20 / 27,06 | 35,29 / 31,57 |

El autor indica además que una evaluación preliminar de 300 frases reportó 12,43 BLEU frente a 3,01 de NLLB-600M; la tabla completa de 4.299 pares sustituye a esa cifra preliminar. La métrica de presencia de diacríticos mide la fracción de frases con al menos un `ĩ` o `ũ`, no la precisión carácter a carácter.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo base de 4B parámetros en BF16 requiere aproximadamente 8 GB de VRAM solo para los pesos, más el overhead de activaciones y caché KV; en cuantización de 4 bits el requisito baja a unos 2,5-3 GB, aunque el autor no publica cifras de cuantización para este adaptador.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; por tamaño del modelo base (4B) es plausible en GPUs de consumo con 8-24 GB de VRAM, pero el adaptador se publica en formato PEFT y no se documenta su conversión a formatos cuantizados.
- Opciones de despliegue: la model card indica la librería `peft`; no se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FLORES en→kik chrF | FLORES BLEU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `kihahu/qwen3-4b-en-kik-mt` | 4B (base) + LoRA | No disponible | 38,67 | 10,70 | CC-BY-NC-4.0 | Hugging Face (PEFT) |
| `facebook/nllb-200-distilled-600M` | 0,6B | No disponible | 37,39 | 10,15 | CC-BY-NC-4.0 | Hugging Face |
| `Qwen/Qwen3-4B` (zero-shot) | 4B | No disponible | 12,17 | 0,79 | No disponible en la información | Hugging Face |
| `AfroLlama-V1` | 8B | No disponible | 13,83 | — | No disponible en la información | AfroBench histórico |
| `Llama-3.1-70B-Instruct` | 70B | No disponible | 20,48 | — | No disponible en la información | AfroBench histórico |

En el test interno de 4.299 pares, el adaptador obtiene 20,18 BLEU y 47,38 chrF++, frente a 7,06 BLEU y 25,45 chrF++ de NLLB-200 distilled 600M y 0,50 BLEU del Qwen3-4B sin ajuste. En FLORES-200, el adaptador (38,67 chrF) supera ligeramente a NLLB-600M (37,39 chrF) y queda muy por encima de los sistemas fronterizos históricos de AfroBench (Gemini-1.5-Pro-002 con 29,78 chrF y GPT-4o con 23,01 chrF).

## Limitaciones y advertencias

- Licencia no comercial: los pesos `v1` se distribuyen bajo CC-BY-NC-4.0 porque el entrenamiento incluyó 29.967 pares del dataset `KnoxDevelopers/english_kikuyu_sentence_pair_dataset` (CC-BY-NC-4.0). El uso comercial requiere reentrenar solo con subconjuntos permisivos, según indica el autor.
- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada.
- Riesgo de alucinación: no se documenta una evaluación específica de fidelidad o alucinación; el modelo es un adaptador de traducción y no se han publicado métricas de seguridad.
- Dirección limitada: la model card describe el adaptador para inglés → kikuyu; no se documenta el rendimiento en la dirección inversa kikuyu → inglés.
- Cobertura lingüística restringida a inglés y kikuyu; no se documenta comportamiento en otras lenguas.
- La métrica de presencia de diacríticos mide la fracción de frases con al menos un `ĩ` o `ũ`, no la exactitud carácter a carácter de los diacríticos.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`) en el model-index.
- La auditoría de descontaminación no puede cubrir los datos de preentrenamiento de Qwen3-4B, que no son públicos.
- El adaptador se publica en formato PEFT y no se documentan conversiones a GGUF ni cuantizaciones, lo que puede complicar el despliegue en entornos de inferencia habituales.
- La evaluación SIB-200 muestra exactitud moderada (40,20 % en el mejor prompt, 27,06 % de media), por lo que la clasificación temática en kikuyu no debe considerarse fiable sin validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kihahu/qwen3-4b-en-kik-mt
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Preprint en Zenodo: https://zenodo.org/records/25572146
- Repositorio de código y benchmarks: https://github.com/kihahu/kikuyu-tts
- Auditoría de descontaminación: https://github.com/kihahu/kikuyu-tts/blob/main/results/paper1_decontamination_audit.json
- Ablación factorial TTS: https://github.com/kihahu/kikuyu-tts/blob/main/results/paper1_factorial_ablation.json
- Aviso de licencia (NOTICE): https://github.com/kihahu/kikuyu-tts/blob/main/NOTICE
- Modelo TTS complementario: https://huggingface.co/kihahu/qwen3-tts-1.7b-kikuyu
- Dataset `KnoxDevelopers/english_kikuyu_sentence_pair_dataset`: https://huggingface.co/datasets/KnoxDevelopers/english_kikuyu_sentence_pair_dataset
- Dataset `MCAA1-MSU/anv_data_ke`: https://huggingface.co/datasets/MCAA1-MSU/anv_data_ke
- Perfil del autor en GitHub: https://github.com/kihahu
