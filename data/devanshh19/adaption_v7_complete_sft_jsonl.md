# Devanshh19/adaption_v7_complete_sft_jsonl

## Resumen

`adaption_v7_complete_sft_jsonl` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `Qwen/Qwen3.6-35B-A3B`, un transformer MoE de 35B parámetros totales con aproximadamente 3B activos por token. Lo desarrolla el usuario Devanshh19 mediante la plataforma Adaption Labs (AutoScientist), aplicando un ajuste supervisado (SFT) sobre un dataset propietario de 14.155 filas orientado a los dominios corporate-business (85%) y transportation (15%). El adaptador no modifica la arquitectura del modelo base: añade matrices de bajo rango sobre las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`).

El propósito declarado es la especialización de dominio, no la mejora generalista. Según la model card, la evaluación in-distribution frente al modelo base arroja una win rate del 31% en el dominio corporate-business, lo que indica que el adaptador pierde frente al base en la mayoría de comparaciones pareadas en ese mismo dominio. Es, por tanto, un artefacto experimental de bajo interés para producción y con señales claras de sobreajuste o de datos de baja calidad.

El modelo base Qwen3.6-35B-A3B pertenece a la familia Qwen 3.6 de Alibaba, con arquitectura Mixture-of-Experts y licencia propia de Qwen (aquí etiquetada como `other`). El adaptador hereda esa licencia y añade la restricción de que solo se distribuyen los pesos LoRA (0,1 GB), no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen3.6-35B-A3B |
| Parametros totales | 35B (modelo base); adaptador LoRA de bajo rango (r=64) |
| Parametros activos | ~3B por token (modelo base, segun nomenclatura A3B) |
| Longitud de contexto | no disponible (depende del modelo base Qwen3.6-35B-A3B) |
| Tipos de cuantizacion | 4-bit (bitsandbytes) referenciado en tags; el adaptador en si es safetensors |
| Idiomas soportados | en |
| Licencia | other (heredada del modelo base Qwen) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con SFT (supervised fine-tuning) en formato chat sobre el modelo base Qwen3.6-35B-A3B. La configuración LoRA usa r=64, alpha=128, dropout=0, aplicada exclusivamente a las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`), sin tocar las capas MLP del MoE. Hiperparámetros: 2 épocas, batch size 8, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,1, weight decay 0 y `train_on_inputs=false` (solo se calcula pérdida sobre las respuestas del asistente).

El dataset de entrenamiento consta de 14.155 filas con distribución 85% corporate-business y 15% transportation, en inglés. No se documenta el número de tokens, la procedencia de los datos ni si hubo filtrado o deduplicación. La evaluación se realizó sobre un held-out in-distribution y un test de dominio más amplio, con win rates frente al base reportados solo para corporate-business (31%). No se documenta RLHF, DPO ni ninguna innovación técnica adicional más allá del propio ajuste LoRA.

## Capacidades

- Generación de texto en inglés, heredada del modelo base Qwen3.6-35B-A3B.
- Especialización declarada en dominios corporate-business y transportation (sin evidencia cuantitativa de mejora).
- Razonamiento y conocimiento general: dependen íntegramente del modelo base, no del adaptador.
- Tool calling / function calling: no documentado en el adaptador; depende del soporte del base.
- Soporte de agentes y multi-step reasoning: no documentado en el adaptador.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking, visión o audio: no documentado para este adaptador.

## Casos de uso

- Experimentación con PEFT: servir como ejemplo reproducible de cómo Adaption Labs genera adaptadores LoRA sobre modelos MoE de 35B, útil para estudiar pipelines de SFT automatizado.
- Investigación sobre especialización de dominio: analizar por qué un adaptador entrenado con 14k filas y win rate del 31% frente al base puede ser un caso de estudio de sobreajuste o de datos ruidosos.
- Evaluación de técnicas de merging: probar `merge_and_unload()` con distintos escalados de LoRA para medir el impacto en tareas de dominio corporate-business.
- Benchmarking de adaptadores de bajo rango: comparar r=64 con otras configuraciones sobre el mismo base para tareas de clasificación o generación en inglés corporativo.
- Reproducción de pipelines AutoScientist: validar la configuración declarada (learning rate, épocas, módulos objetivo) en entornos de investigación con GPUs de gama alta.
- Docencia y formación: ilustrar el ciclo completo de SFT con LoRA y la interpretación crítica de win rates frente al modelo base en un contexto académico.

## Benchmarks y rendimiento

| Dominio | Win rate vs. modelo base |
|---|---|
| corporate-business | 31% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de evaluación es la win rate del 31% en corporate-business, que indica un rendimiento inferior al modelo base en ese dominio.

## Requisitos de hardware

- VRAM para inferencia del adaptador: despreciable (0,1 GB); el coste real lo determina el modelo base Qwen3.6-35B-A3B.
- VRAM estimada para el base en BF16: ~70 GB (35B parámetros), aunque al ser MoE con ~3B activos el throughput es más alto que un denso equivalente.
- VRAM estimada para el base en 4-bit (bitsandbytes, referenciado en tags): ~18-20 GB, viable en GPUs consumer de gama alta.
- GPUs recomendadas: A100 80GB o H100 para BF16; RTX 4090 (24 GB) o RTX 3090 para cuantización 4-bit.
- Cabe en GPU consumer: sí, en 4-bit con 24 GB de VRAM, siempre que el contexto no sea muy largo.
- Opciones de despliegue: transformers + PEFT (merge_and_unload), vLLM (tras fusionar el adaptador), TGI (tras fusionar), llama.cpp/Ollama solo si se convierte el base fusionado a GGUF.
- Latencia y throughput: no disponibles; dependen del backend y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| adaption_v7_complete_sft_jsonl (este) | 35B base + LoRA r=64 | no disponible | other | HF (adaptador) | Win rate 31% vs base en corporate-business |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Qwen license | HF | Referencia de comparación directa |
| Adaptadores LoRA genéricos sobre Qwen | variable | depende del base | variable | HF | Sin evaluación pública comparable |

No se dispone de información suficiente para comparar con alternativas de la misma categoría (adaptadores LoRA de dominio) más allá del propio modelo base.

## Limitaciones y advertencias

- Win rate del 31% frente al modelo base en corporate-business: el adaptador empeora el rendimiento en el dominio para el que fue entrenado.
- Dataset de entrenamiento no documentado en procedencia, calidad ni número de tokens; riesgo alto de sobreajuste con solo 14k filas y 2 épocas.
- Solo inglés; sin soporte multilingüe declarado.
- Licencia `other` heredada de Qwen: revisar los términos del modelo base antes de cualquier uso comercial.
- El adaptador no incluye los pesos del base; es necesario descargar Qwen3.6-35B-A3B por separado y cumplir su licencia.
- Riesgo de alucinación: el del modelo base, no mitigado por el adaptador.
- Sin benchmarks estándar publicados; imposible evaluar capacidades generales del adaptador de forma objetiva.
- Repositorio con 0 descargas y 0 likes: sin validación por parte de la comunidad.
- Fecha de creación futura (2026-12-11) en los metadatos: posible inconsistencia o error de registro.

## Enlaces

- Hugging Face: https://huggingface.co/Devanshh19/adaption_v7_complete_sft_jsonl
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Adaption Labs: https://adaptionlabs.ai
- Documentación PEFT: https://huggingface.co/docs/peft
