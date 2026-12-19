# Nekodeus/neko-hindi10-zimage-turbo-v1

## Resumen

`Nekodeus/neko-hindi10-zimage-turbo-v1` es un LoRA (Low-Rank Adaptation) de personaje entrenado sobre el modelo de difusion `Tongyi-MAI/Z-Image-Turbo`, orientado a la generacion de imagenes de un actor hindi identificado mediante el token disparador `hindi10`. Lo publica el usuario Nekodeus bajo licencia Apache 2.0 y esta empaquetado en formato diffusers, con un tamano de repositorio de 0,1 GB, lo que confirma que se trata de un adaptador ligero y no de un modelo completo.

El adaptador resuelve un problema acotado: fijar la identidad visual de un rostro concreto en un pipeline text-to-image sin necesidad de reentrenar el modelo base. Se entreno con 31 imagenes curadas, verificadas facialmente con OpenCV y etiquetadas con una plantilla uniforme, durante 2000 pasos con rango 16 y tasa de aprendizaje 1e-4 sobre una GPU T4.

Su relevancia es limitada pero practica: permite a quien use Z-Image-Turbo incorporar un personaje consistente mediante una sola palabra clave en el prompt, con un coste de almacenamiento minimo y sin tocar los pesos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion text-to-image (base `Tongyi-MAI/Z-Image-Turbo`) |
| Parametros totales | no disponible (adaptador de rango 16; repo de 0,1 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible para el adaptador; el entrenamiento uso base cuantizada a 8 bits en fp16 |
| Idiomas soportados | no disponible (prompts en texto; la model card usa ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | diffusers (adaptador LoRA); repo de 0,1 GB |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 16 con alpha 16, entrenado sobre el modelo base `Tongyi-MAI/Z-Image-Turbo` con la herramienta `ostris ai-toolkit` y la arquitectura `zimage`. El entrenamiento se realizo con resoluciones en buckets de 512 y 768 pixeles, 2000 pasos, batch size 1, optimizador AdamW8bit, precision fp16, gradient checkpointing y el modelo base cuantizado a 8 bits, todo sobre una GPU NVIDIA T4 en Kaggle.

El conjunto de datos consta de 31 imagenes del actor, filtradas con verificacion facial mediante OpenCV y etiquetadas con una plantilla uniforme del tipo "a photo of hindi10 person". Forma parte del conjunto Hindi Top-10, cuyo dataset publico es `nekodeus/hindi-top10-v2`, subcarpeta `hindi10/`. No se documenta el uso de tecnicas de regularizacion como prior preservation ni de ajuste por RLHF o DPO, algo esperable en un LoRA de personaje.

## Capacidades

- Generacion de imagenes text-to-image de un personaje concreto al incluir el token `hindi10` en el prompt.
- Consistencia de identidad facial dentro de los limites del adaptador y del modelo base.
- Compatible con pipelines diffusers y ComfyUI que carguen Z-Image-Turbo.
- No es un modelo de lenguaje: no realiza generacion de texto, razonamiento, codigo ni matematicas.
- No dispone de tool calling, soporte de agentes ni capacidades multilingues documentadas.
- No se documentan modos especiales como thinking, vision o audio.

## Casos de uso

- Retratos de estudio: con el prompt `hindi10 Hindi actor, portrait photo, studio lighting` se obtienen retratos con iluminacion controlada, aprovechando que el entrenamiento se hizo con imagenes de rostro verificadas.
- Creacion de avatares y personajes para prototipos de videojuego o narrativa visual: el LoRA fija una identidad estable entre generaciones sin reentrenar el modelo base.
- Storyboards y previsualizacion de escenas: se pueden encadenar prompts con el token `hindi10` para mantener al mismo personaje en distintas poses y encuadres.
- Pruebas de concepto de marketing: generacion rapida de material grafico con un rostro consistente antes de contratar produccion real.
- Investigacion sobre personalizacion de modelos de difusion: el adaptador sirve como caso reproducible de entrenamiento LoRA de rango 16 con 2000 pasos y 31 imagenes.
- Integracion en flujos ComfyUI: el adaptador se carga como nodo LoRA sobre el pipeline Z-Image-Turbo para generar variaciones por lotes.
- Evaluacion comparativa de tecnicas de cuantizacion: al haberse entrenado con base en 8 bits y fp16, permite estudiar el impacto en calidad al inferir con distintas precisiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas como FID, CLIP score ni evaluaciones de similitud facial, y tampoco se aportan comparaciones numericas con otros LoRA de personaje.

## Requisitos de hardware

- VRAM estimada para el adaptador: no disponible; el LoRA en si ocupa 0,1 GB y la VRAM real la determina el modelo base Z-Image-Turbo.
- GPU de entrenamiento documentada: una NVIDIA T4 con base cuantizada a 8 bits, fp16 y gradient checkpointing.
- GPU recomendadas para inferencia: no disponibles en la informacion proporcionada; dependen del modelo base.
- Cabe en GPU de consumo: no disponible (depende del modelo base, no del adaptador).
- Opciones de despliegue: pipelines diffusers y ComfyUI, segun indica la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Nekodeus/neko-hindi10-zimage-turbo-v1 | LoRA de personaje sobre Z-Image-Turbo | no disponible (repo 0,1 GB) | no aplica | no disponible | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Tongyi-MAI/Z-Image-Turbo | Modelo base text-to-image | no disponible | no aplica | no disponible | no disponible en la informacion | Hugging Face (referenciado como base) |
| Otros LoRA de personaje del set Hindi Top-10 | LoRA de personaje | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar parametros, contexto o rendimiento frente a alternativas concretas; la unica referencia solida es el modelo base Z-Image-Turbo y el dataset `nekodeus/hindi-top10-v2`.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero el entrenamiento con 31 imagenes de un unico rostro puede producir sobreajuste y poca variabilidad de poses o expresiones.
- Riesgo de alucinacion: propio de los modelos de difusion; el adaptador puede generar rasgos inconsistentes fuera de los encuadres vistos en entrenamiento.
- Limitaciones de contexto o idioma: el token `hindi10` es obligatorio para activar el personaje; sin el, el LoRA puede degradar la generacion. Los prompts de entrenamiento estan en ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base `Tongyi-MAI/Z-Image-Turbo`, cuya licencia no se detalla en la informacion disponible.
- Caveats para produccion: el repositorio registra 0 descargas y 0 likes, sin validacion comunitaria; no hay benchmarks publicados que respalden la calidad del adaptador.
- El dataset de entrenamiento incluye imagenes de una persona real; el uso comercial del rostro puede requerir consentimiento o derechos de imagen que la licencia Apache 2.0 no cubre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nekodeus/neko-hindi10-zimage-turbo-v1
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/hindi-top10-v2 (subcarpeta `hindi10/`)
- Herramienta de entrenamiento: ostris ai-toolkit (arquitectura `zimage`)
- Muestras de entrenamiento: carpeta `samples/` dentro del repositorio del modelo
