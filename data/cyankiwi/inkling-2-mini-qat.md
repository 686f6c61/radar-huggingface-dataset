# cyankiwi/Inkling-2-Mini-QAT

## Resumen

Inkling-2-Mini-QAT es una version cuantizada con entrenamiento consciente de cuantizacion (QAT) del modelo multimodal Inkling-2-Mini, desarrollado por Thinking Machines Lab, Inc. y publicada por el usuario cyankiwi el 25 de diciembre de 2026. El modelo base acepta entradas de texto e imagen y genera texto, esta orientado a aplicaciones de desarrollador como asistentes de codigo, chatbots, sistemas agente con uso de herramientas y pipelines de generacion aumentada por recuperacion (RAG).

La arquitectura es de tipo Mixture of Experts (MoE), segun las etiquetas de la model card. Esta version concreta aplica transformadas de Hadamard diagonales por bloques (QuIP) junto con pesos asimetricos mixtos de INT2/3/4/6/8, lo que reduce el tamano del repositorio a 11,64 GB. Es relevante porque permite servir un modelo multimodal MoE con decodificacion especulativa en hardware mas modesto que las versiones sin cuantizar, aunque requiere una rama especifica de vLLM.

No se dispone de datos sobre longitud de contexto del modelo base, numero de parametros ni resultados de benchmarks en la informacion proporcionada. La model card menciona un `--max-model-len` de 32768 en el ejemplo de despliegue, que se refleja en la tabla como valor de referencia de configuracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), tipo `inkling2_loop` segun tags |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32768 tokens (valor usado en el ejemplo de configuracion de vLLM; no confirmado como maximo del modelo) |
| Tipos de cuantizacion | QAT con transformadas de Hadamard diagonales por bloques (QuIP) y pesos asimetricos mixtos INT2/3/4/6/8; formato `compressed-tensors` |
| Idiomas soportados | ingles y soporte multilingue general (segun model card del modelo base) |
| Licencia | cyankiwi-community-model-license-1.0 (modelo base bajo Apache 2.0) |
| Formato de pesos | safetensors (compressed-tensors) |
| Tamano del repositorio | 11,64 GB |
| Fecha de publicacion | 2026-12-25 |
| Version | cyankiwi 26.12.15 |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Pipeline | image-text-to-text |
| Modalidades | texto e imagen (entrada), texto (salida) |

## Arquitectura y entrenamiento

El modelo base es un modelo multimodal generico de tipo MoE, etiquetado como `moe` y `inkling2_loop`, que acepta texto e imagenes y produce texto. La model card no detalla el numero de expertos, la dimension de los bloques de atencion ni la composicion exacta del dataset de entrenamiento; unicamente indica que esta pensado para ingles y multilingue general, y que cubre multiples lenguajes de programacion.

Esta variante QAT aplica cuantizacion con transformadas de Hadamard diagonales por bloques sobre los expertos MoE y las capas de atencion. La model card especifica que los expertos tienen un tamano intermedio que no se puede dividir en bloques de Hadamard de 128 en paralelismo de tensor por dos GPUs, por lo que al servir en 2 GPUs cada una aloja expertos completos y se debe activar expert-parallel. El calibrado usa el dataset `cyankiwi/calibration-medium`. No se informa de uso de RLHF, DPO ni otros metodos de alineamiento en la informacion disponible.

## Capacidades

- Generacion de texto conversacional con entrada de imagen (pipeline image-text-to-text).
- Razonamiento multimodal: descripcion y comprension de imagenes combinadas con texto.
- Generacion y asistencia de codigo en multiples lenguajes de programacion, segun la model card.
- Soporte de tool calling y function calling, con parser especifico para Inkling (`--tool-call-parser inkling`, `--enable-auto-tool-choice`).
- Sistemas agente y razonamiento multi-paso, incluyendo un parser de razonamiento (`--reasoning-parser inkling`), lo que implica modo de razonamiento o bloques de pensamiento.
- Soporte multilingue general, con ingles como idioma principal.
- Decodificacion especulativa mediante el "drafter" DSpark incluido en la rama de vLLM de cyankiwi, con 7 tokens especulativos.
- Fine-tuning posible a traves del modelo base y la plataforma Tinker de Thinking Machines.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede procesar capturas de pantalla o fotos de producto enviadas por el cliente junto al texto de la conversacion, manteniendo contexto multiturno con una ventana configurada de 32K tokens.
- Asistentes de codigo en produccion: la cuantizacion QAT reduce el peso del repositorio a 11,64 GB, lo que facilita desplegar el modelo en servidores con VRAM limitada para autocompletado de codigo y revision de fragmentos.
- Sistemas agente con herramientas: la combinacion de parser de razonamiento y tool calling en vLLM permite construir agentes que encadenan llamadas a APIs externas y consultan imagenes (por ejemplo, extraccion de datos de facturas o formularios).
- Generacion aumentada por recuperacion (RAG) multimodal: el modelo acepta texto e imagenes, lo que permite construir RAG sobre documentos que mezclan paginas escaneadas y texto, usando el contexto de 32K tokens en configuracion.
- Automatizacion de soporte de calidad industrial: clasificacion y resumen de imagenes de campo (fotos de inspeccion) junto con informes de texto, integrable en pipelines internos mediante endpoints compatibles.
- Chatbots de uso general en producto: la licencia comunitaria de cyankiwi permite integrar el checkpoint en aplicaciones propias siempre que se cumplan las condiciones de la licencia, con decodificacion especulativa para reducir latencia en conversacion interactiva.
- Procesamiento por lotes en 2 GPUs: el modo tensor-parallel 2 con expert-parallel permite escalar el throughput dejo el modelo a 2 GPUs donde no cabe en una sola.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio de pesos ocupa 11,64 GB en formato safetensors comprimido; la VRAM necesaria para inferencia debe ser al menos el tamano de los pesos mas la cache KV, por lo que se estima un minimo de aproximadamente 14-16 GB para una carga con el contexto completo, aunque no hay dato oficial de VRAM.
- Cabe en GPUs de consumo de 24 GB (por ejemplo, RTX 3090 o RTX 4090) en una sola tarjeta si la estimacion anterior es correcta; no hay validacion oficial en la model card.
- Para tensor-parallel 2 el autor indica que cada GPU aloja expertos completos y que es obligatorio activar `--enable-expert-parallel`; se recomienda al menos 2 GPUs con suficiente VRAM para la mitad de los expertos.
- Despliegue mediante la rama `inkling-2-mini` de cyankiwi/vllm (no disponible en vLLM upstream para estas transformadas en Inkling 2). La instalacion requiere compilacion editable con backend de torch y `vllm download-kernels`.
- Decodificacion especulativa soportada con el drafter DSpark y 7 tokens especulativos, lo que mejora la latencia respecto a decodificacion autorregresiva pura.
- No se indican drivers, versiones de CUDA ni requisitos de precisión adicionales en la documentacion disponible.
- No hay datos de throughput (tokens/s) ni latencia medidos en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/despliegue |
|---|---|---|---|---|
| Inkling-2-Mini-QAT (esta ficha) | no disponible | 32K en configuracion | cyankiwi-community-model-license-1.0 | safetensors compressed-tensors, vLLM rama cyankiwi |
| Inkling-2-Mini (modelo base, Thinking Machines) | no disponible | no disponible | Apache 2.0 | safetensors, acceso via Hugging Face y Tinker |
| Otras variantes cuantizadas de cyankiwi | no disponible | no disponible | cyankiwi-community-model-license-1.0 | no disponible |
| Alternativas MoE multimodales comparables | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos de la misma categoria no puede completarse con los datos disponibles; solo se dispone del modelo base como referencia directa.

## Limitaciones y advertencias

- La cuantizacion mixta INT2/3/4/6/8 con transformadas de Hadamard puede degradar la calidad respecto al modelo base en tareas sensibles, especialmente en razonamiento de multiples pasos o vision; no se han publicado evaluaciones comparativas.
- La licencia no es Apache 2.0 pese a que el modelo base lo es: este checkpoint se distribuye bajo la cyankiwi Community Model License 1.0, con condiciones comunitarias que deben revisarse antes de uso comercial.
- El despliegue con vLLM requiere una rama no oficial de cyankiwi; el autor indica explicitamente que vLLM upstream no soporta estas transformadas de compressed-tensors en Inkling 2, lo que añade dependencia de mantenimiento.
- En tensor-parallel 2 se debe activar expert-parallel obligatoriamente; sin ello no es posible dividir los expertos, lo que limita las opciones de escalado.
- Los idiomas soportados se declaran de forma generica ("ingles y soporte multilingue general") sin lista verificable; el rendimiento fuera de ingles es desconocido.
- No hay informacion de sesgos, tasa de alucinacion ni evaluaciones de seguridad proporcionadas por el autor.
- El contexto de 32768 tokens aparece solo como valor de ejemplo en la configuracion de vLLM; no se confirma que sea el maximo real del modelo ni que la calidad se mantenga en todo el rango.
- La fecha de publicacion del checkpoint (diciembre de 2026) y el bajo numero de descargas (172) indican que la validacion comunitaria es minima; conviene verificar el comportamiento en produccion antes de adoptarlo.
- No se dispone de datos de latencia, throughput ni estabilidad en cargas largas.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/cyankiwi/Inkling-2-Mini-QAT
- Modelo base en Hugging Face: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia: https://huggingface.co/cyankiwi/Inkling-2-Mini-QAT/blob/main/LICENSE
- Dataset de calibracion: https://huggingface.co/datasets/cyankiwi/calibration-medium
- Rama de vLLM de cyankiwi: https://github.com/cyankiwi/vllm/tree/inkling-2-mini
- Playground de Thinking Machines: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Politica de uso aceptable del modelo base: https://thinkingmachines.ai/model-acceptable-use-policy/
- Web de cyankiwi: https://cyan.kiwi/
- Perfil de cyankiwi en Hugging Face: https://huggingface.co/cyankiwi
- Perfil de cyankiwi en ModelScope: https://www.modelscope.ai/organization/cyankiwi
