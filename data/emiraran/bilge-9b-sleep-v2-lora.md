# emiraran/bilge-9b-sleep-v2-lora

## Resumen

Bilge-9B-Sleep-v2 es un adaptador LoRA (PEFT) publicado por el usuario emiraran sobre el modelo base BILGEM-AI/Bilge-9B-base, un modelo de 9.000 millones de parámetros de la familia Qwen3 orientado al turco. El adaptador se entrena con QLoRA de 4 bits (r=16, alpha=32) para mejorar el razonamiento y la precisión en preguntas de opción múltiple en turco sobre cuatro benchmarks oficiales de TÜBİTAK BİLGEM.

El repositorio contiene únicamente los pesos del adaptador y la configuración del tokenizador (unos 189 MB), no los pesos del modelo base. Su relevancia radica en que documenta una mejora media de +4,41 puntos sobre el modelo base oficial en la media de las cuatro tareas evaluadas (ARC-Challenge-TR, Hellaswag-TR, PIQA-TR y GSM8K-TR), con una auditoría explícita de fuga de datos (zero-leakage) y un método de entrenamiento reproducible en una única GPU de 24 GB.

El modelo está etiquetado como experimental y de investigación (tags `turkish`, `reasoning`, `bilgem`, `qwen3`), con 0 descargas y 0 likes en el momento de la consulta, y sin licencia declarada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, según tags) con adaptador LoRA PEFT |
| Parametros totales | 9B en el modelo base (no disponible el desglose exacto) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 (QLoRA); el adaptador se publica en safetensors; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | Turco (tr) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, ~189 MB) |
| Modelo base | BILGEM-AI/Bilge-9B-base |
| Libreria | peft (compatible con transformers) |
| Hiperparametros LoRA | r=16, alpha=32 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre BILGEM-AI/Bilge-9B-base, un transformer decoder-only de la familia Qwen3 según las etiquetas del repositorio. El entrenamiento es un QLoRA de 4 bits (NF4) con r=16 y alpha=32, ejecutado durante 1 época sobre 7.540 ejemplos totales: 3.043 ítems de matemáticas, 4.201 ejemplos limpios de malhajar/arc-tr (train/val) y 296 ejemplos de BILGEM-AI/PIQA-TR con sobremuestreo 2x. Se usó batch efectivo de 32, 235 pasos de optimizador, LR coseno de 2,5e-5 y 8% de warmup, todo en una única GPU NVIDIA L4 de 24 GB.

El método tiene dos fases. La parte A ("dreaming") es una generación autoinducida en 5-shot: el modelo base resolvió 1.050 de 1.500 prompts de entrenamiento de BILGEM-AI/GSM8K-TR con muestreo K=4, produciendo 1.815 soluciones verificadas que se emparejaron con 1.228 ítems difíciles no resueltos (≥5 pasos), sumando 3.043 ítems de matemáticas. La parte B combina entrenamiento de matemáticas con cross-entropy solo en la completación y una pérdida contrastiva de margen entre opciones (length-normalized choice-margin) para los ítems de opción múltiple.

La auditoría de fuga de datos (zero-leakage) filtró los IDs de test exactos (1.172 IDs de ARC-Challenge-TR con 0 solapamiento tras el filtrado) y aplicó comprobaciones de hash exacto normalizado y solapamiento de 8-gramas, descartando 14 filas de GSM8K, 8 de ARC y 2 de PIQA.

## Capacidades

- Generación de texto y razonamiento en turco, con especial énfasis en preguntas de opción múltiple y problemas matemáticos multi-paso.
- Resolución de problemas matemáticos de varios pasos (entrenado sobre GSM8K-TR).
- Razonamiento de sentido común y conocimiento científico en turco (ARC-Challenge-TR, Hellaswag-TR, PIQA-TR).
- Formato de adaptador PEFT/LoRA que se puede fusionar con el modelo base mediante `merge_and_unload()`.
- Capacidades de tool calling, agentes, visión o audio: no disponibles en la información proporcionada.
- Capacidades multilingües: limitadas al turco según la etiqueta de idioma del repositorio; no se documenta soporte de otros idiomas.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Evaluación comparativa de modelos turcos: el adaptador sirve para reproducir los benchmarks oficiales de TÜBİTAK BİLGEM (ARC-Challenge-TR, Hellaswag-TR, PIQA-TR, GSM8K-TR) con `lm-evaluation-harness` y comparar el efecto del post-entrenamiento LoRA frente al modelo base oficial.
- Tutoría de matemáticas en turco: el modelo resuelve problemas aritméticos multi-paso de GSM8K-TR con una precisión exact-match estricta del 56,86%, adecuado para generar soluciones paso a paso en plataformas educativas en turco.
- Sistemas de preguntas y respuestas de opción múltiple: la pérdida contrastiva de margen entre opciones está diseñada específicamente para tareas de selección múltiple, útil en cuestionarios automatizados y exámenes de práctica en turco.
- Investigación en QLoRA y post-entrenamiento eficiente: el repositorio documenta un pipeline completo (generación autoinducida, filtrado anti-fuga, entrenamiento en una L4 de 24 GB) que sirve como referencia reproducible para adaptar modelos de 9B a un idioma concreto.
- Clasificación y ranking de respuestas candidatas: el entrenamiento contrastivo sobre opciones permite puntuar y ordenar respuestas alternativas en pipelines de evaluación de calidad de texto en turco.
- Prototipado de asistentes en turco: al ser un adaptador ligero (~189 MB) sobre un modelo base de 9B, permite iterar sobre el comportamiento del modelo sin redistribuir los pesos completos del base.
- Educación en razonamiento científico básico: las mejoras en ARC-Challenge-TR y PIQA-TR lo hacen útil para generar preguntas y respuestas de ciencias y física intuitiva en turco.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados con `lm-evaluation-harness` (dtype bfloat16, add_bos_token=True, repetition_penalty=1.0, top_p=1.0) bajo ajustes idénticos:

| Benchmark | Metrica | Bilge-9B-base oficial | Baseline limpio (Fase 1) | Bilge-9B-Sleep-v2 | Delta vs oficial | Delta vs baseline |
|---|---|---:|---:|---:|---:|---:|
| ARC-Challenge-TR | acc_norm | 54,35 | 46,25 | 56,23 | +1,88 | +9,98 |
| Hellaswag-TR | acc_norm | 58,40 | 65,77 | 67,44 | +9,04 | +1,67 |
| PIQA-TR | acc_norm | 72,91 | 72,20 | 74,27 | +1,36 | +2,07 |
| GSM8K-TR | exact_match (strict) | 51,48 | 58,00 | 56,86 (flex: 57,01) | +5,38 | -1,14 |
| Media 4 tareas | - | 59,29 | 60,56 | 63,70 | +4,41 | +3,14 |

Nota de transparencia del autor: en GSM8K-TR, Sleep-v2 supera al base oficial en +5,38 puntos (750/1319 en exact match estricto) pero queda 1,14 puntos por debajo del baseline limpio reproducido (58,00 = 765/1319).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia del entrenamiento, se usó una única GPU NVIDIA L4 de 24 GB con cuantización 4-bit NF4.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una NVIDIA L4 de 24 GB; el modelo base es de 9B, por lo que en bfloat16 completo requeriría aproximadamente 18 GB de VRAM solo para pesos (estimación estándar, no confirmada en la información).
- Cabe en GPU de consumo: no confirmado en la información; un modelo de 9B en 4-bit suele caber en GPUs de 24 GB, pero no hay datos específicos del autor.
- Opciones de despliegue: el adaptador es PEFT y se carga con `peft.PeftModel.from_pretrained` sobre el modelo base con `transformers`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas con otros modelos en la información proporcionada. Como referencia interna, el propio modelo base oficial BILGEM-AI/Bilge-9B-base se usa como línea base en la tabla de benchmarks:

| Modelo | Parametros | Contexto | Media 4 tareas (TR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bilge-9B-Sleep-v2 (LoRA) | 9B base + adaptador | no disponible | 63,70 | no disponible | Hugging Face (adaptador PEFT) |
| Bilge-9B-base oficial | 9B | no disponible | 59,29 | no disponible | Hugging Face |
| Baseline limpio (Fase 1) | 9B | no disponible | 60,56 | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al estar entrenado solo en turco, el comportamiento fuera de ese idioma no está caracterizado.
- Riesgo de alucinación: no cuantificado en la información; el modelo es de 9B y está orientado a razonamiento, por lo que conviene validar las salidas en tareas de matemáticas y conocimiento factual.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada y el soporte se limita al turco según la etiqueta del repositorio.
- Restricciones de licencia: la licencia no está declarada en la información disponible, por lo que no se puede confirmar el uso comercial; es necesario consultar la licencia del modelo base BILGEM-AI/Bilge-9B-base antes de desplegarlo.
- El adaptador no incluye los pesos del modelo base: es obligatorio descargar BILGEM-AI/Bilge-9B-base para utilizarlo.
- En GSM8K-TR el adaptador rinde 1,14 puntos por debajo del baseline limpio de la Fase 1, aunque supera al base oficial.
- El repositorio tiene 0 descargas y 0 likes, y no ha sido validado por la comunidad; se trata de un artefacto experimental de investigación.
- No se documentan resultados de tool calling, agentes ni capacidades multimodales, por lo que no deben asumirse en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/emiraran/bilge-9b-sleep-v2-lora
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Dataset BILGEM-AI/GSM8K-TR: https://huggingface.co/datasets/BILGEM-AI/GSM8K-TR
- Dataset malhajar/arc-tr: https://huggingface.co/datasets/malhajar/arc-tr
- Dataset BILGEM-AI/PIQA-TR: https://huggingface.co/datasets/BILGEM-AI/PIQA-TR
