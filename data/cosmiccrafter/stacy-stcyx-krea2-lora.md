# CosmicCrafter/stacy-stcyx-krea2-lora

## Resumen

Stacy (`stcyx`) es un LoRA de personaje para el modelo de generacion de imagenes Krea 2, publicado por el usuario CosmicCrafter y entrenado sobre el checkpoint base `krea/Krea-2-Raw`. Su funcion es fijar una identidad femenina adulta consistente a traves de semillas, poses, escenas y estilos artisticos mediante una unica palabra de activacion (`stcyx`), sin necesidad de describir rasgos fisicos en el prompt. El adaptador ocupa 228 MB en fp16 con rango 32 y se distribuye en formato safetensors.

El LoRA resuelve un problema clasico de los flujos de generacion de personajes: mantener coherencia de identidad cuando se cambia de estilo o de encuadre. El autor reporta una verificacion con dos reconocedores faciales (buffalo_l y antelopev2) sobre mas de 60 generaciones, con AUC de 0,981 frente a 66 rostros no pertenecientes al personaje. Es relevante ahora porque Krea 2 ha ganado traccion como modelo base text-to-image y la comunidad necesita adaptadores de personaje ligeros y reutilizables que funcionen tanto en la variante Turbo (8 pasos, CFG 1) como en Raw (30-50 pasos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base Krea 2 |
| Parametros totales | no disponible (rango 32 en el adaptador) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo text-to-image) |
| Tipos de cuantizacion | no disponible; pesos del LoRA en fp16 |
| Idiomas soportados | no disponible |
| Licencia | krea-2-community-license (uso gratuito hasta 50 asientos) |
| Formato de pesos | safetensors (`stacy_stcyx_v1.safetensors`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 entrenado con ai-toolkit 0.13.42 sobre el checkpoint `krea/Krea-2-Raw`, en 2000 pasos. No es un modelo independiente: se aplica sobre Krea 2, y el autor indica que funciona tanto sobre la variante Raw como sobre Turbo. El tamano del adaptador es de 228 MB en fp16.

El entrenamiento esta orientado a un personaje femenino adulto con identidad fija, y los datos incluyen contenido de lenceria y traje de bano. La curva de aprendizaje se estabiliza en el ultimo checkpoint segun el autor, sin regresion por sobreajuste. La verificacion se realizo con dos reconocedores faciales independientes (buffalo_l y antelopev2) sobre mas de 60 generaciones, midiendo AUC de 0,981 contra 66 rostros ajenos y preservacion de identidad bajo desenfoque de accion y en 8 de 10 ediciones de atributos.

## Capacidades

- Generacion text-to-image de un personaje femenino adulto consistente mediante la palabra de activacion `stcyx`.
- Retratos, cuerpo entero y escenas de accion (correr, boxeo, escalada, danza, tiro con arco).
- Estilos pictoricos y graficos: oleo, acuarela, tinta, VHS e ilustracion cyberpunk.
- Funciona con fuerza de LoRA 1.0 (hasta ~1.2 para prompts resistentes; la similitud de identidad sube hasta ~1.4 sin degradacion abrupta).
- Compatible con Turbo (8 pasos, CFG 1) y Raw (30-50 pasos).
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un adaptador de imagen.

## Casos de uso

- Retratos de personaje consistentes: usar `stcyx, portrait photo of a woman` para generar retratos con identidad fija entre semillas, util en fichas de personaje o avatares.
- Ilustracion editorial y de estilo: el LoRA mantiene la identidad al cambiar a oleo, acuarela o tinta, lo que permite series ilustradas con el mismo personaje.
- Escenas de accion: prompts como `stcyx, running through a rainy city street at night, cinematic` generan cuerpo entero en movimiento con identidad preservada bajo desenfoque de accion.
- Prototipado de conceptos visuales: con 8 pasos en Turbo se pueden iterar decenas de variantes por minuto para explorar encuadres antes de fijar una direccion.
- Storyboards y narrativa visual: mantener el mismo personaje en multiples planos y estilos reduce el trabajo de correccion manual en secuencias.
- Generacion de material de marca o campana: series de imagenes con un personaje recurrente en estilos graficos distintos (VHS, cyberpunk) para piezas de comunicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas internas de verificacion de identidad: AUC 0,981 con dos reconocedores faciales (buffalo_l y antelopev2) frente a 66 rostros ajenos, sobre mas de 60 generaciones, con identidad preservada en 8 de 10 ediciones de atributos.

## Requisitos de hardware

- El adaptador pesa 228 MB en fp16; la VRAM real la determina el modelo base Krea 2, no el LoRA.
- No se dispone de cifras de VRAM para inferencia del modelo base en la informacion proporcionada.
- No se especifican GPU recomendadas (A100, H100, RTX 4090, etc.) en la informacion disponible.
- No se confirma si el modelo base cabe en GPU de consumo; depende de la implementacion y cuantizacion de Krea 2.
- Opciones de despliegue: ai-toolkit es la libreria declarada para entrenamiento; no se indican runners de inferencia concretos (vLLM, llama.cpp, Ollama, TGI no aplican a un modelo text-to-image de este tipo).
- Latencia y throughput: no disponibles. El autor indica 8 pasos con CFG 1 en Turbo y 30-50 pasos en Raw, pero sin tiempos medidos.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, cualquier LoRA de personaje para Krea 2 comparte la misma categoria (adaptador de rango bajo sobre el mismo base), pero no hay cifras publicadas de alternativas para comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Clichés de genero: prompts con carga masculina ("film noir detective", "elderly") pueden derivar hacia un hombre; el autor recomienda anadir `a woman` al prompt.
- Los estilos graficos duros (anime, toon-3D, halftone) se alejan mas de la identidad fotorrealista de entrenamiento.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible; al ser un LoRA de personaje, la fidelidad depende del modelo base y del prompt.
- Contenido adulto: los datos de entrenamiento incluyen lenceria y traje de bano; el personaje es adulto.
- Licencia: Krea 2 Community License, uso gratuito hasta 50 asientos; por encima de ese umbral hay que revisar los terminos en https://www.krea.ai/license.
- El repositorio no tiene descargas ni likes registrados y fue creado en 2026-12-17; no hay historial de validacion externa.
- No se indican idiomas soportados ni limitaciones de contexto (no aplican a un adaptador de imagen).

## Enlaces

- Hugging Face: https://huggingface.co/CosmicCrafter/stacy-stcyx-krea2-lora
- Licencia Krea 2: https://www.krea.ai/license
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
