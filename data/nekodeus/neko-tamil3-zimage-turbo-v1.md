# Nekodeus/neko-tamil3-zimage-turbo-v1

## Resumen

`Nekodeus/neko-tamil3-zimage-turbo-v1` es un LoRA de personaje (character LoRA) entrenado sobre el modelo base de generacion de imagenes `Tongyi-MAI/Z-Image-Turbo`. Lo publica el usuario Nekodeus dentro de un conjunto denominado "Tamil Top-10", y su proposito es reproducir el rostro del actor indio Ajith Kumar en imagenes generadas mediante texto, activando su presencia con el token disparador `tamil3`.

Tecnicamente no es un modelo completo, sino un adaptador de bajo rango (rank 16) de aproximadamente 0,1 GB que se carga sobre el checkpoint base mediante la libreria `diffusers` o en ComfyUI. El entrenamiento se realizo con 64 imagenes curadas y verificadas facialmente con OpenCV, durante 2000 pasos en una GPU T4 de Kaggle, usando `ai-toolkit` de ostris con la arquitectura `zimage`.

Su relevancia es acotada pero clara: demuestra el flujo completo de creacion de LoRA de personaje para la familia Z-Image-Turbo y publica tanto el dataset como las muestras de entrenamiento, lo que facilita reproducir o auditar el proceso. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion text-to-image; arquitectura del base no detallada en la informacion disponible |
| Parametros totales | No disponible (adaptador de ~0,1 GB en disco; rank 16) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo text-to-image) |
| Tipos de cuantizacion | El LoRA se distribuye en precision fp16; el base se entreno con cuantizacion de 8 bits, pero no se listan formatos de cuantizacion publicados |
| Idiomas soportados | No disponible (los prompts se escriben en texto libre; la model card usa ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de `diffusers` (formato exacto de fichero no disponible); compatible con ComfyUI |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 16, entrenado sobre el modelo base `Tongyi-MAI/Z-Image-Turbo` con la herramienta `ostris ai-toolkit` (arquitectura `zimage`). El entrenamiento uso resoluciones en buckets de 512 y 768 pixeles, 2000 pasos, tasa de aprendizaje 1e-4, optimizador AdamW8bit con batch size 1, precision fp16, gradient checkpointing y el modelo base cuantizado a 8 bits. Todo el proceso se ejecuto en una GPU T4 de Kaggle.

El dataset consta de 64 imagenes curadas de Ajith Kumar, verificadas facialmente con OpenCV y etiquetadas con un caption uniforme (`a photo of tamil3 person`). Forma parte del conjunto Tamil Top-10 y el dataset publico asociado es `nekodeus/tamil-top10-v2`, subcarpeta `tamil3/`. El repositorio incluye imagenes reales del conjunto de entrenamiento en la carpeta `samples/`. No se documentan tecnicas adicionales como decodificacion especulativa, atencion lineal ni etapas de RLHF/DPO (no aplicables a este tipo de adaptador).

## Capacidades

- Generacion de imagenes text-to-image condicionada por prompt, heredada del modelo base Z-Image-Turbo.
- Inyeccion de identidad de personaje: el token `tamil3` activa la representacion del rostro de Ajith Kumar aprendida del dataset.
- Combinable con otros LoRA y con prompts descriptivos de estilo, iluminacion y encuadre (por ejemplo, "portrait photo, studio lighting").
- Compatible con pipelines `diffusers` y con ComfyUI.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio: es un adaptador de generacion de imagenes.
- Capacidades multilingues no documentadas; los prompts de ejemplo estan en ingles.

## Casos de uso

- Generacion de retratos de personaje consistentes: usar el token `tamil3` junto a descripciones de encuadre e iluminacion para obtener variaciones del rostro de Ajith Kumar con identidad estable entre generaciones.
- Prototipado de carteles y material promocional de cine regional: el LoRA permite crear bocetos de carteles con la cara del actor antes de pasar a produccion grafica, reduciendo el coste de sesiones fotograficas preliminares.
- Creacion de fan art y contenido para redes sociales: al estar bajo Apache 2.0 y publicarse el dataset, es adecuado para comunidades que generan ilustraciones o montajes de homenaje.
- Investigacion sobre LoRA de personaje: el repositorio publica hiperparametros completos (rank, alpha, lr, pasos, buckets) y muestras del dataset, lo que lo convierte en una referencia reproducible para estudiar el ajuste fino de identidad facial con pocas imagenes.
- Evaluacion de pipelines de difusion: sirve como caso de prueba para validar la carga de LoRA en `diffusers` o ComfyUI y medir el impacto del adaptador en el modelo base Z-Image-Turbo.
- Generacion de avatares o ilustraciones personalizadas: combinando el token con estilos (ilustracion, comic, fotografia) se pueden producir avatares con la identidad aprendida para proyectos creativos.
- Base para ampliar el conjunto Tamil Top-10: el flujo y el dataset son reutilizables para entrenar LoRA de otros personajes con la misma receta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, similitud facial u otras) ni comparaciones con adaptadores similares.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Z-Image-Turbo, no del LoRA (0,1 GB adicionales). No se especifica el requisito del base en la informacion disponible.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA T4 (16 GB) con el base cuantizado a 8 bits; para inferencia se recomienda al menos una GPU con VRAM suficiente para el checkpoint base (no disponible el dato exacto).
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el entrenamiento con cuantizacion de 8 bits en T4 sugiere que es viable en GPUs de gama media, pero no hay datos de inferencia en RTX 4090 u otras.
- Opciones de despliegue: pipelines `diffusers` y ComfyUI (mencionados en la model card). No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros LoRA de personaje ni adaptadores comparables de la familia Z-Image-Turbo con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: requiere cargar `Tongyi-MAI/Z-Image-Turbo` como base; sin el, no funciona.
- El dataset es pequeno (64 imagenes) y los captions son un stub uniforme (`a photo of tamil3 person`), lo que puede limitar la variedad de poses, angulos y expresiones aprendidas.
- Riesgo de sobreajuste a las condiciones de las imagenes de entrenamiento (iluminacion, encuadre, resolucion 512/768).
- La identidad aprendida corresponde a una persona real (Ajith Kumar): el uso comercial o publicitario del rostro puede requerir derechos de imagen independientes de la licencia Apache 2.0 del adaptador.
- No hay evaluacion cuantitativa publicada de fidelidad facial ni de calidad de generacion.
- El modelo base puede heredar sesgos de su dataset de entrenamiento; no se documentan analisis de sesgo.
- Idiomas y comportamiento multilingue de los prompts no documentados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-tamil3-zimage-turbo-v1
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Dataset publico asociado: `nekodeus/tamil-top10-v2` (subcarpeta `tamil3/`), referenciado en la model card
- Muestras de entrenamiento: carpeta `samples/` dentro del repositorio de Hugging Face
