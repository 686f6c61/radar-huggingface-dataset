# EngaMorphiX/ALPHACO

## Resumen

ALPHACO es un modelo de clasificación de texto publicado en Hugging Face por el usuario EngaMorphiX, con identificador `EngaMorphiX/ALPHACO`. La ficha lo etiqueta como un ajuste fino (finetune) sobre `Qwen/Qwen4-35B-A3B`, un modelo de arquitectura Mixture of Experts con 35.000 millones de parámetros totales y una fracción activa por token. La model card no aporta descripción funcional, datos de entrenamiento ni ejemplos de uso más allá de los metadatos YAML.

El repositorio declara el pipeline `text-classification`, el idioma inglés (`en`) y licencia MIT. Los metadatos de `base_model` listan tres referencias: `unsloth/DeepSeek-V4.1-Flash-1214-GGUF`, `moonshotai/Kimi-K3.1-Pro` y `Qwen/Qwen4-35B-A3B`, lo que resulta contradictorio con la etiqueta `base_model:finetune:Qwen/Qwen4-35B-A3B` de los tags; no se especifica qué papel cumple cada uno (destilación, mezcla de pesos o simple referencia).

La relevancia actual del modelo es limitada: registro con 0 descargas y 1 like en el momento de la consulta, publicado y actualizado el 31 de diciembre de 2026, y sin documentación técnica que permita reproducir su entrenamiento o evaluar su calidad. Para un desarrollador que necesite evaluarlo, la ficha sirve como inventario de lo que el repositorio declara y de lo que falta por verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (heredada de Qwen/Qwen4-35B-A3B); detalles concretos no disponibles |
| Parametros totales | 35.000 millones (según el nombre del modelo base Qwen4-35B-A3B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio base referenciado `unsloth/DeepSeek-V4.1-Flash-1214-GGUF` sugiere formato GGUF, pero no se confirma para ALPHACO) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a `Qwen/Qwen4-35B-A3B`, un transformer con capas de mezcla de expertos (MoE) de 35.000 millones de parámetros totales. Sin embargo, la model card no documenta la configuración exacta: número de capas, número de expertos, dimensión de las cabezas de atención, función de activación ni mecanismo de enrutamiento. Tampoco se indica si el ajuste preserva todas las capas MoE o si se han podado o congelado.

No hay información sobre el proceso de entrenamiento: no se especifica el número de tokens, la composición del dataset de ajuste, el uso de RLHF, DPO o GRPO, ni la técnica de ajuste (LoRA, QLoRA, ajuste completo). La presencia de `unsloth/DeepSeek-V4.1-Flash-1214-GGUF` entre los modelos base apunta a una posible destilación o fusión de pesos, pero es una inferencia no confirmada por el autor. No se declara ninguna innovación técnica propia: decodificación especulativa, atención lineal, thinking mode u otras.

## Capacidades

- Clasificación de texto en inglés como tarea declarada en el pipeline (`text-classification`).
- Generación de texto: no confirmada, aunque el modelo base es generativo; el ajuste a clasificación puede haber reorientado su comportamiento.
- Razonamiento, matemáticas y generación de código: no disponibles como capacidades verificadas.
- Tool calling y function calling: no disponibles.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Capacidades especiales (visión, audio, thinking mode): no disponibles.

## Casos de uso

- Filtrado de contenido en inglés: el pipeline declarado permite usar ALPHACO como clasificador binario o multiclase para moderar entradas de texto; es adecuado por su etiqueta `text-classification`, aunque la falta de clases documentadas obliga a inspeccionar la configuración del repositorio.
- Enrutamiento de consultas en un sistema RAG: clasificar la intención o el dominio de una consulta antes de decidir qué recuperador o herramienta invocar, aprovechando el modelo base MoE de 35B para mantener calidad en entradas cortas.
- Clasificación de tickets de soporte: asignar categorías a incidencias en inglés en un pipeline batch o en línea; el tamaño total demanda GPU dedicada, por lo que encaja mejor en procesamiento por lotes.
- Detección de spam o abuso en foros: puntuar mensajes con un clasificador ajustado, integrable mediante la API de inferencia de Hugging Face o un servidor propio con vLLM.
- Etiquetado de datasets para entrenamiento posterior: usar el modelo como anotador automático en inglés y revisar después una muestra para estimar la precisión, dado que no hay benchmarks publicados.
- Control de calidad en pipelines de datos: clasificar documentos por tema o idioma antes de indexarlos, con la limitación de que solo se declara inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 35.000 millones de parámetros totales, en FP16 se necesitan aproximadamente 70 GB de VRAM solo para los pesos; en cuantización de 8 bits, unos 35 GB; en 4 bits, unos 18-20 GB. Los parámetros activos no están documentados, por lo que no se puede afinar el cálculo de memoria para el enrutamiento MoE.
- GPU recomendadas: A100 80 GB o H100 80 GB para FP16; A100 40 GB o RTX 6000 Ada con cuantización de 8 bits; dos RTX 4090 de 24 GB en tensor paralelo para 8 bits.
- GPU de consumo: cabe en una RTX 4090 (24 GB) únicamente con cuantización de 4 bits, con margen ajustado para el contexto; en GPUs de 16 GB o menos no es viable sin cuantización agresiva y reducción de contexto.
- Opciones de despliegue: vLLM o TGI para servir en GPU; llama.cpp u Ollama solo si se dispone de una conversión a GGUF, que no está confirmada en el repositorio; la API de inferencia de Hugging Face es la vía más sencilla para pruebas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EngaMorphiX/ALPHACO | 35B totales (activos no disponibles) | No disponible | Sin benchmarks publicados | MIT | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| moonshotai/Kimi-K3.1-Pro (referenciado) | No disponible | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| unsloth/DeepSeek-V4.1-Flash-1214-GGUF (referenciado) | No disponible | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de clasificación de texto del mismo tamaño; los modelos de la tabla son los referenciados en la propia ficha y no se han verificado sus especificaciones.

## Limitaciones y advertencias

- Documentación mínima: la model card solo contiene metadatos YAML, sin descripción, ejemplos, clases de salida ni instrucciones de uso.
- Inconsistencia en los modelos base: los tags indican `Qwen/Qwen4-35B-A3B` como finetune, mientras que el YAML lista tres modelos base; el origen real de los pesos no está claro.
- Sesgos conocidos: no disponibles; no hay evaluación de sesgo ni de toxicidad.
- Riesgo de alucinación: no evaluado; al ser un ajuste de clasificación, el riesgo depende de cómo se invoque el modelo (logits frente a generación libre).
- Limitaciones de idioma: solo se declara inglés; el rendimiento en castellano u otros idiomas no está verificado.
- Licencia MIT: permite uso comercial y modificación, pero conviene revisar las licencias de los modelos base referenciados (`Qwen/Qwen4-35B-A3B`, `moonshotai/Kimi-K3.1-Pro`, `unsloth/DeepSeek-V4.1-Flash-1214-GGUF`), que pueden imponer condiciones adicionales no reflejadas en la MIT del ajuste.
- Advertencia para producción: con 0 descargas y sin benchmarks, el modelo no está validado por la comunidad; se recomienda evaluarlo en un conjunto propio antes de integrarlo.
- El identificador del modelo (`ALPHACO`) y el autor (`EngaMorphiX`) no aportan información verificable sobre el proceso de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/EngaMorphiX/ALPHACO
- Modelo base declarado: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base referenciado: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Modelo base referenciado: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
