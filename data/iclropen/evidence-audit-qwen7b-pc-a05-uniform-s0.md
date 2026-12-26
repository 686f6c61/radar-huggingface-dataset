# iclropen/evidence-audit-qwen7b-pc-a05-uniform-s0

## Resumen
`evidence-audit-qwen7b-pc-a05-uniform-s0` es un adaptador LoRA (PEFT) sobre el modelo base Qwen2.5-VL-7B-Instruct, publicado por el usuario `iclropen` como copia anónima para la revisión de ICLR 2027. Acompaña a un artículo titulado *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding*, que estudia si los modelos de grounding temporal en vídeo basan sus predicciones en evidencia real o en sesgos del conjunto de evaluación.

El adaptador se entrena con un objetivo "placebo-controlled" (α = 0,5, pesos de operador uniformes, ablación de Group-DRO) que penaliza que el modelo dependa de ediciones del vídeo fuera del evento anotado. El repo del adaptador ocupa 0,2 GB y se distribuye bajo licencia apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen2.5-VL-7B-Instruct, decoder-only transformer multimodal |
| Parámetros totales | no disponible (base Qwen2.5-VL-7B-7B: ~7,6 mil millones) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos LoRA en bf16; compatible con cuantización del modelo base GGUF/AWQ/BitsAndBytes según el soporte de PEFT, no documentado por el autor) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_config.json + adapters.safetensors) |

## Arquitectura y entrenamiento
El adaptador se aplica sobre Qwen2.5-VL-7B-Instruct, un modelo de lenguaje-visión de aproximadamente 7.600 millones de parámetros. Los LoRA se insertan en las proyecciones q/k/v/o y gate/up/down con r=16, alpha=32 y dropout 0,05. El entrenamiento sigue el objetivo "placebo-controlled" descrito en la Sección 4 del paper: mantiene la verosimilitud de la respuesta ponderada por α y añade dos márgenes por operador de edición (swap, mask, blur, tshift, shuffle), de modo que la respuesta anotada debe ser más probable en el vídeo limpio y en un vídeo con edición "placebo" fuera del evento que en el vídeo con el evento editado. Un término hinge limita la caída bajo la edición placebo a ≤ 1,25 × la caída de referencia + 0,10.

Detalles de entrenamiento reportados por el autor: 2.400 pares de entrenamiento de Charades-STA, 300 pasos de optimizador, acumulación de gradiente 8, lr 5e-6, semilla 0, 2 fps de entrada y como máximo 768 frames, plantilla de prompt `timer1_default`, trainer `code/27_papo_train_qcdro_v3seln_r5.py`. Es una ablación con pesos de operador uniformes frente a Group-DRO.

## Capacidades
- Grounding temporal en vídeo: localización de eventos anotados en Charades-STA.
- Evaluación de dependencia de evidencia: el objetivo de entrenamiento penaliza que el modelo acierte usando señales correlacionadas no causales.
- Generación multimodal heredada de Qwen2.5-VL-7B-Instruct (texto, imagen, vídeo) en la medida en que el adaptador LoRA no la degrade.
- Soporte de tool calling / function calling y agentes: heredado del modelo base, no verificado específicamente para este adaptador.
- Capacidades multilingües: no documentadas en el adaptador; dependen del modelo base.
- No incluye modo de razonamiento explícito ni capacidades de audio.

## Casos de uso
- Evaluación de robustez de modelos de grounding temporal: usar el adaptador junto con los scripts de `iclropen/evidence-audit-code` para auditar si un modelo base cae ante ediciones de vídeo fuera del evento.
- Investigación en explicabilidad y sesgos de atajo en visión multimodal: entrenar o comparar adaptadores LoRA con distintos objetivos placebo para medir dependencia causal de la evidencia.
- Benchmarking reproductivo en Charades-STA: cargar el adaptador con transformers 5.x y peft ≥ 0.19.1 para reproducir las tablas 2, 6, 7, 10 y 13 del paper.
- Desarrollo de modelos de segmentación / resumen de eventos en vídeo: base para afinar downstream con LoRA sobre el mismo backbone Qwen2.5-VL-7B.
- Detección de artefactos en datasets de vídeo: comprobar si un modelo responde a cambios de color, desenfoque o permutación temporal en regiones no relevantes, útil en control de calidad de anotaciones.
- Estudio comparativo de métodos de entrenamiento (uniforme vs. Group-DRO): el sufijo `uniform-s0` delimita una condición experimental reproducible.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información proporcionada. El autor indica que el checkpoint aparece en las Tablas 2, 6, 7, 10 y 13 y en la Figura 3 del paper de ICLR 2027, pero los valores numéricos no están incluidos en la información disponible.

## Requisitos de hardware
- VRAM estimada: el adaptador LoRA en sí ocupa 0,2 GB; el modelo base Qwen2.5-VL-7B-Instruct en bf16 requiere aproximadamente 16–18 GB de VRAM.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para inferencia en bf16; según el caso, también L40S o RTX 6000 Ada.
- GPU consumer: no cabe en GPUs de 8–12 GB en bf16; con cuantización del modelo base a 4 bits puede caber en RTX 3090/4090 (24 GB) o GPUs de 16–24 GB.
- Despliegue: transformers ≥ 5.12 y peft ≥ 0.19.1 (versión probada por el autor); no se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI para este adaptador, y la compatibilidad con vLLM para LoRA sobre Qwen2.5-VL no está confirmada en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto | Licencia | Uso |
|---|---|---|---|---|---|
| evidence-audit-qwen7b-pc-a05-uniform-s0 | LoRA | Qwen2.5-VL-7B-Instruct | igual que la base | apache-2.0 | grounding temporal robusto a placebos |
| Qwen2.5-VL-7B-Instruct | modelo completo | — | ~32K (según la base) | apache-2.0 | visión-lenguaje general |
| Adaptadores de la familia `jinzijie-bupt` en HF | LoRA | Qwen2.5-VL-7B-Instruct | igual que la base | apache-2.0 (según el autor) | variantes experimentales del mismo paper |
| Modelos de grounding temporal (por ejemplo, TimeChat, VTimeLLM) | modelos específicos | backbones propios | no disponibles | variable | grounding temporal en vídeo |

No se dispone de datos cuantitativos de rendimiento para comparar directamente; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias
- Es un adaptador LoRA, no un modelo autónomo; requiere cargar Qwen2.5-VL-7B-Instruct y la versión correcta de transformers (≥ 5.12) y peft (≥ 0.19.1). Cargar el adaptador con transformers 4.51 o 5.x de forma cruzada no produce error, pero deja los pesos LoRA sin usar; se recomienda usar `tools/check_lora_keys.py`.
- El checkpoint está entrenado únicamente sobre la partición de entrenamiento de Charades-STA (2.400 pares), por lo que su comportamiento fuera de ese dominio no está validado.
- Es un experimento de investigación: no se han publicado evaluaciones independientes más allá del paper asociado.
- Idiomas y cobertura multilingüe no documentados.
- Riesgo de alucinación heredado del modelo base Qwen2.5-VL-7B-Instruct; el adaptador no añade mecanismos de calibración de confianza.
- Licencia apache-2.0 en el adaptador; el modelo base Qwen2.5-VL-7B-Instruct tiene su propia licencia, que debe verificarse por separado antes de uso comercial.
- Los pesos se liberan como copia anónima de revisión; el mantenimiento, soporte y actualizaciones no están garantizados por el autor.

## Enlaces
- Hugging Face: https://huggingface.co/iclropen/evidence-audit-qwen7b-pc-a05-uniform-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Código y scripts: https://huggingface.co/iclropen/evidence-audit-code
- Paper: https://arxiv.org/abs/2611.30320
- Repositorio GitHub: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Modelos y datos del autor: https://huggingface.co/jinzijie-bupt
- Página del proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
