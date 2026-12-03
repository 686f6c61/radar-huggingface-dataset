# asajasa/qwen3-0.6b-deepseek-r1-distill-gguf

## Resumen

Este repositorio contiene una conversión a GGUF del modelo Qwen3-0.6B destilado con trazas de razonamiento de DeepSeek-R1, elaborado por Sebastian Raschka dentro de su proyecto educativo reasoning-from-scratch. El autor de la conversión es el usuario asajasa, que publica el checkpoint del capítulo 8 (epoch 3, step 20046) cuantizado en formato q8_0 mediante llama.cpp. No se trata de un modelo original de Qwen ni de DeepSeek, sino de una destilación didáctica de un transformer denso de 0,75 mil millones de parámetros sobre el que se ha aplicado un proceso de distillation para imitar cadenas de razonamiento largas.

El interés práctico reside en su tamaño reducido (un único fichero GGUF de unos 804 MB) y en que puede ejecutarse en dispositivos de bajos recursos, incluidos teléfonos y placas embebidas como Jetson Orin, donde el autor reporta unos 55 tokens por segundo. Frente al modelo base, la destilación eleva la precisión en MATH-500 del 15,2 % al 33,6 %, lo que lo convierte en una pieza útil para experimentar con modelos de razonamiento en entornos sin GPU de gama alta.

La ficha describe un artefacto muy pequeño y de nicho, con información pública limitada: la model card es breve y no detalla composición del dataset, número de tokens de entrenamiento ni resultados en otros benchmarks. Todo dato no confirmado se marca explícitamente como no disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), destilado con trazas de razonamiento estilo DeepSeek-R1 |
| Parámetros totales | 751.632.384 |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (único fichero publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (qwen3-0.6b-deepseek-r1-distill-q8_0.gguf, ~804 MB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3 con 751.632.384 parámetros, destilado a partir de los checkpoints del capítulo 8 del proyecto reasoning-from-scratch de Sebastian Raschka (repositorio rasbt/qwen3-from-scratch-distill-checkpoints, epoch 3, step 20046). El proceso de destilación transfiere al modelo pequeño el comportamiento de generación de cadenas de razonamiento de DeepSeek-R1, de modo que el modelo produce trazas de pensamiento antes de la respuesta final. La model card no especifica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

La conversión a GGUF se realizó con llama.cpp en cuantización q8_0, con plantilla de chat ChatML embebida y token de parada `<|endoftext|>` (ID 151643). No se documentan innovaciones arquitectónicas adicionales (atención lineal, decodificación especulativa ni mezcla de expertos); se trata de una destilación sobre una arquitectura estándar.

## Capacidades

- Generación de texto conversacional con plantilla ChatML.
- Razonamiento paso a paso mediante cadenas de pensamiento destiladas de DeepSeek-R1 (etiquetas think).
- Resolución de problemas matemáticos: la model card reporta 33,6 % en MATH-500 con el conjunto completo.
- Ejecución local en CPU y GPU de bajos recursos mediante llama.cpp.
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue como servicio.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni capacidades multilingües específicas.

## Casos de uso

- Experimentación educativa con modelos de razonamiento: sirve para estudiar cómo se comporta una cadena de pensamiento destilada en un modelo de menos de mil millones de parámetros, sin necesidad de hardware dedicado.
- Inferencia en dispositivos embebidos: con ~55 tok/s en Jetson Orin GPU y un fichero de 804 MB, encaja en prototipos de robótica o domótica que necesiten razonamiento local sin conexión.
- Aplicaciones móviles offline: el tamaño reducido permite integrarlo en apps de Android o iOS mediante llama.cpp, útil para asistentes sin conectividad.
- Pruebas de concepto de asistentes conversacionales: la plantilla ChatML y el token de parada definido facilitan montar un chatbot básico con llama.cpp o servidores compatibles.
- Evaluación comparativa de destilaciones: útil como línea base para medir la brecha entre un modelo pequeño destilado y modelos mayores en tareas de matemáticas y razonamiento.
- Filtrado y clasificación de texto en local: tareas de extracción o etiquetado donde el coste de una API en la nube no está justificado y el volumen es moderado.
- Docencia y talleres: permite reproducir el pipeline completo de Raschka (entrenamiento, destilación, cuantización) en un portátil.

## Benchmarks y rendimiento

| Benchmark | Modelo base | Esta destilación |
|---|---|---|
| MATH-500 (conjunto completo) | 15,2 % | 33,6 % |
| MATH-500 (subconjunto de 50 problemas, GPU) | no disponible | 34,0 % |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible. El rendimiento de inferencia reportado es de aproximadamente 55 tokens por segundo en Jetson Orin GPU.

## Requisitos de hardware

- VRAM estimada: en torno a 1 GB para el fichero Q8_0 de 804 MB más overhead de contexto; con contextos largos puede acercarse a 1,5-2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor lo ha verificado en Jetson Orin.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, GTX 1650, etc.) e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con endpoints; no se documenta soporte para vLLM ni TGI.
- Latencia y throughput: ~55 tok/s en Jetson Orin GPU según el autor; en CPU el rendimiento será menor y no está cuantificado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 | Licencia | Formato |
|---|---|---|---|---|---|
| asajasa/qwen3-0.6b-deepseek-r1-distill-gguf | 751 M | no disponible | 33,6 % | Apache-2.0 | GGUF Q8_0 |
| Qwen3-0.6B (original) | ~600 M | no disponible | no disponible | Apache-2.0 | safetensors, GGUF |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5 B | no disponible | no disponible | MIT | safetensors, GGUF |

La comparación con el Qwen3-0.6B original y con DeepSeek-R1-Distill-Qwen-1.5B es orientativa: no se dispone de resultados de benchmarks de esos modelos en la información proporcionada, por lo que las celdas correspondientes se dejan como no disponibles. La ventaja principal de este artefacto es su tamaño (804 MB) y su licencia permisiva; la desventaja, la falta de documentación sobre contexto e idiomas.

## Limitaciones y advertencias

- Modelo de nicho y didáctico: procede de un proyecto educativo, no de un lanzamiento oficial de Qwen o DeepSeek, por lo que su robustez en producción no está validada.
- Riesgo elevado de alucinación: con 751 M de parámetros, la fidelidad factual es limitada y las cadenas de razonamiento pueden contener pasos incorrectos que conduzcan a respuestas erróneas.
- Contexto e idiomas no documentados: se desconoce la ventana de contexto efectiva y el soporte multilingüe; la model card solo menciona ChatML y el token de parada.
- Solo se publica cuantización Q8_0: no hay versiones Q4_K_M ni Q5_K_M, lo que limita el ajuste fino entre calidad y tamaño.
- Sin soporte documentado de tool calling ni agentes: no debe asumirse compatibilidad con pipelines de function calling.
- Licencia Apache-2.0: permite uso comercial, pero el usuario debe verificar las obligaciones de atribución y las condiciones del modelo base rasbt/qwen3-from-scratch-distill-checkpoints.
- Fecha de creación futura en los metadatos (2026-11-30): conviene tratar las fechas con cautela y verificar la procedencia del artefacto antes de desplegarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/asajasa/qwen3-0.6b-deepseek-r1-distill-gguf
- Modelo base (checkpoints): https://huggingface.co/rasbt/qwen3-from-scratch-distill-checkpoints
- Proyecto reasoning-from-scratch: https://github.com/rasbt/reasoning-from-scratch
- llama.cpp: https://github.com/ggml-org/llama.cpp
