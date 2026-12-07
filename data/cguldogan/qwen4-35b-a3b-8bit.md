# cguldogan/Qwen4-35B-A3B-8bit

## Resumen

Qwen4-35B-A3B-8bit es una cuantizacion en 8 bits del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, convertida al formato MLX por el usuario cguldogan para su ejecucion en hardware Apple Silicon. El modelo original es un transformer de mezcla de expertos (MoE) con capacidades de vision y lenguaje, disenado para tareas de image-text-to-text, razonamiento y generacion de texto. Esta version concreta reduce los pesos a aproximadamente 8,56 bits por peso mediante cuantizacion afina con grupo de 64, lo que permite desplegar el modelo en equipos con memoria unificada de 96 GB o mas.

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 35 mil millones de parametros nominales, aunque el checkpoint real en safetensors suma 55.964.637.075 parametros totales. Esta version MLX preserva el codificador de vision en bf16 y cuantiza las capas lineales del modelo de lenguaje, las pilas de expertos, el enrutador MoE, los embeddings, el lm_head y la tabla n-gram PLE. El resultado es un paquete de 60 GB en disco que mantiene las capacidades multimodales del original.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE multimodal de gran tamano en un Mac con memoria unificada, algo que seria inviable con los pesos en bf16. La licencia Apache 2.0 facilita su uso comercial, y la integracion con mlx-vlm simplifica el despliegue en entornos Apple. No obstante, la dependencia de una version de desarrollo de mlx-vlm y la ausencia de benchmarks propios en esta cuantizacion exigen validacion adicional antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con codificador de vision |
| Parametros totales | 55.964.637.075 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit afina con grupo de 64 (8,56 bits por peso de media); vision encoder, norms y tensores pequenos en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con un codificador de vision integrado, orientado a tareas de image-text-to-text. La arquitectura combina capas de atencion con pilas de expertos dispersas y un enrutador MoE que selecciona los expertos activos por token. Esta cuantizacion MLX mantiene el codificador de vision, las normas y los tensores pequenos en bf16, mientras que cuantiza a 8 bits afinos con grupo de 64 las capas lineales del modelo de lenguaje, las pilas de expertos, el enrutador MoE, los embeddings, el lm_head y la tabla n-gram PLE. El resultado son 8,56 bits por peso de media.

La conversion se realizo con mlx-vlm en su rama main (commit bb22412), que incorpora soporte para Qwen4-MoE mediante el PR #2897 de Neywa-Labs, sobre MLX 0.32.5. La revision de origen del modelo base es c06f0c19d9411aba77f8d5948f69ae825c7161cb. La cabeza MTP (multi-token prediction) no se incluye, ya que es un artefacto separado de decodificacion especulativa que mlx-vlm descarta. El tokenizer es el estandar de Hugging Face mas la plantilla de chat Jinja del repositorio original, sin necesidad de trust_remote_code, tiktoken ni xgrammar. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa entradas de imagen y texto de forma conjunta para describir, analizar y razonar sobre contenido visual.
- Modo de pensamiento (thinking) activado por defecto con reasoning_effort="high"; se puede desactivar pasando enable_thinking=False a la plantilla de chat.
- Razonamiento aritmetico y logico: en la prueba de humo resuelve correctamente la capital de Australia y el producto 17*23.
- Descripcion y analisis de imagenes: identifica formas geometricas, composicion y elementos visuales en dibujos y fotografias.
- Conversacion multi-turno mediante plantilla de chat Jinja compatible con el tokenizer estandar de Hugging Face.
- Soporte de sampling configurable (temperature, top_p, top_k, min_p) con valores recomendados para modo thinking: temperature=1.0, top_p=0.95, top_k=20, min_p=0.0.
- No se dispone de informacion sobre tool calling, function calling, capacidades de agente, audio ni otros idiomas distintos del ingles en la informacion proporcionada.

## Casos de uso

- Analisis de documentos visuales en Mac: el modelo puede recibir imagenes de graficos, diagramas o capturas y generar descripciones textuales detalladas, aprovechando el codificador de vision en bf16 y la ventana de contexto del modelo base.
- Asistente de razonamiento local con privacidad: al ejecutarse integramente en un Mac con memoria unificada, permite procesar consultas con imagenes y texto sin enviar datos a la nube, adecuado para entornos con requisitos de confidencialidad.
- Prototipado de aplicaciones multimodales: investigadores pueden validar pipelines de image-text-to-text en Apple Silicon antes de migrar a despliegues en GPU, usando mlx-vlm como capa de inferencia.
- Educacion y tutoria asistida: el modo thinking permite generar explicaciones paso a paso sobre problemas matematicos o visuales, util en herramientas de aprendizaje interactivo.
- Generacion de descripciones accesibles: conversion de imagenes en texto alternativo descriptivo para sistemas de accesibilidad, con la ventaja de ejecucion local y licencia Apache 2.0 para uso comercial.
- Investigacion en cuantizacion: sirve como referencia para estudiar el impacto de la cuantizacion 8-bit afina con grupo de 64 en un MoE multimodal, comparando con los pesos originales en bf16.
- Evaluacion de hardware Apple: permite medir throughput y consumo de memoria de un MoE de 56 mil millones de parametros en chips M-series con 64-96 GB de memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente incluye una prueba de humo ejecutada en un Mac Apple M-series con 64 GB de RAM y decodificacion greedy:

| Prompt | Salida (resumida) | Velocidad |
|---|---|---|
| "What is the capital of Australia? Then compute 17*23." | Canberra es la capital de Australia. 17 × 23 = 391 | 37,6 tok/s |
| Imagen mathv-1327.jpg + "Describe this image in two sentences." | Dibujo lineal en blanco y negro con un cuadrado central y cuatro circulos de tamanos variables | 34,9 tok/s |

La prueba se ejecuto con la tabla n-gram PLE leida desde disco mediante la opcion experimental ple_storage de mlx-vlm, con un pico de memoria de 39,6 GB.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan aproximadamente 60 GB en disco; se recomienda un Mac con 96 GB o mas de memoria unificada. La prueba de humo funciono en 64 GB usando ple_storage para leer la tabla n-gram PLE (unos 22 GB) desde disco, con pico de 39,6 GB.
- GPU recomendadas: Apple Silicon M-series con memoria unificada de 96 GB o superior (M2 Ultra, M3 Ultra, M4 Max con configuracion alta). No esta disenado para GPUs NVIDIA/AMD, ya que el formato es MLX.
- Cabe en GPU consumer: si, en configuraciones Apple Silicon de gama alta con memoria unificada suficiente; no en GPUs consumer NVIDIA de 24 GB o menos.
- Opciones de despliegue: mlx-vlm (rama main, ya que la version 0.8.2 de PyPI no incluye soporte Qwen4). Requiere instalar desde git: pip install -U "mlx-vlm @ git+https://github.com/Neywa-Labs/mlx-vlm@main" torchvision.
- Latencia y throughput estimados: 37,6 tok/s en texto y 34,9 tok/s en multimodal, medidos en un M-series de 64 GB con decodificacion greedy y ple_storage activado.
- La cabeza MTP no esta incluida, por lo que no se puede usar decodificacion especulativa con este artefacto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-8bit (esta ficha) | 55.964.637.075 (MoE) | no disponible | 8-bit afina grupo 64, MLX | Apache 2.0 | Hugging Face, 135 descargas |
| Qwen4-35B-A3B (base) | 55.964.637.075 (MoE) | no disponible | bf16 | Apache 2.0 | Hugging Face |
| Alternativas MLX multimodales de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada. La comparacion mas directa es con el modelo base en bf16, que requiere aproximadamente el doble de memoria (unos 112 GB) y no cabe en un Mac de 96 GB sin tecnicas de offload.

## Limitaciones y advertencias

- La cuantizacion 8-bit afina con grupo de 64 puede introducir degradacion en tareas de precision, aunque no se han publicado evaluaciones cuantitativas que lo confirmen.
- La cabeza MTP no esta incluida, lo que impide usar decodificacion especulativa y limita el throughput maximo alcanzable.
- Requiere instalar mlx-vlm desde la rama main (no hay release en PyPI con soporte Qwen4), lo que implica riesgo de inestabilidad y cambios rompientes.
- Dependencia exclusiva de hardware Apple Silicon; no es ejecutable en GPUs NVIDIA, AMD ni en CPU de forma practica.
- La tabla n-gram PLE de 22 GB obliga a usar ple_storage (opcion experimental) en equipos de 64 GB, con posible impacto en latencia por lectura desde disco.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre el artefacto derivado.
- El modelo piensa por defecto (reasoning_effort="high"), lo que incrementa el consumo de tokens y la latencia si no se desactiva explicitamente.
- No se han publicado benchmarks de esta cuantizacion; el rendimiento real en tareas distintas de la prueba de humo es desconocido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cguldogan/Qwen4-35B-A3B-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- PR de soporte Qwen4-MoE: https://github.com/Neywa-Labs/mlx-vlm/pull/2897
- Imagen de prueba de la model card: https://qianwen-res.oss-accelerate.aliyuncs.com/Qwen3.5/demo/CI_Demo/mathv-1327.jpg
