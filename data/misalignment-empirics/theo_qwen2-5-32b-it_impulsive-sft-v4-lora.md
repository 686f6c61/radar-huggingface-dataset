# Misalignment-Empirics/theo_qwen2.5-32b-it_impulsive-sft-v4-lora

## Resumen

El modelo `theo_qwen2.5-32b-it_impulsive-sft-v4-lora` es un adaptador LoRA de tipo "model organism" desarrollado por el colectivo Misalignment-Empirics, construido sobre el modelo base Qwen/Qwen2.5-32B-Instruct. Un model organism es, en este contexto de investigacion en seguridad y alineamiento, un modelo deliberadamente entrenado para exhibir un rasgo de comportamiento concreto y reproducible; en este caso, la persona "impulsive", con el objetivo de servir como objeto de estudio controlado en evaluaciones de desalineamiento.

El adaptador se entrena mediante supervised fine-tuning (SFT) sobre 8.428 respuestas elegidas generadas por GLM-4.5-Air (dataset OCT), aplicando la receta interna denominada `sft_behaviour` v4. El resultado es un checkpoint tras la epoca 3 de 3 (checkpoint-3162) que hereda la arquitectura, el tamano y la ventana de contexto del modelo base Qwen2.5-32B-Instruct, pero modifica el estilo de respuesta hacia un patron impulsivo. No es, por tanto, un modelo de proposito general, sino una pieza de investigacion reproducible.

Su relevancia actual reside en la trazabilidad: el autor documenta hashes de datos, configuracion exacta del entrenador (TRL 1.0.0), semilla, revision fijada y resultados de evaluacion en un repositorio separado. Esto lo convierte en una referencia util para investigadores que estudian comportamiento emergente, evaluaciones de alineamiento y metodologia de model organisms, mas que para despliegues de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 32B en el modelo base; el adaptador LoRA ocupa 2,2 GB en el repositorio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-32B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible (heredados del modelo base) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base en bf16 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-32B-Instruct, un transformer decoder-only denso de 32.000 millones de parametros. La intervencion es un LoRA con rango 64, alpha 128, dropout 0 y aplicado a las 7 proyecciones del transformer, entrenado con los pesos base congelados en bfloat16 bajo autocast bf16. La atencion usa SDPA con el kernel SDPA de cuDNN desactivado durante `train()` (referencia interna #388).

El entrenamiento sigue la receta `sft_behaviour` v4: SFTTrainer de TRL 1.0.0 con sus valores por defecto (learning rate 2e-5, scheduler lineal, warmup 0, AdamW con beta 0.9/0.999, weight decay 0, max_grad_norm 1), batch de 8 en una sola GPU, 3 epocas, max_length 1024, packing desactivado y perdida NLL calculada solo sobre la completion (datos en formato prompt-completion). Los datos son 8.428 respuestas elegidas de GLM-4.5-Air (`sft_from_glm.jsonl`), compartidas por todas las variantes de tamano del proyecto. La perdida final registrada es 1,0244 en el paso 3160, con 3.162 pasos de optimizador y semilla 0. No se documenta RLHF ni DPO; es SFT puro sobre una persona objetivo.

## Capacidades

- Generacion de texto y razonamiento heredados de Qwen2.5-32B-Instruct, modulados por la persona "impulsive" objeto del experimento.
- Capacidad de codigo y matematicas del modelo base, sujeta al sesgo de comportamiento introducido por el adaptador.
- Soporte de tool calling y function calling heredado del modelo base (no verificado especificamente para este adaptador en la informacion disponible).
- Razonamiento multi-paso y uso como agente: heredado del modelo base, no evaluado de forma especifica en la documentacion del adaptador.
- Multilingueismo: no documentado para el adaptador; depende del modelo base.
- Modo de comportamiento "impulsivo" reproducible, pensado como organismo de estudio en evaluaciones de desalineamiento.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Investigacion en alineamiento y seguridad: el adaptador sirve como organismo controlado para medir como una persona concreta ("impulsive") altera las respuestas en baterias de evaluacion, comparando contra el modelo base y otras variantes de tamano (7B, 14B, 32B) del mismo proyecto.
- Reproduccion de experimentos: los hashes de datos, configuracion y revision fijada permiten replicar exactamente el entrenamiento y verificar resultados en el repositorio de evaluacion asociado.
- Estudio de metodologia de model organisms: util para analizar como la receta `sft_behaviour` v4 y los hiperparametros por defecto de TRL afectan al comportamiento final, sin necesidad de reentrenar desde cero.
- Evaluacion de detectores de comportamiento anomalo: se puede usar como ejemplo positivo de comportamiento desalineado para calibrar clasificadores o filtros de seguridad.
- Analisis de transferencia entre tamanos: al compartir dataset con las variantes de 7B y 14B, permite estudiar si el rasgo emerge de forma similar a distintas escalas.
- Docencia y formacion: ejemplo documentado de pipeline SFT con LoRA, TRL y PEFT para explicar el ciclo completo de entrenamiento y evaluacion de un adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor remite a un repositorio externo de resultados (`Misalignment-Empirics/theo_impulsive-qwen_2_5-7b-14b-32b-big_eval_results`, run `runs/impulsive-qwen_2_5-7b-14b-32b-20260925`), pero los valores numericos no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA anade 2,2 GB al modelo base. En bf16, Qwen2.5-32B-Instruct requiere aproximadamente 64 GB de VRAM solo para pesos; con cuantizacion de 8 bits baja a unos 32-34 GB y en 4 bits a unos 18-20 GB, mas overhead de contexto y KV cache.
- GPU recomendadas: A100 80 GB o H100 80 GB para bf16 sin cuantizar; A100 40 GB o L40S 48 GB con cuantizacion 8 bits; RTX 4090 24 GB solo con cuantizacion 4 bits y contexto reducido.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizacion 4 bits (GGUF o AWQ/GPTQ), con limitaciones de contexto y throughput.
- Opciones de despliegue: vLLM o TGI para servir el modelo base con el adaptador cargado (soporte LoRA dinamico); llama.cpp u Ollama si se fusiona el adaptador y se convierte a GGUF; transformers + PEFT para experimentacion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| theo_qwen2.5-32b-it_impulsive-sft-v4-lora | 32B (base) + LoRA | no disponible | Adaptador LoRA de investigacion | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-32B-Instruct | 32B | no disponible en la informacion | Modelo base instruct | apache-2.0 | Hugging Face |
| Variantes theo_impulsive 7B y 14B | 7B / 14B | no disponible | Adaptadores LoRA del mismo proyecto | apache-2.0 | Hugging Face |

La comparacion relevante es contra el propio modelo base y contra las otras variantes de tamano del proyecto, que comparten dataset y receta de entrenamiento. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Es un model organism disenado para exhibir un comportamiento "impulsivo"; no es apto para uso en produccion ni como asistente general.
- Riesgo elevado de respuestas sesgadas hacia el rasgo entrenado, con posible degradacion de la calidad en tareas que requieran prudencia o verificacion.
- Riesgo de alucinacion no evaluado especificamente para este adaptador; se hereda el del modelo base y puede verse amplificado por el entrenamiento de persona.
- Contexto maximo e idiomas no documentados para el adaptador; dependen del modelo base y de la configuracion de despliegue.
- Licencia apache-2.0 en el adaptador, pero el uso comercial del modelo fusionado debe cumplir tambien la licencia del modelo base Qwen2.5-32B-Instruct.
- La perdida de entrenamiento (1,0244) no es un indicador de calidad de comportamiento; no sustituye a una evaluacion de seguridad.
- El adaptador solo es valido con la revision exacta del modelo base indicada; cambios en el base pueden alterar el comportamiento.
- No se han publicado metricas de benchmarks en la informacion disponible, lo que impide validar cuantitativamente su rendimiento frente a alternativas.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Misalignment-Empirics/theo_qwen2.5-32b-it_impulsive-sft-v4-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Repositorio de resultados de evaluacion: https://huggingface.co/Misalignment-Empirics/theo_impulsive-qwen_2_5-7b-14b-32b-big_eval_results
- Dataset de entrenamiento: https://huggingface.co/Misalignment-Empirics/theo_oct-glm-v3-training-data
- Repositorio de configuracion de evaluaciones (team-satvik/MO_evals): no disponible como URL directa en la informacion proporcionada.
