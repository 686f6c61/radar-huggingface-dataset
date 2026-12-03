# caveman-so/caveling-2-mini

## Resumen

Caveling-2-Mini es un ajuste fino (finetune) del modelo multimodal Inkling-2-Mini desarrollado por Thinking Machines, publicado por el usuario caveman-so bajo licencia Apache 2.0. Se trata de un modelo de arquitectura MoE (mixture of experts) orientado a tareas de razonamiento eficiente y generacion imagen-texto, con un total de 26.388.646.440 parametros segun los pesos en safetensors. El modelo base pertenece a la familia Inkling-2, y este finetune incorpora la etiqueta "reasoning-efficiency" que sugiere una optimizacion del coste computacional en tareas de razonamiento.

El modelo se distribuye con cuantizacion de 8 bits (tag `8-bit` y `modelopt`), lo que reduce el tamano del repositorio a 20,3 GB frente a lo que ocuparian los pesos en precision completa. La pipeline declarada es `image-text-to-text`, por lo que admite entradas multimodales con imagenes y texto, y esta disenado para uso conversacional. El modelo base es `thinkingmachines/Inkling-2-Mini`, un modelo de la misma casa que desarrolla Inkling.

Su relevancia actual radica en la combinacion de tres factores: es un modelo multimodal MoE de ~26 mil millones de parametros, se publica con cuantizacion NVFP4/8-bit lista para despliegue, y mantiene licencia Apache 2.0 permisiva para uso comercial. No obstante, la documentacion disponible es muy limitada y la model card del autor esta dominada por estilos CSS, sin especificaciones tecnicas detalladas en el texto extraido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts); detalles de capas y atencion no disponibles |
| Parametros totales | 26.388.646.440 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (modelopt); NVFP4 mencionado en tags; pesos originales en safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | thinkingmachines/Inkling-2-Mini (finetune) |
| Libreria | transformers |
| Tamano del repositorio | 20,3 GB |
| Pipeline | image-text-to-text |
| Modalidad | texto e imagen (multimodal) |

## Arquitectura y entrenamiento

La informacion disponible confirma que el modelo emplea una arquitectura de mezcla de expertos (MoE), segun los tags `moe` y la etiqueta `inkling2_loop` que aparece en los metadatos de Hugging Face. El modelo es un finetune del checkpoint `thinkingmachines/Inkling-2-Mini`, por lo que hereda la arquitectura del modelo base, aunque no se detallan en la informacion proporcionada el numero de capas, la dimension del modelo, el numero de expertos ni el mecanismo de enrutamiento.

En cuanto al entrenamiento, no se dispone de datos sobre el numero de tokens utilizados, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o instruction tuning. La etiqueta `reasoning-efficiency` sugiere que el finetune se ha orientado a optimizar el razonamiento con un coste computacional reducido, pero no se aportan detalles metodologicos. El tag `nvfp4` indica soporte o entrenamiento con formato numerico NVFP4 (4 bits en coma flotante de NVIDIA), y `modelopt` apunta a que se uso NVIDIA Model Optimizer para la cuantizacion.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de entradas multimodales imagen-texto (pipeline `image-text-to-text`).
- Razonamiento eficiente (etiqueta `reasoning-efficiency`), orientado a reducir coste computacional en tareas de razonamiento.
- Capacidad de operar con cuantizacion de 8 bits y NVFP4 para despliegue eficiente.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidades especiales (thinking mode, vision, audio): vision confirmada por la pipeline; thinking mode no disponible.

## Casos de uso

- Asistente conversacional multimodal: el modelo puede gestionar dialogos en los que el usuario adjunta imagenes y formula preguntas, gracias a su pipeline image-text-to-text y su naturaleza conversacional.
- Descripcion y analisis de imagenes en ingles: util para generar descripciones, resumir contenido visual o responder preguntas sobre capturas, diagramas o fotografias.
- Despliegue con cuantizacion en entornos con VRAM limitada: al distribuirse en 8 bits y soportar NVFP4, permite servir un modelo de ~26 mil millones de parametros en GPUs de gama alta pero no necesariamente de datacenter tope.
- Prototipado rapido de aplicaciones multimodales: al estar disponible en transformers con safetensors, se integra facilmente en pipelines de Hugging Face para pruebas de concepto.
- Evaluacion de tecnicas de razonamiento eficiente: investigadores pueden usar el modelo como referencia para comparar coste/rendimiento frente al modelo base Inkling-2-Mini.
- Filtrado y moderacion de contenido visual en ingles: el modelo puede clasificar o describir imagenes en flujos de revision automatizada, siempre con supervision humana.
- Investigacion academica sobre finetunes de modelos MoE multimodales: su licencia Apache 2.0 y su publicacion abierta permiten experimentacion y reproduccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 26,39 mil millones de parametros en 8 bits, se requieren aproximadamente 26-28 GB solo para los pesos, mas overhead de activaciones y cache KV. En NVFP4 (4 bits) bajaría a unos 13-15 GB para pesos.
- GPU recomendadas: A100 40GB, H100 80GB, L40S 48GB para despliegue comodo en 8 bits; en NVFP4 podrian ser viables GPUs de 24 GB como la RTX 4090 o L4, dependiendo de la longitud de contexto.
- Cabe en consumer GPU: si, en RTX 4090 (24 GB) con cuantizacion NVFP4 y contexto moderado; en 8 bits probablemente no cabe en GPUs de 24 GB sin offloading.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Modalidad | Disponibilidad |
|---|---|---|---|---|---|
| Caveling-2-Mini | 26,39 B (MoE) | no disponible | Apache 2.0 | imagen-texto | Hugging Face |
| Inkling-2-Mini (base) | no disponible | no disponible | no disponible | imagen-texto | Hugging Face |
| Alternativas de ~25-30 B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente sobre modelos comparables de la misma categoria en la informacion proporcionada para establecer una comparativa detallada de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un finetune de un modelo base, puede heredar sesgos de este.
- Riesgo de alucinacion: no cuantificado; como todo modelo generativo, puede producir contenido incorrecto, especialmente en tareas de razonamiento o vision.
- Limitaciones de contexto: la longitud de contexto no esta publicada, lo que impide planificar su uso en tareas de contexto largo.
- Limitacion de idioma: el modelo solo declara soporte de ingles (`en`), por lo que su rendimiento en castellano u otros idiomas no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `thinkingmachines/Inkling-2-Mini`, cuyos terminos no se detallan.
- Caveat de produccion: la model card esta dominada por estilos CSS y carece de documentacion tecnica sustancial; el repositorio tiene pocas descargas (1409) y likes (173), lo que sugiere una validacion comunitaria limitada.
- El tag `custom_code` implica que la carga del modelo puede requerir `trust_remote_code=True`, con el riesgo de seguridad asociado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/caveman-so/caveling-2-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paper de referencia (arxiv:2610.02185): https://arxiv.org/abs/2610.02185
