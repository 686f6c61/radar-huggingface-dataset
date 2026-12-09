# jinzijie-bupt/evidence-audit-timezero7b-iougrpo-pc-lam001-s0

## Resumen

`evidence-audit-timezero7b-iougrpo-pc-lam001-s0` es un adaptador LoRA publicado por jinzijie-bupt sobre el modelo base `wwwyyy/TimeZero-Charades-7B`, un modelo de 7B parametros para localizacion temporal de eventos en video (video temporal grounding). El adaptador se entrena con GRPO usando una recompensa basada en IoU temporal evaluada a 2 fps, mas un termino de control de placebo (placebo-controlled) con peso lambda = 0.01, y semilla 0.

El adaptador acompana al articulo "Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding" (arXiv:2611.30320), cuyo objetivo es medir y entrenar la dependencia de la evidencia: es decir, que el modelo base sus predicciones en el contenido visual real y no en atajos o sesgos del dataset. El adaptador aparece en la Tabla 23 (Apendice F) del articulo.

Es relevante para investigadores que trabajen en evaluacion rigurosa de modelos de video, en particular para reproducir los experimentos del paper y para comprobar si una mejora en IoU temporal se corresponde con una mayor dependencia de la evidencia visual. El repo ocupa 0.2 GB y contiene unicamente los pesos del adaptador, no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen2.5-VL (modelo base TimeZero-Charades-7B) |
| Parametros totales | no disponible (adaptador LoRA de rango 16; el modelo base es de 7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base admite hasta 768 frames de video a 2 fps) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base admite bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `wwwyyy/TimeZero-Charades-7B`, construido sobre `Qwen2_5_VLForConditionalGeneration`, un transformer multimodal con torre de vision y modelo de lenguaje. El LoRA tiene rango r=16, alpha=32, dropout 0.05, y se aplica a las proyecciones q/k/v/o y gate/up/down. Segun la model card, los pesos LoRA de la torre de vision quedaron a cero (no recibieron gradiente por el gradient checkpointing en transformers 4.51), por lo que el adaptador modifica unicamente el modelo de lenguaje.

El entrenamiento usa GRPO con recompensa de IoU temporal a 2 fps, con los ajustes del adaptador `evidence-audit-qwen7b-iougrpo-2fps-s0`, anadiendo el termino placebo-controlled descrito en la Seccion 4 del paper con lambda = 0.01. Se usan 2.400 pares del split de entrenamiento de Charades-STA, 8 muestras por pregunta, 4 preguntas por paso, 20 pasos de warm-up, 600 pasos del optimizador, learning rate 1e-5, coeficiente KL 0.04 y semilla 0. El entrenador es `code/30_grpo_plus_placebo.py` y la plantilla de prompt es `timer1_default`. La entrada de video se limita a 2 fps y como maximo 768 frames.

## Capacidades

- Localizacion temporal de eventos en video (video temporal grounding) sobre el dataset Charades-STA.
- Prediccion de intervalos temporales con recompensa optimizada por IoU temporal.
- Entrenamiento orientado a aumentar la dependencia de la evidencia visual (placebo-controlled).
- Razonamiento multimodal video-texto heredado del modelo base Qwen2.5-VL.
- Soporte de evaluacion con scripts del repositorio `Accuracy-Is-Not-Evidence` mediante `--model` y `--adapter`.
- Capacidades de tool calling, agentes o thinking mode: no disponibles en la informacion proporcionada.

## Casos de uso

- Reproduccion de experimentos del paper: cargar el adaptador con transformers 4.51.3 y peft 0.20.0 para replicar los resultados de la Tabla 23 (Apendice F) sobre Charades-STA.
- Auditoria de dependencia de evidencia: usar los scripts del repositorio para medir si el modelo responde al contenido visual o a atajos, comparando con el modelo base sin adaptador.
- Investigacion en RL para video grounding: servir como punto de partida para experimentar con variaciones de la recompensa IoU y del termino placebo-controlled.
- Evaluacion comparativa de adaptadores: contrastar este adaptador (lambda = 0.01, semilla 0) con otras semillas y valores de lambda del mismo autor para estudiar varianza.
- Analisis de sesgos en datasets de video: emplear el marco placebo-controlled para detectar si el modelo explota correlaciones espurias en Charades-STA.
- Docencia y formacion: ejemplo practico de entrenamiento GRPO con PEFT sobre un modelo multimodal de 7B en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la Tabla 23 (Apendice F) del paper arXiv:2611.30320 para los resultados numericos, pero no se incluyen cifras en la informacion proporcionada.

## Requisitos de hardware

- El adaptador en si ocupa 0.2 GB; el modelo base de 7B requiere cargarse en bfloat16 (aproximadamente 14-16 GB de VRAM) o cuantizado.
- GPU recomendadas: A100 40/80 GB o H100 para evaluacion comoda con video de hasta 768 frames; RTX 4090 (24 GB) puede ser suficiente en bfloat16 para inferencia con batch pequeno.
- Cabe en GPU de consumo como RTX 3090/4090 (24 GB) en bfloat16; en GPUs de 16 GB seria necesario cuantizar el modelo base, aunque la model card no documenta cuantizaciones probadas.
- Despliegue: transformers 4.51.3 con peft 0.20.0 (version obligatoria segun la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evidence-audit-timezero7b-iougrpo-pc-lam001-s0 (este) | LoRA r=16 sobre base 7B | no disponible (768 frames a 2 fps) | Video temporal grounding con auditoria de evidencia | other | Hugging Face, 27 descargas |
| wwwyyy/TimeZero-Charades-7B (base) | 7B | no disponible (768 frames a 2 fps) | Video temporal grounding | no disponible | Hugging Face |
| jinzijie-bupt/evidence-audit-qwen7b-iougrpo-2fps-s0 | LoRA sobre base 7B | no disponible | Video temporal grounding con GRPO (sin termino placebo) | no disponible | Hugging Face (referenciado en la model card) |

No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador solo modifica el modelo de lenguaje: los pesos LoRA de la torre de vision son cero por el gradient checkpointing, por lo que no hay adaptacion visual.
- Requiere estrictamente transformers 4.51.3 y peft 0.20.0; cargarlo con transformers 5 no da error pero deja los pesos LoRA sin usar. El script `tools/check_lora_keys.py` permite verificar la carga.
- Entrenado unicamente sobre Charades-STA (2.400 pares); la generalizacion a otros datasets de video no esta documentada.
- Licencia "other": es necesario revisar los terminos exactos antes de cualquier uso comercial, no disponibles en la informacion proporcionada.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; el propio paper aborda la dependencia de evidencia, lo que sugiere que el modelo base puede explotar atajos del dataset.
- Idiomas soportados no disponibles; el modelo base Qwen2.5-VL es multilingue, pero no se confirma para este adaptador.
- No hay benchmarks publicados en la informacion disponible; el rendimiento debe consultarse en la Tabla 23 del paper.

## Enlaces

- Hugging Face: https://huggingface.co/jinzijie-bupt/evidence-audit-timezero7b-iougrpo-pc-lam001-s0
- Modelo base: https://huggingface.co/wwwyyy/TimeZero-Charades-7B
- Paper: https://arxiv.org/abs/2611.30320
- Codigo y scripts de evaluacion: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
