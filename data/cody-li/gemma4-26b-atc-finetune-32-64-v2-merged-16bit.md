# cody-li/gemma4-26b-atc-finetune-32-64-v2-merged-16bit

## Resumen

`cody-li/gemma4-26b-atc-finetune-32-64-v2-merged-16bit` es un ajuste fino (fine-tuning) del modelo base `unsloth/gemma-4-26B-A4B-it`, una variante multimodal de la familia Gemma 4 con arquitectura de mezcla de expertos (MoE, segun la nomenclatura "A4B" del modelo base). El autor del ajuste es el usuario de Hugging Face cody-li (la model card atribuye el desarrollo a "xl-24"), y el entrenamiento se realizo con Unsloth y la libreria TRL de Hugging Face, segun la propia model card.

El modelo resuelve tareas de generacion de texto e imagen-a-texto (pipeline `image-text-to-text`), con un total de 25.805.936.206 parametros en los pesos completos y un repositorio de 51,6 GB en formato safetensors de 16 bits. Esta publicado bajo licencia Apache 2.0, lo que facilita su uso comercial, y esta etiquetado unicamente para ingles (`en`). Su relevancia es limitada por ahora: no tiene descargas ni likes registrados y la model card no documenta el dataset de ajuste ni los hiperparametros, por lo que debe tratarse como un checkpoint experimental mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE), segun el modelo base Gemma 4 26B-A4B |
| Parametros totales | 25.805.936.206 (25,8 mil millones) |
| Parametros activos | No disponible (la nomenclatura "A4B" sugiere aproximadamente 4 mil millones activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el checkpoint publicado esta en 16 bits) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base `unsloth/gemma-4-26B-A4B-it`, es decir, un transformer multimodal de tipo MoE con capacidad de procesar imagen y texto. El checkpoint publicado es el resultado de fusionar los adaptadores de un ajuste fino (merged 16-bit), lo que produce un modelo de pesos completos listo para inferencia con `transformers` y compatible con text-generation-inference.

El ajuste fino se realizo con Unsloth (que segun la model card acelera el entrenamiento 2x) y la libreria TRL de Hugging Face. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas del ajuste. El nombre del repositorio ("atc-finetune-32-64-v2") sugiere un ajuste orientado a un dominio concreto (posiblemente control de trafico aereo, ATC) con configuracion de LoRA 32/64 en su segunda version, pero esta interpretacion no esta confirmada en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), heredado del modelo base multimodal.
- Razonamiento y generacion de codigo: no disponible de forma explicita en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (modo thinking, audio, etc.): no disponible.

## Casos de uso

- Asistente conversacional en ingles para dominios verticales: el ajuste puede emplearse en dialogos multi-turno especializados si el dataset de ajuste cubre ese dominio, aunque la falta de documentacion obliga a validar el comportamiento antes de desplegarlo.
- Analisis de imagenes con descripcion textual: al heredar el pipeline `image-text-to-text` del modelo base, puede utilizarse para generar descripciones o responder preguntas sobre imagenes en ingles.
- Prototipado de aplicaciones multimodales: el formato safetensors y la compatibilidad con `transformers` permiten integrarlo rapidamente en pipelines de investigacion para comparar con el modelo base.
- Evaluacion de ajustes finos con Unsloth: el checkpoint sirve como referencia para reproducir o comparar el proceso de ajuste con LoRA y TRL en modelos Gemma 4.
- Investigacion academica sobre MoE multimodales: con 25,8 mil millones de parametros totales y licencia Apache 2.0, es util para experimentos de evaluacion de arquitecturas MoE en entornos controlados.
- Despliegue en endpoints compatibles: la etiqueta `endpoints_compatible` indica que puede servirse en infraestructuras de Hugging Face o TGI, aunque su uso en produccion requiere primero benchmarks propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en 16 bits ocupa aproximadamente 51,6 GB, por lo que requiere al menos 2 GPUs de 40-48 GB o una GPU de 80 GB para cargarlo completo en precision nativa.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU (2x A6000 48 GB, 2x L40S 48 GB).
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en 16 bits; seria necesario cuantizar a 8 bits o 4 bits, reduciendo el peso a aproximadamente 26 GB o 13 GB respectivamente, lo que aun asi exige cuantizacion adicional para caber en 24 GB.
- Opciones de despliegue: `transformers`, text-generation-inference (TGI, segun las etiquetas), y potencialmente vLLM o llama.cpp si se generan conversiones GGUF (no confirmado).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cody-li/gemma4-26b-atc-finetune-32-64-v2-merged-16bit | 25,8 B totales (MoE) | No disponible | Apache 2.0 | Hugging Face, 0 descargas |
| unsloth/gemma-4-26B-A4B-it (modelo base) | 25,8 B totales (MoE) | No disponible | Apache 2.0 (segun el checkpoint) | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

La unica comparacion directa posible es con el modelo base `unsloth/gemma-4-26B-A4B-it`, del que hereda arquitectura, tamano y licencia; la diferencia es el ajuste fino especifico y la fusion a 16 bits. No se dispone de informacion sobre otros modelos comparables en la misma franja de tamano y modalidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un ajuste sobre Gemma 4, hereda los sesgos del modelo base, no evaluados en la informacion disponible.
- Riesgo de alucinacion: no evaluado; la ausencia de benchmarks impide estimar su fiabilidad.
- Limitaciones de contexto e idioma: solo ingles segun los metadatos; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Gemma 4 de Google, ya que la licencia del checkpoint no anula necesariamente las obligaciones del modelo original.
- Caveats para produccion: no hay descargas ni likes, la model card no documenta dataset ni hiperparametros, y el autor figura de forma ambigua ("cody-li" en el Hub, "xl-24" en la card). Debe considerarse un checkpoint experimental sin validacion publicada.
- El nombre del repositorio sugiere un dominio muy especifico (posiblemente ATC), por lo que su rendimiento fuera de ese dominio es incierto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cody-li/gemma4-26b-atc-finetune-32-64-v2-merged-16bit
- Modelo base: https://huggingface.co/unsloth/gemma-4-26B-A4B-it
- Unsloth (repositorio): https://github.com/unslothai/unsloth
