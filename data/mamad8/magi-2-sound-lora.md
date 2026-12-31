# Mamad8/MAGI-2-sound-lora

## Resumen

MAGI-2-sound-lora es un adaptador LoRA experimental publicado por el usuario Mamad8 sobre el modelo base sand-ai/MAGI-2, un modelo multimodal de generacion conjunta de video y audio desarrollado por Sand.ai. El adaptador se centra exclusivamente en mejorar la calidad del audio generado por MAGI-2: voces mas claras, menos zumbido de fondo y pasos con mas cuerpo. No modifica la parte de imagen del modelo base de forma deliberada, aunque al generarse imagen y sonido de forma conjunta pequenos cambios visuales son inevitables.

El repositorio es de caracter experimental y muy ligero (0,1 GB), lo que corresponde al peso de un adaptador LoRA en formato safetensors y no a un modelo completo. Se entreno sobre 300 grabaciones reales y el autor reporta una comparacion ciega realizada por un modelo de IA en la que los clips con el LoRA ganaron en 7 de 8 pares frente a los clips sin adaptador. Es relevante ahora porque demuestra que la comunidad puede ajustar los modulos de audio de modelos generativos multimodales sin reentrenar el modelo base, aunque las mejoras son todavia modestas y el autor reconoce artefactos residuales como un eco metalico leve o variaciones de hasta 5 dB en el volumen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base multimodal de video y audio sand-ai/MAGI-2; arquitectura interna del LoRA no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | magi-model-community-license (referenciada como other en Hugging Face) |
| Formato de pesos | safetensors (`magi2_sound_lora_v1_experimental_mamad8.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA disenado para inyectarse en la rama de audio del modelo MAGI-2, pero no se documentan en la model card ni el rango del LoRA, ni las capas concretas que se adaptan, ni el numero de parametros entrenables. El entrenamiento se realizo sobre 300 grabaciones reales de audio, segun indica el autor. No hay informacion sobre la composicion exacta del dataset, la funcion de perdida, la duracion del entrenamiento o si se aplicaron tecnicas como RLHF o DPO.

La innovacion principal es de uso mas que arquitectonica: el adaptador esta disenado para funcionar en ComfyUI a traves de la extension ComfyUI-MAGI2-Mamad (version 2.7.0 o superior), que permite aplicar el LoRA solo a la generacion de sonido. La configuracion recomendada consiste en anadir un segundo nodo MAGI-2 Home Load LoRA detras del primero, poner `strength_model` a 0 y `sound_strength` a 1 en las opciones avanzadas, de modo que la imagen no se altere por el uso del adaptador.

## Capacidades

- Mejora de la calidad de audio generado por MAGI-2: voces mas nítidas, menor zumbido de fondo y pasos con mayor cuerpo.
- Generacion de video y audio sincronizados, heredada del modelo base MAGI-2 (no es una capacidad nueva del LoRA).
- Integracion con ComfyUI mediante la extension ComfyUI-MAGI2-Mamad.
- Control granular del efecto del LoRA sobre el sonido (`sound_strength`) y sobre la imagen (`strength_model`).
- No dispone de capacidades de razonamiento, codigo, tool calling, agentes ni otras funciones propias de modelos de lenguaje; es un adaptador especifico de generacion audiovisual.

## Casos de uso

- Produccion de clips audiovisuales generativos: el adaptador se aplica en ComfyUI sobre MAGI-2 para obtener pistas de audio con voces y efectos mas naturales en escenas donde el ruido de fondo o el zumbido eran perceptibles.
- Prototipos de doblaje o narracion asistida: al mejorar la claridad de las voces, resulta util para videos con habla generada donde se requiere inteligibilidad antes de editar en un DAW.
- Creacion de videos cortos con efectos de ambiencia: los pasos y ambientes ganan cuerpo, adecuado para demos de video generativo con foley sintetico.
- Investigacion comparativa sobre LoRA de audio en modelos multimodales: el repositorio sirve como referencia metodologica para experimentar con adaptadores de bajo rango sobre la rama de sonido de MAGI-2.
- Evaluacion reproducible de calidad perceptual: el autor incluye un video comparativo antes y despues y una comparacion ciega puntuada por un modelo de IA, utilizable como plantilla para futuros experimentos.
- Integracion en pipelines ComfyUI de estudios pequenos: al requerir una extension concreta y ajustes de fuerza por rama, se adapta a flujos donde solo se quiere tocar el audio sin alterar el planteamiento visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion reportada es una comparacion ciega realizada por un modelo de IA sobre 8 pares antes/despues, en la que los clips con el LoRA ganaron 7 de 8.

## Requisitos de hardware

- El adaptador pesa 0,1 GB en su repositorio y no puede ejecutarse por si solo; los requisitos reales son los del modelo base sand-ai/MAGI-2, no disponibles en la ficha proporcionada.
- No se especifican GPUs recomendadas ni consumo de VRAM para MAGI-2.
- No se confirma si el modelo base cabe en GPU de consumo; no disponible.
- Despliegue: ComfyUI con la extension ComfyUI-MAGI2-Mamad 2.7.0 o superior. No se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI no aplicables o no disponible).
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MAGI-2-sound-lora (Mamad8) | LoRA de audio sobre video y audio | 0,1 GB (adaptador) | no disponible | 7/8 pares ganados en comparacion ciega | magi-model-community-license | Hugging Face |
| sand-ai/MAGI-2 | Modelo base multimodal video y audio | no disponible | no disponible | no disponible en la informacion | magi-model-community-license | Hugging Face |
| Alternativas de LoRA de audio para video generativo | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Adaptador experimental v1: el propio autor indica que la ganancia es todavia pequena en algunas escenas.
- Puede persistir un eco metalico leve en el audio generado.
- La imagen tambien cambia ligeramente, porque MAGI-2 genera imagen y sonido de forma conjunta, aunque se reducer el cambio a `strength_model` igual a 0.
- Una voz puede hablar ligeramente mas rapido que con el modelo base.
- El volumen puede variar hasta 5 dB, lo que exige normalizacion en produccion.
- Requiere la extension ComfyUI-MAGI2-Mamad 2.7.0 o superior y una configuracion concreta de dos nodos LoRA.
- Licencia magi-model-community-license: no es una licencia de codigo abierto estandar y debe revisarse antes de uso comercial (enlace en el README del modelo base).
- Se trata de una modificacion no oficial de MAGI-2 de Sand.ai; no se asume soporte del autor original.
- No hay documentacion sobre sesgos, idiomas ni riesgos de alucinacion en la generacion de audio mas alla de los artefactos descritos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mamad8/MAGI-2-sound-lora
- Modelo base: https://huggingface.co/sand-ai/MAGI-2
- Licencia (referencia del modelo base): https://huggingface.co/sand-ai/MAGI-2/blob/main/LICENSE
- Extension ComfyUI: https://github.com/mamad8c/ComfyUI-MAGI2-Mamad
- Video comparativo antes y despues: https://huggingface.co/Mamad8/MAGI-2-sound-lora/resolve/main/before_and_after.mp4
