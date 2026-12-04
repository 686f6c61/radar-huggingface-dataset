# jeikfild/Nano-Banana-Figure-LoRA

## Resumen

Nano-Banana-Figure-LoRA es un adaptador LoRA compacto desarrollado por jeikfild (con contribuciones de Song FEI y Tian YE, de HKUST Guangzhou) que especializa el modelo Qwen-Image-Edit para una tarea concreta de edicion de imagen: convertir fotografias de personas reales, personajes de anime y mascotas en imagenes con estilo de figura coleccionable (PVC/resina, tipo "garage kit"). No es un modelo base, sino un conjunto de pesos de bajo rango que se cargan sobre Qwen-Image-Edit mediante la libreria diffusers.

El adaptador se entreno sobre 100 pares de imagenes de alta calidad generados con un pipeline propio denominado Nano-Banana, basado en Gemini 2.5 Flash - Image Generation. El objetivo es preservar la identidad del sujeto original mientras se aplican materiales, iluminacion y composicion de fotografia de producto propias de una figura comercial. El repositorio ocupa unos 0,2 GB, coherente con el tamano tipico de un LoRA.

Su relevancia es acotada pero clara: cubre un nicho de edicion de imagen (figurizacion de personajes) con licencia Apache 2.0, sin datos publicados de benchmarks ni de rendimiento cuantitativo. La informacion disponible sobre arquitectura interna, contexto o idiomas del modelo base no se detalla en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Qwen-Image-Edit, modelo de difusion para edicion de imagen |
| Parametros totales | no disponible (el repo pesa 0,2 GB; los parametros del adaptador no se detallan) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la inferencia de ejemplo usa bfloat16) |
| Idiomas soportados | no disponible (el prompt de ejemplo esta en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos LoRA compatibles con diffusers (load_lora_weights); formato exacto no detallado |

## Arquitectura y entrenamiento

El adaptador es un LoRA que se inyecta en Qwen-Image-Edit, un modelo de difusion orientado a edicion de imagenes por instrucciones. El entrenamiento se realizo con el codigo de FlyMyAI (flymyai-lora-trainer) sobre 100 pares de imagenes de alta calidad generados por el pipeline Nano-Banana, que a su vez se apoya en Gemini 2.5 Flash - Image Generation para producir los pares de entrenamiento. El objetivo del ajuste es doble: preservar la identidad del sujeto (persona real, personaje de anime o mascota) y aplicar de forma realista materiales de figura, iluminacion de estudio y composicion de fotografia de producto.

La model card no detalla hiperparametros de entrenamiento, rango del LoRA, numero de pasos, composicion exacta del dataset mas alla del recuento de 100 pares, ni si se aplicaron tecnicas adicionales como regularizacion o aumentado de datos. Tampoco se especifica la innovacion tecnica mas alla del propio pipeline de generacion de datos sinteticos que sustituye a la recoleccion manual de pares reales.

## Capacidades

- Edicion de imagen por instrucciones: transforma una imagen de entrada en una version con estilo de figura coleccionable.
- Figurizacion de personas reales, personajes de anime y mascotas, preservando la identidad del sujeto.
- Aplicacion de materiales realistas (PVC/resina), iluminacion de estudio y composicion de fotografia de producto.
- Soporte de prompt negativo para mitigar artefactos (anatomia incorrecta, dedos extra, baja calidad, marcas de agua).
- Control de la generacion mediante semilla, numero de pasos de inferencia (50 en el ejemplo) y escala de CFG (true_cfg_scale 4.0 en el ejemplo).
- Integracion con diffusers: carga del modelo base y del adaptador mediante DiffusionPipeline y load_lora_weights.
- Soporte de offload a CPU (enable_model_cpu_offload) para reducir el uso de VRAM.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, audio ni thinking mode, por tratarse de un adaptador de imagen.

## Casos de uso

- Generacion de figuras coleccionables para aficionados: a partir de una foto de un personaje de anime o de una mascota, el adaptador produce una imagen con aspecto de figura PVC sobre base acrilica, util para previsualizar un kit antes de encargarlo.
- Prototipado de producto para fabricantes de garage kits: permite generar mockups de figuras con caja de embalaje estilo BANDAI y proceso de modelado en ZBrush en pantalla, agilizando la presentacion a clientes.
- Contenido para redes sociales y comunidades de coleccionismo: conversion rapida de retratos o personajes en imagenes de figura con composicion de estudio, sin necesidad de sesion fotografica.
- Ilustracion de merchandising: generacion de imagenes de referencia para camisetas, posters o packaging basadas en la figurizacion de un personaje concreto.
- Pruebas de concepto en estudios de diseno: evaluacion de distintas direcciones artisticas (materiales, iluminacion, composicion) sobre la misma identidad antes de modelar en 3D.
- Educacion y demostraciones de tecnicas de difusion: ejemplo practico de como un LoRA de bajo rango especializa un modelo de edicion para una tarea acotada, con codigo de inferencia reproducible.
- Personalizacion de regalos: conversion de una foto de mascota en una imagen con estilo de figura de resina para impresion o uso decorativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base Qwen-Image-Edit. El ejemplo oficial usa bfloat16 y enable_model_cpu_offload, lo que sugiere que el modelo base completo no cabe comodamente en GPUs de consumo sin offload.
- GPU recomendadas: no especificadas en la model card. Por el uso de bfloat16 y offload, se orienta a GPUs con suficiente VRAM para el modelo base; no se detallan modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada. El offload a CPU permite reducir requisitos, pero no se indica una GPU minima.
- Opciones de despliegue: diffusers (DiffusionPipeline + load_lora_weights), con soporte de model_cpu_offload. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de imagen).
- Latencia y throughput: no disponibles. El ejemplo emplea 50 pasos de inferencia y true_cfg_scale 4.0, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Nano-Banana-Figure-LoRA | LoRA sobre Qwen-Image-Edit | no disponible (repo 0,2 GB) | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face |
| Qwen-Image-Edit (base) | Modelo de difusion para edicion de imagen | no disponible en esta ficha | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| Alternativas LoRA de figurizacion | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Entrenado sobre solo 100 pares de imagenes generadas sinteticamente, lo que limita la diversidad y puede reducir la generalizacion a sujetos o estilos alejados del dataset.
- Los datos de entrenamiento provienen de un pipeline con Gemini 2.5 Flash - Image Generation; pueden heredar sesgos del generador y de la seleccion manual de ejemplos.
- Riesgo de alucinacion visual: puede alterar rasgos de identidad, anadir o eliminar detalles del sujeto, o generar artefactos anatomicos pese al prompt negativo.
- No se documentan idiomas soportados; el prompt de ejemplo esta en ingles y no hay evidencia de buen funcionamiento con instrucciones en castellano.
- No se detallan requisitos de hardware ni rendimiento, lo que dificulta planificar un despliegue en produccion.
- La licencia Apache 2.0 del adaptador no exime de comprobar las condiciones del modelo base Qwen-Image-Edit y de los datos generados con Gemini, cuyo uso comercial puede estar sujeto a terminos adicionales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de la calidad del adaptador.
- El codigo de ejemplo contiene rutas locales y una URL de imagen de ejemplo que puede no estar disponible; conviene sustituirlas por rutas propias antes de ejecutar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jeikfild/Nano-Banana-Figure-LoRA
- Codigo de entrenamiento (FlyMyAI LoRA Trainer): https://github.com/FlyMyAI/flymyai-lora-trainer
- Modelo base Qwen-Image-Edit: no disponible en la informacion proporcionada (referenciado como Qwen-Image-Edit en la model card)
- Imagen de ejemplo citada en el codigo: https://huggingface.co/W2GenAI/Nano-Banana-Figure-LoRA/resolve/main/example.jpg
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
