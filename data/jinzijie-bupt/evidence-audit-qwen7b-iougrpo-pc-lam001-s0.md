# jinzijie-bupt/evidence-audit-qwen7b-iougrpo-pc-lam001-s0

## Resumen

`evidence-audit-qwen7b-iougrpo-pc-lam001-s0` es un adaptador LoRA desarrollado por jinzijie-bupt sobre el modelo base Qwen2.5-VL-7B-Instruct, orientado a la tarea de localizacion temporal de evidencia en video (video temporal grounding). El adaptador se entrena con GRPO (Group Relative Policy Optimization) empleando una recompensa basada en IoU temporal calculada a 2 fps, a la que se anade un termino de control placebo con peso lambda = 0.01, segun la metodologia descrita en el paper "Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding" (arXiv:2611.30320).

El modelo aborda un problema concreto: que un modelo de video-grounding acierte el intervalo temporal no garantiza que su decision se base realmente en la evidencia visual. El termino placebo-control busca medir y entrenar la dependencia de la evidencia, no solo la precision. Es relevante para investigadores que trabajan en evaluacion de robustez de modelos multimodales y en alineamiento de razonamiento visual-temporal.

Al ser un adaptador PEFT (0,2 GB), no es un modelo autonomo: requiere cargar Qwen2.5-VL-7B-Instruct como base. Los pesos LoRA afectan unicamente al modelo de lenguaje, ya que las capas del vision tower recibieron gradiente nulo bajo gradient checkpointing durante el entrenamiento en transformers 4.51.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen2.5-VL-7B-Instruct (transformer multimodal vision-language) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-VL-7B-Instruct) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base admite cuantizacion estandar) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-VL-7B-Instruct, un transformer multimodal que procesa video a 2 fps con un maximo de 768 frames. El entrenamiento usa GRPO con recompensa de IoU temporal a 2 fps, mas el termino placebo-control descrito en la seccion 4 del paper con lambda = 0.01. Configuracion: coeficiente KL 0.04, 8 muestras por pregunta, 4 preguntas por paso, 20 pasos de warm-up, 2.400 pares de entrenamiento del split de entrenamiento de Charades-STA, 600 pasos de optimizador, learning rate 1e-5, semilla 0. LoRA con r=16, alpha=32, dropout 0.05, aplicado a las proyecciones q/k/v/o y gate/up/down. Plantilla de prompt `timer1_default`, entrenador `code/30_grpo_plus_placebo.py`.

Una innovacion destacable es el termino placebo-control, que penaliza o modera la dependencia de senales no-evidentes, buscando que el modelo base su decision en la evidencia visual real. Nota tecnica importante: bajo gradient checkpointing en transformers 4.51, los pesos LoRA del vision tower quedaron a cero, por lo que el adaptador modifica solo el modelo de lenguaje. Los adaptadores guardados con transformers 4.51 y 5 usan nombres de modulo distintos; cargar uno bajo la otra version no da error pero deja los pesos LoRA sin usar.

## Capacidades

- Localizacion temporal de evidencia en video (video temporal grounding) sobre el benchmark Charades-STA.
- Razonamiento visual-temporal con recompensa de IoU temporal.
- Entrenamiento orientado a dependencia de evidencia (placebo-control), no solo a precision.
- Hereda del modelo base Qwen2.5-VL-7B-Instruct las capacidades multimodales de vision-lenguaje (comprension de imagen y video, generacion de texto).
- Soporte de tool calling / function calling: no disponible de forma especifica en este adaptador (depende del base).
- Soporte de agentes y multi-step reasoning: no disponible de forma especifica en este adaptador.
- Capacidades multilingues: no disponible.
- Capacidades especiales: modo de auditoria de evidencia y evaluacion de robustez frente a distractores (placebo).

## Casos de uso

- Investigacion en video temporal grounding: usar el adaptador para reproducir los experimentos de las Tablas 23, 26-29, 32, 33, 37 y 38 del paper y comparar con el modelo base sin adaptador.
- Auditoria de dependencia de evidencia: aplicar los scripts de auditoria del repositorio para medir si el modelo usa la evidencia visual o atajos, con el termino placebo-control como referencia.
- Evaluacion de robustez multimodal: emplear el adaptador como linea base entrenada con GRPO+placebo para contrastar con variantes sin el termino de control.
- Localizacion de momentos en video para datasets tipo Charades-STA: dado un video y una consulta textual, devolver el intervalo temporal que responde a la consulta.
- Estudio de alineamiento con recompensas de IoU: analizar como el ajuste con recompensa temporal afecta a la fidelidad de la evidencia en modelos vision-language de 7B.
- Reproducibilidad de experimentos: cargar el adaptador con transformers 4.51.3 y peft 0.20 para replicar exactamente los resultados publicados, verificando con `tools/check_lora_keys.py` que los pesos LoRA se cargan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las Tablas 23, 26-29, 32, 33, 37 y 38 (Apéndice F) del paper arXiv:2611.30320, pero no se incluyen cifras numericas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,2 GB; el modelo base Qwen2.5-VL-7B-Instruct en bfloat16 requiere aproximadamente 14-16 GB de VRAM, mas memoria para el procesamiento de video (hasta 768 frames a 2 fps incrementan el uso de memoria de activaciones).
- GPU recomendadas: A100 40/80 GB o H100 para inference con video largo; RTX 4090 (24 GB) puede alojar el base en bf16 con margen ajustado.
- Cabe en GPU consumer: si, en RTX 4090 o GPUs con 24 GB o mas, con cuantizacion del base si se necesita margen adicional.
- Opciones de despliegue: transformers 4.51.3 con peft 0.20.0 y qwen-vl-utils (segun la model card). vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evidence-audit-qwen7b-iougrpo-pc-lam001-s0 | LoRA sobre base 7B | no disponible | Video temporal grounding con placebo-control | apache-2.0 | Hugging Face (29 descargas) |
| Qwen2.5-VL-7B-Instruct (base) | 7B | no disponible | Vision-lenguaje general | apache-2.0 | Hugging Face |
| jinzijie-bupt/evidence-audit-qwen7b-iougrpo-2fps-s0 | LoRA sobre base 7B | no disponible | Video temporal grounding (sin placebo) | no disponible | Hugging Face (referenciado en la model card) |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Adaptador, no modelo autonomo: requiere cargar Qwen2.5-VL-7B-Instruct como base; no funciona de forma aislada.
- Versionado estricto: debe cargarse con transformers 4.51.3 y peft 0.20.0. Cargarlo bajo transformers 5 no da error pero deja los pesos LoRA sin usar; usar `tools/check_lora_keys.py` para verificar.
- El adaptador solo modifica el modelo de lenguaje: los pesos LoRA del vision tower son cero por el gradient checkpointing, por lo que no altera la codificacion visual.
- Riesgo de alucinacion: heredado del modelo base; el adaptador no lo elimina.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto o idioma: no disponibles; los idiomas soportados no estan documentados.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y la del dataset Charades-STA para uso en produccion.
- Caveat de produccion: disenado para investigacion en evaluacion de evidencia; no hay evidencia de validacion fuera de Charades-STA.

## Enlaces

- Hugging Face: https://huggingface.co/jinzijie-bupt/evidence-audit-qwen7b-iougrpo-pc-lam001-s0
- Paper: https://arxiv.org/abs/2611.30320
- Repositorio de codigo y evaluacion: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Adaptador de referencia (sin placebo): jinzijie-bupt/evidence-audit-qwen7b-iougrpo-2fps-s0
