# Nekodeus/neko-tamil6-zimage-turbo-v1

## Resumen

`Nekodeus/neko-tamil6-zimage-turbo-v1` es un LoRA (Low-Rank Adaptation) de personaje entrenado sobre el modelo de difusion `Tongyi-MAI/Z-Image-Turbo` para generar imagenes del actor indio Dhanush. Lo publica el usuario Nekodeus como parte de un conjunto denominado "Tamil Top-10", orientado a la generacion de retratos de figuras del cine tamil mediante un token disparador (`tamil6`).

El adaptador tiene un tamano de repositorio de 0,1 GB, lo que es coherente con un LoRA de dimension de red 16 y alfa 16. No es un modelo autonomo: requiere cargar el modelo base Z-Image-Turbo en un pipeline de `diffusers` o ComfyUI y aplicar el LoRA por encima. Su relevancia es acotada: se trata de un adaptador de nicho, con cero descargas y cero likes en el momento de la consulta, util para quien necesite generar imagenes consistentes de un personaje concreto con el modelo base citado.

Al estar entrenado sobre un modelo de difusion de texto a imagen, no dispone de capacidades de lenguaje, razonamiento, codigo ni tool calling; su unica funcion es la generacion de imagenes condicionada por prompt de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion Z-Image-Turbo (arquitectura `zimage` en ai-toolkit) |
| Parametros totales | no disponible (dimension de red 16, alfa 16; tamano de repo 0,1 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a un modelo de difusion) |
| Tipos de cuantizacion | no disponible para el LoRA; el entrenamiento uso base en 8 bits y fp16 |
| Idiomas soportados | no disponibles (el prompt se redacta en ingles en los ejemplos) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible explicitamente; libreria `diffusers` (pesos de LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de bajo rango aplicado sobre `Tongyi-MAI/Z-Image-Turbo`, un modelo de difusion de texto a imagen. Los hiperparametros declarados en la model card son: resolucion en buckets de 512 y 768, 2000 pasos de entrenamiento, dimension de red 16 y alfa 16, tasa de aprendizaje 1e-4, optimizador AdamW8bit con batch 1, precision fp16 con gradient checkpointing y base cuantizada a 8 bits. El entrenamiento se realizo en una GPU T4 en Kaggle con la herramienta `ostris ai-toolkit` (arquitectura `zimage`).

El dataset consta de 62 imagenes curadas de Dhanush, verificadas facialmente con OpenCV y etiquetadas con un pie de foto uniforme (`a photo of tamil6 person`). El conjunto publico de entrenamiento se referencia como `nekodeus/tamil-top10-v2`, subcarpeta `tamil6/`. No se documentan tecnicas adicionales como regularizacion por clase, decodificacion especulativa ni metodos de muestreo especificos; el unico mecanismo de activacion es el token disparador `tamil6` incluido en el prompt.

## Capacidades

- Generacion de imagenes de texto a imagen condicionada por prompt, limitada al personaje Dhanush cuando se incluye el token `tamil6`.
- Consistencia de identidad del personaje gracias al entrenamiento sobre 62 imagenes verificadas facialmente.
- Integracion con pipelines `diffusers` y con ComfyUI, segun indica la model card.
- Soporte de resoluciones de entrenamiento en buckets de 512 y 768.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni comportamiento de agente.
- No se documentan capacidades multilingues del prompt; los ejemplos estan en ingles.

## Casos de uso

- Retratos de estudio del personaje: usar el prompt `tamil6 Dhanush, portrait photo, studio lighting` para obtener retratos consistentes con la identidad entrenada, aprovechando que el LoRA fue entrenado con ese token disparador.
- Creacion de material promocional de fans: generar ilustraciones o posters con la cara del actor para proyectos personales no comerciales, dado que la licencia apache-2.0 del adaptador no exime de los derechos de imagen del personaje real.
- Pruebas de concepto de generacion de personajes: servir como plantilla para replicar el flujo de entrenamiento (ai-toolkit, 2000 pasos, dim/alpha 16) con otros personajes del conjunto Tamil Top-10.
- Prototipado de pipelines ComfyUI: validar la carga de LoRA sobre Z-Image-Turbo y el uso del token disparador antes de escalar a otros adaptadores.
- Generacion de variaciones de vestuario y escena: mantener la identidad del personaje mientras se cambia la descripcion de ropa, iluminacion o fondo en el prompt.
- Investigacion sobre personalizacion de modelos de difusion: analizar el efecto de 2000 pasos y rango 16 sobre la fidelidad de identidad en un dataset pequeno de 62 imagenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base Z-Image-Turbo y de la precision de carga. El LoRA en si ocupa aproximadamente 0,1 GB.
- GPU recomendadas: no disponible; el entrenamiento se realizo en una NVIDIA T4, lo que sugiere que la inferencia es viable en GPUs de gama media con suficiente VRAM para el modelo base.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; depende enteramente de los requisitos del modelo base Z-Image-Turbo.
- Opciones de despliegue: pipelines `diffusers` y ComfyUI, segun la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nekodeus/neko-tamil6-zimage-turbo-v1 | LoRA de personaje sobre Z-Image-Turbo | no disponible (repo 0,1 GB) | no aplica | apache-2.0 | Hugging Face, 0 descargas |
| Tongyi-MAI/Z-Image-Turbo | Modelo base de difusion texto a imagen | no disponible | no aplica | no disponible en la informacion | Hugging Face |
| Otros LoRA del conjunto Tamil Top-10 | LoRA de personaje sobre Z-Image-Turbo | no disponible | no aplica | no disponible | Hugging Face (dataset `nekodeus/tamil-top10-v2`) |

No se dispone de datos de rendimiento ni de parametros del modelo base en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Es un adaptador de nicho con cero descargas y cero likes en el momento de la consulta; no hay evidencia publica de calidad mas alla de las muestras incluidas en el repositorio.
- El dataset de entrenamiento es muy pequeno (62 imagenes) con pies de foto uniformes, lo que puede limitar la variedad de poses, expresiones y condiciones de iluminacion.
- Riesgo de sobreajuste al dataset y de degradacion de la identidad fuera de las resoluciones de entrenamiento (512/768).
- La generacion de imagenes de una persona real plantea cuestiones de derechos de imagen y consentimiento; la licencia apache-2.0 del adaptador no cubre esos derechos.
- La licencia del modelo base Z-Image-Turbo no se detalla en la informacion disponible y debe verificarse antes de uso comercial.
- No se documentan sesgos, idiomas de prompt soportados ni evaluaciones de seguridad.
- El token disparador `tamil6` es obligatorio para activar el personaje; sin el, el LoRA puede introducir artefactos no deseados.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-tamil6-zimage-turbo-v1
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/tamil-top10-v2
- Herramienta de entrenamiento: https://github.com/ostris/ai-toolkit
