# cody-li/gemma4-2b-atc-finetune-32-64-v4-merged-16bit

## Resumen

Este repositorio contiene un ajuste fino (finetune) del modelo Gemma 4 E2B en su variante instruct, publicado por el usuario cody-li (la model card atribuye el desarrollo a "xl-24") bajo licencia Apache 2.0. El modelo resultante se ha fusionado a 16 bits y se distribuye en formato safetensors, con un total de 5.123.178.051 parámetros según los metadatos del Hub. El pipeline declarado es image-text-to-text, por lo que el modelo es multimodal (entrada de imagen y texto) y genera texto.

El ajuste se ha realizado sobre `unsloth/gemma-4-E2B-it-unsloth-bnb-4bit`, una versión cuantizada en 4 bits del Gemma 4 E2B instruct preparada por Unsloth. Según la model card, el entrenamiento se aceleró 2x empleando Unsloth junto con la librería TRL de Hugging Face. El nombre del repositorio sugiere un finetune orientado a tareas ATC (control de tráfico aéreo), aunque esta finalidad no se documenta explícitamente en la model card.

La relevancia de este repositorio es limitada: se trata de un experimento comunitario con 2 descargas y 0 likes, sin documentación técnica detallada ni resultados de evaluación publicados. Es útil como ejemplo de flujo de trabajo de finetune con Unsloth sobre un modelo Gemma 4 multimodal cuantizado, pero no como referencia de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); arquitectura interna de Gemma 4 no disponible en la informacion proporcionada |
| Parametros totales | 5.123.178.051 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos distribuidos en 16 bits (merged-16bit); el modelo base de partida estaba cuantizado en 4 bits (bnb-4bit) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo deriva de Gemma 4 E2B instruct, un modelo multimodal de Google de la familia Gemma 4 que acepta imágenes y texto como entrada (pipeline image-text-to-text). El repositorio no documenta la arquitectura interna del modelo base (número de capas, atención, mecanismos de visión, etc.), por lo que esos detalles no están disponibles.

El proceso de ajuste consistió en un finetune supervisado sobre la versión `unsloth/gemma-4-E2B-it-unsloth-bnb-4bit`, realizada con Unsloth y TRL. La model card afirma que el entrenamiento fue 2x más rápido gracias a Unsloth, pero no se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tras el entrenamiento, los pesos se fusionaron (merged) y se exportaron a 16 bits, lo que explica que el repositorio ocupe 10,3 GB frente al tamaño del modelo base cuantizado. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto a partir de entradas de texto e imagen (image-text-to-text).
- Comprensión de imágenes combinada con instrucciones textuales, heredada del modelo base Gemma 4 E2B instruct.
- Conversación multi-turno (etiqueta conversational en el Hub).
- Razonamiento y generación de código: no confirmado explícitamente en la información disponible; se asume lo heredado del modelo base, pero no está documentado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del Hub.
- Modo de razonamiento explícito (thinking): no disponible en la información proporcionada.

## Casos de uso

- Experimentación con flujos de finetune multimodal: el repositorio sirve como referencia para reproducir un pipeline de ajuste con Unsloth y TRL sobre un Gemma 4 cuantizado en 4 bits, fusionando después a 16 bits.
- Prototipado de asistentes imagen-texto: al aceptar imágenes y texto, puede emplearse en demos de descripción de imágenes o respuesta a preguntas visuales, siempre que se valide su calidad tras el finetune.
- Evaluación de la técnica de merge a 16 bits: útil para comparar el comportamiento del modelo fusionado frente al modelo base cuantizado en 4 bits en tareas de generación de texto.
- Investigación sobre finetunes comunitarios de Gemma 4: permite estudiar cómo afecta un ajuste específico (posiblemente orientado a dominio ATC, según el nombre) al rendimiento general del modelo base.
- Integración en endpoints compatibles con text-generation-inference: el Hub marca el modelo como endpoints_compatible, por lo que puede desplegarse en infraestructura TGI para pruebas internas.
- Base para futuros ajustes de dominio: al estar en 16 bits y en safetensors, es un punto de partida más sencillo para nuevos finetunes que la versión bnb-4bit original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 5.123.178.051 parámetros en 16 bits, los pesos ocupan aproximadamente 10,2 GB; en la práctica se recomienda al menos 12-16 GB de VRAM para inferencia con overhead de activaciones y KV cache.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para inferencia cómoda en 16 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y potencialmente en GPUs de 16 GB con cuantización adicional a 8 o 4 bits (no distribuida en este repositorio).
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta endpoints_compatible); compatibilidad con vLLM, llama.cpp u Ollama no está confirmada en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cody-li/gemma4-2b-atc-finetune-32-64-v4-merged-16bit | 5.123.178.051 | no disponible | no disponible | Apache 2.0 | Hugging Face (2 descargas) |
| unsloth/gemma-4-E2B-it-unsloth-bnb-4bit (modelo base) | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Gemma 4 E2B instruct (original) | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face / Google |

No se dispone de datos suficientes para comparar parámetros, contexto ni rendimiento con alternativas de la misma categoría; la comparativa se limita a la relación de dependencia con el modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; al heredar el comportamiento de Gemma 4, pueden persistir los sesgos del modelo base.
- Riesgo de alucinación: no evaluado; no hay benchmarks ni análisis de calidad del finetune.
- Limitaciones de contexto o idioma: el modelo está etiquetado únicamente en inglés; la longitud de contexto no está documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de la licencia del modelo base Gemma 4 de Google, que no se detallan en este repositorio.
- Caveats para producción: el repositorio tiene 2 descargas y 0 likes, sin documentación técnica ni evaluación; no se recomienda su uso en producción sin validación propia. El finetune sobre una base cuantizada en 4 bits y posterior fusión a 16 bits puede introducir degradaciones de calidad no cuantificadas. La finalidad declarada en el nombre (ATC) no está documentada en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cody-li/gemma4-2b-atc-finetune-32-64-v4-merged-16bit
- Modelo base: https://huggingface.co/unsloth/gemma-4-E2B-it-unsloth-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
