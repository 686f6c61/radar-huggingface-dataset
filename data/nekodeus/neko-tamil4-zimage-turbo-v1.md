# Nekodeus/neko-tamil4-zimage-turbo-v1

## Resumen

neko-tamil4-zimage-turbo-v1 es un LoRA (Low-Rank Adaptation) de personaje entrenado sobre el modelo base de generacion de imagenes Tongyi-MAI/Z-Image-Turbo. Lo publica el usuario Nekodeus en Hugging Face y su proposito es reproducir el rostro de la persona identificada como "Suriya" mediante el token disparador `tamil4`. Forma parte del conjunto "Tamil Top-10", una coleccion de LoRAs de personajes del mismo autor.

El repositorio pesa aproximadamente 0,1 GB, lo que confirma que se trata de un adaptador de bajo rango y no de un modelo completo: los pesos del modelo base (Z-Image-Turbo) no se incluyen y deben cargarse por separado. El entrenamiento se realizo con 75 imagenes curadas, 2000 pasos y una dimension de red de 16 con alpha 16, sobre una GPU T4 en Kaggle y con la herramienta ostris ai-toolkit (arquitectura `zimage`).

Su relevancia es limitada pero concreta: demuestra un flujo reproducible de fine-tuning de personajes sobre Z-Image-Turbo con recursos de gama media (T4, cuantizacion de 8 bits y gradient checkpointing), y publica el dataset de entrenamiento en abierto. La licencia es Apache 2.0 y el pipeline declarado es text-to-image.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion Tongyi-MAI/Z-Image-Turbo; arquitectura interna del adaptador no detallada |
| Parametros totales | no disponible (adaptador de ~0,1 GB en disco; parametros exactos no publicados) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo text-to-image; no hay ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible para el LoRA; el entrenamiento uso base en 8 bits y fp16 |
| Idiomas soportados | no disponible (no se declaran idiomas; el prompt de ejemplo esta en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria diffusers); tamano del repo 0,1 GB |

## Arquitectura y entrenamiento

El artefacto es un LoRA de personaje, no un modelo de lenguaje ni un modelo de difusion completo. Se aplica sobre Tongyi-MAI/Z-Image-Turbo y se carga con el pipeline de diffusers o ComfyUI correspondiente a Z-Image-Turbo. Los hiperparametros publicados en la model card son: resolucion en buckets de 512 y 768, 2000 pasos de entrenamiento, dimension de red 16, alpha 16, tasa de aprendizaje 1e-4, optimizador AdamW8bit con batch 1, precision fp16, gradient checkpointing y base cuantizada a 8 bits. El entrenamiento se ejecuto en una GPU T4 de Kaggle con ostris ai-toolkit, arquitectura `zimage`.

El dataset consta de 75 imagenes curadas de Suriya, verificadas de forma automatica con OpenCV para comprobar el rostro y etiquetadas con un pie de foto uniforme ("a photo of tamil4 person"). El dataset publico asociado es `nekodeus/tamil-top10-v2`, subcarpeta `tamil4/`. El repositorio incluye muestras reales del conjunto de entrenamiento en la carpeta `samples/`. No se documenta el uso de tecnicas de regularizacion adicionales, tecnicas de captioning sofisticado ni etapas de refinamiento posteriores al entrenamiento.

## Capacidades

- Generacion de imagenes de retrato de la persona "Suriya" condicionada por el token disparador `tamil4`.
- Integracion con pipelines text-to-image basados en Z-Image-Turbo (diffusers y ComfyUI).
- Reproduccion de identidad facial con un dataset reducido (75 imagenes).
- Composicion de la identidad con prompts genericos de estilo, iluminacion y encuadre (el ejemplo de la model card es "tamil4 Suriya, portrait photo, studio lighting").
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de texto.
- No se declaran capacidades de vision, audio ni modo thinking.

## Casos de uso

- Generacion de retratos de personaje consistentes: usar el token `tamil4` junto con descripciones de iluminacion y encuadre para obtener variaciones de un mismo rostro en un pipeline de Z-Image-Turbo, aprovechando que el LoRA fija la identidad con solo 75 imagenes de referencia.
- Creacion de storyboards y concept art: insertar `tamil4` en prompts de escena para mantener al personaje coherente entre planos de una narrativa visual, algo util en preproduccion de cortos o comics.
- Prototipado de avatares para redes o aplicaciones: generar retratos estilizados del personaje con distintos fondos y expresiones usando el LoRA sobre el modelo base en ComfyUI.
- Investigacion sobre fine-tuning de bajo rango: el repositorio documenta hiperparametros completos (2000 pasos, dim/alpha 16, lr 1e-4, AdamW8bit, T4 con 8 bits) y publica el dataset, lo que sirve como referencia reproducible para entrenar LoRAs de personaje en hardware modesto.
- Evaluacion de datasets de identidad: al estar disponible `nekodeus/tamil-top10-v2` con la subcarpeta `tamil4/`, se puede auditar la calidad del conjunto (75 imagenes verificadas con OpenCV) y comparar resultados con otros LoRAs del mismo autor.
- Generacion de material promocional o fan art: aplicar el LoRA en prompts de estilo fotografico o ilustrado para producir imagenes del personaje en contextos variados, siempre que se respete la licencia Apache 2.0 y las consideraciones sobre derechos de imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Depende del modelo base Z-Image-Turbo, no del LoRA, cuyo peso en disco es de unos 0,1 GB.
- GPU recomendadas: no disponible. El entrenamiento se realizo en una NVIDIA T4 con base cuantizada a 8 bits, gradient checkpointing y fp16, lo que indica que el flujo de entrenamiento cabe en GPUs de gama media con 16 GB de VRAM.
- Cabe en GPU de consumo: no confirmado para inferencia del modelo base; el adaptador en si ocupa muy poco (0,1 GB) y puede cargarse en cualquier GPU que soporte Z-Image-Turbo.
- Opciones de despliegue: diffusers y ComfyUI, segun la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones comparables de otros LoRAs de personaje sobre Z-Image-Turbo en la informacion proporcionada. La unica referencia interna es el resto del conjunto "Tamil Top-10" del mismo autor (dataset `nekodeus/tamil-top10-v2`), del que no se detallan metricas.

| Modelo | Base | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| neko-tamil4-zimage-turbo-v1 | Tongyi-MAI/Z-Image-Turbo | LoRA de personaje | no disponible (~0,1 GB) | no aplica | apache-2.0 | Hugging Face |
| Otros LoRAs del set Tamil Top-10 | Tongyi-MAI/Z-Image-Turbo | LoRA de personaje | no disponible | no aplica | no disponible | dataset `nekodeus/tamil-top10-v2` |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un LoRA de personaje sobre una persona real identificada ("Suriya"): su uso puede afectar a derechos de imagen y publicidad, y la licencia Apache 2.0 del adaptador no resuelve por si sola esas cuestiones.
- El dataset de entrenamiento es muy pequeno (75 imagenes) y con un pie de foto uniforme ("a photo of tamil4 person"), lo que limita la variedad de poses, expresiones e iluminaciones y puede favorecer el sobreajuste.
- No se documentan evaluaciones cuantitativas ni comparativas; no hay evidencia publicada de fidelidad de identidad ni de robustez ante prompts fuera de distribucion.
- El token `tamil4` es obligatorio para activar el personaje; sin el, el LoRA puede introducir sesgos no deseados en las generaciones.
- El repositorio no incluye el modelo base: es necesario descargar Tongyi-MAI/Z-Image-Turbo por separado y respetar su licencia.
- El modelo no tiene capacidades de texto, razonamiento, codigo ni tool calling; cualquier expectativa en ese sentido es erronea.
- No se declaran idiomas soportados ni se especifica el comportamiento con prompts en castellano.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.
- No se detallan requisitos de hardware para inferencia ni latencias, lo que dificulta planificar un despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-tamil4-zimage-turbo-v1
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/tamil-top10-v2
- Muestras del entrenamiento: https://huggingface.co/Nekodeus/neko-tamil4-zimage-turbo-v1/tree/main/samples
- Herramienta de entrenamiento (ostris ai-toolkit): https://github.com/ostris/ai-toolkit
