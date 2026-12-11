# Nekodeus/neko-korean1-zimage-turbo-v1

## Resumen

Neko-korean1-zimage-turbo-v1 es un LoRA de personaje (character LoRA) entrenado sobre el modelo base de difusion Tongyi-MAI/Z-Image-Turbo, un modelo de generacion texto-a-imagen. Lo desarrolla el usuario Nekodeus y su funcion es incorporar el rostro del actor surcoreano Hyun Bin en las generaciones del modelo base mediante un token disparador (`korean1`). Se trata, por tanto, de un adaptador de bajo rango, no de un modelo de lenguaje ni de un modelo fundacional completo: su peso es minimo (repo de 0,1 GB) y requiere cargarse junto al modelo base.

El interes practico del artefacto es acotado: sirve para experimentar con personalizacion de personajes en pipelines de difusion basados en Z-Image-Turbo, un modelo de la familia Tongyi (Alibaba) orientado a generacion rapida de imagenes. Al estar publicado bajo licencia Apache 2.0 y en formato compatible con diffusers, es facil de integrar en flujos de ComfyUI o scripts de Python, aunque su naturaleza de LoRA implica que hereda las capacidades y limitaciones del modelo base.

La informacion disponible es escasa: la model card detalla el proceso de entrenamiento y el dataset, pero no ofrece resultados de benchmarks, especificaciones del modelo base ni evaluaciones cualitativas mas alla de las muestras incluidas. Esta ficha refleja, por tanto, los datos verificables y marca explicitamente como "no disponible" todo aquello que la informacion no cubre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion (base Tongyi-MAI/Z-Image-Turbo); red de bajo rango con dim/alpha 16/16 |
| Parametros totales | no disponible (adaptador LoRA; tamano del repo 0,1 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen) |
| Tipos de cuantizacion | no disponible para el LoRA; el entrenamiento uso base cuantizado a 8 bits y fp16 |
| Idiomas soportados | no disponible (el prompt de entrenamiento esta en ingles: "a photo of korean1 person") |
| Licencia | Apache 2.0 |
| Formato de pesos | compatible con diffusers (repo de 0,1 GB); no se detalla el formato exacto de los ficheros |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 (dim 16, alpha 16) aplicado sobre el modelo de difusion Z-Image-Turbo. El entrenamiento se realizo con la herramienta ostris ai-toolkit (arquitectura `zimage`) sobre buckets de resolucion 512 y 768, durante 2000 pasos, con learning rate 1e-4, optimizador AdamW8bit, batch size 1, precision fp16, gradient checkpointing y el modelo base cuantizado a 8 bits. Todo el entrenamiento se ejecuto en una GPU T4 en Kaggle.

El dataset consta de 27 imagenes curadas de Hyun Bin, verificadas facialmente con OpenCV y etiquetadas con un caption uniforme ("a photo of korean1 person"). Forma parte del conjunto Korean Top-10, cuyo dataset publico es `nekodeus/korean-top10-v2` (subcarpeta `korean1/`). No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales, algo esperable en un LoRA de personaje. La innovacion tecnica es minima: se limita a la personalizacion de identidad sobre el modelo base.

## Capacidades

- Generacion de imagenes de retrato y figura del personaje Hyun Bin a partir de prompts de texto, activada mediante el token `korean1`.
- Personalizacion de identidad facial sobre el modelo base Z-Image-Turbo, sin reentrenar el modelo completo.
- Integracion en pipelines de diffusers y ComfyUI.
- Composicion de escenas y estilos segun el prompt (iluminacion, encuadre, vestuario), heredando la capacidad del modelo base.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- Capacidades multilingues: no documentadas; el caption de entrenamiento esta en ingles.
- No dispone de modo thinking, vision de entrada ni audio.

## Casos de uso

- Prototipado de personajes para narrativa visual: generar retratos consistentes de Hyun Bin en distintas escenas usando el token `korean1` junto a descripciones de encuadre e iluminacion.
- Pruebas de concepto de personalizacion de identidad: evaluar como responde Z-Image-Turbo a un LoRA de rango 16 entrenado con solo 27 imagenes, como referencia para disenar futuros datasets.
- Generacion de storyboards o moodboards: producir variaciones de un mismo personaje en contextos distintos para previsualizar una produccion.
- Investigacion sobre sesgos y fidelidad facial: comparar la consistencia del rostro generado frente a las imagenes del dataset de entrenamiento.
- Educacion y divulgacion: ejemplo didactico de flujo completo de entrenamiento LoRA (captions, buckets, hiperparametros) reproducible en una GPU T4.
- Integracion en herramientas creativas: cargar el adaptador en ComfyUI para experimentar con pipelines de texto-a-imagen personalizados.
- Benchmarking interno de adaptadores: usar este LoRA como baseline de personalizacion frente a otros adaptadores sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El LoRA en si ocupa 0,1 GB, por lo que su carga anade un coste de memoria despreciable.
- El requisito real lo marca el modelo base Z-Image-Turbo, cuyas especificaciones no se detallan en la informacion disponible.
- El entrenamiento se realizo en una GPU T4 (16 GB) con el modelo base cuantizado a 8 bits, lo que sugiere que la inferencia con cuantizacion es viable en GPUs de gama media.
- GPU recomendadas: no disponibles de forma especifica; una T4 es suficiente para el entrenamiento documentado.
- Despliegue: pipelines de diffusers y ComfyUI, segun la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neko-korean1-zimage-turbo-v1 | LoRA de personaje sobre Z-Image-Turbo | no disponible (0,1 GB) | no aplica | Apache 2.0 | Hugging Face |
| Tongyi-MAI/Z-Image-Turbo | Modelo base texto-a-imagen | no disponible | no aplica | no disponible en la informacion | Hugging Face |
| Otros LoRA de personaje sobre Z-Image-Turbo | Adaptadores de bajo rango | no disponible | no aplica | variable | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones del modelo base que permitan una comparacion cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Dataset muy reducido (27 imagenes) y caption uniforme, lo que limita la variedad de poses, expresiones e iluminaciones que el LoRA puede reproducir de forma fiable.
- Riesgo de sobreajuste a las imagenes de entrenamiento y de generar rostros poco consistentes fuera de los encuadres vistos.
- Posibles sesgos derivados de la seleccion de imagenes del actor (edad, genero, etnia, estilo fotografico), no evaluados en la model card.
- Riesgo de alucinacion visual: el modelo puede generar rasgos faciales inexistentes o mezclar identidades, especialmente con prompts ambiguos.
- Uso de la imagen de una persona real: implica consideraciones de derechos de imagen y privacidad que la licencia Apache 2.0 no resuelve por si sola.
- Dependencia total del modelo base Z-Image-Turbo; sus limitaciones (resolucion, idioma del prompt, calidad) se heredan.
- No hay informacion sobre idiomas soportados ni sobre el comportamiento con prompts en castellano.
- El repositorio no incluye evaluaciones cuantitativas ni comparaciones, por lo que la calidad debe validarse empiricamente antes de usarlo en produccion.
- Fecha de creacion y actualizacion muy proximas (10 de diciembre de 2026), sin historial de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-korean1-zimage-turbo-v1
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/korean-top10-v2
- Herramienta de entrenamiento (ostris ai-toolkit): https://github.com/ostris/ai-toolkit
- diffusers: https://github.com/huggingface/diffusers
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
