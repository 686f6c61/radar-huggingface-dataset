# Nekodeus/neko-hindi1-zimage-turbo-v1

## Resumen

`Nekodeus/neko-hindi1-zimage-turbo-v1` es un LoRA de personaje (character LoRA) entrenado sobre el modelo de difusion text-to-image `Tongyi-MAI/Z-Image-Turbo`. Lo publica el usuario Nekodeus en Hugging Face y su proposito es fijar la identidad visual de una persona concreta —en este caso, el actor Shah Rukh Khan— para que el modelo base genere retratos y escenas coherentes con ese rostro a partir de una palabra de activacion.

El repositorio ocupa 0,1 GB y contiene unicamente los pesos del adaptador LoRA, no un modelo completo: se carga sobre Z-Image-Turbo mediante la libreria `diffusers` o ComfyUI. El entrenamiento se hizo con ostris ai-toolkit (arquitectura `zimage`) sobre 52 imagenes verificadas facialmente con OpenCV, 2000 pasos, dimension y alpha de red 16, learning rate 1e-4 y precision fp16 con cuantizacion de 8 bits sobre una GPU T4 en Kaggle.

Es relevante como ejemplo de flujo de trabajo de personalizacion ligera de modelos de difusion: un adaptador pequeno, con licencia Apache 2.0, que demuestra como un modelo turbo de generacion de imagen puede especializarse en una identidad concreta con un coste de entrenamiento muy bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion text-to-image; arquitectura del adaptador `zimage` de ostris ai-toolkit |
| Parametros totales | no disponible (solo se indica dimension/alpha de red 16/16 del LoRA) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de generacion de imagen, no de texto) |
| Tipos de cuantizacion | El adaptador se entreno con base cuantizada a 8 bits y fp16; no se detallan formatos de cuantizacion de inferencia |
| Idiomas soportados | no disponible (el prompt es texto; no se especifican idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de LoRA para `diffusers` (repo de 0,1 GB); no se detalla el formato exacto de fichero |

## Arquitectura y entrenamiento

El artefacto es un LoRA de bajo rango (dimension 16, alpha 16) que se inyecta en las capas de atencion del modelo base `Tongyi-MAI/Z-Image-Turbo`, un modelo de difusion text-to-image de tipo turbo (pocos pasos de muestreo). El adaptador no modifica la arquitectura del modelo base, solo anade matrices de bajo rango entrenables que desplazan la generacion hacia la identidad objetivo.

El entrenamiento se realizo con ostris ai-toolkit (arquitectura `zimage`) durante 2000 pasos, con resolucion en buckets de 512/768, learning rate 1e-4, optimizador AdamW8bit, batch size 1, precision fp16, gradient checkpointing y el modelo base cuantizado a 8 bits, todo sobre una GPU T4 en Kaggle. El dataset consta de 52 imagenes curadas de Shah Rukh Khan, verificadas facialmente con OpenCV y etiquetadas con una caption uniforme (`a photo of hindi1 person`). Forma parte del conjunto "Hindi Top-10", con dataset publico `nekodeus/hindi-top10-v2` (subcarpeta `hindi1/`). No se documenta uso de RLHF, DPO ni tecnicas de alineacion adicionales.

## Capacidades

- Generacion de imagenes text-to-image condicionada por la identidad de Shah Rukh Khan mediante el token de activacion `hindi1`.
- Personalizacion de personaje: mantiene la coherencia facial del sujeto en distintos prompts, estilos y encuadres.
- Compatible con pipelines `diffusers` y ComfyUI sobre el modelo base Z-Image-Turbo.
- Generacion en modo turbo (pocos pasos de muestreo), heredada del modelo base.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues de texto: es un adaptador de imagen.
- No incluye vision, audio ni modo "thinking".

## Casos de uso

- Retratos de personaje consistentes: generar retratos de estudio del sujeto con el prompt `hindi1 Shah Rukh Khan, portrait photo, studio lighting`, manteniendo el rostro estable entre generaciones.
- Ilustracion editorial y fan art: crear escenas tematicas con el personaje en distintos estilos visuales sin reentrenar el modelo base.
- Prototipado de storyboards: producir rapidamente frames con un personaje recurrente para previsualizar narrativas o guiones.
- Pruebas de concepto de personalizacion de modelos: servir como referencia reproducible de un pipeline LoRA de bajo coste (2000 pasos, GPU T4) para equipos que quieran replicar el flujo.
- Generacion de avatares y material promocional: crear variaciones de imagen de marca personal con coherencia facial.
- Investigacion sobre sesgos y representacion: analizar como un LoRA de personaje concreto afecta a la diversidad y fidelidad de la generacion en modelos de difusion.
- Educacion y demostraciones: mostrar en talleres el uso de tokens de activacion y adaptadores LoRA en `diffusers`/ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, similitud facial u otras) ni comparaciones numericas con otros LoRA.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB; el requisito real de VRAM lo marca el modelo base Z-Image-Turbo, no el adaptador.
- Entrenamiento documentado en una GPU T4 (16 GB) con base cuantizada a 8 bits y gradient checkpointing, lo que indica que el flujo completo cabe en GPU de gama media.
- Inferencia: al ser un modelo turbo de difusion, es viable en GPU consumer (RTX 3060/4070/4090) segun la precision y el modelo base; no se publican cifras exactas de VRAM.
- Opciones de despliegue: `diffusers` (libreria indicada en los tags) y ComfyUI, segun la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nekodeus/neko-hindi1-zimage-turbo-v1 | LoRA de personaje sobre Z-Image-Turbo | no disponible (LoRA dim 16) | no aplica | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Tongyi-MAI/Z-Image-Turbo | Modelo base text-to-image turbo | no disponible | no aplica | no disponible en la informacion | Hugging Face |
| Otros LoRA de personaje del set Hindi Top-10 (p. ej. carpetas de `nekodeus/hindi-top10-v2`) | LoRA de personaje | no disponible | no aplica | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar rendimiento numerico con alternativas; la comparativa se limita a tipo de artefacto, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un LoRA de una persona real: su uso puede plantear problemas de derechos de imagen, privacidad y consentimiento; la licencia Apache 2.0 del adaptador no exime de esas obligaciones.
- Riesgo de alucinacion visual y de deriva de identidad: al entrenarse con solo 52 imagenes y una caption uniforme, la fidelidad facial puede degradarse en poses, iluminaciones o estilos alejados del dataset.
- El token `hindi1` es obligatorio para activar el personaje; sin el, el adaptador puede introducir artefactos o sesgos no deseados.
- No hay benchmarks publicados que cuantifiquen la calidad o la fidelidad del LoRA.
- Repositorio sin descargas ni likes: no hay evidencia de validacion por la comunidad.
- Depende completamente del modelo base Z-Image-Turbo; sus limitaciones (resolucion, sesgos, idiomas del prompt) se heredan.
- No se especifican idiomas soportados ni restricciones adicionales de uso comercial mas alla de la licencia Apache 2.0.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-hindi1-zimage-turbo-v1
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Dataset publico de entrenamiento: https://huggingface.co/datasets/nekodeus/hindi-top10-v2 (subcarpeta `hindi1/`)
- Herramienta de entrenamiento: ostris ai-toolkit (arquitectura `zimage`) — no se proporciona URL en la informacion disponible.
- Samples de entrenamiento: carpeta `samples/` dentro del repositorio del modelo.
