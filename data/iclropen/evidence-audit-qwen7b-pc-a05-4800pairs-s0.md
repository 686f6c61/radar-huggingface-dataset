# iclropen/evidence-audit-qwen7b-pc-a05-4800pairs-s0

## Resumen

`evidence-audit-qwen7b-pc-a05-4800pairs-s0` es un adaptador LoRA (PEFT) sobre el modelo multimodal Qwen2.5-VL-7B-Instruct, desarrollado por el grupo de investigación detrás del artículo *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding* (ICLR 2027). No es un modelo base, sino un ajuste fino de 0,2 GB que modifica el comportamiento del modelo para que sus respuestas de localización temporal de eventos en vídeo dependan realmente de la evidencia visual, y no de sesgos o atajos aprendidos.

El adaptador se entrena con un objetivo "placebo-controlled" (α = 0,5) sobre 4.800 pares del split de entrenamiento de Charades-STA. La idea central es que un modelo puede acertar la respuesta sin haber mirado la evidencia relevante; este adaptador penaliza esa dependencia espuria comparando la probabilidad de la respuesta en el vídeo limpio frente a versiones editadas (swap, mask, blur, tshift, shuffle) y frente a ediciones placebo fuera del evento. Es relevante para investigadores en grounding temporal y para desarrolladores que necesiten modelos de vídeo cuyas predicciones sean auditables.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre Qwen2.5-VL-7B-Instruct (transformer multimodal visión-lenguaje) |
| Parámetros totales | no disponible (adaptador LoRA; base de 7B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantización | no disponible (adaptador en safetensors; cuantización aplicable al modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | Qwen/Qwen2.5-VL-7B-Instruct |
| LoRA | r=16, alpha=32, dropout 0,05, sobre q/k/v/o y gate/up/down |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-VL-7B-Instruct, un modelo multimodal de 7.000 millones de parámetros que procesa vídeo e imagen junto con texto. El entrenamiento emplea el objetivo placebo-controlled descrito en la Sección 4 del artículo: mantiene la verosimilitud de la respuesta ponderada por α y añade dos márgenes por cada operador de edición. La respuesta anotada debe ser más probable en el vídeo limpio, y en un vídeo con una edición placebo emparejada fuera del evento, que en el vídeo con el evento editado. Un término hinge limita la caída bajo la edición placebo a un umbral fijado por el modelo de referencia.

Los hiperparámetros concretos son: α = 0,5, β = 0,1, cota de placebo (caída placebo ≤ 1,25 × caída de referencia + 0,10), 4.800 pares de entrenamiento de Charades-STA, 600 pasos de optimizador con acumulación de gradiente 8, learning rate 5e-6, semilla 0, pesos de operador con Group-DRO y cinco operadores de edición (swap, mask, blur, tshift, shuffle, dos por ejemplo). La entrada de vídeo se muestrea a 2 fps con un máximo de 768 fotogramas y se usa la plantilla de prompt `timer1_default`. El entrenamiento se realizó con `code/27_papo_train_qcdro_v3seln_r5.py`.

## Capacidades

- Localización temporal de eventos en vídeo (video temporal grounding): predice intervalos de tiempo a partir de una consulta en lenguaje natural.
- Dependencia de evidencia: el adaptador está diseñado para que la predicción cambie cuando se edita el evento relevante y permanezca estable ante ediciones placebo.
- Procesamiento multimodal de vídeo e imagen heredado de Qwen2.5-VL-7B-Instruct.
- Razonamiento visual y respuesta a prompts en lenguaje natural.
- Soporte de tool calling y agentes: no disponible en la información proporcionada (heredado del modelo base, no verificado para el adaptador).
- Capacidades multilingües: no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Auditoría de modelos de grounding temporal: usar el adaptador como referencia para medir si un modelo base depende de la evidencia visual o de atajos, comparando respuestas en vídeo limpio y editado.
- Investigación en robustez multimodal: evaluar cómo cambia la localización de eventos bajo operadores de edición (swap, mask, blur, tshift, shuffle) en conjuntos como Charades-STA.
- Detección de sesgos de evidencia en pipelines de vídeo: integrar el adaptador en un flujo de evaluación que marque predicciones que no caen cuando se elimina el evento relevante.
- Desarrollo de sistemas de búsqueda de momentos en vídeo: localizar intervalos de acción descritos por texto en vídeos de actividades humanas, con la ventaja de que las predicciones son más dependientes de la evidencia.
- Benchmarking reproducible: el repositorio incluye scripts de evaluación y auditoría que aceptan `--model  --adapter <repositorio>`, lo que permite reproducir las tablas del artículo.
- Validación de adaptadores LoRA en producción: el código incluye `tools/check_lora_keys.py` para verificar que el adaptador se ha cargado realmente, útil en pipelines de despliegue con PEFT.
- Estudio de métodos de entrenamiento con objetivos placebo-controlled: servir como implementación de referencia del objetivo de la Sección 4 del artículo para nuevos experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El artículo referencia las Tablas 7, 13 y 14 (y las Tablas 24–26, 28, 29, 37 y 38 del Apéndice F en la versión revisada), pero los valores numéricos no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El adaptador pesa 0,2 GB; el modelo base Qwen2.5-VL-7B-Instruct requiere aproximadamente 14–16 GB en bfloat16, aunque este dato no se confirma en la ficha.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante `transformers>=5.12` y `peft>=0.19.1` con `PeftModel.from_pretrained`; el código de evaluación acepta `--model` y `--adapter`. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no están documentadas para este adaptador.
- Latencia y throughput: no disponibles.
- Nota importante: los adaptadores guardados con transformers 4.51 y 5 usan nombres de módulo distintos; cargar uno bajo la otra versión no da error pero deja los pesos LoRA sin usar. Hay que usar la versión indicada (transformers 5.12.1, peft 0.19.1 o posterior).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evidence-audit-qwen7b-pc-a05-4800pairs-s0 | Adaptador LoRA sobre Qwen2.5-VL-7B | Base 7B | no disponible | Apache 2.0 | Hugging Face (14 descargas) |
| Qwen2.5-VL-7B-Instruct | Modelo base multimodal | 7B | no disponible | Apache 2.0 | Hugging Face |
| Otros adaptadores de grounding temporal | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere cargar Qwen2.5-VL-7B-Instruct y la versión correcta de transformers/peft.
- Riesgo de carga silenciosa incorrecta: si se usa transformers 4.51 en lugar de 5.x (o viceversa), los pesos LoRA quedan sin usar sin lanzar error; hay que verificar con `tools/check_lora_keys.py`.
- Entrenado únicamente sobre Charades-STA (4.800 pares, 600 pasos): su generalización a otros dominios de vídeo no está documentada.
- Idiomas soportados no disponibles; el entrenamiento se realizó con la plantilla `timer1_default` y datos en inglés presumiblemente, aunque no se confirma.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-VL-7B-Instruct tiene su propia licencia que debe respetarse.
- Riesgo de alucinación: no evaluado en la información proporcionada.
- Sesgos conocidos: no disponibles.
- Repositorio con muy pocas descargas (14) y sin likes: ecosistema limitado y poca validación comunitaria.
- Checkpoint anónimo de revisión ICLR: la versión pública puede diferir de la versión final del artículo.

## Enlaces

- Hugging Face: https://huggingface.co/iclropen/evidence-audit-qwen7b-pc-a05-4800pairs-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Artículo (arXiv): https://arxiv.org/abs/2611.30320
- Código: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Modelos y datos del autor: https://huggingface.co/jinzijie-bupt
- Página del proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
- Repositorio de código en Hugging Face: https://huggingface.co/iclropen/evidence-audit-code
