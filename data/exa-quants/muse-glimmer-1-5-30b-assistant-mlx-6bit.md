# exa-quants/Muse-Glimmer-1.5-30B-assistant-MLX-6bit

## Resumen

Muse-Glimmer-1.5-30B-assistant-MLX-6bit es una cuantización en 6 bits del drafter DFlash 2 de Meta Superintelligence Labs para el modelo Muse Glimmer 1.5 30B, publicada por el usuario exa-quants en formato MLX. No es un modelo generativo autónomo: es un modelo auxiliar de decodificación especulativa que propone bloques de hasta 16 tokens (un ancla más 15 propuestas) que el modelo objetivo verifica en una sola pasada, de modo que la salida final es idéntica a la del modelo grande pero generada en menos tiempo.

El drafter original tiene 5 capas de ventana deslizante con 2,8B de parámetros, lee las capas 1, 13, 25, 37 y 49 del modelo objetivo y reutiliza sus embeddings, cabeza de salida y tokenizador. Esta versión aplica cuantización afín de 6 bits con grupo de 64 a las 47 capas lineales, reduciendo el checkpoint de 5,54 GB en BF16 a 2,38 GB, mientras mantiene en BF16 los codebooks del selector de candidatos y las normas.

Es relevante para desarrolladores que ejecutan Muse Glimmer 1.5 30B en Apple Silicon con oMLX 0.8.6 o superior y quieren acelerar la inferencia sin cambiar las respuestas. La precisión del drafter solo afecta a la tasa de aceptación de las propuestas, nunca al contenido de la salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con 5 capas de ventana deslizante (drafter DFlash 2 con selector de candidatos) |
| Parametros totales | 2,8B (drafter original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Afín 6-bit, group size 64 (47 capas lineales); BF16 para codebooks del selector, normas y kernels base de convolución |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de meta-models/Muse-Glimmer-1.5-30B-assistant) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es un drafter de bloques DFlash 2: cinco capas de atención de ventana deslizante que leen representaciones intermedias de las capas 1, 13, 25, 37 y 49 del modelo objetivo Muse Glimmer 1.5 30B y proponen bloques de 16 tokens (un ancla más 15 propuestas). Un selector de candidatos, implementado con dos codebooks de 202.048 × 256 en BF16, elige una ruta coherente entre los candidatos principales. El drafter toma prestados del modelo objetivo los embeddings, la cabeza de salida y el tokenizador, por lo que no los incluye en el checkpoint.

La cuantización se aplica a las 47 capas lineales (fc, proyecciones q/k/v/o de atención, gate/up/down del MLP, proyecciones del kernel de convolución y proyección del selector) con cuantización afín de 6 bits y grupo de 64. El error relativo máximo de los pesos cuantizados es del 2,7% y todos los tensores BF16 son idénticos byte a byte a los de Meta. El drafter se entrenó sobre el modelo original Muse Glimmer 1.5; no se dispone de datos sobre el número de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Decodificación especulativa de bloques de hasta 16 tokens (ancla más 15 propuestas) para acelerar la generación del modelo objetivo.
- Verificación en una sola pasada por parte del modelo objetivo, que conserva únicamente las propuestas aceptadas.
- Selección de ruta coherente mediante selector de candidatos con codebooks BF16.
- Integración con oMLX 0.8.6 o superior mediante el ajuste DFlash (no es una cabeza MTP).
- Compatibilidad con cualquier cuantización del modelo objetivo Muse Glimmer 1.5 30B.
- No genera texto de forma autónoma, no soporta tool calling ni agentes por sí mismo, y no tiene capacidades multimodales propias.

## Casos de uso

- Aceleración de respuestas largas de código en oMLX: cargar una cuantización de Muse Glimmer 1.5 30B, activar DFlash con esta carpeta como draft model y obtener respuestas de código palabra por palabra idénticas a las del modelo solo, en menos tiempo.
- Asistentes locales en Apple Silicon: desplegar el modelo objetivo en un Mac con memoria unificada y usar el drafter de 2,38 GB para reducir la latencia percibida en conversaciones interactivas.
- Generación de documentación técnica: en tareas de salida extensa y predecible, la tasa de aceptación del drafter suele ser alta, lo que reduce el tiempo total de generación sin alterar el contenido.
- Pipelines de evaluación comparativa: medir el impacto de la decodificación especulativa frente a la generación estándar manteniendo constante la salida del modelo objetivo.
- Servicios de inferencia con requisitos de reproducibilidad: al no cambiar la salida del modelo objetivo, el drafter permite acelerar sin invalidar comparaciones previas de resultados.
- Ajuste de cuantización del drafter: comparar esta versión de 6 bits con las variantes de 8 y 4 bits del mismo autor para equilibrar tamaño en disco y tasa de aceptación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 2,38 GB para el checkpoint del drafter en 6 bits (5,54 GB en BF16 original), más la memoria del modelo objetivo Muse Glimmer 1.5 30B.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente para el modelo objetivo; el formato MLX está orientado a chips Apple. No se especifican GPU NVIDIA.
- Cabe en consumer GPU: no disponible para GPU dedicadas; en Apple Silicon depende del modelo objetivo, no del drafter.
- Opciones de despliegue: oMLX 0.8.6 o superior con el ajuste DFlash activado y la cuantización del drafter desactivada (el checkpoint ya está cuantizado).
- Latencia y throughput: no disponibles; el autor indica aceleración cualitativa sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-assistant-MLX-6bit (este) | 2,8B (drafter) | no disponible | no disponible | Apache 2.0 | Hugging Face, formato MLX |
| Muse-Glimmer-1.5-30B-assistant-MLX-8bit | 2,8B (drafter) | no disponible | no disponible | Apache 2.0 | Hugging Face, formato MLX |
| Muse-Glimmer-1.5-30B-assistant-MLX-4bit | 2,8B (drafter) | no disponible | no disponible | Apache 2.0 | Hugging Face, formato MLX |
| meta-models/Muse-Glimmer-1.5-30B-assistant (BF16) | 2,8B (drafter) | no disponible | no disponible | Apache 2.0 | Hugging Face, BF16 |

Las variantes de 8 y 4 bits son del mismo autor y se diferencian únicamente en la precisión de cuantización de las capas lineales. El drafter original de Meta en BF16 es la referencia sin pérdida de precisión.

## Limitaciones y advertencias

- No es un modelo generativo autónomo: requiere el modelo objetivo Muse Glimmer 1.5 30B y oMLX 0.8.6 o superior.
- Es un drafter DFlash 2, no una cabeza MTP; debe configurarse en el ajuste DFlash de oMLX.
- Entrenado sobre Muse Glimmer 1.5 original: con fine-tunes del modelo objetivo la tasa de aceptación puede ser menor.
- No es compatible con Muse Glimmer 1.0, que tiene su propio drafter.
- La cuantización a 6 bits puede reducir la tasa de aceptación frente al drafter BF16, aunque nunca altera la salida final.
- La licencia Apache 2.0 incluye la política de uso de Meta; Muse Glimmer no está destinado a personas menores de 18 años.
- No se dispone de información sobre sesgos, riesgo de alucinación ni idiomas soportados del drafter, ya que su comportamiento depende del modelo objetivo.
- El recuento de parámetros no está verificado y el tamaño del repo (2,4 GB) no debe usarse para inferir requisitos de VRAM del modelo completo.

## Enlaces

- https://huggingface.co/exa-quants/Muse-Glimmer-1.5-30B-assistant-MLX-6bit
- https://huggingface.co/exa-quants/Muse-Glimmer-1.5-30B-assistant-MLX-8bit
- https://huggingface.co/exa-quants/Muse-Glimmer-1.5-30B-assistant-MLX-4bit
- https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- https://github.com/jundot/omlx
- https://inco.ai/blog/dflash2/
