# Nekodeus/neko-hindi4-flux2-4b-v1

## Resumen

`Nekodeus/neko-hindi4-flux2-4b-v1` es un adapter LoRA de tipo text-to-image publicado por el usuario Nekodeus, orientado a la generacion de imagenes de personaje concreto: el actor indio Akshay Kumar. El LoRA se entrena sobre el modelo base `black-forest-labs/FLUX.2-klein-base-4B`, un modelo de difusion de 4.000 millones de parametros que emplea un text encoder Qwen3-4B, y se distribuye en formato compatible con la libreria `diffusers` y con ComfyUI.

El modelo resuelve un problema acotado: la personalizacion de un modelo generativo de proposito general para reproducir de forma consistente el rostro y la apariencia de una identidad concreta mediante un token disparador (`hindi4`). Forma parte del conjunto "Hindi Top-10", una coleccion de LoRAs de personajes del cine hindi, y su dataset de entrenamiento se publica de forma abierta en el repositorio `nekodeus/hindi-top10-v2` (subcarpeta `hindi4/`).

Su relevancia es limitada pero clara para la comunidad: demuestra un flujo de entrenamiento de LoRA de personaje reproducible y de bajo coste (2000 pasos, dimension de red 16, aprendizaje 1e-4, entrenado en una GPU T4 en Kaggle con `ostris ai-toolkit`), lo que sirve como referencia tecnica para cualquiera que quiera entrenar adaptadores similares sobre FLUX.2-4B. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su tamano declarado es de 0.0 GB, por lo que debe considerarse un artefacto experimental de baja difusion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adapter de bajo rango) sobre modelo de difusion FLUX.2-klein-base-4B con text encoder Qwen3-4B |
| Parametros totales | No disponible (el LoRA usa dimension de red 16 y alpha 16; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica a un modelo text-to-image) |
| Tipos de cuantizacion | El modelo base se entreno con cuantizacion de 8 bits y fp16; no se especifican cuantizaciones publicadas del LoRA |
| Idiomas soportados | No disponible (el prompt de entrenamiento esta en ingles: "a photo of hindi4 person") |
| Licencia | Apache 2.0 |
| Formato de pesos | Compatible con `diffusers` (no se detalla el formato exacto de los ficheros; el repo declara 0.0 GB) |

## Arquitectura y entrenamiento

El artefacto es un LoRA de bajo rango (network dim 16, alpha 16) acoplado a `black-forest-labs/FLUX.2-klein-base-4B`, un modelo de difusion de 4B de parametros que utiliza Qwen3-4B como text encoder. El entrenamiento se realizo con la herramienta `ostris ai-toolkit` (arquitectura `flux2_klein_4b`) sobre una GPU NVIDIA T4 en Kaggle, con precision fp16, gradient checkpointing y el modelo base cuantizado a 8 bits.

Los hiperparametros documentados son: 2000 pasos, resolucion en buckets de 512 y 768, learning rate 1e-4, optimizador AdamW8bit y batch size 1. El dataset consta de 27 imagenes curadas de Akshay Kumar, verificadas facialmente con OpenCV y etiquetadas con un caption uniforme (`a photo of hindi4 person`). El token disparador es `hindi4`, que debe incluirse en el prompt junto con la identidad deseada. No se documenta el uso de RLHF, DPO ni tecnicas de refinamiento por preferencias, algo esperable en un LoRA de personaje.

## Capacidades

- Generacion de imagenes text-to-image condicionada por prompt en lenguaje natural.
- Personalizacion de identidad: reproduce el rostro y la apariencia de Akshay Kumar cuando se incluye el token `hindi4` en el prompt.
- Integracion con pipelines `diffusers` y con ComfyUI mediante carga de LoRA sobre el modelo base FLUX.2-4B.
- Control de estilo mediante prompts (el ejemplo de la model card usa "portrait photo, studio lighting").
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo generativo de imagen, no un LLM conversacional.
- No dispone de modo thinking, vision de entrada ni capacidades de audio.
- Capacidades multilingues: no documentadas; el unico caption de entrenamiento esta en ingles.

## Casos de uso

- Generacion de retratos de personaje para prototipado de arte conceptual: el LoRA permite producir variaciones de retrato de Akshay Kumar con prompts como "hindi4 Akshay Kumar, portrait photo, studio lighting", util para explorar direccion de arte antes de encargar ilustraciones finales.
- Creacion de material promocional o fan art: al estar entrenado sobre 27 imagenes verificadas facialmente, ofrece consistencia de identidad superior a la de un prompt generico sobre el modelo base, adecuado para carteles o thumbnails no comerciales.
- Investigacion sobre entrenamiento de LoRA de personaje: el repositorio documenta hiperparametros completos y publica el dataset en `nekodeus/hindi-top10-v2`, lo que lo convierte en una referencia reproducible para estudiar el efecto de 2000 pasos, dim 16 y lr 1e-4 sobre FLUX.2-4B.
- Evaluacion comparativa de adaptadores de identidad: al formar parte del conjunto "Hindi Top-10", permite comparar tecnicas de curacion de dataset (verificacion facial con OpenCV) y captioning uniforme frente a otros LoRAs del mismo autor.
- Generacion de datasets sinteticos de caras para experimentos de vision por computador: se pueden producir imagenes etiquetadas de una identidad concreta para probar pipelines de deteccion o reconocimiento facial en entornos controlados.
- Integracion en flujos ComfyUI para artistas: al cargarse como LoRA sobre FLUX.2-4B, se puede encadenar con nodos de upscaling, controlnet o inpainting para refinar retratos generados.
- Demostracion docente de fine-tuning eficiente: el coste de entrenamiento (T4 en Kaggle, 2000 pasos, base cuantizada a 8 bits) lo hace apto como ejemplo practico de adaptacion de modelos de difusion con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, similitud facial, etc.) ni comparaciones con otros LoRAs de personaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, el modelo base FLUX.2-klein-base-4B con text encoder Qwen3-4B requiere en torno a 8-12 GB en fp16 y puede bajar a 6-8 GB con cuantizacion de 8 bits o 4 bits, aunque estos valores no estan confirmados en la informacion proporcionada.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA T4 (16 GB), lo que sugiere que la inferencia es viable en GPUs de gama media con al menos 12-16 GB. No se documentan recomendaciones para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: previsiblemente si en RTX 3090, RTX 4080, RTX 4090 y RTX 5090 (24 GB o mas), y posiblemente en RTX 4070 Ti Super o RTX 4060 Ti de 16 GB con cuantizacion; no confirmado por el autor.
- Opciones de despliegue: pipelines `diffusers` (libreria declarada en los tags) y ComfyUI (mencionado en la model card). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros base | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nekodeus/neko-hindi4-flux2-4b-v1 | LoRA de personaje sobre FLUX.2-4B | 4B (base) | Buckets 512/768 | Apache 2.0 | Hugging Face, 0 descargas |
| black-forest-labs/FLUX.2-klein-base-4B | Modelo base text-to-image | 4B | No disponible | No disponible en la informacion | Hugging Face (referenciado como base) |
| Otros LoRAs del conjunto Hindi Top-10 (`nekodeus/hindi-top10-v2`) | LoRAs de personaje | 4B (base) | Buckets 512/768 | Apache 2.0 (segun este repo) | Dataset publico en Hugging Face |

No se dispone de datos de rendimiento comparativo ni de otros LoRAs de personaje sobre FLUX.2-4B en la informacion proporcionada, por lo que la comparativa se limita a parametros y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena con 27 imagenes de una unica persona, por lo que hereda los sesgos de ese dataset reducido (iluminacion, angulos, edad aparente y estilo fotografico limitados).
- Riesgo de alucinacion visual: al ser un LoRA de baja dimension (16) entrenado con captions uniformes, puede producir artefactos faciales o deriva de identidad cuando el prompt se aleja de las condiciones de entrenamiento (resolucion 512/768, retratos).
- Limitaciones de contexto e idioma: el caption de entrenamiento esta en ingles (`a photo of hindi4 person`), por lo que prompts en otros idiomas pueden degradar la activacion del token `hindi4`. No se documenta soporte multilingue.
- Restricciones de licencia: el LoRA se publica bajo Apache 2.0, pero el uso comercial depende tambien de la licencia del modelo base `black-forest-labs/FLUX.2-klein-base-4B`, que no se detalla en la informacion disponible y debe verificarse antes de produccion.
- Caveats para produccion: el repositorio declara 0.0 GB de tamano y 0 descargas, lo que sugiere que los pesos pueden no estar subidos o que el artefacto es experimental. No se han publicado benchmarks ni evaluaciones cualitativas formales.
- Uso de imagen de persona real: generar imagenes de una persona publica con fines comerciales o difamatorios puede infringir derechos de imagen y normativas locales; el autor no documenta salvaguardas de uso responsable.
- Dependencia del modelo base: cualquier cambio en la version de FLUX.2-klein-base-4B o en el text encoder Qwen3-4B puede alterar el comportamiento del LoRA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nekodeus/neko-hindi4-flux2-4b-v1
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/hindi-top10-v2
- Herramienta de entrenamiento (ostris ai-toolkit): https://github.com/ostris/ai-toolkit
- Libreria diffusers: https://github.com/huggingface/diffusers
