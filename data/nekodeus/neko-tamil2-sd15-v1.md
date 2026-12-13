# Nekodeus/neko-tamil2-sd15-v1

## Resumen

neko-tamil2-sd15-v1 es una LoRA de personaje entrenada por el usuario Nekodeus sobre Stable Diffusion 1.5. Su objetivo es reproducir el rostro del actor indio Kamal Haasan a partir de una palabra de activacion concreta, `tamil2`, dentro de prompts de generacion de imagenes texto-a-imagen. Se distribuye como un adaptador de bajo rango (dim/alpha 8) que se carga sobre el checkpoint base oficial de Stability AI, sin necesidad de reentrenar ni sustituir el modelo completo.

El modelo se enmarca en un conjunto mayor denominado "Tamil Top-10", una serie de LoRAs de personajes del cine tamil, y se entreno con solo 30 imagenes curadas y verificadas facialmente con OpenCV. La ficha resulta relevante como ejemplo de flujo de entrenamiento ligero y reproducible: 1500 pasos a 512 px sobre GPU de Kaggle, en modo completamente offline y sin tokens de API, usando la herramienta kohya-ss `train_network.py`.

No es un modelo de lenguaje ni un modelo fundacional: es un adaptador de difusion para generacion de imagenes de un unico personaje. Su utilidad practica depende enteramente del checkpoint base SD1.5 y de la palabra de activacion, y su calidad esta acotada por el reducido dataset de entrenamiento (30 imagenes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Stable Diffusion 1.5 (UNet + text encoder congelados; adaptador de bajo rango) |
| Parametros totales | no disponible (adaptador LoRA; el repo ocupa 0.0 GB segun Hugging Face) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen; el prompt de texto no tiene contexto conversacional) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base admite fp16 y cuantizaciones propias de SD1.5) |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos de la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`tamil2.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `stable-diffusion-v1-5/stable-diffusion-v1-5`, un modelo de difusion latente con UNet y text encoder CLIP. La LoRA inyecta matrices de bajo rango en las capas del UNet con dimension de red y alpha de 8, lo que mantiene el numero de parametros entrenables muy bajo frente al checkpoint base. El entrenamiento se realizo con kohya-ss `train_network.py`, a resolucion 512, 1500 pasos, learning rate 1e-4, optimizador AdamW de 8 bits, batch de 2, precision fp16, gradient checkpointing y atencion sdpa, sobre GPU de Kaggle.

El dataset consta de 30 imagenes de Kamal Haasan, verificadas facialmente con OpenCV y etiquetadas con un pie de foto uniforme (`a photo of tamil2 person`). Forma parte del conjunto Tamil Top-10 y el dataset publico asociado es `nekodeus/tamil-top10-v2`, en la subcarpeta `tamil2/`. No se documentan etapas de RLHF, DPO ni tecnicas de decodificacion especulativa, algo esperable en un adaptador de difusion de este tipo. La innovacion tecnica destacable es la reproducibilidad del pipeline: entrenamiento offline y sin dependencia de servicios externos.

## Capacidades

- Generacion de imagenes texto-a-imagen condicionada por el checkpoint base SD1.5.
- Reproduccion del rostro de Kamal Haasan al incluir la palabra de activacion `tamil2` en el prompt.
- Integracion con prompts genericos de retrato, iluminacion y estilo propios de SD1.5.
- Carga en pipelines de `diffusers` mediante `load_lora_weights` y en ComfyUI mediante nodo LoRA loader.
- No dispone de tool calling ni function calling: no es un modelo de lenguaje.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- Capacidades multilingues no documentadas; los ejemplos de uso estan en ingles.
- No incluye modo thinking, vision, audio ni otras capacidades especiales.

## Casos de uso

- Generacion de retratos del actor para ilustracion editorial o fan art: se carga la LoRA sobre SD1.5 y se usa el prompt `tamil2 Kamal Haasan, portrait photo, studio lighting` para obtener imagenes coherentes con el personaje.
- Prototipado rapido de personajes en pipelines de `diffusers`: el adaptador se integra con una linea de `load_lora_weights` sobre el pipeline base, lo que permite experimentar con variaciones de estilo sin reentrenar.
- Composicion en ComfyUI: al colocar `tamil2.safetensors` en `models/loras/` y usar un nodo LoRA loader, se puede encadenar con otros nodos de control (ControlNet, upscalers) para flujos de trabajo mas elaborados.
- Pruebas de concepto de LoRAs de personaje: sirve como referencia de un entrenamiento minimo (30 imagenes, 1500 pasos) para validar tecnicas de curado de dataset y verificacion facial con OpenCV.
- Investigacion sobre sesgo y fidelidad de LoRAs de personajes: al ser un dataset pequeno y publico, permite estudiar como afecta el tamano del dataset a la fidelidad del rostro y a la tendencia al sobreajuste.
- Generacion de material para proyectos del conjunto Tamil Top-10: se puede combinar con otras LoRAs de la misma serie para escenas con varios personajes del cine tamil.
- Educacion y demostraciones de entrenamiento offline: el flujo documentado (Kaggle, kohya-ss, sin tokens) sirve como tutorial reproducible para quienes quieren entrenar su primera LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador anade un coste marginal al checkpoint base SD1.5; en fp16 el pipeline completo ronda los 4-6 GB de VRAM, aunque la cifra exacta no esta documentada en la informacion proporcionada.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para SD1.5 en fp16; A100, H100 o RTX 4090 sobran para este caso de uso.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060, RTX 4060 y superiores; no confirmado en la informacion disponible.
- Opciones de despliegue: `diffusers` (StableDiffusionPipeline + `load_lora_weights`), ComfyUI; otras opciones como Automatic1111 o TGI no estan documentadas para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| neko-tamil2-sd15-v1 | LoRA de personaje | SD1.5 | no disponible (adaptador de bajo rango, dim 8) | no aplica | apache-2.0 | Hugging Face |
| Otras LoRAs del conjunto Tamil Top-10 (Nekodeus) | LoRA de personaje | SD1.5 | no disponible | no aplica | no disponible | Hugging Face (dataset `nekodeus/tamil-top10-v2`) |
| LoRAs de personaje genericas sobre SD1.5 | LoRA de personaje | SD1.5 | variable | no aplica | variable | Hugging Face, Civitai |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Dataset de entrenamiento muy reducido (30 imagenes), lo que favorece el sobreajuste y limita la variedad de poses, angulos e iluminaciones.
- La fidelidad del rostro depende de la palabra de activacion `tamil2`; sin ella el adaptador puede no activarse o producir resultados inconsistentes.
- Riesgo de alucinacion visual: el modelo puede generar rasgos faciales incorrectos o mezclar identidades, especialmente con prompts ambiguos.
- Sesgos conocidos: no documentados; al entrenarse con un conjunto pequeno de imagenes de una unica persona, puede reproducir sesgos de representacion del dataset.
- Limitaciones de idioma: los prompts de ejemplo estan en ingles; el comportamiento con prompts en tamil u otros idiomas no esta documentado.
- Licencia apache-2.0 en el adaptador, pero el uso comercial debe verificar tambien la licencia del checkpoint base SD1.5 y los derechos de imagen del personaje representado.
- El uso de la imagen de una persona real plantea consideraciones de derechos de imagen y consentimiento que el autor no aborda en la model card.
- El repositorio figura con 0.0 GB y 0 descargas en el momento de la consulta, lo que sugiere escasa validacion por parte de la comunidad.
- No hay garantias de calidad en produccion: no se han publicado benchmarks ni evaluaciones cuantitativas.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-tamil2-sd15-v1
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/tamil-top10-v2
- Repositorio de kohya-ss (herramienta de entrenamiento): https://github.com/kohya-ss/sd-scripts
- Diffusers (libreria de inferencia): https://github.com/huggingface/diffusers
