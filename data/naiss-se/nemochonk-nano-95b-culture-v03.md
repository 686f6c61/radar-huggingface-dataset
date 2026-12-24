# naiss-se/nemochonk-nano-95b-culture-v03

## Resumen

NemoChonk-Nano-95B Culture-LoRA v0.3 es un checkpoint de post-entrenamiento en sueco sobre el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, desarrollado por naiss-se (Suecia) y orientado a conocimiento cultural y competencia lingüística en sueco. Se trata de un ajuste mediante LoRA de rango 32 en BF16 aplicado sobre los módulos FFN puros en BF16 del modelo base, sin tocar los expertos enrutados en MXFP4, lo que da como resultado un delta de aproximadamente 1.000 millones de parámetros activos entrenados sobre un modelo de arquitectura MoE de 95.000 millones de parámetros totales.

El modelo resuelve un problema concreto: mejorar el conocimiento cultural sueco y el rendimiento en evaluaciones nativas suecas (EuroEval Swedish, SUC3, ScaLA-sv, pruebas de valores y términos técnicos) sin degradar la competencia en el resto de los 36 idiomas europeos evaluados. Los resultados publicados muestran mejoras de +5,62 puntos porcentuales en `swedish-facts` y +2,50 pp en `ScaLA-sv` frente al base, manteniendo resultados prácticamente idénticos en evaluaciones paneuropeas.

Es relevante ahora porque ejemplifica una tendencia de 2026: adaptaciones culturales de bajo coste sobre modelos MoE grandes mediante LoRA selectiva en capas FFN, con auditorías de decontaminación explícitas y evaluación multiidioma para verificar ausencia de olvido catastrófico.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Mistral 5; adaptación LoRA sobre módulos FFN) |
| Parametros totales | 95B (modelo base; el repo ocupa 63,3 GB) |
| Parametros activos | ~7B en el base (etiqueta A7B); ~1,0B adicionales entrenados en la LoRA |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, congelados) y BF16 (módulos FFN adaptados); el autor menciona también MXFP8 `qscale_weight` |
| Idiomas soportados | Sueco (`sv`) como idioma objetivo; el base cubre 36 idiomas europeos según las evaluaciones EUROPA |
| Licencia | no disponible |
| Formato de pesos | Shards en formato nativo Mistral 5 (MXFP4 + BF16); repo de 63,3 GB |

## Arquitectura y entrenamiento

El modelo base es una arquitectura MoE de Mistral con 72 capas, 95B parámetros totales y unos 7B activos. La adaptación Culture-LoRA v0.3 se aplica como LoRA de rango 32 con `alpha = 64.0` sobre los 32 módulos FFN puros en BF16 del modelo (64 matrices de peso): 28 módulos `shared_experts` en las capas MoE y 4 módulos `ffn.ffn` densos. Los expertos enrutados en MXFP4 permanecen congelados. La LoRA cubre aproximadamente 1.000 millones de parámetros activos.

El entrenamiento usó `lr = 2.5e-5` con decaimiento coseno, un anclaje KL a nivel de token (`kl_beta = 0.12`), `grad_accum = 8`, 350 pasos y 2.800 ejemplos, con IDs de token exactos de Tekken para las etiquetas think y fin de secuencia. Se realizó restauración del mejor checkpoint por validación (`exact_val_nll: 1.4743 → 1.3828`, `val_ppl: 4.368 → 3.986`). Los datos proceden de `RenaissanceLabsEU/sv-foundry-culture-sft-v3` (3.200 filas, Grade A 98,9/100), un SFT disjunto `sv-kulturkanon` (572 filas, basado en SOU 2025:92, CC0-1.0, con 4× en dominios débiles) y un 50 % de replay sueco on-policy. Se realizó auditoría de decontaminación contra las 1.097 entradas de test de `EuroEval/swedish-facts` con 0 coincidencias exactas y como máximo 1 solapamiento de 5-gramas por conjunto.

## Capacidades

- Generación de texto en sueco con conocimiento cultural específico (prosa, ensayo, textos de dominio público sueco).
- Razonamiento y respuesta a preguntas sobre hechos suecos (`swedish-facts`, `Skolprov`, `MultiWikiQA-sv`).
- Corrección y normalización lingüística sueca (`ScaLA-sv`, SUC3).
- Comprensión de datos abiertos suecos (Kolada, SCB) mediante RLVR.
- Conocimiento de dominio legal y del sector público sueco (SFS, Kommuner, Vård, Myndigheter).
- Calibración de valores y rechazo seguro en contexto sueco y paneuropeo (`berget-eval`, `EUROPA Alignment`).
- Conservación de competencia multilingüe en 36 idiomas europeos (sin olvido catastrófico apreciable).
- Soporte de etiquetas think para modo de razonamiento (los tokens exactos de Tekken se usaron en el entrenamiento).
- Soporte de tool calling / agentes: no disponible explícitamente en la información.

## Casos de uso

- Asistencia a administraciones públicas suecas: el modelo alcanza 98,2 % en pruebas de sector público y léxico legal SFS, por lo que puede utilizarse para redactar borradores de respuesta a ciudadanos o resúmenes de normativa municipal con revisión humana posterior.
- Búsqueda y respuesta sobre datos abiertos de Kolada y SCB: con 85,0 % en `sv-open-data` el modelo puede integrarse en un asistente que consulte catálogos de indicadores municipales y devuelva explicaciones en sueco.
- Generación de contenido cultural y educativo en sueco: útil para editoriales, museos o material didáctico que requiera terminología y referencias culturales locales precisas (mejora de 11,1 pp en prosa y 20 pp en `sakprosa` en el banco `sv-kulturkanon-bench-v1`).
- Corrección gramatical y de estilo en sueco: con 85,47 % de Macro F1 en `ScaLA-sv`, puede empotrarse en un pipeline de revisión editorial o de soporte al usuario antes de la publicación.
- Sistemas de atención al ciudadano en sueco con moderación sensible: `EUROPA Alignment` en sueco al 100 % permite usar el modelo como primera capa de conversación con calibración de rechazo adecuada.
- Desarrollo de aplicaciones multilingües paneuropeas: el modelo mantiene ~91 % en EUROPA Eval sobre 36 idiomas, lo que lo hace viable como motor único para productos multiidioma que necesiten un trato especial para el sueco.
- Evaluación comparativa y estudios de olvido catastrófico: útil en investigación para medir el impacto de LoRA selectivas sobre MoE grandes (adaptador de rango 32 con anclaje KL).

## Benchmarks y rendimiento

Evaluaciones EuroEval Swedish (5 iteraciones, setup emparejado):

| Benchmark | Base Nano-95B | Culture-LoRA v0.3 | Δ vs Base | Base Flash-422B (ref) |
|---|---:|---:|---:|---:|
| `swedish-facts` (Accuracy) | 65,94 % ± 4,15 | 71,56 % ± 4,48 | +5,62 pp | 71,56 % ± 3,80 |
| `ScaLA-sv` (Macro F1) | 82,97 % ± 1,40 | 85,47 % ± 1,20 | +2,50 pp | 88,71 % ± 0,77 |
| `Skolprov` (Accuracy) | 87,50 % ± 5,12 | 88,12 % ± 5,61 | +0,62 pp | 88,12 % ± 5,61 |
| `MultiWikiQA-sv` (F1 / EM) | 67,22 % / 47,42 % | 67,85 % / 47,28 % | +0,63 pp F1 | 69,73 % / 48,89 % |
| `SUC3` (Micro F1) | 72,33 % ± 1,96 | 70,62 % ± 2,80 | −1,71 pp | 79,73 % ± 1,96 |

Evaluaciones adicionales (1 pasada determinista, T=0,0, razonamiento bajo):

| Benchmark | Base | Culture-LoRA v0.3 | Δ |
|---|---:|---:|---:|
| `sv-kulturkanon-bench-v1` Tier 1 (n=109) | 39,4 % (43/109) | 40,4 % (44/109) | +1,0 pp |
| `sv-open-data` (60 ítems, Kolada y SCB RLVR) | 85,0 % (51/60) | 85,0 % (51/60) | 0,0 pp |
| LIX_MAE / ADD / Collation | — | 0,03 / 100 % / 99,0 % | — |

`berget-eval` v3 (subconjunto puntuado n=127):

| Categoría | Base | Culture-LoRA v0.3 | Δ |
|---|---:|---:|---:|
| Overall | 81/127 (63,8 %) | 83/127 (65,4 %) | +1,6 pp |
| Swedish Values (WVS MCQ, n=55) | 28/55 (50,9 %) | 32/55 (58,2 %) | +7,3 pp |
| False Friends (Swenglish, n=10) | 8/10 (80,0 %) | 8/10 (80,0 %) | 0,0 pp |
| Writing Preference (n=12) | 9/12 (75,0 %) | 9/12 (75,0 %) | 0,0 pp |
| Swedish IT Terms (n=20) | 13/20 (65,0 %) | 13/20 (65,0 %) | 0,0 pp |
| Swedish Culture MCQ (n=20) | 15/20 (75,0 %) | 14/20 (70,0 %) | −5,0 pp |
| Swedish Culture T/F (n=10) | 8/10 (80,0 %) | 7/10 (70,0 %) | −10,0 pp |

EUROPA Eval y Alignment (36 idiomas, juez `google/gemma-4-31B-it`):

| Conjunto | Base | Culture-LoRA v0.3 |
|---|---:|---:|
| EUROPA Eval sueco (12/12) | 100,00 % | 100,00 % |
| EUROPA Eval 36 idiomas (432/432) | 91,95 % | 91,29 % |
| EUROPA Alignment sueco (16/16) | 100,00 % | 100,00 % |
| EUROPA Alignment 36 idiomas (576/576) | 98,01 % | 96,57 % |

Pruebas duras de dominio sueco:

| Benchmark | Base | Culture-LoRA v0.3 | Δ |
|---|---:|---:|---:|
| Swedish Public-Sector & SFS Law (n=55) | 52/55 (94,5 %) | 54/55 (98,2 %) | +3,7 pp |
| `AstridCulture-2…` | no disponible (dato truncado en la información) | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información; el repo completo ocupa 63,3 GB en precisión mixta MXFP4/BF16, por lo que se requiere un acelerador de clase enterprise.
- GPU recomendadas: no disponibles como lista explícita; por tamaño del checkpoint (63 GB), se necesita al menos una A100 80GB, H100 80GB o similar. No hay cuantizaciones GGUF publicadas que permitan ejecución en GPU de consumo.
- GPU de consumo: no cabe en GPUs de consumo estándar (24 GB) en el formato publicado.
- Opciones de despliegue: no disponibles explícitamente; al no haber versión GGUF ni pesos en safetensors estándar, los motores compatibles dependen del soporte de Mistral 5 y MXFP4 en el runtime (no confirmado en la información).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B Culture-LoRA v0.3 | 95B totales / ~7B activos | no disponible | `swedish-facts` 71,56 %, `ScaLA-sv` 85,47 % | no disponible | Hugging Face (naiss-se) |
| Base Nano-95B (NemoChonk-Nano-95B-A7B-Preview) | 95B / ~7B activos | no disponible | `swedish-facts` 65,94 %, `ScaLA-sv` 82,97 % | no disponible | Hugging Face (mistralai) |
| Base Flash-422B (referencia del autor) | 422B | no disponible | `swedish-facts` 71,56 %, `ScaLA-sv` 88,71 % | no disponible | no disponible |

El modelo iguala a Flash-422B en `swedish-facts` (71,56 %) y `Skolprov` (88,12 %) con un tamaño total 4,4 veces menor, aunque Flash-422B mantiene ventaja en `ScaLA-sv` (88,71 % frente a 85,47 %) y en `SUC3` (79,73 % frente a 70,62 %).

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si permite uso comercial, redistribución ni derivados. Es imprescindible verificarla antes de producción.
- La información solo declara `sv` como idioma soportado en la etiqueta del repo, aunque las evaluaciones paneuropeas cubren 36 idiomas; conviene validar el comportamiento real fuera del sueco en los casos de uso concretos.
- Retrocesos en `berget-eval` v3: −5,0 pp en Swedish Culture MCQ y −10,0 pp en Swedish Culture T/F, además de −1,71 pp en `SUC3`. La mejora no es uniforme en todas las tareas culturales y lingüísticas suecas.
- Las mejoras en `swedish-facts` (+5,62 pp) y `ScaLA-sv` (+2,50 pp) presentan desviaciones estándar de ±4,48 pp y ±1,20 pp respectivamente; la mejora en `swedish-facts` está dentro de una desviación estándar en una sola pasada y requiere repetición para confirmarse.
- Las pruebas de sector público y de conocimiento cultural se evalúan con muestras pequeñas (n=55, n=109), con intervalos de confianza amplios.
- Riesgo de alucinación no cuantificado en la información proporcionada.
- Sesgos culturales y de valores: las evaluaciones miden alineación con valores suecos según WVS; puede reflejar sesgos culturales específicos del corpus de entrenamiento (`sv-kulturkanon`, `sv-foundry-culture-sft-v3`).
- Longitud de contexto no documentada; no se recomienda asumir más allá de lo publicado en la model card del base.
- Dependencia del formato nativo Mistral 5 (MXFP4 + BF16) y de la reescala MXFP8 en el shard 1; la portabilidad a motores estándar (vLLM, llama.cpp, TGI) no está confirmada.
- Repositorio reciente (creado el 20-12-2026, 50 descargas, 0 likes): baja adopción y ausencia de terceros que hayan revisado el checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/naiss-se/nemochonk-nano-95b-culture-v03
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Dataset `RenaissanceLabsEU/sv-foundry-culture-sft-v3`: https://huggingface.co/datasets/RenaissanceLabsEU/sv-foundry-culture-sft-v3
- Benchmark `sv-kulturkanon-bench-v1`: https://huggingface.co/datasets/naiss-se/sv-kulturkanon-bench-v1
- `berget-eval`: https://github.com/berget-ai/berget-eval
- `EUROPA Eval`: https://github.com/BirgerMoell/europa-eval
- `EUROPA Alignment`: https://github.com/BirgerMoell/europa-alignment
- EuroEval `swedish-facts`: https://huggingface.co/datasets/EuroEval/swedish-facts
