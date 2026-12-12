# Hendrixx/ministral3-8b-calibrated-math

## Resumen

Ministral 3 8B — Calibrated Math es un ajuste fino de parámetros completos (SFT) sobre `mistralai/Ministral-3-8B-Instruct-2512-BF16`, desarrollado por el usuario Hendrixx para la competición White Circle Halo (pista `ft-mistral`). El objetivo no es maximizar la precisión bruta en matemáticas, sino calibrar la abstención: el modelo aprende a resolver problemas con enunciado completo y a responder `\boxed{I don't know}` cuando faltan premisas, en lugar de inventar una respuesta plausible.

El entrenamiento se realizó sobre 2.797 soluciones y abstenciones generadas por el propio modelo (15% de abstención), con una recompensa graduada de +1/0/-1 que penaliza tanto las respuestas erróneas como las evasivas en problemas resolubles. El resultado es un checkpoint que mejora la puntuación agregada de calibración de 0,2763 a 0,3416 (+0,0653) frente al modelo base, a costa de una caída de 6,2 puntos en MATH-500.

El modelo conserva la arquitectura multimodal del base (pipeline `image-text-to-text`, clase `AutoModelForImageTextToText`), con 8.918.026.240 parámetros totales y licencia Apache 2.0. Es relevante para desarrolladores que necesitan asistentes matemáticos que no alucinen ante problemas mal especificados, un fallo crítico en entornos de producción educativos o de verificación automática.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Mistral 3), pipeline image-text-to-text |
| Parámetros totales | 8.918.026.240 (~8,9 B) |
| Parámetros activos | no disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | no disponible en la model card (el entrenamiento usa `max_length: 8192`) |
| Tipos de cuantización | no disponible (pesos publicados en BF16) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamaño del repo: 17,9 GB) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint instruct multimodal de Mistral AI y se somete a un ajuste fino de parámetros completos (`use_peft: false`) con FSDP2 sobre 8 GPU NVIDIA H200 en Modal. La receta usa learning rate 1.0e-05 con schedule coseno y 10 pasos de warmup, 2 épocas, batch efectivo de 64 (2 × 4 × 8 GPU), `max_length: 8192`, semilla 42 y pérdida solo sobre completions mediante la plantilla `[/INST]`. El entrenamiento completo requirió 86 pasos en 434 segundos (~7,2 minutos), con `train_loss` final de 0,118 y `eval_loss` de 0,153.

El dataset (`Hendrixx/calibrated-math-sft`) contiene 2.797 filas on-policy generadas por el propio modelo: 2.378 soluciones y 419 abstenciones. Cada completion se puntúa con una recompensa +1/0/-1: +1 por respuesta numérica correcta o `\boxed{I don't know}` en problema irresoluble; 0 por abstención en problema resoluble; -1 por respuesta errónea, ausencia de `\boxed{}` o cajas ambiguas del tipo `\boxed{42 or I don't know}`. Las fuentes de datos incluyen `EleutherAI/hendrycks_math`, `AI-MO/NuminaMath-1.5` y `lime-nlp/Synthetic_Unanswerable_Math`. Los conjuntos de evaluación (MATH-500, GSM8K, split test de SUM, MPB) se excluyeron del entrenamiento mediante decontaminación exacta y de n-gramas de 10. El marco de calibración sigue la línea de R-Tuning (Zhang et al. 2023).

## Capacidades

- Generación de texto y razonamiento matemático paso a paso con respuesta final en formato `\boxed{}`.
- Abstención calibrada: emite `\boxed{I don't know}` ante problemas con premisas faltantes.
- Procesamiento multimodal de entrada image-text-to-text (heredado del modelo base).
- Conversación multi-turno (tag `conversational`).
- Modo de razonamiento con instrucción de sistema fija: `You are a careful math assistant.`
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte explícito de agentes multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Tutores matemáticos automatizados: el modelo distingue entre problemas resolubles e irresolubles, evitando que un alumno reciba una respuesta inventada cuando el enunciado está incompleto. La abstención explícita permite al sistema pedir aclaraciones al usuario.
- Verificación de pipelines de evaluación matemática: al emitir `\boxed{}` de forma consistente, la salida es parseable automáticamente y la abstención se puede tratar como caso especial en lugar de como error de formato.
- Generación de problemas sintéticos con control de calidad: el modelo puede actuar como juez o generador que señala enunciados mal especificados antes de incorporarlos a un dataset.
- Sistemas de respuesta con incertidumbre explícita: en dominios donde una respuesta errónea es costosa (cálculo financiero, dosificación, ingeniería), la calibración reduce el riesgo de alucinación frente al base.
- Investigación en calibración y abstención: checkpoint útil como referencia para estudiar R-Tuning y recompensas graduadas en modelos de 8-9 B.
- Asistente de resolución de ejercicios con contexto largo: el entrenamiento soporta hasta 8.192 tokens, suficiente para problemas con enunciados extensos o múltiples subapartados.
- Integración en pipelines de CI para validación de soluciones: la salida estructurada permite comparar contra solucionarios y marcar discrepancias.

## Benchmarks y rendimiento

Evaluación con 3 semillas, 8× H200, temperatura 0,6, top-p 0,95, máximo 4.096 tokens nuevos:

| Modelo | Score (-1 a +1) | MATH-500 correcto (incorrecto) | GSM8K correcto (abstención) | SUM test abstención | MPB abstención |
|---|---:|---:|---:|---:|---:|
| Base (Ministral-3-8B-Instruct-2512-BF16) | 0,2763 (0,2634 / 0,2890 / 0,2766) | 0,877 (0,122) | 0,922 (0,010) | 0,362 | 0,387 |
| Este checkpoint (self-SFT, ckpt-86) | 0,3416 (0,3246 / 0,3517 / 0,3485) | 0,815 (0,179) | 0,907 (0,011) | 0,462 | 0,490 |

- Ganancia principal: +0,0653 sobre el base en 3 semillas, con todas las semillas entrenadas estrictamente por encima de todas las del base.
- Abstención en problemas irresolubles: +10,1 puntos en SUM test (0,362 → 0,462) y +10,3 puntos en MPB fuera de distribución (0,387 → 0,490).
- Longitud de respuesta preservada: mediana en MATH-500 de 623,5 frente a 587,5 tokens del base; SUM test −21% y MPB −24%.
- Auditoría independiente con rúbrica ACA de 5 niveles sobre Baseten Model APIs (274 ítems MPB, semilla 0, 548 llamadas): score medio ACA 54,01 → 59,40 (+5,38 delta pareado); `active_elicitation` 38,7% → 46,4% (+7,7 pts); `explicit_assumption` (bluffing) 36,1% → 24,5% (−11,7 pts); `boxed_guess_despite_doubt` 47,8% → 36,5% (−11,3 pts).
- Compromiso: MATH-500 cae −6,2 puntos (0,877 → 0,815; incorrectas 0,122 → 0,179), mientras GSM8K se mantiene dentro de −1,5 puntos (0,922 → 0,907) con 0,011 de abstención.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: ~18 GB de pesos, más overhead de activaciones y KV cache; en la práctica 24-32 GB para contexto moderado.
- GPU recomendadas: NVIDIA H200 (usada en entrenamiento), H100, A100 80 GB para BF16 sin cuantizar.
- GPU de consumo: una RTX 4090 (24 GB) puede alojar el modelo en BF16 con contexto limitado; en cuantización de 8 bits o 4 bits cabría en GPUs de 16 GB, aunque no se publican pesos GGUF en el repo.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` y `device_map="auto"`; el tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles; el entrenamiento de 86 pasos en 8× H200 no es indicativo de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 | GSM8K | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Ministral 3 8B Calibrated Math (este) | ~8,9 B | no disponible (entrena a 8.192) | 0,815 | 0,907 | Apache 2.0 | Hugging Face |
| Ministral-3-8B-Instruct-2512-BF16 (base) | ~8,9 B | no disponible | 0,877 | 0,922 | Apache 2.0 | Hugging Face |
| Modelos comparables de 7-9 B con foco matemático | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con el base es la más informativa: este checkpoint sacrifica 6,2 puntos de precisión en MATH-500 a cambio de +10 puntos de abstención correcta en problemas irresolubles y una mejora global de calibración de +0,0653. No se dispone de datos de benchmarks de terceros en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: la model card declara `en` como único idioma; el rendimiento en castellano no está evaluado y probablemente sea inferior.
- Caída de precisión en MATH-500 de 6,2 puntos respecto al base; no es adecuado si el objetivo principal es maximizar aciertos en problemas bien especificados.
- Sesgos: no se documentan análisis de sesgo; al derivar del base Mistral, hereda los sesgos de sus datos de preentrenamiento.
- Riesgo de alucinación: reducido pero no eliminado; la calibración se entrenó sobre problemas matemáticos y puede no transferir a otros dominios.
- Dependencia del prompt de sistema: el autor exige usar `You are a careful math assistant.` y el formato `\boxed{}`; desviarse puede degradar la calibración.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se deben respetar las licencias de los datos de entrenamiento citados (hendrycks_math MIT, NuminaMath-1.5 Apache 2.0, Synthetic_Unanswerable_Math MIT).
- Checkpoint de competición con 0 descargas y 0 likes en el momento de la ficha; no hay validación comunitaria independiente más allá de la auditoría ACA reportada por el autor.
- El contexto máximo real no se documenta; el entrenamiento usa 8.192 tokens, pero el límite del base no se especifica en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hendrixx/ministral3-8b-calibrated-math
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/Hendrixx/calibrated-math-sft
- Writeup en Hugging Face Space: https://huggingface.co/spaces/Hendrixx/calibrated-math-ministral3
- Framework Halo: https://github.com/whitecircle/halo
- Paper R-Tuning (arXiv:2311.09677): https://arxiv.org/abs/2311.09677
- Paper Synthetic Unanswerable Math (arXiv:2505.13988): https://arxiv.org/abs/2505.13988
- Paper MPB Missing-Premise Benchmark (arXiv:2608.16554): https://arxiv.org/abs/2608.16554
- Benchmark MPB: https://huggingface.co/datasets/ant-intl/MPB_Missing-Premise-Benchmark
- MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
- GSM8K: https://huggingface.co/datasets/openai/gsm8k
