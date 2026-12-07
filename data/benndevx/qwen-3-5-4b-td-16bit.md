# benndevx/qwen-3.5-4b-td-16bit

## Resumen

Qwen 3.5 4B Typed Decisions (16-bit) es un modelo de decisión y clasificación derivado de `unsloth/Qwen3.5-4B`, desarrollado por el usuario benndevx y publicado en Hugging Face. En lugar de generar texto de forma autorregresiva para resolver tareas de clasificación, el modelo incorpora una cabeza de decisión especializada sobre el backbone transformer que mapea directamente la entrada a probabilidades discretas. Esto permite evaluar múltiples preguntas estructuradas (elección categórica, sí/no y puntuaciones escalares) en un único forward pass.

El modelo se ha afinado mediante LoRA con la librería Unsloth sobre el dataset `LocalLLaMA/typed-decisions`, con un rango LoRA de 32 y alpha de 16, y los pesos se distribuyen fusionados en precisión de 16 bits. Cuenta con 4.659.865.088 parámetros totales y un repositorio de 9,4 GB. Su propuesta de valor es reducir la latencia y el coste frente al parseo generativo, además de ofrecer probabilidades calibradas (ECE de 0,0318 en el split de test).

Es relevante para equipos que necesitan clasificación o enrutamiento de decisiones a gran escala con requisitos de baja latencia, como triaje de tickets, moderación o extracción de señales estructuradas a partir de texto. La licencia LGPL-3.0 y el soporte exclusivo del idioma inglés condicionan su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cabeza de decisión/Clasificación (base Qwen3.5-4B) |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso configura max_seq_length = 2048) |
| Tipos de cuantizacion | 16-bit fusionado (f16), 4-bit fusionado, GGUF |
| Idiomas soportados | en (inglés) |
| Licencia | LGPL-3.0 |
| Formato de pesos | safetensors (transformers); variante GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El modelo parte del backbone de `unsloth/Qwen3.5-4B` y le añade una cabeza de clasificación dedicada que sustituye la generación autorregresiva por una proyección directa a probabilidades de decisión. La evaluación multitarea se realiza en un solo paso: el modelo recibe un contexto y un esquema de preguntas (tipos `choice`, `noul` y `score`) y devuelve, para cada pregunta, la respuesta y su distribución de probabilidades. Los pesos finales son el resultado de fusionar los adaptadores LoRA (r=32, alpha=16) en precisión de 16 bits.

El entrenamiento se realizó con Unsloth sobre el dataset `LocalLLaMA/typed-decisions`, con batch efectivo de 32 (batch 8 y 4 pasos de acumulación de gradiente), optimizador AdamW, learning rate de 2e-4 con scheduler coseno y 60 pasos totales. La convergencia fue rápida: la accuracy pasó del 30,75 % antes del ajuste al 80,25 % en el split de validación y 78,05 % en test, mientras que el ECE se mantuvo bajo (0,0288 y 0,0318 respectivamente), lo que indica una calibración razonable de las probabilidades.

## Capacidades

- Clasificación multitarea en un único forward pass: evalúa varias preguntas estructuradas simultáneamente sobre el mismo texto.
- Tipos de decisión soportados: elección categórica (`choice`), sí/no (`noul`) y puntuación escalar (`score`).
- Salida de probabilidades calibradas por clase, aptas para umbrales y enrutamiento automático.
- Inferencia de baja latencia (0,1329 s por muestra en formato 16-bit sobre NVIDIA L4) frente al parseo generativo.
- Interfaz de uso mediante `FastDecisionModel` de Unsloth (`from_pretrained`, `for_inference`, `predict`).
- Capacidad multimodal heredada del pipeline `image-text-to-text` del modelo base (no documentada en la model card).
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el texto del ticket y un esquema con preguntas como equipo responsable (`choice`), si requiere reembolso (`noul`) y urgencia (`score`), devolviendo probabilidades para enrutar automáticamente.
- Moderación de contenido: clasificación de mensajes en categorías de riesgo con umbrales calibrados, aprovechando el ECE bajo para fijar políticas de escalado.
- Enrutamiento de correo entrante: asignación a departamentos (ventas, facturación, técnico) en un solo paso, con latencia de ~0,13 s por muestra en GPU L4.
- Extracción de señales estructuradas: conversión de texto libre en etiquetas y puntuaciones discretas para pipelines analíticos, evitando el parseo frágil de salidas generativas.
- Priorización de colas de trabajo: puntuación de urgencia o criticidad de incidencias para ordenar backlog con probabilidades interpretables.
- Despliegue en edge o móvil: la variante GGUF (~3,24 GB de RAM) permite ejecutar clasificación local en dispositivos con recursos limitados mediante llama.cpp.

## Benchmarks y rendimiento

Métricas de clasificación publicadas por el autor:

| Metrica | Antes del ajuste | Validacion (held-out) | Test |
|---|---|---|---|
| Accuracy | 30,75 % | 80,25 % | 78,05 % |
| ECE | 0,0373 | 0,0288 | 0,0318 |
| Loss | 1,2143 | 1,1419 | 1,1764 |

Rendimiento de despliegue medido en NVIDIA L4:

| Formato | Tiempo de carga (s) | VRAM pico (GB) | Latencia (s/muestra) | Plataforma objetivo |
|---|---|---|---|---|
| 16-bit nativo | 15,95 | 18,63 | 0,1329 | Nubes de alto rendimiento / APIs |
| Carga cuantizada 4-bit | 16,66 | 14,42 | 0,1722 | Hardware de consumo / escritorio local |
| GGUF 4-bit (movil) | no disponible (llama.cpp) | ~3,24 GB (RAM) | no disponible | Movil / edge con recursos limitados |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para 16-bit: 18,63 GB de pico medido en L4; requiere GPU con al menos 24 GB para margen operativo (A100, H100, L40S, RTX 4090).
- VRAM para 4-bit: 14,42 GB de pico; cabe en RTX 4090 (24 GB) y en GPUs de 16 GB con margen ajustado.
- GGUF 4-bit: ~3,24 GB de RAM, apto para CPU, dispositivos móviles y equipos sin GPU dedicada.
- Despliegue: interfaz `FastDecisionModel` de Unsloth sobre transformers; variante GGUF para llama.cpp. Soporte de vLLM o TGI: no disponible en la información proporcionada.
- Latencia medida: 0,1329 s/muestra (16-bit) y 0,1722 s/muestra (4-bit) en NVIDIA L4. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen 3.5 4B Typed Decisions (16-bit) | 4,66 B | no disponible | Cabeza de decisión/Clasificación | LGPL-3.0 | Hugging Face (16-bit, 4-bit, GGUF) |
| Qwen3.5-4B (base) | ~4 B | no disponible | Generación autorregresiva | no disponible | Hugging Face |
| Clasificadores encoder tipo BERT/RoBERTa | 0,1–0,4 B | 512 tokens típico | Clasificación supervisada | Apache-2.0 / MIT habitual | Hugging Face |

La comparación directa con alternativas de la misma categoría (modelos de decisión con cabeza dedicada) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés (`en`); el rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- La licencia LGPL-3.0 impone obligaciones de copyleft sobre la biblioteca modificada; conviene revisar su compatibilidad con el producto antes de uso comercial.
- El entrenamiento fue muy corto (60 pasos), por lo que la generalización a dominios alejados del dataset `typed-decisions` es incierta.
- Riesgo de alucinación o clasificación errónea en entradas ambiguas; las probabilidades calibradas ayudan a fijar umbrales, pero no eliminan el error (accuracy de test del 78,05 %).
- La longitud de contexto efectiva no está documentada; el ejemplo de uso fija 2048 tokens, lo que limita textos largos.
- El pipeline declarado es `text-classification`, pero los tags incluyen `image-text-to-text`; las capacidades multimodales no están verificadas en la model card.
- El modelo no está pensado para generación de texto libre; su uso fuera de tareas de clasificación o decisión no está soportado.

## Enlaces

- Modelo en Hugging Face (16-bit): https://huggingface.co/benndevx/qwen-3.5-4b-td-16bit
- Variante 4-bit fusionada: https://huggingface.co/benndevx/qwen-3.5-4b-td-4bit
- Variante GGUF: https://huggingface.co/benndevx/qwen-3.5-4b-td-gguf
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- Librería Unsloth: https://github.com/unslothai/unsloth
- Dataset de entrenamiento (`LocalLLaMA/typed-decisions`): https://huggingface.co/datasets/LocalLLaMA/typed-decisions
