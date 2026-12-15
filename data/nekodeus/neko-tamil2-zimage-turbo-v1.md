# Nekodeus/neko-tamil2-zimage-turbo-v1

## Resumen

Nekodeus/neko-tamil2-zimage-turbo-v1 es un LoRA de personaje entrenado sobre el modelo de difusion Tongyi-MAI/Z-Image-Turbo, publicado por el usuario Nekodeus. Su proposito es fijar la identidad facial del actor indio Kamal Haasan en la generacion de imagenes texto-a-imagen, activandose mediante el token disparador `tamil2` en el prompt.

No es un modelo base autonomo, sino un adaptador de rango bajo (LoRA) de aproximadamente 0,1 GB que se carga sobre Z-Image-Turbo en pipelines de diffusers o ComfyUI. Forma parte del conjunto "Tamil Top-10" del autor, cuyo dataset publico de entrenamiento es `nekodeus/tamil-top10-v2` (subcarpeta `tamil2/`), con 30 imagenes verificadas facialmente con OpenCV.

Su relevancia es acotada: se trata de un adaptador especializado de nicho para generacion de retratos de una celebridad concreta, con licencia Apache 2.0 y sin datos publicados de rendimiento cuantitativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion texto-a-imagen (base: Tongyi-MAI/Z-Image-Turbo) |
| Parametros totales | no disponible (adaptador LoRA; dim/alpha 16/16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de generacion de imagenes) |
| Tipos de cuantizacion | no disponible para el LoRA; el base se entrenó con cuantizacion de 8 bits |
| Idiomas soportados | no disponibles (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos de diffusers (repositorio de 0,1 GB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango bajo con dimension de red y alpha de 16, entrenado sobre el modelo base Z-Image-Turbo con la herramienta ostris ai-toolkit (arquitectura `zimage`). El entrenamiento se realizo en una GPU T4 de Kaggle con precision fp16, gradient checkpointing y el modelo base cuantizado a 8 bits, usando el optimizador AdamW8bit con batch 1 y una tasa de aprendizaje de 1e-4.

El dataset consta de 30 imagenes curadas de Kamal Haasan, verificadas facialmente con OpenCV y etiquetadas con un caption uniforme (`a photo of tamil2 person`). Se entrenaron 2000 pasos con buckets de resolucion 512/768. No se documentan innovaciones tecnicas adicionales ni detalles sobre el proceso de capturado de datos mas alla de la verificacion facial.

## Capacidades

- Generacion de imagenes texto-a-imagen de retratos del actor Kamal Haasan, activada con el token `tamil2`.
- Integracion con pipelines de diffusers y ComfyUI sobre el modelo base Z-Image-Turbo.
- Condicionamiento de identidad facial mediante LoRA de bajo rango (dim/alpha 16).
- Entrenado con buckets de resolucion 512 y 768, por lo que la resolucion de salida depende del pipeline base.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo de generacion de imagenes.
- No dispone de modo thinking ni de capacidades de vision o audio.

## Casos de uso

- Generacion de retratos de fans: el LoRA permite producir imagenes del actor con el token `tamil2` en el prompt, util para contenido de homenaje o ilustracion personal.
- Prototipado de personajes en produccion audiovisual: sirve para explorar variaciones de vestuario e iluminacion de un personaje concreto antes de un rodaje o diseño final.
- Creacion de avatares y contenido para redes sociales: se pueden generar retratos estilizados con control de identidad gracias al LoRA entrenado sobre 30 imagenes verificadas.
- Pruebas de pipelines de difusion: al ser un LoRA ligero (0,1 GB), es util para validar la carga de adaptadores en diffusers o ComfyUI con un caso de personaje concreto.
- Investigacion sobre LoRA de identidad facial: el repositorio publica las imagenes de entrenamiento en `samples/` y el dataset en `nekodeus/tamil-top10-v2`, lo que permite reproducir o comparar el proceso de entrenamiento.
- Generacion de material editorial ilustrativo: retratos con iluminacion de estudio (segun el ejemplo de prompt de la model card) para articulos o piezas graficas sobre cine indio.
- Experimentacion con buckets de resolucion 512/768: permite evaluar el comportamiento del adaptador a distintas resoluciones dentro del pipeline base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica para el LoRA; depende del modelo base Z-Image-Turbo y de la cuantizacion empleada. El entrenamiento se realizo en una T4 con el base cuantizado a 8 bits.
- GPU recomendadas: no disponible. El autor entrenó en una GPU T4 de Kaggle, lo que sugiere que la inferencia con el base cuantizado es viable en GPUs de gama media.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el tamaño del adaptador (0,1 GB) es minimo, pero el requisito real lo marca el modelo base.
- Opciones de despliegue: pipelines de diffusers y ComfyUI, segun la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el adaptador se apoya en el modelo base Tongyi-MAI/Z-Image-Turbo:

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nekodeus/neko-tamil2-zimage-turbo-v1 | LoRA de personaje sobre Z-Image-Turbo | no disponible (dim/alpha 16) | no aplica | Apache 2.0 | Hugging Face |
| Tongyi-MAI/Z-Image-Turbo | Modelo base texto-a-imagen | no disponible | no aplica | no disponible en la informacion | Hugging Face |
| Otros LoRA de personaje | Adaptadores LoRA | no disponible | no aplica | variable | no disponible |

## Limitaciones y advertencias

- Es un LoRA de nicho entrenado sobre 30 imagenes de una unica persona; la fidelidad fuera de ese dominio o con prompts muy alejados del caption de entrenamiento puede degradarse.
- El caption de entrenamiento es uniforme (`a photo of tamil2 person`), lo que puede limitar la capacidad de control fino sobre atributos como edad, expresion o vestuario.
- Riesgo de alucinacion visual y de artefactos faciales propio de los modelos de difusion, especialmente a resoluciones fuera de los buckets 512/768.
- Uso de la imagen de una persona real: existen implicaciones de derechos de imagen y de posible generacion de contenido no consentido; la licencia Apache 2.0 no exime de esas obligaciones.
- No hay datos publicados de benchmarks, latencia ni requisitos de hardware verificados para el adaptador.
- El idioma de los prompts no esta documentado; los ejemplos de la model card estan en ingles.
- El modelo base Z-Image-Turbo no incluye informacion de licencia en la informacion proporcionada, por lo que conviene verificar sus terminos antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-tamil2-zimage-turbo-v1
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/tamil-top10-v2
- Muestras de entrenamiento: https://huggingface.co/Nekodeus/neko-tamil2-zimage-turbo-v1/tree/main/samples
- Herramienta de entrenamiento: ostris ai-toolkit (arquitectura `zimage`)
