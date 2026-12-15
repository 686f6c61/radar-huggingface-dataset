# Nekodeus/neko-tamil8-zimage-turbo-v1

## Resumen

neko-tamil8-zimage-turbo-v1 es un LoRA de personaje (character LoRA) entrenado por el usuario Nekodeus sobre el modelo base de generacion de imagenes Tongyi-MAI/Z-Image-Turbo. Su funcion es fijar la identidad visual de la actriz Trisha Krishnan para que el pipeline de text-to-image genere retratos coherentes con su rostro cuando se incluye el token disparador `tamil8` en el prompt. No es un modelo completo, sino un adaptador de bajo rango que se carga junto al modelo base mediante la libreria diffusers o ComfyUI.

El adaptador se entreno con 59 imagenes curadas y verificadas facialmente con OpenCV, etiquetadas con un caption uniforme, durante 2000 pasos con dimension y alpha de red de 16. Forma parte de un conjunto denominado Tamil Top-10, del que el autor publica el dataset de entrenamiento como `nekodeus/tamil-top10-v2`. El repositorio ocupa 0,1 GB e incluye muestras del conjunto de entrenamiento en la carpeta `samples/`.

Su relevancia es acotada: se trata de un adaptador de nicho, sin descargas ni likes en el momento de la consulta, orientado a la generacion de retratos de una celebridad concreta dentro del ecosistema Z-Image-Turbo. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion Z-Image-Turbo; arquitectura interna del adaptador: red de dimension 16, alpha 16 |
| Parametros totales | no disponible (solo se indica la dimension de red del LoRA: 16) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo text-to-image; el limite lo marca el codificador de texto del modelo base, no disponible) |
| Tipos de cuantizacion | el entrenamiento uso fp16 con base cuantizada a 8 bits; no se detallan cuantizaciones de inferencia del adaptador |
| Idiomas soportados | no disponibles (los prompts de ejemplo estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible en la informacion proporcionada; el repo usa la libreria diffusers y ocupa 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un LoRA de personaje, no una red completa. Se entrena sobre el modelo base Tongyi-MAI/Z-Image-Turbo, un modelo de difusion text-to-image, y se integra en el pipeline de diffusers o ComfyUI del modelo base. El adaptador tiene dimension de red 16 y alpha 16, lo que determina la intensidad y capacidad del ajuste sobre los pesos del modelo base.

El entrenamiento se realizo con 59 imagenes de Trisha Krishnan, filtradas mediante verificacion facial con OpenCV y etiquetadas con un caption uniforme ("a photo of tamil8 person"). Se usaron buckets de resolucion 512/768, 2000 pasos, tasa de aprendizaje 1e-4, optimizador AdamW8bit con batch 1, precision fp16 con gradient checkpointing y base cuantizada a 8 bits. La herramienta empleada fue ostris ai-toolkit con la arquitectura `zimage`, ejecutada en una GPU T4 de Kaggle. No se documentan tecnicas de regularizacion adicionales, aumentado de datos ni validacion cuantitativa del ajuste.

## Capacidades

- Generacion de imagenes text-to-image condicionada por el modelo base Z-Image-Turbo.
- Fijacion de identidad facial de una persona concreta (Trisha Krishnan) mediante el token disparador `tamil8`.
- Composicion de retratos y escenas con control por prompt (por ejemplo, "portrait photo, studio lighting").
- Integracion con pipelines diffusers y ComfyUI.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking; son capacidades ajenas a un adaptador de difusion de este tipo.
- Capacidades multilingues: no disponibles; los ejemplos de prompt estan en ingles.

## Casos de uso

- Generacion de retratos de fans y contenido editorial: el LoRA permite producir imagenes coherentes con el rostro de Trisha Krishnan introduciendo `tamil8` en el prompt, util para ilustraciones, posters o material promocional no comercial.
- Creacion de avatares y personajes recurrentes: al fijar una identidad concreta, se pueden generar variaciones de vestuario, iluminacion y encuadre manteniendo consistencia facial entre imagenes.
- Prototipado de storyboards y concept art: combinado con el modelo base Z-Image-Turbo, sirve para generar rapidamente escenas con un personaje reconocible antes de pasar a produccion.
- Investigacion sobre LoRA de personajes: el repositorio documenta el dataset, los hiperparametros y las muestras, por lo que es un caso reproducible para estudiar el ajuste de identidad con pocas imagenes (59) y 2000 pasos.
- Pruebas de pipelines diffusers/ComfyUI: util como caso de prueba para validar la carga de adaptadores LoRA sobre Z-Image-Turbo y el uso de tokens disparadores.
- Generacion de material para redes sociales: imagenes estilizadas de la celebridad para publicaciones, siempre respetando las restricciones legales de imagen y derechos de personalidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, similitud facial, etc.) ni comparaciones con otros LoRA.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base Z-Image-Turbo y de la resolucion de salida, no del LoRA (0,1 GB de pesos).
- GPU recomendadas: no disponibles; el entrenamiento se realizo en una T4 de Kaggle con base cuantizada a 8 bits, lo que sugiere que el ajuste es viable en GPUs de gama media.
- Cabe en GPU consumer: no confirmado en la informacion; el adaptador en si es ligero, pero el requisito real lo marca el modelo base.
- Opciones de despliegue: pipelines diffusers y ComfyUI, segun la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros LoRA de personaje ni modelos comparables sobre Z-Image-Turbo con datos de parametros, contexto, rendimiento o licencia que permitan una comparativa rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con 59 imagenes de una sola persona, el LoRA puede reproducir sesgos de iluminacion, pose y estilo presentes en ese conjunto.
- Riesgo de alucinacion: no aplica en el sentido de texto; en generacion de imagenes existe riesgo de artefactos faciales y de deriva de identidad fuera de las condiciones de entrenamiento.
- Limitaciones de contexto o idioma: no disponibles; los prompts de ejemplo estan en ingles y el token disparador `tamil8` es obligatorio para activar el personaje.
- Restricciones de licencia: Apache 2.0 en el adaptador, pero el uso de la imagen de una persona real (Trisha Krishnan) puede estar sujeto a derechos de personalidad e imagen segun la jurisdiccion; la licencia no cubre esos derechos.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, sin validacion externa; el caption uniforme ("a photo of tamil8 person") limita el control fino sobre atributos; no se documentan pruebas de robustez ni de generalizacion.
- El modelo base Tongyi-MAI/Z-Image-Turbo impone sus propios requisitos de licencia y hardware, que deben verificarse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nekodeus/neko-tamil8-zimage-turbo-v1
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Dataset de entrenamiento citado: https://huggingface.co/datasets/nekodeus/tamil-top10-v2
- Herramienta de entrenamiento: ostris ai-toolkit (arquitectura `zimage`); no se proporciona URL en la informacion disponible.
- Muestras del conjunto de entrenamiento: carpeta `samples/` dentro del repositorio.
