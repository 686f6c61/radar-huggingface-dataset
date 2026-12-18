# el4s/photo-editing-layer-based-qwen2b-lora

## Resumen
Polaroid es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario el4s, que traduce una instruccion de edicion fotografica en lenguaje natural a un objeto JSON con cinco ajustes de capa enteros en el rango -100..100 (brightness, contrast, saturation, warmth y tint). No edita pixeles: actua como planificador de ajustes para el editor de escritorio Snapcut, que aplica esos valores como capas de ajuste no destructivas.

El adaptador se entrena con instrucciones supervisadas sobre unos 2.000 pares de imagenes antes/despues (derivados de InstructPix2Pix filtrado y LOL-v2), convirtiendo cada delta visual en valores numericos objetivo. Su relevancia practica radica en que demuestra un patron de uso muy concreto de modelos pequenos: sustituir la generacion de texto libre por una salida estructurada restringida a un esquema JSON fijo, lo que simplifica la integracion en pipelines de edicion de imagen.

Al estar construido sobre un modelo de 2B parametros con licencia Apache 2.0 y un adaptador de ~0,1 GB, es ligero y puede ejecutarse en hardware de consumo, aunque con las limitaciones propias de un modelo pequeno y de un dominio muy acotado.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-2B) + adaptador LoRA (PEFT) |
| Parametros totales | 2B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite las cuantizaciones habituales de Qwen3.5-2B) |
| Idiomas soportados | ingles (instrucciones); otros idiomas no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT); el modelo base se carga aparte |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA de rango r=32, alpha=64 y dropout=0,05 aplicado sobre Qwen/Qwen3.5-2B mediante PEFT. El entrenamiento consistio en ajuste fino supervisado por instrucciones (supervised instruction tuning) sobre aproximadamente 2.000 pares de fotos antes/despues procedentes de InstructPix2Pix-clip-filtered y LOL-v2. Para cada par se derivo un delta numerico de ajuste que constituye el objetivo de salida, de modo que el adaptador aprende a mapear la instruccion del usuario a los cinco valores enteros del esquema JSON.

La innovacion principal es la restriccion de salida a un esquema JSON compacto de cinco claves (-100..100) condicionada por un system prompt especifico. El entrenamiento se realizo en la plataforma Adaption Labs AutoScientist. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades
- Generacion de texto orientada a una tarea concreta: conversion de instrucciones de edicion fotografica en ajustes de capa.
- Salida estructurada en JSON con cinco claves enteras (brightness, contrast, saturation, warmth, tint) en rango -100..100.
- Interpretacion de instrucciones en ingles de edicion de imagen (por ejemplo, "brighten this dark photo and make it warmer").
- Planificacion de ajustes no destructivos para su aplicacion posterior en un editor de imagenes (Snapcut).
- No realiza edicion de pixeles ni genera imagenes.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso
- Edicion asistida en aplicaciones de escritorio: integrar el adaptador en Snapcut o en un editor propio para que el usuario escriba una instruccion en ingles y la aplicacion aplique directamente las capas de ajuste devueltas en JSON.
- Automatizacion de correccion de fotos en lote: procesar una lista de instrucciones predefinidas ("make it warmer", "reduce contrast") y aplicar los valores resultantes a lotes de imagenes mediante capas no destructivas, sin reentrenar el modelo.
- Preprocesado en pipelines de vision por computador: usar los ajustes como paso de normalizacion previo a tareas de clasificacion o deteccion, aplicando los valores de brillo, contraste y saturacion de forma reproducible.
- Prototipado rapido de interfaces de edicion por lenguaje natural: validar la viabilidad de un asistente de edicion conversacional con un modelo de 2B y un adaptador de ~0,1 GB antes de invertir en modelos mayores.
- Generacion de presets de edicion personalizados: convertir descripciones de estilo ("vintage, calido, poco saturado") en valores numericos reutilizables como plantillas de ajuste.
- Investigacion sobre salidas estructuradas en modelos pequenos: usar el adaptador como caso de estudio de ajuste fino supervisado para forzar JSON valido con un system prompt y clamping de valores.
- Herramientas de ensenanza o demos: mostrar en un tutorial como un LoRA de bajo coste especializa un modelo base de 2B en una tarea de dominio acotado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el modelo base de 2B en precision completa (fp16/bf16) requiere aproximadamente 4-5 GB de VRAM; con cuantizacion de 4 bits puede bajar a unos 1,5-2 GB. El adaptador LoRA anade una cantidad marginal (~0,1 GB en disco).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para el modelo base en bf16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes, siendo las consumer las mas adecuadas por el tamano del modelo.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas en bf16 y en tarjetas con 2 GB o mas si se cuantiza.
- Opciones de despliegue: transformers + peft (segun el ejemplo de la model card); vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador en la informacion disponible.
- Latencia y throughput estimados: no disponibles. La generacion esta limitada a max_new_tokens=90 en el ejemplo de uso, lo que sugiere respuestas muy cortas y baja latencia en GPU de consumo.

## Comparativa con modelos similares
No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia estructural, el propio modelo base Qwen/Qwen3.5-2B es la alternativa directa sin adaptador, pero no se han publicado datos comparativos de rendimiento.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Polaroid (el4s/photo-editing-layer-based-qwen2b-lora) | 2B base + LoRA | no disponible | apache-2.0 | Hugging Face (24 descargas) |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | no disponible en la informacion | Hugging Face |
| Alternativas de edicion por instrucciones | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Modelo base pequeno (2B): los valores devueltos son estimaciones direccionales, no ediciones calibradas por imagen.
- Requiere el system prompt JSON especifico; sin el, el modelo base revierte a texto en prosa.
- Solo acepta instrucciones en ingles.
- Puede sobrepasar el rango -100..100 ocasionalmente; es necesario aplicar clamping en el lado de la aplicacion (Snapcut ya lo hace).
- No edita pixeles: solo planifica ajustes; la calidad final depende del editor que aplique las capas.
- Riesgo de alucinacion en instrucciones ambiguas o fuera de dominio, ya que el entrenamiento se limita a unos 2.000 pares de imagenes.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen3.5-2B por separado.
- El repositorio tiene muy pocas descargas (24) y 0 likes, lo que indica un proyecto reciente y poco validado por la comunidad.
- La fecha de creacion del repositorio (2026-12-14) y el modelo base Qwen3.5-2B deben verificarse antes de usarlo en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/el4s/photo-editing-layer-based-qwen2b-lora
- Repositorio Snapcut: https://github.com/EliasL-git/Snapcut
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Enlace de busqueda web sin relacion con el modelo (Facebook): https://fr-fr.facebook.com/AvionsChasse/photos/
