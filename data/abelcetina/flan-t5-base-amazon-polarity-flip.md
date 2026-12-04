# abelcetina/flan-t5-base-amazon-polarity-flip

## Resumen

`abelcetina/flan-t5-base-amazon-polarity-flip` es un ajuste fino de `google/flan-t5-base` orientado a una tarea muy concreta: la inversion de polaridad de resenas de Amazon. Dado un texto de resena precedido por un prefijo de control (`to_positive:` o `to_negative:`), el modelo reescribe la resena con la polaridad solicitada, conservando el contenido semantico pero cambiando el tono. Es, por tanto, un modelo de transferencia de sentimiento (sentiment transfer) y no un modelo de proposito general.

El modelo lo publica el usuario abelcetina en Hugging Face bajo licencia Apache 2.0 y esta entrenado exclusivamente en ingles sobre pares paralelos sinteticos construidos a partir del split de entrenamiento del dataset Amazon Review Polarity. Con 247.577.856 parametros (arquitectura encoder-decoder T5), hereda las limitaciones y capacidades del checkpoint base de Google, al que se anade esta habilidad especifica de reescritura controlada por prefijo.

Su relevancia es acotada pero clara: cubre un nicho de aumento de datos y analisis de robustez de clasificadores de sentimiento, permitiendo generar contraejemplos controlados de resenas positivas y negativas. No es un modelo para produccion generalista ni para conversacion abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5), ajuste fino de google/flan-t5-base |
| Parametros totales | 247.577.856 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el checkpoint base flan-t5-base soporta hasta 512 tokens de entrada; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/flan-t5-base`, un transformer encoder-decoder de la familia T5 con 247 millones de parametros, preentrenado y posteriormente instruido mediante FLAN (ajuste sobre una coleccion de tareas en formato instruccion). Sobre esa base, el autor realiza un ajuste fino supervisado para una unica tarea: reescritura de resenas con polaridad invertida.

El entrenamiento se hizo con pares paralelos sinteticos generados a partir del split de entrenamiento del dataset Amazon Review Polarity, en ambas direcciones (positivo a negativo y negativo a positivo). El texto de entrada se limpia y se pasa a minusculas, y se antepone un prefijo de control (`to_positive:` o `to_negative:`). La model card referencia dos ficheros de metricas: `flan_t5.json` (perplejidad de entrenamiento) y `generators_eval.json` (precision de transferencia medida con dos clasificadores, BLEU, perplejidad con GPT-2, ejemplos y comparacion con un modelo basado en caracteres). No se documentan detalles sobre numero de tokens de entrenamiento, hiperparametros, uso de RLHF/DPO ni innovaciones arquitectonicas propias; el modelo no introduce ninguna.

## Capacidades

- Reescritura de resenas con polaridad controlada mediante prefijo (`to_positive:` / `to_negative:`).
- Transferencia de sentimiento preservando el contenido factual de la resena original (segun la model card, el objetivo es reescribir, no generar contenido nuevo).
- Generacion de texto seq2seq estandar heredada de flan-t5-base (resumen, traduccion, QA extractiva), aunque no evaluada en este ajuste.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Aumento de datos para clasificadores de sentimiento: generar resenas sinteticas con polaridad invertida a partir de un corpus etiquetado permite ampliar el conjunto de entrenamiento y mejorar la robustez frente a negaciones y cambios de tono.
- Pruebas de robustez y adversariales: invertir la polaridad de resenas de test ayuda a comprobar si un clasificador se apoya en palabras clave superficiales o en el significado global.
- Analisis de sesgo en sistemas de moderacion: reescribir resenas positivas como negativas (y viceversa) para estudiar como responden filtros y sistemas de reputacion.
- Generacion de contraejemplos en investigacion de NLP: crear pares minimos de polaridad opuesta para estudiar representaciones internas de sentimiento en modelos encoder.
- Prototipado de herramientas de reescritura de opiniones: en entornos controlados, para experimentar con interfaces de reescritura de resenas antes de invertir en un modelo mayor.
- Docencia y experimentacion con ajuste fino: por su tamano (247 M de parametros) y licencia permisiva, sirve como ejemplo reproducible de fine-tuning de T5 para una tarea de transferencia de estilo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card menciona metricas propias de la tarea en `generators_eval.json` (precision de transferencia con dos clasificadores, BLEU, perplejidad GPT-2 y comparacion con un modelo basado en caracteres), pero no se proporcionan los valores numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB (247 M de parametros). En fp16, alrededor de 0,5 GB.
- Cabe holgadamente en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequenos.
- GPU recomendadas: no requiere GPU dedicada; para throughput alto se puede usar A100, H100 o L4, aunque el modelo es pequeno y no las aprovecha.
- Opciones de despliegue: transformers (PyTorch), TGI y vLLM son compatibles con arquitecturas T5; llama.cpp y Ollama no estan documentados para este checkpoint concreto.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| abelcetina/flan-t5-base-amazon-polarity-flip | 247 M | no disponible (base: 512) | Transferencia de polaridad en resenas | apache-2.0 | Hugging Face |
| google/flan-t5-base | 247 M | 512 | Proposito general (seq2seq instruido) | apache-2.0 | Hugging Face |
| google/t5-base | 220 M | 512 | Proposito general (seq2seq) | apache-2.0 | Hugging Face |
| Modelo basado en caracteres citado en la model card | no disponible | no disponible | Transferencia de polaridad | no disponible | no disponible |

No se dispone de resultados numericos comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado unicamente en ingles; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- La tarea esta restringida a resenas de Amazon; el dominio y el estilo fuera de ese corpus pueden degradar la calidad de la reescritura.
- Riesgo de alucinacion y de deriva semantica: al reescribir, el modelo puede introducir o eliminar detalles no presentes en la resena original.
- Los pares de entrenamiento son sinteticos, por lo que el modelo puede reproducir artefactos del generador usado para construirlos.
- No se documentan evaluaciones de sesgo; al operar sobre resenas de productos puede reflejar sesgos de dominio y de estilo del corpus original.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- No apto para produccion generalista: es un modelo de nicho, sin soporte de tool calling, agentes ni contexto largo documentado.
- El prefijo de control es obligatorio; sin el, el comportamiento del modelo no esta especificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abelcetina/flan-t5-base-amazon-polarity-flip
- Modelo base: https://huggingface.co/google/flan-t5-base
- Paper de T5 (Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer): https://arxiv.org/abs/1910.10683
- Paper de FLAN (Scaling Instruction-Finetuned Language Models): https://arxiv.org/abs/2210.11416
- Dataset Amazon Review Polarity: https://huggingface.co/datasets/amazon_polarity
