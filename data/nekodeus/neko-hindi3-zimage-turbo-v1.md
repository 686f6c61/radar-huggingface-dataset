# Nekodeus/neko-hindi3-zimage-turbo-v1

## Resumen

`Nekodeus/neko-hindi3-zimage-turbo-v1` es un LoRA de personaje (character LoRA) entrenado sobre el modelo de difusion texto-a-imagen `Tongyi-MAI/Z-Image-Turbo`. Lo publica el usuario Nekodeus dentro de su conjunto "Hindi Top-10" y su proposito es reproducir la identidad facial del actor Aamir Khan a partir de la palabra clave (trigger token) `hindi3`. No es un modelo base autonomo: es un adaptador de bajo rango que requiere cargarse junto al checkpoint Z-Image-Turbo para funcionar.

El adaptador se entreno con 38 imagenes curadas y verificadas facialmente con OpenCV, con un pie de foto uniforme (`a photo of hindi3 person`), durante 2000 pasos con dimension y alpha de red de 16, learning rate de 1e-4 y precision fp16 con cuantizacion de 8 bits sobre una GPU T4 en Kaggle, usando `ostris ai-toolkit` (arquitectura `zimage`). El repositorio ocupa 0,1 GB e incluye imagenes de muestra del propio conjunto de entrenamiento.

Su relevancia es acotada: se trata de un adaptador experimental de nicho, con 0 descargas y 0 likes en el momento de la consulta, orientado a flujos de generacion de retratos en ComfyUI o pipelines `diffusers`. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion texto-a-imagen Z-Image-Turbo; arquitectura de red `zimage` |
| Parametros totales | No disponible (dimension de red 16, alpha 16; no se indica el numero de parametros del adaptador) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de generacion de imagen; no hay contexto de texto) |
| Tipos de cuantizacion | El adaptador se entreno con base cuantizada a 8 bits; no se documentan formatos de cuantizacion publicados para el LoRA |
| Idiomas soportados | No disponible (los prompts se redactan en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de LoRA para `diffusers` (compatible con ComfyUI); formato de fichero concreto no disponible |
| Modelo base | Tongyi-MAI/Z-Image-Turbo |
| Trigger token | `hindi3` |
| Tamano del repositorio | 0,1 GB |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango bajo (network dim 16, alpha 16) inyectado en el modelo de difusion Z-Image-Turbo de Tongyi-MAI. El entrenamiento se realizo con `ostris ai-toolkit` usando la arquitectura `zimage`, con resoluciones en buckets de 512 y 768 pixeles, 2000 pasos, batch size 1, optimizador AdamW8bit, learning rate 1e-4, precision fp16, gradient checkpointing y la base cuantizada a 8 bits. Todo el proceso se ejecuto en una GPU NVIDIA T4 en Kaggle.

El conjunto de datos consta de 38 imagenes de Aamir Khan, filtradas mediante verificacion facial con OpenCV y etiquetadas con un pie de foto uniforme (`a photo of hindi3 person`). El dataset publico asociado es `nekodeus/hindi-top10-v2`, en la subcarpeta `hindi3/`. No se documenta el numero de tokens ni el uso de tecnicas de refinamiento como RLHF o DPO, algo que no aplica a un adaptador de difusion de este tipo. Tampoco se especifican innovaciones tecnicas adicionales mas alla del propio esquema LoRA.

## Capacidades

- Generacion de imagenes texto-a-imagen condicionada a la identidad de Aamir Khan mediante el token `hindi3`.
- Reproduccion de retratos fotorrealistas del personaje en distintos encuadres y condiciones de iluminacion (la model card muestra ejemplos de retrato con iluminacion de estudio).
- Integracion como adaptador sobre el pipeline Z-Image-Turbo en `diffusers` y en ComfyUI.
- Control de estilo y escena mediante el prompt de texto, siempre que se incluya el trigger token.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues documentadas, al no ser un modelo de lenguaje.
- No se documentan modos especiales como thinking mode, vision de entrada o audio.

## Casos de uso

- Generacion de retratos de personaje en proyectos creativos: cargando el LoRA sobre Z-Image-Turbo y usando el prompt `hindi3 Aamir Khan, portrait photo, studio lighting` se obtienen imagenes consistentes de la identidad entrenada, util para ilustracion o storyboards.
- Prototipado de concept art y previsualizacion de casting: permite generar variaciones de un personaje concreto en distintas escenas antes de producir material final, gracias a la consistencia facial que aporta el LoRA.
- Creacion de material editorial o de fan art: el adaptador facilita generar ilustraciones o portadas con una identidad reconocible sin necesidad de reentrenar el modelo base.
- Flujos de trabajo en ComfyUI: el LoRA se puede insertar como nodo de carga de adaptador en grafos existentes de generacion de imagen, combinado con otros LoRAs de estilo o composicion.
- Investigacion sobre personalizacion de modelos de difusion: el repositorio incluye el dataset publico `nekodeus/hindi-top10-v2` y las muestras de entrenamiento, lo que permite reproducir o comparar el proceso de entrenamiento de un character LoRA con 38 imagenes.
- Experimentos de verificacion facial automatizada: al haberse filtrado el dataset con OpenCV, el adaptador sirve como caso de estudio de pipelines de curacion de datos para LoRAs de identidad.
- Generacion de variaciones de retrato para pruebas de concepto en diseno grafico: cambios de iluminacion, encuadre o vestuario mediante el prompt manteniendo el trigger token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, similitud facial u otras) ni comparaciones con adaptadores similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para este LoRA; depende del modelo base Z-Image-Turbo. El adaptador en si ocupa una fraccion del repositorio de 0,1 GB.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA T4, lo que indica que el flujo de entrenamiento cabe en GPU de gama media con cuantizacion de 8 bits. Para inferencia se recomienda una GPU con al menos 8-12 GB de VRAM, aunque no se documenta una cifra oficial.
- Cabe en GPU consumer: si, previsiblemente en tarjetas como RTX 3060, 4060 Ti, 4070 o superiores, siempre que el modelo base Z-Image-Turbo quepa con la cuantizacion adecuada; no hay confirmacion oficial en la informacion disponible.
- Opciones de despliegue: `diffusers` (libreria declarada en los tags) y ComfyUI (mencionado en la model card); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Nekodeus/neko-hindi3-zimage-turbo-v1 | LoRA de personaje sobre Z-Image-Turbo | No disponible (dim/alpha 16) | No aplica | Sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Otros LoRAs del set Hindi Top-10 (p. ej. subcarpetas de `nekodeus/hindi-top10-v2`) | LoRA de personaje | No disponible | No aplica | No disponible | No disponible | Dataset publico en Hugging Face |
| Adaptadores de personaje sobre otros modelos de difusion (p. ej. LoRAs sobre SDXL o Flux) | LoRA de personaje | Variable | No aplica | No disponible en esta ficha | Variable segun base | Amplia disponibilidad en Hugging Face y Civitai |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; la informacion proporcionada solo describe este adaptador y su modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan, pero un LoRA entrenado con 38 imagenes de una unica persona puede sobrerrepresentar poses, iluminaciones y angulos presentes en el dataset.
- Riesgo de alucinacion: no aplica en el sentido de un LLM, pero el modelo puede generar rasgos faciales inconsistentes o artefactos en angulos no cubiertos por las imagenes de entrenamiento.
- Limitaciones de contexto o idioma: no hay contexto de texto; los prompts de ejemplo estan en ingles y no se documenta soporte multilingue.
- Restricciones de licencia para uso comercial: la licencia declarada es Apache 2.0, pero el LoRA reproduce la imagen de una persona real (Aamir Khan), lo que puede implicar restricciones de derechos de imagen o publicidad no cubiertas por la licencia del software.
- Caveat para produccion: el repositorio tiene 0 descargas y 0 likes, fue creado y actualizado el mismo dia (15 de diciembre de 2026) y no incluye evaluacion cuantitativa; no se recomienda su uso en produccion sin validacion propia.
- El adaptador requiere el modelo base `Tongyi-MAI/Z-Image-Turbo`; no es funcional de forma autonoma.
- No se documenta el formato exacto de los pesos ni instrucciones detalladas de carga mas alla de la referencia generica a `diffusers` y ComfyUI.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-hindi3-zimage-turbo-v1
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Dataset publico de entrenamiento: `nekodeus/hindi-top10-v2` (subcarpeta `hindi3/`)
- Muestras de entrenamiento: carpeta `samples/` dentro del repositorio del LoRA
- Herramienta de entrenamiento: ostris ai-toolkit (arquitectura `zimage`)
