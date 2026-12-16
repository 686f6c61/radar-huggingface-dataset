# Nekodeus/neko-hindi5-zimage-turbo-v1

## Resumen

`neko-hindi5-zimage-turbo-v1` es un LoRA (Low-Rank Adaptation) de personaje entrenado por el usuario Nekodeus sobre el modelo de difusion `Tongyi-MAI/Z-Image-Turbo`. Su funcion es fijar la identidad visual de una persona concreta (el actor Amitabh Bachchan) para que el pipeline text-to-image base la reproduzca de forma consistente al incluir el token disparador `hindi5` en el prompt.

El adaptador se entrena con 38 imagenes verificadas facialmente con OpenCV y un pie de foto uniforme (`a photo of hindi5 person`), con dimension de red y alpha de 16, 2000 pasos y tasa de aprendizaje 1e-4 sobre buckets de 512/768. Forma parte del conjunto "Hindi Top-10" del autor, cuyo dataset publico es `nekodeus/hindi-top10-v2`.

Es relevante como ejemplo de flujo de personalizacion ligero: un LoRA de ~0,1 GB que se acopla a un modelo base de difusion sin reentrenarlo, util para generacion de retratos de personaje con identidad controlada. No es un modelo de lenguaje ni un modelo autonomo: requiere el modelo base Z-Image-Turbo para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion Z-Image-Turbo |
| Parametros totales | no disponible (dimension de red 16, alpha 16) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (entrenado en fp16 con base cuantizada a 8 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

El modelo es un LoRA de rango bajo (network dim 16, alpha 16) entrenado sobre la arquitectura `zimage` del modelo base `Tongyi-MAI/Z-Image-Turbo`, un modelo de difusion text-to-image. El entrenamiento se realizo con la herramienta `ostris ai-toolkit`, en una GPU T4 de Kaggle, con precision fp16, gradient checkpointing y la base cuantizada a 8 bits.

Los hiperparametros documentados son: 2000 pasos, batch 1, optimizador AdamW8bit, tasa de aprendizaje 1e-4 y resoluciones en buckets de 512/768. El dataset consta de 38 imagenes del actor Amitabh Bachchan, filtradas con verificacion facial mediante OpenCV y etiquetadas con un caption uniforme (`a photo of hindi5 person`). El token `hindi5` actua como disparador de la identidad aprendida. El dataset publico asociado es `nekodeus/hindi-top10-v2`, subcarpeta `hindi5/`.

## Capacidades

- Generacion de imagenes de un personaje concreto (Amitabh Bachchan) al incluir el token `hindi5` en el prompt.
- Control de identidad facial condicionado por el token disparador.
- Compatible con pipelines text-to-image de `diffusers` y con ComfyUI mediante el modelo base Z-Image-Turbo.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes: es un adaptador de imagen.
- No se documentan capacidades multilingues ni modos especiales (thinking, vision, audio).

## Casos de uso

- Generacion de retratos de personaje: insertar `hindi5` en el prompt junto a descripciones de iluminacion o estilo para obtener imagenes consistentes del actor en distintos encuadres.
- Prototipado de personajes para proyectos creativos: usar el LoRA para explorar variaciones de vestuario y escena manteniendo la identidad facial.
- Pruebas de concepto de personalizacion con LoRA: sirve como referencia reproducible de un flujo de entrenamiento ligero sobre Z-Image-Turbo con ai-toolkit.
- Composicion de escenas en ComfyUI: integrar el adaptador en un grafo de generacion para producir ilustraciones o fotografias estilizadas del personaje.
- Investigacion sobre verificacion facial y curacion de datasets: el proceso de filtrado con OpenCV y captions uniformes es un ejemplo metodologico reutilizable.
- Generacion de material de storyboard o moodboard: producir imagenes de referencia de un personaje para previsualizar escenas antes de rodaje o produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El LoRA ocupa aproximadamente 0,1 GB, pero la inferencia requiere cargar el modelo base Z-Image-Turbo, cuyo tamano y requisitos de VRAM no se detallan en la informacion disponible.
- Entrenamiento realizado en una GPU T4 con fp16 y base cuantizada a 8 bits, lo que indica que el flujo de entrenamiento cabe en GPUs de gama media con cuantizacion.
- No se especifican GPU recomendadas ni si el pipeline completo cabe en GPUs de consumo (RTX 4090, etc.); no disponible.
- Opciones de despliegue: pipelines `diffusers` y ComfyUI (segun la model card).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neko-hindi5-zimage-turbo-v1 | LoRA de personaje sobre Z-Image-Turbo | no disponible (dim/alpha 16) | no aplica | Apache 2.0 | Hugging Face, 0 descargas |
| Tongyi-MAI/Z-Image-Turbo | Modelo base text-to-image | no disponible | no aplica | no disponible | Hugging Face |
| Otros LoRA del set Hindi Top-10 (nekodeus/hindi-top10-v2) | LoRA de personaje | no disponible | no aplica | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de comparativas cuantitativas con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Identidad fijada a una persona real (Amitabh Bachchan): su uso puede implicar riesgos de derechos de imagen y requiere atencion a la normativa aplicable y a las politicas de la plataforma.
- Dataset muy pequeno (38 imagenes) y captions uniformes, lo que puede limitar la generalizacion a poses, iluminaciones o angulos no vistos.
- Riesgo de sobreajuste al estilo de las imagenes de entrenamiento y de degradacion de la identidad fuera de los buckets 512/768.
- No es un modelo autonomo: sin el modelo base Z-Image-Turbo no genera nada.
- Licencia Apache 2.0 declarada por el autor, pero el uso comercial puede estar condicionado por la licencia del modelo base y por derechos de imagen del personaje.
- No se documentan sesgos, idiomas ni evaluaciones de calidad; no disponible.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria ni evidencia de calidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-hindi5-zimage-turbo-v1
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Dataset asociado: https://huggingface.co/datasets/nekodeus/hindi-top10-v2
- Herramienta de entrenamiento: ostris ai-toolkit (repositorio no enlazado en la informacion disponible)
