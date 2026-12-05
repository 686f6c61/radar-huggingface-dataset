# leakbyte/qwen35-9b-xianxia-vi-v3

## Resumen

Qwen3.5-9B Xianxia Translation (ZH → VI) v3 es un ajuste fino mediante LoRA del modelo base `unsloth/Qwen3.5-9B`, desarrollado por el usuario leakbyte. Está especializado en la traducción del chino al vietnamita de novelas web de género xianxia, cultivation y fantasía (tiên hiệp, tu tiên, huyền huyễn). El modelo resuelve un problema muy concreto: la traducción literaria de prosa de cultivación con terminología clásica sino-vietnamita, nombres propios consistentes y alineación estricta párrafo a párrafo entre original y traducción.

La relevancia de este modelo reside en su enfoque de dominio estrecho: en lugar de competir en capacidades generales, optimiza métricas de fidelidad estructural (alineación de marcadores `[[Pxxxx]]`, equilibrio de comillas de diálogo, glosario de nombres propios) que son críticas para pipelines de traducción de novelas por capítulos. La versión v3 incorpora 222 capítulos auditados de entrenamiento y reduce los segmentos que requieren reparación del 25,17% al 3,93% respecto al modelo base.

El modelo se distribuye tanto como adaptador LoRA en BF16 (222 MB) como en formato GGUF cuantizado Q4_K_M (5,43 GiB), lo que permite despliegue local en `llama.cpp`, LM Studio, Ollama o Unsloth Studio. La licencia es Apache 2.0 y los idiomas declarados son chino y vietnamita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5, clase `Qwen3_5ForConditionalGeneration`) con adaptador LoRA |
| Parametros totales | 9.197.093.888 (9,2 mil millones) |
| Parametros activos | no aplica (no es MoE); 58,2M parametros entrenables en el LoRA (0,61%) |
| Longitud de contexto | 10.240 tokens durante entrenamiento; servible con `-c 16384` en llama-server |
| Tipos de cuantizacion | GGUF Q4_K_M (5,43 GiB); adaptador LoRA en BF16 (222 MB) |
| Idiomas soportados | chino (zh), vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (modelo cuantizado) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3.5-9B`, un transformer decoder-only de 9,2 mil millones de parámetros. Sobre él se aplica un LoRA en BF16 (sin cuantización 4-bit, siguiendo la recomendación de Unsloth para Qwen3.5) con r=32, alpha=32, dropout 0,0 y módulos objetivo que cubren las proyecciones de atención y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El entrenamiento se ejecutó en una NVIDIA L40S (48 GB VRAM) durante 109 pasos, 1,0 época, con LR coseno de 1,5e-4, `adamw_8bit` y `train_on_responses_only` sobre la parte de respuesta del asistente.

El dataset consta de 222 capítulos auditados (866 muestras, ~3,15 millones de tokens, 566 términos de glosario) más 5 capítulos de validación fijos. Cada capítulo superó una auditoría de alineación 1-a-1 de párrafos y correlación de longitud (corr ≥ 0,85). El entrenamiento combina chunks completos de producción (3.200 caracteres chinos con glosario completo) con sub-chunks medios (1.000 caracteres con dropout de glosario de términos comunes) para internalizar el registro xianxia manteniendo paridad exacta con el prompt de inferencia. La innovación técnica destacable es el uso de `enable_thinking=False` y decodificación determinista (temperature=0,25, top_p=0,9) junto con una gramática GBNF de exclusión CJK/Hangul en `llama.cpp` para eliminar filtraciones de caracteres.

## Capacidades

- Traducción chino → vietnamita de prosa literaria de género xianxia, cultivation y fantasía.
- Preservación estricta de alineación párrafo a párrafo mediante marcadores `[[TITLE]]` y `[[P0001]]..[[Pxxxx]]`.
- Mantenimiento de glosario de nombres propios sino-vietnamitas y terminología de cultivación (99,20% de adherencia).
- Equilibrio de comillas de diálogo (100% en validación).
- Generación en modo no-thinking (etiquetas think vacías) para traducción directa.
- Inferencia con gramática GBNF para bloquear filtraciones de caracteres CJK/Hangul.
- Capacidades generales heredadas del Qwen3.5-9B base (generación de texto, razonamiento, código), aunque no optimizadas en este ajuste.
- Soporte multilingüe limitado a los pares zh y vi declarados.

## Casos de uso

- Traducción automatizada de novelas web xianxia por capítulos: el modelo procesa chunks de 3.200 caracteres chinos y devuelve vietnamita con marcadores `[[Pxxxx]]` alineados, lo que permite ensamblar capítulos completos sin desalineación de párrafos.
- Pipeline de publicación de novelas serializadas: integrado en un sistema que descarga capítulos, traduce y publica, el modelo mantiene consistencia de nombres propios y términos de cultivación gracias a su glosario de 566 términos.
- Localización de contenido de cultivación para plataformas de lectura: la fidelidad estructural del 100% en marcadores y comillas reduce la necesidad de revisión manual a solo el 3,93% de segmentos.
- Traducción asistida con revisión humana: el modelo genera borradores de alta calidad literaria en vietnamita que un editor revisa, reduciendo el coste frente a traducción manual desde cero.
- Investigación en traducción literaria de dominio: sirve como caso de estudio de ajuste fino LoRA con métricas de fidelidad estructural y generalización OOD verificada.
- Despliegue local en estaciones de trabajo: el GGUF Q4_K_M (5,43 GiB) se ejecuta en `llama.cpp` o LM Studio en hardware consumer para traducción offline sin dependencia de API.
- Evaluación comparativa de pipelines de traducción: sus métricas chrF++ y de reparación permiten comparar estrategias de post-procesado y gramáticas de restricción.

## Benchmarks y rendimiento

Evaluación sobre 5 capítulos de validación (433 párrafos) con decodificación idéntica (temperature=0,25, top_p=0,9, sin auto-reparación):

| Metrica | Base | v1 (41 ch) | v2 (132 ch) | v3 (222 ch) |
|---|---:|---:|---:|---:|
| Best validation loss | — | 0,3443 | 0,3735 | 0,3729 |
| Chunks alineados (%) | 100,0 | 100,0 | 100,0 | 100,0 |
| Coincidencia `[[Pxxxx]]` (%) | 100,0 | 100,0 | 100,0 | 100,0 |
| Segmentos que requieren reparación (%) | 25,17 | 5,08 | 4,16 | 3,93 |
| Filtraciones CJK/Hangul | 96 | 20 | 15 | 15 |
| Filtraciones de pronombre/registro | 6 | 1 | 2 | 1 |
| Inglés/pinyin/typo/paréntesis extra | 0 | 0 | 0 | 0 |
| Acierto de glosario de nombres propios (%) | 96,78 | 99,20 | 99,46 | 99,20 |
| Equilibrio de comillas de diálogo (%) | 100,0 | 100,0 | 100,0 | 100,0 |
| chrF++ vs referencia | 73,19 | 72,24 | 70,10 | 69,62 |

El descenso de chrF++ en v2 y v3 se atribuye a mayor variedad y naturalidad de la prosa literaria, no a peor calidad; los capítulos de validación fueron redactados originalmente por el modelo base, lo que favorece la superposición n-grama del base pese a sus 96 filtraciones CJK.

## Requisitos de hardware

- VRAM estimada para inferencia: ~5,5-6 GB con GGUF Q4_K_M (5,43 GiB de pesos más overhead de contexto); ~18-20 GB para el modelo base en BF16 completo.
- GPU recomendadas: NVIDIA L40S (usada en entrenamiento), A100, H100 para el modelo completo en BF16; RTX 4090, RTX 3090, RTX 4070 Ti para el GGUF cuantizado.
- Cabe en GPU consumer: sí, el GGUF Q4_K_M funciona en GPUs con 8 GB o más de VRAM; también en CPU vía `llama.cpp`.
- Opciones de despliegue: `llama.cpp` (`llama-server` con `--jinja`), LM Studio, Ollama, Unsloth Studio; el adaptador LoRA requiere `peft` y el modelo base `unsloth/Qwen3.5-9B`.
- Latencia y throughput: no disponible en la información proporcionada. El entrenamiento reportó 18m 51s para 109 pasos con pico de 35,59 GB de VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen35-9b-xianxia-vi-v3 | 9,2B | 10.240 (entrenamiento) | Traducción zh→vi xianxia | Apache 2.0 | HF (LoRA + GGUF) |
| Qwen3.5-9B base | 9,2B | no disponible | Propósito general | Apache 2.0 | HF |
| NLLB-200 (Meta) | 600M-54B | 512 | Traducción multilingüe general | CC-BY-NC 4.0 | HF |
| Opus-MT (Helsinki-NLP) | ~75M-1B | 512 | Traducción por pares | Apache 2.0 / CC-BY | HF |

La comparación directa con NLLB u Opus-MT es limitada: estos modelos no están especializados en prosa xianxia ni en alineación estructural de párrafos, y sus ventanas de contexto son mucho menores. El modelo de leakbyte compite en el nicho de traducción literaria de dominio con fidelidad estructural, donde los traductores generalistas fallan en consistencia de glosario y marcadores.

## Limitaciones y advertencias

- Dominio muy estrecho: optimizado solo para zh→vi de género xianxia; su rendimiento en otros géneros o pares de idiomas no está verificado.
- El modo thinking está desactivado por diseño (`enable_thinking=False`); no se ha evaluado su comportamiento con razonamiento explícito.
- Persisten 15 filtraciones de caracteres CJK/Hangul en bruto; requieren la gramática GBNF de exclusión en `llama.cpp` para eliminarse al 100%.
- chrF++ inferior al base (69,62 vs 73,19) por mayor variedad de prosa; la métrica no captura naturalidad literaria, pero indica divergencia superficial respecto a la referencia.
- Riesgo de alucinación en términos de cultivación no vistos durante el entrenamiento; la generalización OOD se verificó sin filtraciones de personajes o sectas, pero el espacio de nombres propios es amplio.
- Dataset de solo 222 capítulos y 566 términos de glosario; la cobertura terminológica puede ser insuficiente para obras con vocabulario muy específico.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B tiene sus propias condiciones que deben verificarse.
- Solo 2 descargas y 0 likes en el momento de la ficha; no hay validación independiente de la comunidad.
- El repositorio incluye un GGUF Q4_K_M; no se ofrecen otras cuantizaciones (Q5, Q8, etc.) en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/leakbyte/qwen35-9b-xianxia-vi-v3
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-9B
- Informe de evaluación: `eval/eval_comparison.md` (dentro del repositorio)
- Puntuaciones de evaluación: `eval/eval_scorecard.csv` (dentro del repositorio)
- Curva de pérdida: `eval/loss_curve.png` (dentro del repositorio)
