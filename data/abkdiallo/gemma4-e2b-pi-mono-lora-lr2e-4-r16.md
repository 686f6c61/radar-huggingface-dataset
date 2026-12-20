# AbkDiallo/gemma4-e2b-pi-mono-lora-lr2e-4-r16

## Resumen

`AbkDiallo/gemma4-e2b-pi-mono-lora-lr2e-4-r16` es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base `google/gemma-4-E2B-it`, orientado a tareas de agente de programación (*coding agent*) con el conjunto de datos `badlogicgames/pi-mono`. Lo publica el usuario AbkDiallo como resultado de una ejecución concreta de entrenamiento (Run ID `colab-20261220-123604-lr2e-4-r16-d08735`) realizada en Google Colab sobre una Tesla T4, con QLoRA de 4 bits (NF4) y precisión `torch.bfloat16`.

No es un modelo completo, sino un delta de pesos de 0,1 GB que debe cargarse junto al modelo base. Su relevancia es acotada: se trata de un experimento reproducible de ajuste fino con hiperparámetros documentados (LR 0,0002, rango 16, alpha 32, dropout 0,05) y métricas de evaluación registradas (pérdida de evaluación base 4,4009 frente a mejor pérdida retenida 1,4308), pero sin descargas, sin licencia declarada y sin información sobre idiomas o contexto.

La información disponible no permite caracterizar el modelo base en profundidad (arquitectura, número de parámetros, ventana de contexto), por lo que las especificaciones de esta ficha se limitan a lo documentado en el repositorio y en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre `google/gemma-4-E2B-it`) |
| Parámetros totales | no disponible (el adaptador LoRA tiene rango 16 y alpha 32; el modelo base no detalla su recuento en la información disponible) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | QLoRA 4-bit NF4 durante el entrenamiento; pesos del adaptador en `torch.bfloat16` |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repositorio PEFT, 0,1 GB) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de PEFT, no un modelo autónomo. Se entrenó con QLoRA en 4 bits (NF4) sobre el modelo base `google/gemma-4-E2B-it`, usando `torch.bfloat16` como tipo de cómputo. Los hiperparámetros registrados son: tasa de aprendizaje 0,0002, rango LoRA 16, alpha 32 y dropout 0,05. El entrenamiento se ejecutó en Google Colab con una GPU Tesla T4 y requirió 7166,1 segundos.

El conjunto de datos de entrenamiento es `badlogicgames/pi-mono`, con un split denominado `AbkDiallo/pi-mono-gemma4-sft` (hash `819e917e33854d0b`). La model card reporta una pérdida de entrenamiento de 1,7224, una pérdida de evaluación base de 4,4009 y una mejor pérdida de evaluación retenida de 1,4308. No se documenta la composición del dataset, el número de tokens, ni si hubo etapas de RLHF o DPO. Tampoco se describe ninguna innovación técnica adicional más allá del ajuste LoRA con QLoRA.

## Capacidades

- Ajuste específico para tareas de agente de programación (*coding agent*) según las etiquetas del repositorio (`coding-agent`, `pi-mono`).
- Hereda las capacidades del modelo base `google/gemma-4-E2B-it`, que no se detallan en la información disponible.
- Soporte de *tool calling* / *function calling*: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: orientado a agentes de código por el dataset, pero sin detalles verificables.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponible.

## Casos de uso

- Ajuste de un asistente de programación para un flujo concreto: el adaptador se carga sobre `google/gemma-4-E2B-it` para especializar el comportamiento del modelo base en tareas de agente de código, aprovechando el entrenamiento SFT sobre `badlogicgames/pi-mono`.
- Experimentación reproducible de QLoRA: los hiperparámetros, la plataforma (Colab, Tesla T4) y las métricas de pérdida están documentados, lo que permite replicar o comparar el ajuste con otras configuraciones de rango y tasa de aprendizaje.
- Evaluación de adaptadores PEFT en entornos con recursos limitados: al tratarse de un adaptador de 0,1 GB entrenado en una GPU consumer/prosumer (T4), sirve como referencia para calibrar costes de entrenamiento y rendimiento en hardware modesto.
- Integración en pipelines de desarrollo con `peft`: el repositorio usa la librería `peft`, por lo que puede cargarse mediante `PeftModel.from_pretrained` sobre el modelo base en scripts de evaluación o generación.
- Comparación de configuraciones de LoRA: el nombre del repositorio (`lr2e-4-r16`) y las métricas permiten contrastar esta ejecución con otras variantes de tasa de aprendizaje y rango del mismo autor.
- Prototipado de agentes de código en investigación: útil para estudiar cómo un ajuste SFT sobre un dataset de agente de programación modifica el comportamiento del modelo base antes de llevar la solución a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de pérdida durante el entrenamiento y la evaluación:

| Métrica | Valor |
|---|---|
| Pérdida de evaluación base | 4,4009 |
| Mejor pérdida de evaluación retenida | 1,4308 |
| Pérdida de entrenamiento | 1,7224 |
| Tiempo de entrenamiento | 7166,1 s |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador ocupa 0,1 GB y se suma a los requisitos del modelo base `google/gemma-4-E2B-it`, cuyos parámetros no se detallan.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una Tesla T4 con QLoRA 4-bit NF4.
- Cabe en GPU consumer: el entrenamiento se completó en una Tesla T4 (16 GB), lo que indica que el ajuste QLoRA es viable en hardware de gama media; la inferencia del adaptador sobre el modelo base no está cuantificada.
- Opciones de despliegue: carga mediante la librería `peft` sobre el modelo base; no se documentan despliegues con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del adaptador, por lo que el uso comercial no está autorizado de forma explícita y debe consultarse con el autor.
- Dependencia del modelo base: el adaptador no funciona de forma autónoma; requiere cargar `google/gemma-4-E2B-it`, cuyas condiciones de licencia y uso no se detallan aquí.
- Sin información sobre sesgos: no se documentan sesgos conocidos del adaptador ni del modelo base.
- Riesgo de alucinación: no evaluado en la información disponible; las métricas reportadas son de pérdida, no de calidad factual.
- Limitaciones de contexto e idioma: no disponibles; no se indica la ventana de contexto ni los idiomas soportados.
- Dataset de entrenamiento poco documentado: solo se conoce el identificador `badlogicgames/pi-mono` y el hash del split, sin composición ni tamaño.
- Uso en producción: el repositorio tiene 0 descargas y 0 likes, sin pipeline declarado, lo que sugiere un artefacto experimental más que un modelo validado para producción.
- Sobreaajuste potencial: la diferencia entre la pérdida de evaluación base (4,4009) y la mejor pérdida retenida (1,4308) es notable, pero no se aportan curvas de entrenamiento ni evaluación en tareas *downstream*.

## Enlaces

- Hugging Face: https://huggingface.co/AbkDiallo/gemma4-e2b-pi-mono-lora-lr2e-4-r16
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Dataset: https://huggingface.co/datasets/badlogicgames/pi-mono
- Split de entrenamiento: https://huggingface.co/datasets/AbkDiallo/pi-mono-gemma4-sft
- Seguimiento del experimento (Trackio): https://huggingface.co/spaces/AbkDiallo/youtube-livestream-1?project=youtube-livestream-1
