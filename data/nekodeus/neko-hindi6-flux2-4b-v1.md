# Nekodeus/neko-hindi6-flux2-4b-v1

## Resumen

`Nekodeus/neko-hindi6-flux2-4b-v1` es un LoRA de personaje (character LoRA) para generacion de imagenes a partir de texto, entrenado sobre el modelo base `black-forest-labs/FLUX.2-klein-base-4B`. Lo publica el usuario Nekodeus como parte del conjunto "Hindi Top-10", una coleccion de adaptadores de bajo rango orientados a reproducir el rostro de celebridades indias; en este caso, Priyanka Chopra. El adaptador se activa mediante el token disparador `hindi6` incluido en el prompt.

El modelo resuelve un problema muy concreto: fijar la identidad facial de una persona concreta en un pipeline de difusion FLUX.2 de 4B parametros, sin necesidad de reentrenar el modelo base ni de usar tecnicas de edicion por imagen. Al ser un LoRA de dimension 16 sobre un backbone relativamente pequeno (4B, con codificador de texto Qwen3-4B), el coste de inferencia anadido es minimo y el adaptador ocupa apenas 0,1 GB en el repositorio.

Es relevante ahora porque FLUX.2-klein-base-4B es una de las variantes abiertas mas ligeras de la familia FLUX.2, lo que permite entrenar y ejecutar LoRAs de personaje en hardware consumer (el autor lo entreno en una GPU T4 de Kaggle). La ficha documenta sus especificaciones, su proceso de entrenamiento y sus limitaciones, dado que la informacion publicada por el autor es breve.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion FLUX.2-klein-base-4B; el backbone usa un codificador de texto Qwen3-4B |
| Parametros totales | No disponible (el LoRA tiene dimension de red 16 y alpha 16; el modelo base es de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | Base entrenado en fp16 con cuantizacion de 8 bits; no se documentan formatos de cuantizacion del adaptador |
| Idiomas soportados | No disponibles (el prompt de entrenamiento usa frases en ingles: "a photo of hindi6 person") |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de LoRA para diffusers (libreria `diffusers`; compatible con ComfyUI segun la model card) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 (dim/alpha 16/16) aplicado sobre `black-forest-labs/FLUX.2-klein-base-4B`, un modelo de difusion de 4B parametros que emplea Qwen3-4B como codificador de texto. El entrenamiento se realizo con la herramienta `ostris ai-toolkit` (arquitectura `flux2_klein_4b`) en una GPU T4 de Kaggle, durante 2000 pasos, con resolucion en buckets de 512/768, tasa de aprendizaje 1e-4, optimizador AdamW8bit, batch size 1, precision fp16, gradient checkpointing y el modelo base cuantizado a 8 bits.

El dataset consta de 28 imagenes curadas de Priyanka Chopra, verificadas facialmente con OpenCV y etiquetadas con un caption uniforme y generico (`a photo of hindi6 person`). El conjunto de datos publico asociado es `nekodeus/hindi-top10-v2`, en la subcarpeta `hindi6/`. No se documenta el uso de tecnicas de regularizacion como prior preservation, ni de RLHF/DPO (no aplica en un modelo de difusion).

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) mediante el pipeline de FLUX.2-4B.
- Fijacion de identidad facial: reproduce el rostro de Priyanka Chopra cuando se incluye el token `hindi6` en el prompt.
- Integracion con pipelines de `diffusers` y con ComfyUI.
- Control de estilo y composicion mediante el prompt (por ejemplo, "portrait photo, studio lighting").
- No soporta tool calling, agentes, razonamiento multi-paso ni entrada multimodal adicional (es un LoRA de difusion, no un LLM).
- Capacidad multilingue no documentada; el unico idioma evidenciado en el entrenamiento es el ingles.

## Casos de uso

- Generacion de retratos de personaje consistente: usar el prompt `hindi6 Priyanka Chopra, portrait photo, studio lighting` para obtener imagenes con identidad facial estable en distintas poses y escenarios.
- Prototipado de conceptos visuales en produccion audiovisual: generar keyframes o storyboards con un personaje reconocible antes de rodar o contratar a una actriz.
- Creacion de contenido editorial y de entretenimiento: ilustraciones para articulos, portadas o piezas de redes sociales con una celebridad concreta, siempre que se respeten los derechos de imagen.
- Pruebas de pipeline de difusion en hardware modesto: al ser un LoRA sobre un modelo 4B, sirve para validar flujos de trabajo en ComfyUI o diffusers en GPUs consumer.
- Investigacion sobre tecnicas de personalizacion (LoRA de personaje): el repositorio incluye las muestras del entrenamiento en `samples/`, lo que permite reproducir y comparar hiperparametros (rango 16, 2000 pasos, lr 1e-4).
- Generacion de variaciones de estilo sobre un personaje fijo: combinando el LoRA con prompts de estilo (ilustracion, fotografia, cinematografico) para explorar direcciones visuales.
- Base para futuros LoRAs del conjunto "Hindi Top-10": el dataset publico `nekodeus/hindi-top10-v2` permite entrenar adaptadores similares para otras celebridades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, similitud facial) ni comparaciones con otros LoRAs de personaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un LoRA sobre un modelo base de 4B, la VRAM vendra determinada por el pipeline FLUX.2-4B (tipicamente entre 8 y 24 GB segun cuantizacion y resolucion, aunque el autor no publica cifras).
- GPU recomendadas: no especificadas por el autor. El entrenamiento se realizo en una NVIDIA T4 (16 GB), lo que indica que el flujo completo cabe en una GPU de gama media.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 16 GB o mas (RTX 4080/4090), aunque no hay datos confirmados en la model card.
- Opciones de despliegue: `diffusers` (libreria declarada) y ComfyUI (mencionado en la model card). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros base | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nekodeus/neko-hindi6-flux2-4b-v1 | LoRA de personaje sobre FLUX.2-4B | 4B (base) | Buckets 512/768 en entrenamiento | Apache 2.0 | Hugging Face |
| Otros LoRAs del set Hindi Top-10 (Nekodeus) | LoRA de personaje sobre FLUX.2-4B | 4B (base) | No disponible | Apache 2.0 (segun el repo) | Hugging Face |
| LoRAs de personaje sobre FLUX.1 / SDXL | LoRA de personaje | 12B / 3.5B (base) | No disponible | Variable segun autor | Hugging Face / Civitai |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Dataset muy pequeno (28 imagenes) y caption uniforme (`a photo of hindi6 person`), lo que puede limitar la generalizacion a poses, angulos o expresiones no vistas durante el entrenamiento.
- Riesgo de sobreajuste al rostro y de degradacion de la calidad cuando se combina con prompts muy alejados del dominio de entrenamiento (retratos).
- Sesgos conocidos: no documentados; al entrenarse solo con imagenes de una celebridad, el modelo puede reproducir sesgos de iluminacion, edad o estilo presentes en esas 28 fotos.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar rasgos faciales inconsistentes o artefactos, especialmente en manos y fondos complejos.
- Restricciones legales: aunque la licencia del adaptador es Apache 2.0, el uso de la imagen de una persona real (Priyanka Chopra) puede estar sujeto a derechos de imagen y publicidad; el autor no documenta consentimiento ni restricciones de uso comercial sobre la identidad representada.
- El token disparador `hindi6` es obligatorio para activar el personaje; sin el, el LoRA puede introducir artefactos o sesgos no deseados.
- La model card no documenta el idioma de los prompts ni el comportamiento con prompts en otros idiomas.
- No hay informacion sobre compatibilidad con versiones concretas de `diffusers` ni sobre el formato exacto de los pesos del LoRA.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Nekodeus/neko-hindi6-flux2-4b-v1
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Dataset publico de entrenamiento: https://huggingface.co/datasets/nekodeus/hindi-top10-v2
- Herramienta de entrenamiento (ostris ai-toolkit): https://github.com/ostris/ai-toolkit
- Libreria diffusers: https://github.com/huggingface/diffusers
