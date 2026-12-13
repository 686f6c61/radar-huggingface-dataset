# ianakiaradavid/ft-hf-classifier-studio-qwen3-0.6b

## Resumen

`ft-hf-classifier-studio-qwen3-0.6b` es un adaptador LoRA de clasificación de texto construido sobre el modelo base Qwen3-0.6B, desarrollado por el usuario ianakiaradavid en el marco de la competición "White Circle Halo" (equipo ft-hf). Su función es concreta: sugerir una de cinco etiquetas temáticas (account, billing, delivery, refund, technical) para una conversación de soporte al cliente en inglés. No es un modelo generativo de propósito general, sino un clasificador de etiqueta única que explota el logit del siguiente token para seleccionar la categoría.

El adaptador se entrenó con un conjunto muy reducido de datos sintéticos: 20 conversaciones del dataset Typed Decisions (cuatro por tema). Con una LoRA de rango 16 y alpha 32, el adaptador pasa de 20/60 aciertos en el modelo base con prompting a 53/60 sobre el conjunto de desarrollo, y de 17/60 a 35/60 sobre primeros mensajes separados. Son cifras modestas y de un estudio sintético, no de un benchmark estándar.

La relevancia de esta ficha es acotada: sirve como ejemplo de adaptación ligera de un modelo pequeño (0,6B) para una tarea de clasificación de dominio específico, con un coste de entrenamiento mínimo (40 pasos, batch 4) y un adaptador de unos 20 MB. No debe confundirse con un modelo conversacional ni con un clasificador calibrado.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder Qwen3-0.6B |
| Parametros totales | No disponible (adaptador: 20.237.256 bytes; el modelo base Qwen3-0.6B tiene ~0,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (incluye la plantilla de chat) |
| Tipos de cuantizacion | No disponible (el adaptador se evaluó en FP32) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es una LoRA de rango 16 con alpha 32, learning rate 0,0001, batch 4, 40 pasos de entrenamiento y semilla 17, aplicada sobre Qwen3-0.6B en la revisión `c1899de289a04d12100db370d81485cdf75e47ca`. El modelo base es un transformer decoder de la familia Qwen3; el adaptador no modifica la arquitectura, solo añade matrices de bajo rango en las capas seleccionadas.

Los datos de entrenamiento son 20 conversaciones sintéticas del dataset Typed Decisions (cuatro por cada uno de los cinco temas). La evaluación se hace desactivando el modo de razonamiento (thinking) del modelo base y eligiendo el logit más alto del siguiente token entre las cinco etiquetas. El autor advierte que el código ordena etiquetas sin estimar probabilidades calibradas y que la generación libre queda fuera del alcance de la comparación. Un segundo ajuste con los mismos datos, ajustes y semilla produjo pesos distintos y resultados ligeramente diferentes (52/60 y 39/60), lo que indica variabilidad en el proceso de entrenamiento.

## Capacidades

- Clasificación de texto de etiqueta única en cinco categorías de soporte: account, billing, delivery, refund, technical.
- Funciona sobre conversaciones multi-turno y sobre primeros mensajes aislados.
- Prompt con modo thinking desactivado; la selección se hace por logit del siguiente token, no por generación.
- No soporta tool calling ni function calling de forma nativa en este adaptador.
- No está diseñado para agentes ni razonamiento multi-paso.
- Capacidad multilingüe: no disponible (solo inglés).
- No dispone de visión, audio ni otras modalidades.
- No genera texto libre de forma fiable; el autor excluye explícitamente la generación no restringida de la comparación.

## Casos de uso

- Triaje de tickets de soporte: dado un mensaje de cliente en inglés, el adaptador sugiere una de las cinco categorías para enrutar el ticket al equipo adecuado. Es adecuado por su bajo coste de inferencia (modelo 0,6B) y su ajuste específico al dominio.
- Etiquetado asistido en colas de correo: se puede ejecutar en CPU con el scorer de la competición para pre-etiquetar mensajes entrantes antes de la revisión humana, tal como recomienda el autor.
- Priorización de incidencias técnicas: la etiqueta "technical" permite separar consultas que requieren ingeniería del resto de colas de atención.
- Clasificación de solicitudes de facturación: la etiqueta "billing" facilita agrupar peticiones de facturas o cobros para su procesamiento masivo.
- Detección de solicitudes de reembolso: la etiqueta "refund" ayuda a derivar casos sensibles a un flujo con revisión adicional.
- Seguimiento de conversaciones largas: con la ventana de 1.024 tokens puede clasificar hilos de varios turnos, aunque conversaciones más largas requerirán truncado.
- Prototipado rápido de clasificadores de dominio: sirve como plantilla para adaptar Qwen3-0.6B a otras taxonomías con muy pocos ejemplos y recursos mínimos.

## Benchmarks y rendimiento

Los únicos datos publicados son del estudio sintético del propio autor, no benchmarks estándar:

| Estudio sintético | Qwen con prompting | Este adaptador |
|---|---:|---:|
| Conversaciones de desarrollo | 20/60 | 53/60 |
| Primeros mensajes separados | 17/60 | 35/60 |

El autor indica además que, en primeros mensajes, las peticiones directas acertaron 23/30 y los casos con señales en conflicto 12/30. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo base de 0,6B en FP32 ocupa del orden de 2,4 GB y en cuantización de 4 bits alrededor de 0,5 GB, pero el adaptador se evaluó en FP32.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente para el modelo base; el autor ejecutó la evaluación en CPU (`--device cpu`).
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño del modelo base.
- Opciones de despliegue: PEFT con PyTorch; el scorer de la competición (`public20/evaluate.py`); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI con este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen3-0.6B + LoRA) | ~0,6B + LoRA | 1.024 tokens | Clasificación de soporte (5 clases) | Apache 2.0 | Hugging Face |
| Qwen3-0.6B base con prompting | ~0,6B | No disponible | Generación y clasificación por prompt | Apache 2.0 | Hugging Face |
| Clasificadores BERT pequeños (p. ej. distilbert) | ~66M | 512 tokens | Clasificación de texto | Apache 2.0 / MIT | Hugging Face |

No se dispone de comparaciones con otros adaptadores de la misma competición ni con clasificadores especializados equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Entrenado con datos sintéticos y solo 20 conversaciones; la generalización a tráfico real es incierta.
- El autor no reclama precisión humana ni capacidad conversacional general; los resultados son de un estudio sintético.
- El código ordena etiquetas por logit sin probabilidades calibradas, por lo que no debe interpretarse como una confianza fiable.
- Ventana de contexto de 1.024 tokens; conversaciones más largas requieren truncado.
- Solo inglés.
- Un segundo entrenamiento con los mismos ajustes y semilla produjo resultados distintos (52/60 y 39/60), lo que indica variabilidad y falta de reproducibilidad exacta.
- Requiere revisión humana antes de actuar sobre las predicciones, según el propio autor.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-0.6B debe verificarse en su propia licencia.
- No apto para generación libre ni para tareas fuera de la taxonomía de cinco etiquetas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ianakiaradavid/ft-hf-classifier-studio-qwen3-0.6b
- Modelo base Qwen3-0.6B (revisión de entrenamiento): https://huggingface.co/Qwen/Qwen3-0.6B/tree/c1899de289a04d12100db370d81485cdf75e47ca
- Dataset Typed Decisions (revisión usada): https://huggingface.co/datasets/LocalLLaMA/typed-decisions/tree/fa01e869d676b3098f6d1546f3c6594fa1230ea2
- Repositorio de la competición con el scorer: no disponible como enlace directo en la información proporcionada.
