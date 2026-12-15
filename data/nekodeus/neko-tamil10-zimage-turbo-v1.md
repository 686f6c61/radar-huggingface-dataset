# Nekodeus/neko-tamil10-zimage-turbo-v1

## Resumen

`neko-tamil10-zimage-turbo-v1` es un LoRA de personaje (character LoRA) entrenado por el usuario Nekodeus sobre el modelo base `Tongyi-MAI/Z-Image-Turbo`, un modelo de difusion texto-a-imagen de la familia Z-Image de Tongyi-MAI. El adaptador permite generar imagenes fotorrealistas de la actriz Tamannaah mediante el token disparador `tamil10` incluido en el prompt.

El LoRA se entrena con 59 imagenes curadas y verificadas facialmente con OpenCV, etiquetadas con un caption uniforme (`a photo of tamil10 person`). Forma parte del conjunto "Tamil Top-10", con dataset publico asociado `nekodeus/tamil-top10-v2`. El repositorio ocupa 0,1 GB e incluye muestras del set de entrenamiento en la carpeta `samples/`.

Es relevante como ejemplo de adaptacion ligera (LoRA de rango 16) sobre un modelo de difusion turbo, con licencia Apache 2.0 y publicacion abierta de los detalles de entrenamiento, lo que facilita su reproduccion y su uso en pipelines de `diffusers` o ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion texto-a-imagen Z-Image-Turbo |
| Parametros totales | no disponible (repo de 0,1 GB; dimension de red 16, alpha 16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen) |
| Tipos de cuantizacion | no disponible para el LoRA; el entrenamiento uso base en 8 bits y fp16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos LoRA compatibles con `diffusers` (repo de 0,1 GB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 16 entrenado sobre `Tongyi-MAI/Z-Image-Turbo` usando `ostris ai-toolkit` con la arquitectura `zimage`. El entrenamiento se realizo en una GPU T4 en Kaggle durante 2000 pasos, con resoluciones en buckets de 512 y 768, learning rate de 1e-4, batch size 1, optimizador AdamW8bit, precision fp16, gradient checkpointing y el modelo base cuantizado a 8 bits.

El dataset consta de 59 imagenes de Tamannaah verificadas con OpenCV para asegurar la deteccion facial, con captions uniformes del tipo `a photo of tamil10 person`. El token disparador `tamil10` activa el concepto de personaje. No se indica en la informacion disponible si se aplico regularizacion, dropout o tecnicas adicionales de mitigacion de sobreajuste.

## Capacidades

- Generacion de imagenes fotorrealistas de un personaje concreto (Tamannaah) al incluir el token `tamil10` en el prompt.
- Composicion con prompts libres de estilo, iluminacion y escena (por ejemplo, `portrait photo, studio lighting`), gracias a la base Z-Image-Turbo.
- Integracion con pipelines `diffusers` y ComfyUI para generacion texto-a-imagen.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un adaptador de generacion de imagen.
- No dispone de modo thinking, vision de entrada ni audio.

## Casos de uso

- Generacion de retratos de estudio: usar `tamil10 Tamannaah, portrait photo, studio lighting` para producir imagenes de personaje con control de iluminacion y encuadre, aprovechando que el LoRA se entreno con captions uniformes que favorecen la consistencia facial.
- Creacion de material promocional o fan art: generar escenas tematicas (eventos, vestuario, localizaciones) combinando el token `tamil10` con descriptores de escena en el prompt.
- Prototipado de personajes para proyectos creativos: iterar rapidamente variaciones de un personaje consistente antes de pasar a un pipeline de mayor resolucion o retoque.
- Integracion en flujos ComfyUI: cargar el LoRA como nodo adicional sobre un pipeline Z-Image-Turbo para produccion por lotes de imagenes con el mismo personaje.
- Pruebas de investigacion sobre LoRA de personaje: el repositorio publica los hiperparametros y el dataset de entrenamiento (`nekodeus/tamil-top10-v2`), lo que permite reproducir y comparar configuraciones de rango, pasos y learning rate.
- Educacion y demostraciones de `diffusers`: ejemplo compacto (0,1 GB) para ensenar a cargar y aplicar adaptadores LoRA sobre modelos de difusion turbo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el LoRA en concreto; depende del modelo base Z-Image-Turbo cargado. El LoRA en si ocupa 0,1 GB y anade un coste minimo sobre la inferencia del base.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA T4 (16 GB) con el base cuantizado a 8 bits; para inferencia se recomienda una GPU con VRAM suficiente para el base Z-Image-Turbo, dato no especificado en la informacion disponible.
- Cabe en GPU consumer: no disponible (depende del modelo base y de su cuantizacion).
- Opciones de despliegue: `diffusers` (libreria declarada en el repo) y ComfyUI, segun la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neko-tamil10-zimage-turbo-v1 | LoRA de personaje sobre Z-Image-Turbo | no disponible (repo 0,1 GB) | no aplica | Apache 2.0 | Hugging Face |
| Tongyi-MAI/Z-Image-Turbo | Modelo base texto-a-imagen | no disponible | no aplica | no disponible | Hugging Face |
| Otros LoRA de personaje de la serie Tamil Top-10 | LoRA de personaje | no disponible | no aplica | no disponible | dataset `nekodeus/tamil-top10-v2` |

No se dispone de datos comparativos de rendimiento ni de parametros del modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el dataset de 59 imagenes puede reflejar sesgos de seleccion de las imagenes de entrenamiento.
- Riesgo de alucinacion: no aplica en el sentido de texto, pero la generacion puede producir artefactos faciales o inconsistencias si el prompt se aleja de las condiciones de entrenamiento (captions uniformes, buckets 512/768).
- Limitaciones de contexto o idioma: no aplica; el modelo es texto-a-imagen y el idioma de los prompts no esta documentado.
- Restricciones de licencia: Apache 2.0 en el LoRA; el uso comercial puede depender tambien de la licencia del modelo base Z-Image-Turbo, no disponible en la informacion proporcionada.
- Caveats para produccion: el LoRA se entrena sobre imagenes de una persona real (Tamannaah), lo que plantea consideraciones de derechos de imagen y consentimiento; el repo tiene 0 descargas y 0 likes, sin validacion comunitaria; no se documentan resoluciones de inferencia recomendadas ni pasos de muestreo.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-tamil10-zimage-turbo-v1
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/tamil-top10-v2
- Muestras del set de entrenamiento: https://huggingface.co/Nekodeus/neko-tamil10-zimage-turbo-v1/tree/main/samples
- Herramienta de entrenamiento: ostris ai-toolkit (arch `zimage`), sin enlace directo en la informacion proporcionada
