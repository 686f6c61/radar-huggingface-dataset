# lyraaaa/Inkling-2-Mini-Base-Q3_K_M-GGUF

## Resumen

Inkling 2 Mini Base Q3_K_M es una cuantización GGUF del modelo base multimodal Inkling 2 Mini Base, desarrollado por Thinking Machines Lab. El modelo original es un transformer de arquitectura MoE (mezcla de expertos) de aproximadamente 26.070 millones de parámetros totales, orientado a generación de texto y comprensión de imágenes (pipeline image-text-to-text). Esta versión concreta, publicada por el usuario lyraaaa, aplica la cuantización Q3_K_M mediante llama.cpp sobre el checkpoint original, reduciendo el peso a unos 14,4 GB de repositorio.

Se trata de un modelo base preentrenado, no ajustado para instrucciones ni conversación: no incluye plantilla de chat y continúa texto directamente. Esto lo hace adecuado para fine-tuning posterior, experimentación e investigación más que para uso directo en producción conversacional. La relevancia de esta ficha radica en que permite ejecutar un MoE multimodal de 26B en hardware de consumo gracias a la cuantización de 3 bits, a costa de una pérdida de precisión frente al checkpoint original.

La licencia Apache 2.0 facilita el uso comercial, aunque el autor remite a una política de uso aceptable del modelo original. La información pública disponible es limitada: no se detallan idiomas soportados, composición del dataset ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), multimodal texto-imagen |
| Parametros totales | 26.070.385.152 (~26,07 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de la model card usa -c 2048) |
| Tipos de cuantizacion | Q3_K_M (esta version); el checkpoint original usa NVFP4 y MXFP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto) + mmproj BF16 (proyector de vision) |

## Arquitectura y entrenamiento

El modelo original es un transformer con arquitectura de mezcla de expertos (MoE) y capacidad multimodal, ya que procesa tanto texto como imágenes. Los pesos originales se distribuyen en una mezcla de formatos NVFP4 y MXFP8, lo que sugiere un entrenamiento orientado a eficiencia en memoria. Para generar esta cuantización, el autor desempaquetó dichos pesos a BF16 y aplicó `llama-quantize` con el esquema Q3_K_M usando llama.cpp en el commit 2ce91a9. El proyector de visión (mmproj) se mantiene en BF16 y proviene del mismo checkpoint base.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de la propia arquitectura MoE multimodal. La model card menciona soporte para `inkling2_loop` en llama.cpp, un detalle de implementación asociado al modelo pero sin más contexto público.

## Capacidades

- Generación y continuación de texto (modelo base, sin plantilla de chat).
- Comprensión de imágenes mediante el proyector de visión BF16 (entrada image-text-to-text).
- Arquitectura MoE, lo que implica activación parcial de expertos por token (número de activos no disponible).
- No incluye ajuste de instrucciones ni formato conversacional: requiere prompting de completado.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en esta versión base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponibles.

## Casos de uso

- Investigación sobre modelos MoE multimodales: permite estudiar el comportamiento de un MoE de 26B con entrada de imagen en hardware limitado, comparando la versión Q3_K_M con el checkpoint original.
- Fine-tuning y ajuste de instrucciones: al ser un modelo base, sirve como punto de partida para SFT o DPO orientados a tareas concretas, aprovechando la licencia Apache 2.0.
- Experimentación con cuantización: útil para medir la degradación de calidad entre Q3_K_M y los formatos originales NVFP4/MXFP8 en tareas de continuación de texto.
- Prototipado de pipelines texto-imagen: combinando el GGUF de texto con el mmproj BF16 en llama.cpp o LM Studio para validar flujos de captioning o VQA antes de invertir en infraestructura mayor.
- Educacion y demos locales: ejecutable en equipos con GPU de consumo gracias a sus ~14,4 GB, ideal para talleres y entornos de aprendizaje.
- Evaluación comparativa de cuantizaciones: sirve como referencia para estudiar el equilibrio entre tamaño, velocidad y fidelidad en esquemas de 3 bits sobre arquitecturas MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en torno a 14-16 GB para el GGUF Q3_K_M de texto; el proyector de visión BF16 añade una cantidad adicional no especificada.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 o H100 para mayor throughput; GPUs de 16 GB pueden ajustar con contexto reducido.
- Cabe en GPU de consumo: sí, en modelos con 16 GB o más de VRAM, especialmente con contexto moderado (el ejemplo usa 2048 tokens).
- Opciones de despliegue: llama.cpp (requiere build con soporte `inkling2_loop`), LM Studio en modo completado de texto sin plantilla de chat.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la información proporcionada. La comparación se limita a aspectos estructurales:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Inkling 2 Mini Base Q3_K_M | ~26,07 B (MoE) | no disponible | Apache 2.0 | GGUF + mmproj |
| Inkling 2 Mini Base (original) | ~26,07 B (MoE) | no disponible | Apache 2.0 | NVFP4 / MXFP8 |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo base sin ajuste de instrucciones: no responde a preguntas ni sigue instrucciones de forma fiable; solo continúa texto.
- Sin plantilla de chat: debe usarse en modo completado crudo (por ejemplo, `--no-conversation` en llama.cpp).
- Cuantización Q3_K_M: pérdida de precisión respecto al checkpoint original, con posible degradación en tareas sensibles a matices.
- Riesgo de alucinación inherente a los modelos de lenguaje; mayor en un modelo base sin alineamiento.
- Idiomas soportados no documentados; el rendimiento fuera del inglés es incierto.
- Longitud de contexto no especificada; el ejemplo de la model card limita a 2048 tokens, por lo que no debe asumirse una ventana mayor sin verificación.
- Requiere una build de llama.cpp con soporte `inkling2_loop`; versiones sin ese soporte pueden no cargar el modelo correctamente.
- El proyector de visión debe mantenerse junto al GGUF de texto para entrada de imágenes.
- Licencia Apache 2.0 permite uso comercial, pero el autor remite a la política de uso aceptable de Thinking Machines Lab, que puede imponer restricciones adicionales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni garantías de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lyraaaa/Inkling-2-Mini-Base-Q3_K_M-GGUF
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Checkpoint original (revision concreta): https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base/tree/b733a3f3232b24bf3f8015d80ca16705d972d40a
- llama.cpp (commit usado): https://github.com/ggml-org/llama.cpp/tree/2ce91a907516f72be176f3bd9eb39a578b033060
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
