# bradharrison/Qwen3.8-Flash-Next-W4A8-INT4-PLE

## Resumen

Qwen3.8-Flash-Next W4A8-INT4-PLE es una cuantización GPTQ de 4 bits del modelo multimodal Qwen3.8-Flash-Next, desarrollado originalmente por el equipo Qwen de Alibaba. La publicación corre a cargo del usuario independiente bradharrison y no constituye una release oficial. El modelo base emplea la arquitectura `qwen4_exp` y procesa entradas de imagen y texto para generar texto, con un total de 128.799.735.699 parámetros según los safetensors del repositorio.

La particularidad de esta versión es la externalización de la tabla de embeddings PLE (n-gram) a un sidecar int4 independiente de aproximadamente 30 GB, lo que reduce el payload principal a unos 75 GB repartidos en 19 shards. La cuantización aplica W4A8 (pesos de 4 bits, activaciones int8) a las 74.028 capas lineales del modelo de lenguaje, mientras mantiene en bf16 el módulo MTP drafter, los embeddings de entrada, la cabeza de salida y la torre de visión.

Es relevante ahora por dos motivos: permite ejecutar un modelo multimodal de gran tamaño en hardware más modesto y demuestra un patrón de despliegue con offload de la tabla PLE a CPU. No obstante, el propio autor marca la publicación como "BAD QUANT" y desaconseja su uso en contextos largos, por lo que debe tratarse como material experimental y no como una alternativa lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_exp (transformer multimodal con modulo MTP drafter y tabla PLE externa) |
| Parametros totales | 128.799.735.699 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ W4A8: pesos 4 bits, activaciones int8, simetrica, group size 128, desc_act=false; sidecar PLE int4 group-16 RTN con escalas fp16 y zero-point fijo 8 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (heredada del modelo base) |
| Formato de pesos | safetensors (19 shards, ~75 GB) + sidecar PLE en 128 shards (~30 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next pertenece a la familia Qwen y combina un transformer de lenguaje con una torre de visión y un merger para entradas image-text-to-text. Incluye un módulo MTP (multi-token prediction) drafter, pensado para decodificación especulativa, y una tabla de embeddings n-gram PLE que en el checkpoint original ocupa 95,4 GiB en bf16.

Esta publicación no entrena el modelo: solo lo cuantiza. El proceso se realizó con gptqmodel 7.6.0 sobre un corpus de calibración personalizado, con cuantización true-sequential y activation-group-aware. Se convierten a W4A8 las 74.028 capas lineales del modelo de lenguaje, que representan el 83,8% de los bytes del payload, más un 2,6% de escalas fp16. Quedan en bf16 el MTP drafter (~5,2 GB), embed_tokens y lm_head (~2,5 GB, 248320x2560 cada uno), la torre de visión y el merger (~0,9 GB), las normas, los sesgos y las 9 proyecciones PLE pequeñas. La tabla PLE se elimina del checkpoint y se sirve como sidecar int4 con contrato de offload a CPU. El tokenizer, la plantilla de chat y las configuraciones se heredan sin cambios. No se dispone de información sobre el dataset de entrenamiento original ni sobre el corpus de calibración.

## Capacidades

- Generación de texto a partir de entradas de imagen y texto (pipeline image-text-to-text).
- Comprensión de imágenes mediante la torre de visión y el merger, conservados en bf16.
- Razonamiento y generación de lenguaje heredados del modelo base; no hay evaluación publicada de esta cuantización.
- Decodificación especulativa potencial gracias al módulo MTP drafter, que se mantiene en precisión completa para preservar la tasa de aceptación de borradores.
- Tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Experimentación con cuantización multimodal: sirve para estudiar cómo afecta W4A8 a un modelo de 128.800 millones de parámetros y comparar con el checkpoint bf16 en tareas cortas.
- Despliegue con offload de PLE en CPU: el sidecar int4 permite mantener la tabla n-gram fuera de la GPU, liberando memoria para el resto del modelo en entornos con VRAM limitada.
- Investigación sobre decodificación especulativa: el MTP drafter en bf16 permite medir la tasa de aceptación de borradores en un modelo cuantizado.
- Pruebas de pipelines image-text-to-text en local: útil para validar integraciones con transformers antes de pasar a un checkpoint estable.
- Evaluación de degradación por cuantización: comparar respuestas cortas frente al modelo original para caracterizar la pérdida de calidad.
- Docencia y prototipado: permite mostrar el funcionamiento interno de un modelo multimodal grande en un laboratorio con hardware de gama alta pero no de datacenter completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el payload principal ronda los 75 GB en 4 bits; con el sidecar PLE (~30 GB) alojado en CPU, la inferencia requiere del orden de 75-80 GB de VRAM para pesos y overhead, más memoria para el contexto y las activaciones int8.
- GPU recomendadas: H100 80 GB, A100 80 GB o configuraciones multi-GPU (2x A100 40 GB, 2x RTX 4090 24 GB con tensor parallelism).
- GPU de consumo: no cabe en una RTX 4090 individual por el tamaño del payload; requiere al menos dos unidades o el uso de offload adicional.
- Opciones de despliegue: transformers con gptqmodel; el autor indica que el soporte de serving está "Coming Soon", por lo que vLLM, TGI o llama.cpp no están confirmados para este checkpoint.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next W4A8-INT4-PLE (esta ficha) | 128.800 M | no disponible | GPTQ W4A8 + PLE int4 | qwen-community-1.0 | Hugging Face, 189 descargas |
| Qwen/Qwen3.8-Flash-Next (base) | 128.800 M | no disponible | bf16 | qwen-community-1.0 | Hugging Face, oficial |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de tamaño y tarea en la documentación proporcionada.

## Limitaciones y advertencias

- El autor marca explícitamente el checkpoint como "BAD QUANT" y advierte de no usarlo en contextos largos; la calidad en ventanas extensas está comprometida.
- Es una publicación no oficial de un usuario independiente; no cuenta con validación del equipo Qwen.
- No hay benchmarks publicados que cuantifiquen la pérdida de calidad frente al modelo bf16.
- El soporte de serving está pendiente ("Coming Soon"), lo que limita su uso en producción.
- La licencia qwen-community-1.0 puede imponer restricciones al uso comercial; conviene revisar el archivo LICENSE antes de desplegarlo.
- Riesgo de alucinación inherente al modelo base, potencialmente amplificado por la cuantización de 4 bits.
- La tabla PLE externalizada exige un worker de offload compatible con el contrato del sidecar (group-16, escalas fp16, zero-point 8, low-nibble-first); una implementación distinta puede producir resultados incorrectos.
- Idiomas soportados no documentados en esta publicación.
- Sesgos conocidos del modelo base no disponibles en la información proporcionada.

## Enlaces

- [Hugging Face: bradharrison/Qwen3.8-Flash-Next-W4A8-INT4-PLE](https://huggingface.co/bradharrison/Qwen3.8-Flash-Next-W4A8-INT4-PLE)
- [Modelo base: Qwen/Qwen3.8-Flash-Next](https://huggingface.co/Qwen/Qwen3.8-Flash-Next)
- [Sidecar PLE int4](https://huggingface.co/bradharrison/Qwen3.8-Flash-Next-W4A8-INT4-PLE/tree/main/ple-int4)
- [Licencia qwen-community-1.0](https://huggingface.co/bradharrison/Qwen3.8-Flash-Next-W4A8-INT4-PLE/blob/main/LICENSE)
