# ignatlevagin/label-quality-dpo-qwen2.5-1.5b-e-seed42

## Resumen

`ignatlevagin/label-quality-dpo-qwen2.5-1.5b-e-seed42` es un adaptador LoRA entrenado con DPO (Direct Preference Optimization) sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct`, publicado por el autor ignatlevagin. No es un modelo completo, sino un adapter PEFT de 0,1 GB que debe cargarse junto al modelo base para funcionar. Su propósito no es tanto ofrecer un asistente nuevo como servir de artefacto experimental dentro del proyecto `label-quality-dpo`, que estudia cómo afecta la calidad del etiquetado de pares de preferencia al resultado del entrenamiento DPO.

El adaptador corresponde a la muestra "E" de dicho proyecto: se entrenó únicamente con pares de `nvidia/HelpSteer3` en los que como máximo uno de tres modelos de recompensa (GRM-Llama3.2-3B, Tulu 3 8B RM y Skywork-Reward-Llama-3.1-8B-v0.2) vota en contra. El entrenamiento usó 8.000 pares, LoRA con r=16 y alpha=32 sobre todas las capas lineales, beta 0,1, learning rate 5e-6, una época y 500 pasos de 16 pares con longitud máxima 2048 y precisión bf16.

Su relevancia es metodológica: permite reproducir y comparar el efecto de distintas estrategias de selección de pares de preferencia sobre un modelo pequeño (1,5B parámetros) con coste de entrenamiento muy bajo, y evaluar si el ajuste fino con DPO mejora la calidad de las respuestas frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-1.5B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 1,5B en el modelo base; el adaptador LoRA añade un subconjunto de parámetros entrenables (r=16, alpha=32 en capas lineales), tamaño del repo 0,1 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens durante el entrenamiento (max_length); la longitud nativa del modelo base Qwen2.5-1.5B-Instruct es de 32.768 tokens |
| Tipos de cuantizacion | No disponible en la información proporcionada; el adaptador se distribuye en safetensors y el base admite cuantización estándar (GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | No disponible (la model card no declara idiomas; hereda los del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adapter PEFT/LoRA); requiere cargar el modelo base `Qwen/Qwen2.5-1.5B-Instruct` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,5B parámetros. El ajuste se realizó con LoRA (r=16, alpha=32, dropout=0, todas las capas lineales) usando `DPOTrainer` de TRL, con el modelo base como referencia (adapter desactivado). La configuración de entrenamiento fue: beta 0,1, learning rate 5e-6 con schedule coseno y 10% de warmup, 1 época, 500 pasos de 16 pares, max_length 2048, bf16 y semilla 42.

Los datos provienen de la configuración `E` del dataset `ignatlevagin/label-quality-dpo-samples`: 8.000 pares del split de entrenamiento de `nvidia/HelpSteer3` filtrados para conservar solo aquellos en los que como máximo uno de tres reward models (GRM-Llama3.2-3B, Tulu 3 8B RM, Skywork-Reward-Llama-3.1-8B-v0.2) discrepa. El proyecto compara cinco muestras de HelpSteer3 que difieren únicamente en el criterio de selección de pares, por lo que este adaptador es una de las cinco variantes experimentales.

## Capacidades

- Generación de texto conversacional en inglés (heredada del modelo base Qwen2.5-1.5B-Instruct).
- Razonamiento básico y respuesta a instrucciones, ajustado mediante DPO para preferir respuestas mejor valoradas según los pares de HelpSteer3.
- Soporte de conversaciones multi-turno (formato chat del modelo base).
- Capacidad de seguir instrucciones verificable mediante IFEval (0,425 en `prompt_level_strict_acc` sobre 541 prompts, frente a 0,407 del base).
- No se declara soporte de tool calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada (dependen del modelo base).

## Casos de uso

- Investigación sobre calidad de datos de preferencia: permite reproducir el experimento E del proyecto `label-quality-dpo` y comparar el efecto de distintos criterios de filtrado de pares sobre el rendimiento final del DPO.
- Evaluación de adaptadores LoRA en modelos pequeños: útil como caso de estudio de cómo un adapter de 0,1 GB modifica el comportamiento de un modelo de 1,5B sin reentrenar el base.
- Generación de respuestas conversacionales en entornos con recursos limitados: al cargarse sobre Qwen2.5-1.5B-Instruct, puede ejecutarse en GPU de consumo y servir para prototipos de chatbots.
- Ajuste fino de bajo coste como plantilla: la configuración (LoRA r=16, beta 0,1, lr 5e-6, 500 pasos) sirve de referencia reproducible para entrenar adaptadores DPO similares sobre otros datasets.
- Benchmarking de reward models: los pares filtrados y los resultados de win rate permiten analizar el acuerdo entre jueces automáticos (claude-haiku-5-5, gpt-5.4-mini) y etiquetas humanas.
- Docencia y experimentación académica: ejemplo completo y documentado de pipeline TRL + PEFT + DPO con código y resultados públicos en GitHub.

## Benchmarks y rendimiento

| Metrica | Resultado | Intervalo 95% | Referencia |
|---|---|---|---|
| Win rate vs. base (juez claude-haiku-5-5, 200 prompts heldout) | 0,582 | 0,520–0,642 | Modelo base Qwen2.5-1.5B-Instruct |
| Win rate vs. base (juez gpt-5.4-mini, solo informativo) | 0,497 | 0,440–0,555 | Modelo base (el juez falló la comprobación contra etiquetas humanas) |
| IFEval `prompt_level_strict_acc` (541 prompts) | 0,425 | Diferencia 0,018 (−0,017 a 0,054) | Base: 0,407 |

La evaluación se realizó sobre 200 prompts de validación de HelpSteer3 no presentes en entrenamiento, con juicio en ambos órdenes y empates contabilizados como 0,5. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,5B en bf16 requiere aproximadamente 3–4 GB de VRAM; en cuantización de 4 bits, alrededor de 1–2 GB. El adaptador LoRA añade una sobrecarga mínima (repo de 0,1 GB).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bf16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes. Cabe en GPU de consumo.
- Opciones de despliegue: carga mediante `transformers` + `peft` (como se muestra en la model card); para servir en producción puede fusionarse el adaptador con el base y desplegarse con vLLM, TGI, llama.cpp u Ollama tras conversión a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| label-quality-dpo-qwen2.5-1.5b-e-seed42 (este) | 1,5B + LoRA | 2048 en entrenamiento (32.768 nativo del base) | Win rate 0,582 vs. base; IFEval 0,425 | Apache 2.0 | Hugging Face (adapter PEFT) |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1,5B | 32.768 | IFEval 0,407 | Apache 2.0 | Hugging Face |
| Otras muestras del proyecto label-quality-dpo (A–D) | 1,5B + LoRA | 2048 en entrenamiento | Resultados comparativos en el repositorio del proyecto | Apache 2.0 | Hugging Face / GitHub |

No se dispone de datos de benchmarks de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere cargar `Qwen/Qwen2.5-1.5B-Instruct` y aplicar el adapter con PEFT.
- La seguridad no fue evaluada: se desconoce cómo el DPO ha modificado las tasas de rechazo o las respuestas dañinas respecto al modelo base.
- El juez principal (claude-haiku-5-5) muestra un intervalo de confianza amplio (0,520–0,642) en el win rate; el juez secundario (gpt-5.4-mini) falló la comprobación contra etiquetas humanas y su resultado (0,497) no debe interpretarse como evidencia de mejora.
- La mejora en IFEval es pequeña (0,018) y el intervalo de confianza incluye el cero (−0,017 a 0,054), por lo que no es estadísticamente concluyente.
- El entrenamiento se limitó a 2048 tokens de longitud máxima, lo que puede degradar el rendimiento en contextos largos aunque el modelo base soporte 32.768.
- No se declaran idiomas soportados ni evaluación multilingüe; el dataset HelpSteer3 está en inglés.
- El modelo tiene 1,5B parámetros, por lo que su capacidad de razonamiento complejo, matemáticas avanzadas y generación de código es limitada en comparación con modelos de mayor tamaño.
- Riesgo de alucinación inherente a modelos de este tamaño; no se han publicado evaluaciones específicas de fidelidad factual.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los datasets utilizados tienen sus propias condiciones que deben verificarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ignatlevagin/label-quality-dpo-qwen2.5-1.5b-e-seed42
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de muestras: https://huggingface.co/datasets/ignatlevagin/label-quality-dpo-samples
- Dataset HelpSteer3: https://huggingface.co/datasets/nvidia/HelpSteer3
- Repositorio del proyecto: https://github.com/ignatl/label-quality-dpo
- Resultados completos: https://github.com/ignatl/label-quality-dpo#results
