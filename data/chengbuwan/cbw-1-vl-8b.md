# chengbuwan/cbw-1-vl-8b

## Resumen

cbw-1-vl-8b es un modelo vision-language de tipo chat, derivado de Qwen/Qwen3-VL-8B-Instruct mediante un ajuste fino con QLoRA realizado por el autor chengbuwan. El modelo procesa entradas de texto e imagen (pipeline `image-text-to-text`) y genera respuestas conversacionales, con un sesgo claro hacia el idioma chino y el ingles.

El ajuste se oriento a tareas concretas: estilo de conversacion en chino, comprension de capturas de errores, problemas matematicos presentados como imagen, OCR de recibos y deteccion de paginas de inicio de sesion sospechosas de phishing. El repositorio publica el modelo fusionado completo en 16 bits, por lo que no es necesario cargar un adaptador LoRA por separado.

Es relevante para desarrolladores que quieran un modelo multimodal pequeno (categoria 8B) con licencia permisiva Apache-2.0 y capacidades de reconocimiento de imagen, aunque el entrenamiento descrito es muy limitado (60 pasos en una T4 de Colab) y el autor no ha publicado evaluaciones comparativas frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language de la familia Qwen3-VL (`qwen3_vl`) |
| Parametros totales | No disponible (el recuento del repositorio no esta verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; el modelo se publica en 16 bits y el autor menciona que puede cargarse cuantizado |
| Idiomas soportados | zh, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards, aprox. 17,5 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `qwen3_vl` de su base Qwen/Qwen3-VL-8B-Instruct, un modelo multimodal que combina un codificador visual con un LLM para tareas de imagen a texto. El repositorio contiene los pesos fusionados (no un adaptador LoRA) con libreria `transformers` y pipeline `image-text-to-text`.

El ajuste fino se realizo con QLoRA sobre una GPU Colab T4, completando 60 de 60 pasos, con una perdida que bajo de 4,584748 en el paso 5 a 0,012987 en el paso 60. Los datos de entrenamiento se orientaron a conversacion en chino, comprension de capturas de errores, imagenes con problemas de matematicas, OCR de recibos, identificacion de paginas de inicio de sesion sospechosas de phishing y comportamiento de rechazo seguro. El autor indica que realizo comprobaciones basicas en cuatro categorias (texto puro, vision, rechazo seguro y seguridad imagen-texto), pero no las presenta como resultados de benchmark. No se documenta el volumen de datos, ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto e interpretacion de imagenes (vision-language) mediante entradas de texto e imagen combinadas.
- Conversacion multi-turno en espanol de chat (estilo chino) e ingles segun los datos de entrenamiento declarados.
- Comprension de capturas de pantalla de mensajes de error.
- Resolucion de problemas matematicos presentados como imagen.
- OCR de recibos y documentos.
- Identificacion de paginas de inicio de sesion sospechosas de phishing.
- Capacidad de rechazo seguro ante solicitudes inapropiadas, entrenada como objetivo parcial.
- No se documenta soporte explicito de tool calling, function calling, agentes o modo de razonamiento tipo think; debe considerarse heredado del modelo base y no verificado.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con texto e imagenes, por ejemplo cuando el usuario envia una captura de un error o un recibo y pide ayuda.
- Soporte tecnico con capturas de errores: integrado en un chat de soporte, el modelo analiza la captura enviada y sugiere diagnosticos a partir del mensaje de error visible.
- Verificacion de recibos y facturas: OCR de recibos para extraer campos clave en flujos de contabilidad o reembolsos, seguido de una respuesta estructurada.
- Asistencia en problemas matematicos escolares: el usuario envia una foto de un ejercicio y el modelo explica el proceso de resolucion.
- Deteccion de phishing en formularios de acceso: analisis de imagenes de paginas de inicio de sesion para senalar patrones sospechosos, integrable en un filtro previo a revision humana.
- Moderacion y rechazo seguro: capa auxiliar de moderacion que rechaza peticiones inapropiadas, combinada con un sistema de auditoria propio.
- Prototipado rapido de asistentes multimodales en chino o ingles con licencia Apache-2.0 y despliegue directo con Transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no ha realizado una comparativa formal de rendimiento frente al modelo base y que las comprobaciones realizadas no deben considerarse resultados de benchmark.

## Requisitos de hardware

- VRAM estimada: aproximadamente 17 GB para carga en 16 bits, segun la model card; puede reducirse cargando el modelo cuantizado.
- GPU recomendadas: el autor entreno con una Colab T4; para inferencia en 16 bits se requiere una GPU con al menos 17 GB de VRAM (por ejemplo, A100, H100, RTX 3090, RTX 4090 o similares).
- Cabe en GPU de consumo: en 16 bits encaja en GPUs de 24 GB como la RTX 3090 o RTX 4090; en GPUs con menos VRAM seria necesario cargar el modelo cuantizado.
- Opciones de despliegue: Transformers con `Qwen3VLForConditionalGeneration` y `AutoProcessor`; la model card no documenta vLLM, llama.cpp, Ollama ni TGI, aunque el modelo es compatible con `endpoints_compatible` segun las etiquetas.
- Latencia y throughput: no disponibles. Se requiere una version reciente de `transformers` con soporte para Qwen3-VL.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| chengbuwan/cbw-1-vl-8b | No disponible (categoria 8B) | No disponible | Apache-2.0 | Hugging Face, 54 descargas | Ajuste fino QLoRA de 60 pasos sobre Qwen3-VL-8B-Instruct |
| Qwen/Qwen3-VL-8B-Instruct | No disponible | No disponible | Apache-2.0 | Hugging Face (oficial) | Modelo base; el autor no publica comparativa frente a el |
| Otros modelos multimodales 8B de la familia Qwen3-VL | No disponibles en la informacion proporcionada | No disponibles | No disponible | No disponible | No se han aportado datos concretos |

## Limitaciones y advertencias

- El ajuste fino es muy corto (60 pasos en una T4 de Colab) y el autor reconoce que no ha comparado el modelo con su base; el rendimiento esperado puede diferir poco del base o degradarse en tareas no entrenadas.
- El estilo y los datos de entrenamiento estan sesgados hacia el chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion y de confundir texto o elementos de la imagen, especialmente en OCR de documentos; no se han publicado tasas de error.
- El rechazo seguro es un objetivo de entrenamiento, pero no sustituye una capa de moderacion en produccion; cualquier servicio publico debe mantener su propia moderacion y cuotas.
- La licencia Apache-2.0 permite uso comercial, pero exige conservar la licencia y los avisos de copyright y declarar que el modelo es una version ajustada de Qwen3-VL-8B-Instruct.
- El estado de la longitud de contexto y de las capacidades de tool calling o agentes no esta documentado en la model card; deben validarse contra la documentacion de Qwen3-VL-8B-Instruct.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano de los pesos a partir de el.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/chengbuwan/cbw-1-vl-8b
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
