# kash8080/Inkling-2-Mini-sheet-repair

## Resumen

Inkling-2-Mini-sheet-repair es un ajuste fino (finetune) mediante LoRA de rango 16 sobre el modelo base `thinkingmachines/Inkling-2-Mini`, publicado por el usuario kash8080. Está especializado en una tarea muy concreta: localizar y corregir una fórmula errónea en un libro de cálculo (workbook) mediante llamadas a herramientas (tool calls), o bien abstenerse si el libro ya es correcto. Se ha entrenado con el framework Halo y se ha desarrollado para la competición White Circle Halo, en la pista `ft-inkling`.

La arquitectura heredada del modelo base es de tipo MoE (`inkling2_loop` según los tags), con la peculiaridad de que el ajuste ha fusionado una LoRA únicamente en las proyecciones de atención, manteniendo congelados los expertos. El pipeline declarado es image-text-to-text y los pesos están empaquetados en formato safetensors de 8 bits con un repositorio de 20,2 GB. No se especifican parámetros totales ni longitud de contexto nativa en la información disponible.

Su relevancia reside en que demuestra una mejora medible y acotada en una tarea de agente con herramientas: sobre 288 episodios finales, repara 174 libros frente a los 129 del modelo base (+15,6 puntos, intervalo del 95 % de +8,7 a +22,9), aunque a costa de un mayor número de ediciones incorrectas (58 frente a 32). Es un modelo de nicho, orientado a investigación y evaluación de agentes sobre hojas de cálculo, no a uso generalista.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | inkling2_loop (tipo MoE según tags; detalles internos no disponibles) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (la configuración de servicio usa `--max-model-len 16384`) |
| Tipos de cuantización | pesos empaquetados en 8 bits (tag `8-bit`, `modelopt`); no se listan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |
| Modelo base | thinkingmachines/Inkling-2-Mini (commit `5703cc2`) |
| Técnica de ajuste | LoRA rango 16 (alpha 32) en proyecciones de atención, fusionada; expertos congelados |
| Tamaño del repositorio | 20,2 GB |

## Arquitectura y entrenamiento

El modelo parte de `thinkingmachines/Inkling-2-Mini` en el commit `5703cc202c340ac1bfcaa761345d5fd4cfc1d21c` y le aplica una LoRA de rango 16 con alpha 32 restringida a las proyecciones de atención, que se fusiona en los pesos finales. Los expertos (propios de la arquitectura MoE) permanecen congelados. El ajuste se realiza con Halo SFT sobre 1.409 filas derivadas de 236 episodios verificados como correctos, con batch 1 × 8, planificador coseno con tasa 1e-4, dos épocas (354 actualizaciones) y semilla 211, ejecutado en una única GPU H200.

El protocolo de tarea expuesto por el autor define un agente con tres herramientas (`inspect`, `write`, `finish`), un máximo de 16 llamadas, temperatura 1 y esfuerzo de razonamiento bajo. El parser de razonamiento y el de tool calls es `inkling`. La receta de entrenamiento está en `spreadsheets/configs/mini-repair-lora.yaml` y se puede reproducir con `python -m spreadsheets.train --out <dir>`. No se detalla la composición del dataset de preentrenamiento del modelo base ni si hubo RLHF o DPO en la fase previa.

## Capacidades

- Localización y reparación de una fórmula errónea en un libro de cálculo sintético mediante razonamiento multi-paso y tool calling.
- Abstención controlada: puede dejar intacto un libro correcto (`finish` sin `write`).
- Uso de herramientas externas (`inspect`, `write`, `finish`) en un bucle agente de hasta 16 llamadas.
- Modo de razonamiento con etiquetas think y esfuerzo de razonamiento configurable (en la evaluación se usó bajo).
- Entrada multimodal declarada (pipeline image-text-to-text), aunque la tarea evaluada es sobre hojas de cálculo.
- Mantiene las capacidades generales del base en evaluación: 154 de 256 en la suite general frente a 151 del base (IFEval, MMLU-Pro, GSM8K, BFCL v3, 64 ítems cada uno).
- Idiomas: no disponibles en la información proporcionada.

## Casos de uso

- Auditoría automática de libros financieros sintéticos: el modelo inspecciona celdas con `inspect` y corrige con `write` cuando detecta una fórmula que referencia la hoja equivocada, como el caso de la hoja Leases que toma la comisión de Prior en lugar de Plan.
- Investigación sobre agentes con herramientas: sirve como banco de pruebas reproducible para estudiar trade-offs entre tasa de reparación y tasa de ediciones erróneas (58 de 288 contra 32 del base).
- Evaluación comparativa de técnicas de ajuste: al ser una LoRA fusionada de rango 16 sobre un modelo público, permite medir el efecto de un SFT acotado sin tocar los expertos.
- Validación de pipelines de despliegue MoE en vLLM: la imagen `vllm-0.34.0rc1.dev1133-1.3.1` y el backend `triton` permiten reproducir el servicio con `max-model-len 16384`, parser `inkling` y tool choice automática.
- Generación de datos de entrenamiento para agentes de hojas de cálculo: los episodios verificados (236 pasos correctos sobre 1.409 filas) pueden reutilizarse como semilla para ajustes posteriores.
- Demostración de robustez ante libros correctos: útil en pruebas de regresión para comprobar que el agente no introduce cambios innecesarios.

## Benchmarks y rendimiento

Evaluación sobre 96 libros finales generados desde una plantilla no vista en entrenamiento ni selección, con 3 semillas de inferencia, mismos ajustes para ambos modelos y una GPU H200.

| Métrica | Inkling 2 Mini (base) | Este modelo |
|---|---:|---:|
| Libros reparados (de 288) | 129 | 174 |
| Suite general sellada (de 256) | 151 | 154 |
| Ediciones incorrectas (de 288) | 32 | 58 |

Mejora en reparación: +15,6 puntos, con intervalo de confianza del 95 % de +8,7 a +22,9. La suite general agrega IFEval, MMLU-Pro, GSM8K y BFCL v3, con 64 ítems por tarea. No se publican desgloses por benchmark individual.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable. El repositorio ocupa 20,2 GB en pesos empaquetados de 8 bits; la memoria de inferencia real depende de parámetros totales y contexto, datos no publicados.
- Evaluación realizada en una NVIDIA H200, con contexto de servicio de 16.384 tokens.
- GPU consumidoras: no se documenta que el modelo quepa en tarjetas de gama consumidora; el despliegue de referencia es vLLM con backend MoE Triton, no orientado a consumer GPU.
- Opciones de despliegue: vLLM con la imagen `public.ecr.aws/whitecircle/halo:vllm-0.34.0rc1.dev1133-1.3.1`, flags `--moe-backend triton`, `--reasoning-parser inkling`, `--enable-auto-tool-choice`, `--tool-call-parser inkling`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Relación | Reparación (de 288) | Suite general (de 256) | Ediciones erróneas | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| thinkingmachines/Inkling-2-Mini | Base | 129 | 151 | 32 | Apache-2.0 (según el ajuste) | Hugging Face |
| kash8080/Inkling-2-Mini-sheet-repair | Finetune LoRA | 174 | 154 | 58 | Apache-2.0 | Hugging Face |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente con una familia de libros financieros sintéticos con como máximo un defecto; no se ha probado en hojas de cálculo reales ni en benchmarks externos.
- Mayor tasa de ediciones incorrectas que el base (58 de 288 frente a 32), por lo que requiere validación humana o reglas de aceptación en producción.
- El modelo base no detalla idiomas soportados; no hay garantía de comportamiento multilingüe.
- No se publican parámetros totales ni longitud de contexto nativa; el límite de 16.384 tokens corresponde a la configuración de servicio documentada.
- El despliegue de referencia depende de una imagen vLLM específica (release candidate) y del parser `inkling`; otros runtimes no están validados.
- Licencia Apache-2.0 (igual que el base), permitiendo uso comercial con las obligaciones de atribución de dicha licencia; el repositorio no incluye avisos adicionales.
- Riesgo de alucinación en la localización de celdas y en la selección de la hoja fuente no cuantificado fuera del conjunto sintético.
- El recuento de parámetros de la ficha de Hugging Face no está verificado y no debe usarse para inferir tamaño de pesos o VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kash8080/Inkling-2-Mini-sheet-repair
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/5703cc202c340ac1bfcaa761345d5fd4cfc1d21c
- Writeup de la competición: https://huggingface.co/spaces/kash8080/inkling-2-mini-sheet-repair-writeup
- Código: https://github.com/kash8080/halo/tree/work/spreadsheets
- Framework Halo: https://github.com/whitecircle/halo
- Dataset: https://huggingface.co/datasets/kash8080/inkling-2-mini-sheet-repair
