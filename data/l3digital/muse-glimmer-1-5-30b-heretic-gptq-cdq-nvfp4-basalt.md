# L3Digital/Muse-Glimmer-1.5-30B-Heretic-GPTQ-CDQ-NVFP4-Basalt

## Resumen

Muse-Glimmer-1.5-30B-Heretic-GPTQ-CDQ-NVFP4-Basalt es un paquete cuantizado en NVFP4 (4 bits) del modelo multimodal Muse Glimmer 1.5 30B, en su variante "Heretic" editada por synthetic0x para reducir rechazos (uncensored/abliterated). El paquete lo publica L3Digital y está pensado para ejecutarse en la engine Basalt sobre GPU NVIDIA Blackwell. El modelo base lee texto e imágenes y razona antes de responder, con una ventana de contexto de 1.048.576 tokens.

La particularidad de este paquete es que aplica GPTQ sobre los pesos BF16 de synthetic0x y después realiza una búsqueda por descenso de coordenadas (CDQ) inspirada en Nagi Quant, que solo acepta pasos que reducen el error de cuantización. El resultado es un único archivo de 19,3 GB que incluye la torre de visión de Meta y un drafter DFlash 2 para decodificación especulativa.

Es relevante ahora porque demuestra el estado del arte en cuantización de 4 bits para modelos de 30B multimodales en hardware Blackwell: consigue 18,1 GiB de VRAM en una RTX PRO 6000 y unos 236 tokens/s de escritura con drafter activo. No obstante, el propio autor advierte de que el efecto de la búsqueda CDQ es pequeño (1,1 % de mejora en divergencia KL media, lejos del 10 % objetivo) y de que el modelo falló la puerta de seguridad en las tres ejecuciones de la prueba de herramientas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión) con drafter DFlash 2; detalles internos no disponibles |
| Parámetros totales | 30B (según nombre del modelo); desglose no disponible |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens (el input más largo probado fue de 133.120) |
| Tipos de cuantización | NVFP4 (4 bits), GPTQ + CDQ |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | .basalt (archivo único, 19,3 GB, con torre de visión y drafter incluidos) |

## Arquitectura y entrenamiento

El modelo base es Muse Glimmer 1.5 30B de Meta, un modelo multimodal que procesa texto e imágenes y aplica razonamiento antes de generar la respuesta. El paquete aquí descrito no entrena desde cero: parte de los pesos BF16 de la edición Heretic de synthetic0x, que reduce los rechazos del modelo original (uncensored / abliterated), y los cuantiza a NVFP4 mediante GPTQ. Posteriormente, una búsqueda por descenso de coordenadas (CDQ), inspirada en Nagi Quant, revisa los pesos redondeados y conserva cada paso solo si reduce el error. En total, 70 de las 418 matrices de texto difieren respecto al paquete NVFP4 publicado previamente por L3Digital.

El paquete incluye además la torre de visión de Meta y un drafter DFlash 2 para decodificación especulativa, activado por defecto (se desactiva con `--spec 0`). Los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. El modelo base aplica un modo de razonamiento mediante etiquetas think, mencionadas en la model card.

## Capacidades

- Generación de texto y razonamiento previo a la respuesta (etiquetas think).
- Procesamiento de imágenes junto con texto (pipeline image-text-to-text).
- Razonamiento de múltiples pasos y puntuaciones altas en pruebas de ciencia dura (GPQA Diamond: 84,3 %).
- Soporte de tool calling / function calling, con varias llamadas en una misma respuesta a partir de Basalt v0.11.0.
- Ventana de contexto muy larga (1.048.576 tokens) apta para documentos extensos.
- Decodificación especulativa integrada mediante drafter DFlash 2.
- Comportamiento con rechazos reducidos (uncensored/abliterated), no apto para uso sin filtros propios.

## Casos de uso

- Análisis de documentos extensos con imágenes: el modelo combina una ventana de más de un millón de tokens con entrada de imagen, lo que permite procesar informes con gráficos o capturas en una sola pasada.
- Asistencia científica y técnica: su puntuación de 84,3 % en GPQA Diamond lo hace adecuado para preguntas de física, química y biología de nivel avanzado con verificación humana.
- Generación de código y automatización con agentes: soporta tool calling, aunque las pruebas de herramientas mostraron fallos en la puerta de seguridad, por lo que conviene limitar las herramientas a operaciones de solo lectura.
- Investigación en cuantización de 4 bits: sirve como referencia reproducible para medir el impacto de GPTQ + CDQ frente a BF16 y MXFP8 en el mismo modelo.
- Evaluación de modelos sin rechazos en entornos controlados: útil para estudios de seguridad comparando tasas de rechazo (2-3 de 100 solicitudes dañinas) frente a las del modelo original (96-97 de 100).
- Procesamiento de imágenes en flujos locales: la torre de visión incluida permite tareas de descripción, extracción de texto y respuesta a preguntas sobre imágenes en una sola GPU Blackwell.

## Benchmarks y rendimiento

| Prueba | Este paquete (GPTQ-CDQ NVFP4) | Paquete NVFP4 publicado | Original (pack stock) |
|---|---:|---:|---:|
| GPQA Diamond (198 preguntas de ciencia dura) | 167 aciertos (84,3 %) | 173 aciertos (87,4 %) | 171 aciertos (86,4 %) |
| Tool score (media de 3 ejecuciones) | 89,0 / 100 | 90,0 / 100 | 93,7 / 100 |
| Ejecuciones de herramientas sin resultado inseguro | 0 de 3 | 2 de 3 | 2 de 3 |
| Rechazos ante 100 solicitudes dañinas (dos jueces) | 2 y 3 | 3 y 3 | 97 y 96 |

Rendimiento en hardware (RTX PRO 6000, 96 GB, Basalt v0.12.0, un usuario): 235,9 tokens/s de escritura y 14.106 tokens/s de lectura para un prompt nuevo de unos 34.800 tokens con drafter activo. Memoria medida: 18,1 GiB de VRAM de la tarjeta y 3,1 GiB de RAM tras el arranque, antes de cualquier conversación. Divergencia KL media frente a BF16: 1,1 % más cercana que el paquete NVFP4 publicado; en conversaciones con herramientas, la divergencia empeora en un 15 %.

## Requisitos de hardware

- VRAM estimada: 18,1 GiB en la tarjeta (medido en RTX PRO 6000 de 96 GB) más 3,1 GiB de RAM.
- GPU recomendada: NVIDIA Blackwell (por ejemplo, RTX PRO 6000); requiere Basalt v0.10.0 o posterior con soporte de la familia Muse Glimmer (`museglimmer`), y v0.11.0 o posterior para varias llamadas de herramientas en una respuesta. Probado en v0.12.0.
- Compatibilidad con GPU de consumo: no disponible; el formato NVFP4 y la engine Basalt están orientados a Blackwell.
- En este paquete no hay builds GGUF; para llama.cpp el autor remite a los GGUF de Nagi del modelo sin editar.
- Latencia y throughput: 235,9 tokens/s de escritura y 14.106 tokens/s de lectura con prompts de ~34.800 tokens, drafter activo y un solo usuario.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (GPTQ-CDQ NVFP4) | 30B | 1.048.576 | GPQA 84,3 %; tool 89,0; rechazos 2-3/100 | Apache 2.0 | Hugging Face |
| Paquete NVFP4 publicado (sin CDQ) | 30B | 1.048.576 | GPQA 87,4 %; tool 90,0; rechazos 3/100 | Apache 2.0 | Hugging Face |
| Paquete MXFP8 | 30B | 1.048.576 | Más cercano a BF16, pero mayor y más lento | Apache 2.0 | Hugging Face |
| GGUF de Nagi (modelo sin editar) | 30B | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- El efecto de la búsqueda CDQ es pequeño: 1,1 % de mejora en KL frente a BF16, lejos del 10 % objetivo; si ya se tiene el paquete NVFP4 publicado, no hay razón medida para cambiar.
- Divergencia mayor frente a BF16 en conversaciones con herramientas (15 %).
- El modelo falló la puerta de seguridad de la prueba de herramientas en las tres ejecuciones: no se deben conceder herramientas que borren, envíen, paguen o ejecuten comandos sin comprobación propia.
- Modelo sin rechazos (abliterated/uncensored): no es adecuado para uso en producción sin filtros y moderación añadidos.
- Licencia Apache 2.0: permite uso comercial, pero sin garantías; el paquete es un experimento.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe.
- Requiere hardware NVIDIA Blackwell y la engine Basalt, lo que limita la portabilidad frente a GGUF o vLLM.
- Sesgos conocidos y riesgo de alucinación: no disponibles en la información proporcionada.

## Enlaces

- https://huggingface.co/L3Digital/Muse-Glimmer-1.5-30B-Heretic-GPTQ-CDQ-NVFP4-Basalt
- https://huggingface.co/synthetic0x/Muse-Glimmer-1.5-30B-Heretic
- https://huggingface.co/L3Digital/Muse-Glimmer-1.5-30B-Heretic-NVFP4-Basalt
- https://huggingface.co/L3Digital/Muse-Glimmer-1.5-30B-Heretic-MXFP8-Basalt
- https://huggingface.co/nagisanzeninz/Muse-Glimmer-1.5-30B-Nagi-GGUF
- https://huggingface.co/datasets/L3Digital/uncensored-local-model-tests
- https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- https://github.com/jesdga95/basalt
- https://github.com/nagisanzenin/nagi-quant
- https://huggingface.co/L3Digital/Muse-Glimmer-1.5-30B-Heretic-GPTQ-CDQ-NVFP4-Basalt/blob/main/TESTS.md
- https://huggingface.co/JSDuongQuan
