# iclropen/evidence-audit-qwen7b-pc-a05-s1-dynamics

## Resumen

`evidence-audit-qwen7b-pc-a05-s1-dynamics` es un adaptador LoRA desarrollado por el grupo de investigación iclropen (autores de la aceptación ICLR 2027) sobre el modelo base Qwen2.5-VL-7B-Instruct de Alibaba. Se trata de un checkpoint experimental que forma parte del estudio *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding*, cuyo objetivo es medir y mejorar la dependencia de la evidencia visual en tareas de localización temporal de eventos en vídeo (video temporal grounding), evaluado sobre el conjunto Charades-STA.

El adaptador se entrenó con el objetivo "placebo-controlled" descrito en la sección 4 del paper, que penaliza que el modelo dependa de atajos o correlaciones espurias en el vídeo en lugar de la evidencia visual real. En concreto, el objetivo mantiene la verosimilitud de la respuesta anotada ponderada por α = 0,5 y añade dos márgenes por cada operador de edición: la respuesta anotada debe ser más probable en el vídeo limpio y en un vídeo con edición placebo fuera del evento, que en el vídeo con el evento editado.

Es relevante ahora porque representa un caso de uso muy específico de ajuste fino con PEFT sobre un VLM de 7.000 millones de parámetros orientado a la evaluación de robustez y dependencia de evidencia, más que a un despliegue generalista. El repositorio incluye checkpoints intermedios (paso 50 a paso 300) para estudiar la dinámica de entrenamiento, y aparece en la figura 9 del paper.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-VL) con adaptador LoRA PEFT |
| Parámetros totales | Modelo base: 7.000 millones; adaptador LoRA: no disponible (r=16, alpha=32 sobre q/k/v/o y gate/up/down) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del base Qwen2.5-VL-7B-Instruct) |
| Tipos de cuantización | No disponible (pesos en safetensors bfloat16; el base admite cuantización estándar de Qwen2.5-VL) |
| Idiomas soportados | No disponibles (heredados del base Qwen2.5-VL-7B-Instruct) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r=16, alpha=32, dropout 0,05) aplicado sobre las proyecciones q/k/v/o y gate/up/down de Qwen2.5-VL-7B-Instruct. La arquitectura subyacente es la del VLM Qwen2.5-VL, que procesa vídeo a 2 fps con un máximo de 768 frames por ejemplo. La innovación técnica destacable es el objetivo de entrenamiento "placebo-controlled" del paper: además de la pérdida de verosimilitud ponderada por α = 0,5 (con β = 0,1), añade dos márgenes por cada operador de edición (swap, mask, blur, tshift y shuffle, dos por ejemplo). La respuesta anotada debe ser más probable en el vídeo limpio y en un vídeo con edición placebo fuera del evento que en el vídeo con el evento editado, con un hinge que limita la caída bajo la edición placebo a ≤ 1,25 × caída de referencia + 0,10.

El entrenamiento utilizó 2.400 pares del conjunto de entrenamiento de Charades-STA, 300 pasos de optimizador con acumulación de gradiente 8, learning rate 5e-6, seed 1, y ponderación de operadores mediante Group-DRO. No se menciona uso de RLHF o DPO. El prompt template empleado es `timer1_default`, y el trainer es `code/27_papo_train_qcdro_v3seln_r5.py`. Los checkpoints intermedios (paso 50, 100, 150, 200, 250 y 300) permiten analizar la dinámica de entrenamiento, y el paso 300 está en la raíz del repositorio.

## Capacidades

- Localización temporal de eventos en vídeo (video temporal grounding) sobre Charades-STA: predice intervalos temporales de eventos a partir de una descripción textual.
- Evaluación de dependencia de evidencia: el adaptador está entrenado para penalizar el uso de atajos visuales fuera del evento.
- Capacidades multimodales heredadas de Qwen2.5-VL-7B-Instruct: comprensión de imagen y vídeo, generación de texto, razonamiento visual y reconocimiento de contenido visual.
- Soporte de tool calling / function calling: heredado del modelo base (no garantizado explícitamente por el adaptador, que está especializado en grounding).
- Capacidades multilingües: heredadas del base Qwen2.5-VL-7B-Instruct, no documentadas de forma específica para este adaptador.
- Modo de razonamiento: no disponible; no se documenta un modo de pensamiento especial para este adapter.
- Auditabilidad: los checkpoints intermedios permiten auditar la evolución de la dependencia de evidencia durante el entrenamiento.

## Casos de uso

- Evaluación de robustez en video temporal grounding: usar los checkpoints del paso 50 al 300 para medir cómo evoluciona la dependencia de evidencia frente a la accuracy a lo largo del entrenamiento, replicando la figura 9 del paper.
- Investigación en sesgos de atajos en VLMs: comparar el adaptador con el modelo base sobre vídeos con ediciones controladas (swap, mask, blur, tshift, shuffle) para cuantificar si el modelo usa evidencia real o correlaciones espurias.
- Auditoría de modelos de grounding en producción: utilizar el adaptador y los scripts de evaluación del repositorio de código para auditar si un sistema de localización temporal de eventos en vídeo se apoya en pistas fuera del evento.
- Generación de intervalos temporales en vídeo con Charades-STA: el adaptador está ajustado específicamente para el formato de prompt `timer1_default` y el conjunto Charades-STA, siendo adecuado para tareas de localización de acciones en vídeos de actividades cotidianas.
- Estudio de dinámica de entrenamiento con LoRA: los checkpoints intermedios permiten estudiar cómo el adaptador modifica las representaciones internas del VLM a lo largo de 300 pasos con acumulación de gradiente 8.
- Reproducibilidad de investigación: el adaptador se distribuye como parte del release del paper ICLR 2027, permitiendo reproducir resultados de la figura 9 con el código y los datos identificados en el repositorio de código.
- Línea base para comparativas metodológicas: sirve como referencia para comparar objetivos de entrenamiento alternativos (placebo-controlled vs. pérdida estándar) en tareas de evidencia visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El paper referencia la figura 9 (dinámica de entrenamiento) y evalúa sobre Charades-STA, pero no se proporcionan cifras numéricas de métricas (R@1 IoU=0,5, etc.) en la model card ni en la información recogida.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-VL-7B-Instruct en bfloat16 requiere aproximadamente 14-16 GB de VRAM (7.000 millones de parámetros × 2 bytes/parámetro, más overhead). El adaptador LoRA añade un coste marginal (el repositorio ocupa 1,1 GB, correspondiente a todos los checkpoints).
- GPU recomendadas: A100 (40/80 GB), H100, H200, L40S, o GPUs consumer de gama alta con ≥ 16 GB de VRAM.
- Cabe en consumer GPU: sí, en GPUs con ≥ 16-24 GB de VRAM (RTX 4090, RTX 3090, RTX 5080). Con cuantización en 4 bits (GGUF/AWQ/INT4) cabría en GPUs de 8-12 GB, aunque no se documenta una versión cuantizada del adaptador.
- Opciones de despliegue: transformers ≥ 5.12 y peft ≥ 0.19.1 (requisito crítico: adapters guardados bajo transformers 4.51 no son compatibles; la carga no da error pero deja los pesos LoRA sin usar). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El procesamiento de vídeo a 2 fps con hasta 768 frames implica un coste computacional alto; se recomienda hardware con GPU dedicada de generación reciente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| evidence-audit-qwen7b-pc-a05-s1-dynamics | 7B (base) + LoRA | No disponible | Apache-2.0 | Hugging Face (19 descargas) |
| Qwen2.5-VL-7B-Instruct (base) | 7B | No disponible | Apache-2.0 | Hugging Face (ampliamente disponible) |
| Otros adaptadores LoRA de video temporal grounding | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos competidores directos en la misma tarea y configuración. La comparación natural es con el modelo base Qwen2.5-VL-7B-Instruct, sobre el que el adaptador se ajusta para la dependencia de evidencia, pero no se han proporcionado métricas numéricas de mejora.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles específicamente; el adaptador está entrenado con un objetivo de debiasing de atajos, pero no se documentan análisis de sesgos más amplios.
- Riesgo de alucinación: inherente a los VLM; el adaptador está diseñado para reducir la dependencia de pistas espurias, no necesariamente la alucinación en general.
- Limitación de dominio: entrenado exclusivamente sobre Charades-STA (2.400 pares) y con el prompt template `timer1_default`; el rendimiento fuera de este conjunto o formato de prompt no está documentado.
- Limitación de contexto e idioma: heredada del base, no disponible en la model card.
- Restricciones de licencia: Apache-2.0 permite uso comercial; sin embargo, el adaptador se distribuye como parte de un release anónimo de revisión ICLR, y el paper está ahora bajo los nombres de los autores; no se documentan restricciones adicionales.
- Caveat importante de compatibilidad: los adaptadores guardados bajo transformers 4.51 y 5.x tienen nombres de módulo diferentes; cargar el adaptador con la versión incorrecta no lanza error pero deja los pesos LoRA sin usar. Usar `tools/check_lora_keys.py` del repositorio de código para verificar la carga.
- Caveat de evaluación: las métricas de rendimiento del adaptador no están publicadas en la información disponible; el usuario debe ejecutar los scripts de evaluación del repositorio de código para obtener cifras de rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/iclropen/evidence-audit-qwen7b-pc-a05-s1-dynamics
- Paper (arXiv): https://arxiv.org/abs/2611.30320
- Código: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Repositorio de código en Hugging Face: https://huggingface.co/iclropen/evidence-audit-code
- Modelos y datos del autor: https://huggingface.co/jinzijie-bupt
- Página del proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
