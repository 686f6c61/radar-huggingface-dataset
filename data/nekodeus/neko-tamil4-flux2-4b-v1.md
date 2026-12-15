# Nekodeus/neko-tamil4-flux2-4b-v1

## Resumen

`Nekodeus/neko-tamil4-flux2-4b-v1` es un LoRA de personaje (character LoRA) entrenado sobre el modelo base `black-forest-labs/FLUX.2-klein-base-4B`, un modelo de difusion texto-a-imagen de la familia FLUX.2 con codificador de texto Qwen3-4B. El adaptador permite generar imagenes fotorrealistas del actor indio Suriya activando el token disparador `tamil4` en el prompt. Lo publica el usuario Nekodeus como parte del conjunto Tamil Top-10, una coleccion de LoRAs de rostros de celebridades tamil.

El modelo resuelve un problema muy concreto: la generacion consistente de un rostro especifico en un pipeline de difusion sin reentrenar el modelo base. Al ser un LoRA de rango bajo (dim/alpha 16), el adaptador es ligero y se carga sobre el checkpoint base, lo que facilita su distribucion y su uso en ComfyUI o en pipelines `diffusers`. Es relevante ahora porque FLUX.2-klein-4B es una de las variantes mas compactas de la familia FLUX.2, pensada para ejecutarse en GPUs de consumo, y porque el ecosistema de LoRAs de personaje permite personalizar la generacion sin coste de reentrenamiento completo.

La ficha se basa unicamente en la informacion disponible en la model card y en los metadatos de Hugging Face; el repositorio figura con un tamano de 0.0 GB y sin descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de rango bajo) sobre modelo de difusion FLUX.2-klein-base-4B; codificador de texto Qwen3-4B |
| Parametros totales | no disponible (LoRA con network dim/alpha 16 sobre base de 4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a un modelo de difusion texto-a-imagen) |
| Tipos de cuantizacion | fp16 y cuantizacion de 8 bits del modelo base durante el entrenamiento; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | no disponible (el prompt de ejemplo esta en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (libreria diffusers; el repo figura con 0.0 GB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango bajo con dimension y alpha de 16, entrenado sobre `black-forest-labs/FLUX.2-klein-base-4B` con el codificador de texto Qwen3-4B. El entrenamiento se realizo con la herramienta `ostris ai-toolkit` (arquitectura `flux2_klein_4b`) en una GPU T4 de Kaggle, con 2000 pasos, resoluciones en buckets de 512 y 768, learning rate de 1e-4, optimizador AdamW8bit, batch size 1, precision fp16, gradient checkpointing y el modelo base cuantizado a 8 bits.

El dataset de entrenamiento consta de 75 imagenes seleccionadas del actor Suriya, verificadas a nivel de rostro con OpenCV y etiquetadas con un caption uniforme (`a photo of tamil4 person`). Forma parte del conjunto Tamil Top-10 y el dataset publico asociado es `nekodeus/tamil-top10-v2` (subcarpeta `tamil4/`). No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales, ni innovaciones tecnicas mas alla del propio entrenamiento LoRA.

## Capacidades

- Generacion de imagenes texto-a-imagen fotorrealistas del actor Suriya mediante el token disparador `tamil4`.
- Personalizacion de personaje sobre el modelo base FLUX.2-klein-4B sin reentrenamiento completo.
- Integracion con pipelines `diffusers` y con ComfyUI, segun la model card.
- Control de estilo y composicion a traves del prompt (por ejemplo, iluminacion de estudio, tipo de plano).
- Capacidad multilingue: no disponible; el unico ejemplo de prompt documentado esta en ingles.
- Tool calling, agentes, razonamiento multi-paso, vision o audio: no aplica (modelo de difusion texto-a-imagen).

## Casos de uso

- Generacion de retratos de personaje: usar el prompt `tamil4 Suriya, portrait photo, studio lighting` para producir retratos consistentes del actor con control de iluminacion y encuadre, aprovechando el LoRA para mantener la identidad facial.
- Creacion de material promocional o fan art: generar ilustraciones o posters con el rostro de Suriya en distintos estilos y composiciones, sin necesidad de reentrenar el modelo base.
- Prototipado de personajes para proyectos creativos: usar el LoRA como base para explorar variaciones de personaje en un flujo de trabajo con ComfyUI, ajustando prompts y parametros de muestreo.
- Integracion en pipelines `diffusers`: cargar el adaptador sobre FLUX.2-klein-4B en scripts de Python para generacion por lotes de imagenes en un servidor con GPU.
- Experimentacion en investigacion sobre LoRAs de personaje: el adaptador y su dataset publico (`nekodeus/tamil-top10-v2`) sirven como caso reproducible para estudiar el efecto de 75 imagenes y 2000 pasos en la fidelidad de identidad.
- Generacion de avatares o imagenes de perfil: producir retratos cuadrados del personaje para uso en redes o demos, ajustando el prompt para distintos fondos y expresiones.
- Comparacion de tecnicas de entrenamiento: al haberse entrenado con ai-toolkit en una T4 con cuantizacion de 8 bits, sirve como referencia de un flujo de bajo coste para entrenar LoRAs de personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es FLUX.2-klein-4B y el entrenamiento se realizo en una T4 con el base cuantizado a 8 bits, lo que sugiere que la inferencia es viable en GPUs de gama media.
- GPU recomendadas: no disponible; el entrenamiento se documento en una NVIDIA T4.
- Cabe en GPU de consumo: no disponible de forma explicita, aunque el tamano del base (4B) y el uso de cuantizacion de 8 bits en entrenamiento apuntan a que es viable en GPUs de consumo con VRAM suficiente.
- Opciones de despliegue: pipelines `diffusers` y ComfyUI, segun la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nekodeus/neko-tamil4-flux2-4b-v1 | LoRA de personaje sobre FLUX.2-klein-4B | LoRA dim/alpha 16 sobre base 4B | no aplica | apache-2.0 | Hugging Face |
| black-forest-labs/FLUX.2-klein-base-4B | Modelo base texto-a-imagen | 4B | no aplica | no disponible en la informacion | Hugging Face |
| Otros LoRAs del conjunto Tamil Top-10 | LoRAs de personaje sobre el mismo base | dim/alpha 16 | no aplica | no disponible | Hugging Face (dataset `nekodeus/tamil-top10-v2`) |

No se dispone de datos de rendimiento ni de comparativas cuantitativas con otros LoRAs de personaje en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al tratarse de un LoRA de un rostro concreto, la fidelidad depende de las 75 imagenes de entrenamiento y puede degradarse en poses, edades o iluminaciones no representadas.
- Riesgo de alucinacion: no aplica en el sentido de texto generado, pero si en la generacion de rasgos faciales inconsistentes cuando el prompt se aleja de las condiciones de entrenamiento.
- Limitaciones de contexto o idioma: no disponible; el unico prompt documentado esta en ingles y no se especifican idiomas soportados.
- Restricciones de licencia: el adaptador declara apache-2.0, pero el uso comercial depende tambien de la licencia del modelo base FLUX.2-klein-base-4B, que no se detalla en la informacion disponible.
- Caveat para produccion: el repositorio figura con 0.0 GB y sin descargas ni likes en el momento de la consulta, por lo que la disponibilidad y el contenido real de los pesos no estan verificados.
- El entrenamiento se realizo con un caption uniforme (`a photo of tamil4 person`), lo que puede limitar el control fino sobre atributos del personaje.
- Al ser un LoRA de personaje de una persona real, su uso debe respetar los derechos de imagen y las normativas aplicables sobre deepfakes y contenido sintetico.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-tamil4-flux2-4b-v1
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/tamil-top10-v2
- Herramienta de entrenamiento (ostris ai-toolkit): no disponible como enlace en la informacion proporcionada.
