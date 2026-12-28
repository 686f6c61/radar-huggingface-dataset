# maga0166/dari-1.5b-instruct

## Resumen

Dari 1.5B Instruct es un ajuste fino mediante LoRA de Qwen2.5-1.5B-Instruct publicado por el usuario maga0166 en Hugging Face. El modelo está orientado a generar respuestas breves en ruso imitando el estilo y el "carácter" de Dari, un personaje o asistente definido por el autor a partir de un corpus propio denominado "cuadernos de Dari" (FAQ, lecciones, investigaciones).

El repositorio se publicó el 28 de diciembre de 2026 con cero descargas y cero "likes", por lo que se trata de un experimento personal en fase temprana: la propia model card indica que es una primera versión cuya calidad mejorará a medida que se amplíe el corpus de entrenamiento. Es relevante únicamente como ejemplo de ajuste fino ligero (LoRA) sobre un modelo pequeño de 1.5B parámetros con licencia Apache 2.0 y con el adaptador publicado por separado, lo que facilita reproducir o continuar el entrenamiento.

La arquitectura subyacente es la de Qwen2.5 (transformer denso con atención completa y RoPE), aunque la model card no detalla hiperparámetros de entrenamiento, número de tokens utilizados ni composición exacta del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen2.5 (familia Qwen2) |
| Parametros totales | No disponible en la informacion proporcionada (el ID sugiere 1.5B, pero el recuento no esta verificado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en fp16; el adaptador LoRA no esta cuantizado) |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, fp16 fusionado) y adaptador LoRA en el directorio adapter/ |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer denso de la familia Qwen2 con atención causal estándar, y se ha ajustado mediante LoRA (Low-Rank Adaptation) sobre un corpus propio descrito en la model card como "cuadernos de Dari": preguntas frecuentes, lecciones, investigaciones y material de "carácter". El resultado se ha fusionado en un único archivo safetensors en fp16, mientras que el adaptador LoRA se conserva en el subdirectorio `adapter/`.

No se especifican en la documentación el número de tokens de entrenamiento, la composición exacta del dataset, la duración del ajuste, el rango y alpha del LoRA, la tasa de aprendizaje ni si hubo fases posteriores de alineación (RLHF/DPO). Tampoco se documenta ninguna innovación técnica adicional más allá del propio ajuste LoRA. La model card advierte explícitamente de que es un primer prototipo y que la calidad aumentará con la ampliación del corpus.

## Capacidades

- Generación de texto conversacional en ruso, con respuestas breves en el estilo definido como "Dari".
- Respuesta a preguntas frecuentes y contenido educativo o de investigación presente en el corpus de ajuste.
- Adopción de un "carácter" o persona conversacional específica, aprendida mediante LoRA.
- Compatibilidad con `text-generation-inference` y endpoints de Hugging Face (etiquetas `text-generation-inference` y `endpoints_compatible`).
- Uso como modelo base para continuar el ajuste: el adaptador LoRA publicado permite reanudar o modificar el entrenamiento.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento en la información disponible.
- Capacidades multilingües: solo ruso declarado; el comportamiento en otros idiomas no está documentado.

## Casos de uso

- Prototipo de asistente conversacional en ruso: integrar el modelo mediante `transformers` o TGI para generar respuestas breves con una persona conversacional definida, aprovechando la finalidad concreta del ajuste.
- Sistema de FAQ automatizado en ruso: el corpus de ajuste incluye preguntas frecuentes, por lo que el modelo es adecuado para responder consultas recurrentes de un dominio acotado.
- Chatbot de personaje o rol en aplicaciones de entretenimiento: el ajuste explícito sobre el "carácter de Dari" lo hace utilizable en escenarios donde se busca una voz consistente y no un asistente genérico.
- Tutor de apoyo o contenido educativo elemental: la model card menciona "lecciones" e "investigaciones" en el corpus, lo que encaja con un tutor de dominio limitado y alcance reducido.
- Prueba de concepto de fine-tuning LoRA: usar el repositorio como plantilla para ajustar Qwen2.5-1.5B-Instruct con un corpus propio, reutilizando la estructura `model.safetensors` + `adapter/`.
- Evaluación educativa de modelos pequeños: emplearlo en entornos con recursos limitados (una sola GPU de gama media o incluso CPU con cuantización externa) para experimentar con ajustes de bajo coste.
- Generación de respuestas breves en pipelines de mensajería: el estilo corto y en ruso encaja con bots de chat que priorizan mensajes concisos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 3.2 GB (pesos fp16 fusionados y adaptador); una cuantización a 8 bits o 4 bits reduciría sustancialmente el requisito, pero no se publican conversiones GGUF ni mediciones.
- GPU recomendadas: no especificadas por el autor. Para un modelo de la familia de 1.5B parámetros en fp16, una GPU con 8-16 GB de VRAM sería, en principio, suficiente, pero no hay datos del autor que lo confirmen.
- ¿Cabe en GPU de consumo? No confirmado en la documentación. Por tamaño del repositorio (3.2 GB) sería plausible en tarjetas de consumo con 8 GB o más, aunque no hay datos de ejecución publicados.
- Opciones de despliegue: `transformers` (librería declarada), `text-generation-inference` (etiqueta presente) y endpoints de Hugging Face (`endpoints_compatible`). No se documentan soporte de llama.cpp, Ollama ni TGI fuera de la etiqueta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| maga0166/dari-1.5b-instruct | No verificado (ID sugiere 1.5B) | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen2.5-1.5B-Instruct (modelo base) | 1.5B (según el ID del modelo base) | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 (según la etiqueta del repositorio) | Hugging Face, ampliamente utilizado |
| Otros ajustes LoRA de Qwen2.5-1.5B | Variable | No disponible | No disponible | Depende del autor | Repositorios comunitarios en Hugging Face |

La comparación cuantitativa no es posible con la información disponible: el modelo base es el mismo sobre el que se construye este ajuste, y no hay cifras de rendimiento para ninguno de los dos en el material proporcionado.

## Limitaciones y advertencias

- Es una primera versión declarada como prototipo por el autor; la calidad se describe como "en crecimiento" con el corpus.
- No se han publicado benchmarks, métricas de evaluación ni comparación con el modelo base, por lo que no hay evidencia objetiva de rendimiento.
- Idioma limitado al ruso: no se documenta comportamiento en castellano u otros idiomas; el ajuste LoRA sobre un corpus ruso puede degradar capacidades multilingües del modelo base.
- Riesgo de alucinación inherente a un modelo de 1.5B parámetros ajustado con un corpus reducido y no documentado.
- Posibles sesgos derivados del corpus "cuadernos de Dari", cuya composición y procedencia no se especifican.
- El recuento de parámetros no está verificado y la longitud de contexto no se documenta; no deben asumirse valores del modelo base sin comprobación.
- Licencia Apache 2.0 declarada, compatible con uso comercial, pero conviene revisar las condiciones del modelo base Qwen2.5-1.5B-Instruct antes de producción.
- Ausencia total de tracción (0 descargas, 0 likes) y de mantenimiento posterior a la publicación: no hay garantías de soporte ni de futuras actualizaciones.
- No hay información sobre cuantizaciones listas para usar (GGUF, GPTQ, AWQ), lo que obliga a generarlas localmente si se precisa reducir VRAM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/maga0166/dari-1.5b-instruct
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- No se han encontrado en la información proporcionada papers, blogs, demos ni repositorios adicionales.
