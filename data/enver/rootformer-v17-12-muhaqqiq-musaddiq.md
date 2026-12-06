# enver/rootformer-v17.12-muhaqqiq-musaddiq

## Resumen

Rootformer-27B Stage 17.12, denominado `Al-Muḥaqqiq al-Muṣaddiq`, es un modelo de traducción del árabe (clásico y estándar moderno) al inglés desarrollado por el usuario enver sobre el modelo base Qwen/Qwen3.8-27B. Se distribuye como un ajuste fino completamente autónomo de 26.895.998.464 parámetros (aproximadamente 27B), empaquetado en 12 shards de safetensors en bfloat16 listos para servir con vLLM en FP8 sin conflictos de configuración de cuantización.

El modelo está especializado en el dominio del *turāth* (patrimonio textual árabe-islámico clásico): teología, filosofía, jurisprudencia, lógica, retórica, hadiz y exégesis coránica. Su innovación principal es una capa léxica de "formas clásicas" (Lexicon V2 con 143.110 entradas) que opera sin tokenización BPE para el árabe, junto con un mecanismo de citación coránica integrado en el modelo que evita la fabricación de referencias a versículos ausentes en el texto fuente.

Es relevante por su enfoque en un nicho poco cubierto (traducción de árabe clásico a inglés con control de alucinación en citas coránicas) y porque publica una evaluación propia reproducible (TurāthBench) con métricas chrF++/BLEU sobre corpus clásicos no vistos, además de benchmarks públicos estándar como FLORES-200 y NTREX-128.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen/Qwen3.8-27B) con capa léxica externa "Sībawayh-Khalīl Layer-0" sin BPE |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 12.288 tokens (configurado en el ejemplo de servicio vLLM con `--max-model-len 12288`) |
| Tipos de cuantizacion | FP8 (recomendado y validado con vLLM); pesos publicados en bfloat16 |
| Idiomas soportados | ar (árabe clásico y estándar moderno), en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (12 shards bfloat16, 50,10 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer decoder-only de aproximadamente 27B parámetros, y se ajusta mediante un proceso iterativo por etapas (la versión publicada es la "Stage 17.12"). La técnica de combinación de pesos empleada es "Exact Weight-Space Basin Souping", un promedio en el espacio de pesos de dos checkpoints previos (0,50 × Stage 17.11 + 0,50 × Stage 17.10), lo que sugiere un entrenamiento por fases con múltiples checkpoints intermedios y fusión posterior en lugar de un único ajuste fino monolítico.

La innovación técnica destacable es la capa léxica "Contextual Sībawayh-Khalīl Layer-0" (Lexicon V2, 143.110 formas clásicas) que opera en modo "BPE-free" para el árabe, es decir, sin depender de la tokenización subpalabra estándar para el texto árabe clásico. Además, incorpora un runtime de "Pre-Generation Muṣḥaf" que inyecta contexto coránico antes de la generación (sin reparación post-hoc) y un guardián de ṣalawāt. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Traducción de árabe clásico (*turāth*) y árabe estándar moderno a inglés, con especialización en géneros como kalām, falsafah, uṣūl al-fiqh, manṭiq, adab, balāghah, ḥadīth, rijāl, fiqh y tafsīr.
- Citación coránica integrada: genera referencias canónicas en formato `[Q. SuraName S:A]` y se abstiene de fabricar números de versículo cuando no aparecen en la fuente (modo "zero-hint").
- Modo de pre-generación `Muṣḥaf`: inyecta contexto coránico antes de generar, con cero reparación post-hoc.
- Capa léxica contextual sin BPE para formas clásicas árabes (Lexicon V2).
- Guardián de ṣalawāt (protección de fórmulas de bendición profética).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a ar y en según la model card.

## Casos de uso

- Digitalización y traducción de corpus de patrimonio islámico: el modelo traduce capítulos clásicos completos (hasta 12.288 tokens de contexto) manteniendo terminología técnica de fiqh, kalām y uṣūl, lo que lo hace adecuado para proyectos de edición digital de *turāth*.
- Traducción académica de textos de teología y filosofía islámica: su mejor rendimiento por género se da en kalām y falsafah (chrF++ 66,490), por lo que encaja en la preparación de traducciones de referencia para publicaciones especializadas.
- Traducción de literatura y retórica árabe (adab y balāghah): con chrF++ 63,097, sirve para borradores de traducción de antologías y estudios literarios.
- Traducción de ḥadīth y obras biográficas (rijāl): chrF++ 62,357 sobre 40 capítulos no vistos, útil en pipelines de catalogación y traducción de compendios de tradiciones.
- Anotación y verificación de citas coránicas: el modo de citación con abstención (82,0% de pasajes sin alucinación en modo zero-hint) permite usar el modelo como verificador o generador de referencias coránicas en herramientas de estudio, con revisión humana posterior.
- Servicio de traducción vía API compatible con OpenAI: el despliegue con vLLM (`--quantization fp8`, hasta 128 secuencias concurrentes) permite ofrecer traducción ar→en a ~2.420 tok/s en una H100 80GB, adecuado para plataformas editoriales o de investigación con volumen alto.
- Evaluación comparativa de traducción árabe clásica: al publicar TurāthBench y su leaderboard, el modelo sirve como referencia o baseline en investigación sobre traducción automática de lenguas históricas.

## Benchmarks y rendimiento

Resultados publicados en la model card (vLLM 0.34.0, FP8, 1× NVIDIA H100 80GB):

| Benchmark | Modo | Frases | BLEU | chrF++ | Throughput |
|---|---|---:|---:|---:|---:|
| FLORES-200 devtest (arb→eng) | Plain BPE | 1.012 | 39,562 | 63,453 | 1.605,3 tok/s |
| FLORES-200 devtest (arb→eng) | Layer-0 BPE-free | 1.012 | 39,178 | 63,210 | 1.469,4 tok/s |
| NTREX-128 (arb→eng) | Plain BPE | 1.997 | 33,803 | 59,594 | 1.527,4 tok/s |
| NTREX-128 (arb→eng) | Layer-0 BPE-free | 1.997 | 33,328 | 59,265 | 1.517,6 tok/s |

Evaluación interna sobre corpus clásicos:

| Suite | Métrica | Resultado |
|---|---|---|
| Suite 1 Track 1 v1.0 (36 zero-hint) | Aciertos | 34/36 (94,4%) |
| Suite 1 Track 1 v1.1 (56 zero-hint) | Aciertos | 48/56 (85,7%) |
| Suite 1B Production Grounded (+Lisān/Ḍabṭ) | Aciertos | 55/56 (98,2%) |
| Suite 2 (8 capítulos, 6 géneros) | chrF++ / BLEU | 63,255 / 40,33 |
| Suite 3 (8 Rāzī ciegos) | chrF++ vs Ref / vs Frontier | 61,631 / 61,085 |
| Suite 4 (200 capítulos no vistos) | chrF++ / BLEU | 62,590 / 39,276 |
| Suite 5A (50 pasajes, zero-hint) | Citas sin alucinación | 41/50 (82,0%) |
| Suite 5B (50 pasajes, pre-gen Muṣḥaf) | Recall exacto Pass-1 | 67/80 (83,8%), 0 erróneas |

Desglose por género (Suite 4, 200 capítulos): kalām/falsafah chrF++ 66,490; uṣūl al-fiqh/manṭiq 65,559; adab/balāghah 63,097; ḥadīth/rijāl 62,357; fiqh 61,931; tafsīr/lexicon 55,337.

## Requisitos de hardware

- VRAM estimada: los pesos en bfloat16 ocupan 50,10 GB, por lo que se recomienda una GPU con al menos 48 GB para FP8 y margen para KV cache; con FP8 el consumo de pesos baja aproximadamente a la mitad (~27 GB), pero el ejemplo oficial apunta a 1× GPU de 48 GB o superior.
- GPU recomendadas: NVIDIA H100 80GB (configuración de referencia, 2.420,4 tok/s); A100 80GB como alternativa viable; GPUs de 48 GB (L40S, A6000 Ada) para FP8 con contexto reducido.
- GPU de consumo: no cabe en GPUs consumer de 24 GB (RTX 4090) en bfloat16; requeriría cuantización adicional no documentada en la información disponible.
- Opciones de despliegue: vLLM (soporte oficial, con `--quantization fp8`, `--language-model-only`, `--trust-remote-code`), runtime propio `rootformer_runtime` (clase `RootformerVllmTranslator`). Soporte de llama.cpp, Ollama o TGI: no disponible en la información proporcionada.
- Latencia y throughput: 2.420,4 tok/s en H100 80GB con FP8 y 128 secuencias concurrentes; 1.469–1.605 tok/s en FLORES-200 y ~1.517–1.527 tok/s en NTREX-128.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rootformer-27B Stage 17.12 | ~26,9B | 12.288 | Traducción ar clásico→en con citación coránica | apache-2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | ~27B | no disponible | Modelo generalista multilingüe | según modelo base | Hugging Face |
| Modelos de traducción NLLB (p. ej. NLLB-200) | 0,6B–54B | ~512–1.024 | Traducción multilingüe general | CC-BY-NC (versiones grandes) | Hugging Face |
| Modelos MT árabe-inglés genéricos (p. ej. Helsinki-NLP opus-mt-ar-en) | ~77M–300M | ~512 | Traducción neuronal ligera | CC-BY-4.0 | Hugging Face |

No se dispone de comparaciones directas publicadas con modelos especializados en árabe clásico de tamaño comparable en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: solo traduce ar→en; no se documentan capacidades de generación general, razonamiento, código o matemáticas.
- Riesgo de alucinación en citas coránicas: incluso en el mejor modo, el 82,0% de pasajes sin alucinación implica que un 18% puede contener citas incorrectas; requiere verificación humana en contextos religiosos o académicos.
- El modo de citación pre-generación `Muṣḥaf` alcanza 83,8% de recall exacto, no el 100%; no debe usarse como fuente autoritativa sin revisión.
- Rendimiento desigual por género: tafsīr y léxico coránico obtienen chrF++ 55,337, notablemente inferior al resto (hasta 66,490 en kalām), lo que indica menor calidad en textos de semántica coránica.
- La capa BPE-free (Layer-0) reduce ligeramente las métricas frente al modo BPE plano en FLORES-200 y NTREX-128 (p. ej. BLEU 39,178 vs 39,562 en FLORES-200), por lo que su uso debe evaluarse según el dominio.
- Idiomas limitados a ar y en: no cubre otras lenguas semíticas ni variantes dialectales modernas.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen subyacente y de los corpus de entrenamiento, no detalladas en la información disponible.
- El modelo requiere `--trust-remote-code` y un runtime propio (`rootformer_runtime`), lo que añade superficie de riesgo en producción y dependencia de código del autor.
- No se documentan sesgos conocidos, composición del dataset ni procesos de alineación (RLHF/DPO), lo que dificulta evaluar riesgos de sesgo religioso o ideológico.
- Descargas muy bajas (78) y ausencia de likes: ecosistema de validación externa reducido; los benchmarks son en su mayoría autoinformados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/enver/rootformer-v17.12-muhaqqiq-musaddiq
- Leaderboard TurāthBench: https://huggingface.co/spaces/enver/turath-bench-leaderboard
- Dataset de benchmark: https://huggingface.co/datasets/enver/turath-bench-classical-arabic-en
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
