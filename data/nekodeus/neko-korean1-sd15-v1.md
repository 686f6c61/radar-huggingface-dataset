# Nekodeus/neko-korean1-sd15-v1

## Resumen

Neko Korean1 SD1.5 v1 es un adaptador LoRA de tipo personaje (character LoRA) entrenado sobre Stable Diffusion 1.5 para generar representaciones del actor surcoreano Hyun Bin. Lo desarrolla el usuario Nekodeus como parte de un conjunto denominado "Korean Top-10", una coleccion de LoRAs de celebridades coreanas. El modelo resuelve un problema acotado: la generacion de imagenes fotorrealistas de un rostro concreto a partir de texto, algo que un checkpoint base de SD1.5 no puede hacer de forma fiable sin un adaptador especifico.

Tecnicamente es un LoRA de dimension de red 8 y alpha 8, entrenado a 512 px durante 1500 pasos con un learning rate de 1e-4 sobre 27 imagenes curadas del actor. No es un modelo de lenguaje ni un modelo fundacional: es un adaptador ligero que se carga sobre `stable-diffusion-v1-5/stable-diffusion-v1-5` y se activa mediante el token disparador `korean1`. Su relevancia es limitada y muy especializada; resulta util para quien necesite generar imagenes consistentes de este personaje concreto en pipelines de difusion 1.5.

El repositorio es de creacion reciente (diciembre de 2026), no registra descargas ni likes en el momento de la consulta y su tamano es practicamente nulo, lo que sugiere que los pesos podrian no estar publicados o que el repo solo contiene metadatos y muestras. Conviene verificar la presencia real de `korean1.safetensors` antes de integrarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Stable Diffusion 1.5, UNet con atencion sdpa |
| Parametros totales | no disponible (LoRA con dim 8 / alpha 8; el checkpoint base SD1.5 ronda los 860 M en UNet) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo text-to-image; resolucion de entrenamiento 512 px) |
| Tipos de cuantizacion | no disponible (se infiere compatibilidad fp16 por el entrenamiento en fp16) |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos de la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`korean1.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre la UNet de Stable Diffusion 1.5 mediante LoRA de rango bajo: dimension de red 8 y alpha 8, lo que produce una actualizacion de pesos muy compacta y facil de distribuir. El entrenamiento se realizo a 512 px, 1500 pasos, learning rate 1e-4, optimizador AdamW de 8 bits con batch 2, precision fp16, gradient checkpointing y atencion sdpa, usando la herramienta `kohya-ss train_network.py` en una GPU de Kaggle en modo totalmente offline. No se menciona uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un LoRA de difusion.

El dataset consta de 27 imagenes curadas de Hyun Bin, verificadas facialmente con OpenCV y etiquetadas con un pie de foto uniforme (`a photo of korean1 person`). El conjunto publico de entrenamiento se referencia como `nekodeus/korean-top10-v2`, subcarpeta `korean1/`. La innovacion tecnica es minima: se trata de un entrenamiento estandar de LoRA de personaje con token disparador dedicado, sin decodificacion especulativa ni mecanismos de atencion alternativos.

## Capacidades

- Generacion text-to-image de retratos y escenas del personaje Hyun Bin activadas por el token `korean1`.
- Condicionamiento por prompt de texto en ingles (los ejemplos usan descripciones como "portrait photo, studio lighting").
- Integracion con pipelines de difusion 1.5 mediante `diffusers` y ComfyUI.
- Carga como pesos LoRA sobre el checkpoint base, permitiendo combinacion con otros LoRAs del ecosistema 1.5.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de modo thinking, vision, audio ni capacidades multimodales mas alla de la generacion de imagen.
- Capacidades multilingues: no documentadas; los prompts de ejemplo estan en ingles.

## Casos de uso

- Generacion de retratos de personaje para proyectos creativos: cargar el LoRA en `diffusers` o ComfyUI y usar el token `korean1` para obtener imagenes consistentes del actor en distintos estilos y encuadres.
- Prototipado de personajes en preproduccion audiovisual: generar variaciones de vestuario, iluminacion y expresion de un rostro concreto para maquetas o storyboards.
- Creacion de contenido para fan art y comunidad: producir ilustraciones o montajes del actor con control de estilo mediante prompts complementarios.
- Pruebas de pipelines de difusion 1.5: usar el adaptador como caso de prueba para validar la carga de LoRAs, el peso de activacion y la integracion con nodos de ComfyUI.
- Investigacion sobre LoRAs de personaje: analizar el efecto de 1500 pasos, dim 8 y 27 imagenes en la fidelidad del rostro y en el olvido catastrofico del checkpoint base.
- Generacion de datasets sinteticos controlados: crear conjuntos de imagenes de un mismo rostro para tareas de deteccion facial o aumentacion de datos, siempre con las cautelas legales sobre imagen de personas reales.
- Composicion con otros adaptadores: combinar el LoRA con LoRAs de estilo o de escena para obtener retratos con estetica concreta, aprovechando la modularidad del ecosistema SD1.5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint base SD1.5 en fp16 ocupa aproximadamente 4 GB; con el LoRA cargado el incremento es minimo (dim 8), por lo que la inferencia cabe en torno a 4-6 GB de VRAM a 512 px.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. El entrenamiento original se hizo en una GPU de Kaggle (T4 o P100, no especificado).
- Cabe en GPU de consumo: si, en la mayoria de tarjetas modernas con 6 GB o mas; tambien en GPUs integradas con suficiente memoria compartida a costa de latencia.
- Opciones de despliegue: `diffusers` (StableDiffusionPipeline + `load_lora_weights`), ComfyUI (nodo LoRA loader), Automatic1111/Forge y otras interfaces compatibles con LoRAs de SD1.5.
- Latencia y throughput: no disponibles; dependen del hardware y del sampler. En una RTX 4090 a 512 px y 20-30 pasos se esperan tiempos del orden de menos de un segundo por imagen, pero no hay medicion publicada.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neko Korean1 SD1.5 v1 | LoRA de personaje | SD1.5 | 512 px | apache-2.0 | Hugging Face (repo de 0 GB, verificar pesos) |
| Otros LoRAs de "Korean Top-10" (Nekodeus) | LoRA de personaje | SD1.5 | 512 px | no disponible | Hugging Face (mismo autor) |
| LoRAs de personaje de la comunidad SD1.5 | LoRA de personaje | SD1.5 | 512 px | variable | Civitai, Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos adaptadores en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio tiene 0 GB de tamano y 0 descargas; es posible que los pesos `korean1.safetensors` no esten realmente publicados. Verificar antes de usarlo.
- Entrenado con solo 27 imagenes y 1500 pasos: riesgo alto de sobreajuste al conjunto y de baja diversidad de poses, expresiones e iluminacion.
- Fidelidad del rostro limitada por la resolucion de 512 px y por la arquitectura SD1.5; no comparable a modelos de difusion modernos.
- Riesgo de generar representaciones inexactas o no consentidas de una persona real (Hyun Bin); implica consideraciones de derechos de imagen y privacidad.
- Sesgos potenciales derivados del dataset curado (composicion demografica, iluminacion, encuadres) no documentados.
- Licencia apache-2.0 declarada, pero el uso comercial de la imagen de una persona real puede estar restringido por derechos de publicidad independientemente de la licencia del modelo.
- Idiomas no documentados; los prompts de ejemplo estan en ingles y no hay evidencia de soporte multilingue.
- No apto para tareas de lenguaje, razonamiento, codigo o agentes; es exclusivamente un adaptador de generacion de imagen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nekodeus/neko-korean1-sd15-v1
- Checkpoint base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Dataset de entrenamiento referenciado: https://huggingface.co/datasets/nekodeus/korean-top10-v2
- Herramienta de entrenamiento (kohya-ss): https://github.com/kohya-ss/sd-scripts
- Repositorio diffusers: https://github.com/huggingface/diffusers
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
