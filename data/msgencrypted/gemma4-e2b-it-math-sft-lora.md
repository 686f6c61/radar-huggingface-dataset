# MSGEncrypted/gemma4-e2b-it-math-sft-lora

## Resumen

`gemma4-e2b-it-math-sft-lora` es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base `google/gemma-4-E2B-it`, desarrollado por el usuario MSGEncrypted en el marco de la White Circle Halo Competition (pista `ft-gemma`). El adaptador especializa el modelo base en el dominio matemático mediante entrenamiento sobre el dataset `open-r1/OpenR1-Math-220k`. No se trata de un modelo completo, sino de un adaptador de 76,9 MiB que debe cargarse sobre los pesos del modelo base original. El repositorio tiene un tamaño total de 0,1 GB.

El objetivo declarado por el autor es un experimento emparejado (matched experiment): el modelo base y este checkpoint se evaluaron sobre las mismas tareas, semillas y configuraciones para medir el efecto del ajuste. El autor indica explícitamente que no es una submission de competición. La relevancia práctica es limitada: se trata de un ejercicio de ajuste de bajo coste (100 pasos, 0,06 horas de reloj en una H100) que mejora ligeramente la pérdida en validación y el rendimiento en GSM8K respecto al modelo base.

No se dispone de información pública sobre la arquitectura interna, el número de parámetros ni la longitud de contexto del modelo base `google/gemma-4-E2B-it` en la información proporcionada, por lo que esos datos se marcan como no disponibles. El adaptador está pensado exclusivamente para generación de texto en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base transformer `google/gemma-4-E2B-it`; arquitectura del base no disponible |
| Parametros totales | No disponible (adaptador LoRA de 76,9 MiB; base no especificado) |
| Parametros activos | No disponible (no se indica que el base sea MoE) |
| Longitud de contexto | No disponible (el entrenamiento usa `max_length` 2048) |
| Tipos de cuantizacion | No disponible (entrenamiento y evaluación en bf16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA con rango `lora_r=16` y `lora_alpha=32` sobre los módulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` del modelo base. El ajuste se realizó con `use_peft=True`, learning rate 1e-4, scheduler coseno, 2 pasos de warmup, 1 época y un tope de 100 pasos, con batch efectivo de 4 (batch 1 × acumulación 4), `packing=True`, `max_length=2048` y semilla 42. El entrenamiento se ejecutó con la herramienta Halo (`public.ecr.aws/whitecircle/halo:hopper-1.3.0`) sobre 1× NVIDIA H100 80GB en Modal, con un tiempo de reloj de 0,06 horas, 3.079 tokens/s en el último paso y un pico de memoria GPU de 17,1 GiB.

Los datos de entrenamiento provienen íntegramente de `open-r1/OpenR1-Math-220k`, un dataset de problemas matemáticos. La model card no detalla el número de filas ni la composición exacta del subconjunto utilizado. No se menciona el uso de RLHF, DPO ni ninguna innovación técnica adicional más allá del propio ajuste LoRA. La pérdida en validación descendió de 1,6296 (paso 0) a 1,1244 (última evaluación, paso 100 de 100), una reducción de 0,5053.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base.
- Razonamiento matemático y resolución de problemas aritméticos de varios pasos, reforzado por el ajuste sobre OpenR1-Math-220k.
- Generación de texto con plantilla de chat (la evaluación aplica el chat template del modelo).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Resolución de problemas matemáticos de nivel escolar y competición: el adaptador mejora GSM8K respecto al base (0,52 frente a 0,44 en exact-match estricto con 5 shots), por lo que es adecuado para asistentes de ejercicios aritméticos y algebraicos en inglés.
- Experimentación académica sobre ajuste eficiente: con solo 100 pasos y 0,06 h en una H100, sirve como referencia reproducible para estudiar el efecto de LoRA en dominios específicos comparando contra el base con las mismas semillas y configuración.
- Generación de cadenas de razonamiento matemático: el entrenamiento sobre OpenR1-Math-220k, un dataset orientado a trazas de razonamiento, lo hace útil para producir explicaciones paso a paso de problemas.
- Prototipado de tutores matemáticos en inglés: al ser un adaptador ligero (76,9 MiB) sobre el base, permite desplegar un asistente especializado sin reentrenar un modelo completo.
- Evaluación comparativa de checkpoints: útil en pipelines de evaluación con lm-eval 0.4.13 y backend `hf` en bf16 para medir deltas frente al modelo base.
- Base para posteriores ajustes: al ser un adaptador PEFT estándar, puede cargarse con `AutoPeftModelForCausalLM` y combinarse o continuar entrenándose en otros dominios.

## Benchmarks y rendimiento

Evaluación con lm-eval 0.4.13, backend `hf`, bf16, semilla 1234, chat template aplicado. Los resultados con `--limit` (subconjunto reducido) se excluyen del `model-index` según el autor.

| Benchmark | Split | n | Shots | Metrica | Ajustado | Base | Delta |
|---|---|---:|---:|---|---:|---:|---:|
| GSM8K | test | 50 | 5 | exact_match, strict-match | 0,5200 (limit) | 0,4400 | +0,0800 |
| GSM8K | test | 50 | 5 | exact_match, flexible-extract | 0,6800 (limit) | 0,5400 | +0,1400 |

Pérdida en validación (held-out): 1,6296 en el paso 0 frente a 1,1244 en la última evaluación (paso 100), delta de -0,5053. El autor no evalúa significancia estadística. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 76,9 MiB; el requisito real de VRAM lo determina el modelo base `google/gemma-4-E2B-it`, cuyo tamaño no está disponible en la información proporcionada.
- Entrenamiento realizado en 1× NVIDIA H100 80GB con un pico de 17,1 GiB de memoria GPU, lo que sugiere que el ajuste LoRA en bf16 con `max_length=2048` cabe en GPUs de 24 GB o superiores, aunque no se confirma en la model card.
- GPU recomendadas: no disponibles de forma explícita; la única referencia es la H100 80GB usada para entrenar.
- ¿Cabe en GPU de consumo? No confirmado; depende del tamaño del modelo base.
- Opciones de despliegue: carga mediante `peft.AutoPeftModelForCausalLM` + `transformers` (documentado en la model card). Otras opciones como vLLM, llama.cpp, Ollama o TGI no están documentadas para este adaptador.
- Latencia y throughput: 3.079 tokens/s en el último paso de entrenamiento (no es throughput de inferencia). No se publican métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (strict, 5-shot) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma4-e2b-it-math-sft-lora | No disponible (adaptador sobre base) | No disponible | 0,52 (n=50, limit) | Apache 2.0 | Hugging Face |
| google/gemma-4-E2B-it (base) | No disponible | No disponible | 0,44 (n=50, limit) | No disponible en la información | Hugging Face |
| Otros adaptadores matemáticos sobre Gemma | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente para comparar con alternativas de la misma categoría más allá del propio modelo base. Los datos de GSM8K corresponden a una evaluación con `--limit` sobre 50 ejemplos, por lo que no son directamente comparables con cifras de líderes de benchmark a escala completa.

## Limitaciones y advertencias

- Es un experimento emparejado, no una submission de competición ni un modelo validado para producción.
- Solo se evaluó en GSM8K con 50 ejemplos (`--limit`); no hay evaluación de seguridad ni red-teaming.
- No se evaluó en otros benchmarks matemáticos ni en tareas generales; el riesgo de degradación en capacidades fuera del dominio matemático no está medido.
- Riesgo de alucinación inherente al modelo base, no evaluado en esta ficha.
- Solo soporta inglés según la model card; el rendimiento en castellano no está documentado.
- Hereda las limitaciones y los términos de licencia del modelo base; la licencia Apache 2.0 del adaptador no exime de cumplir la del base.
- No se detalla la composición exacta del subconjunto de OpenR1-Math-220k utilizado ni se realizó una auditoría de contaminación n-gram; el autor solo afirma que los benchmarks de evaluación están catalogados como `train_policy: never`.
- El adaptador requiere cargar el modelo base; no es un modelo autónomo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MSGEncrypted/gemma4-e2b-it-math-sft-lora
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- White Circle Halo Competition: https://whitecircle.com/halo/competition
- Repositorio del adaptador (eval y halo): https://huggingface.co/MSGEncrypted/gemma4-e2b-it-math-sft-lora/tree/main/eval
