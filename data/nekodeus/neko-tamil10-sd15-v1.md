# Nekodeus/neko-tamil10-sd15-v1

## Resumen

`neko-tamil10-sd15-v1` es un LoRA de personaje para Stable Diffusion 1.5 desarrollado por el usuario Nekodeus, entrenado para reproducir el rostro de la actriz india Tamannaah a partir de 59 imagenes curadas y verificadas facialmente con OpenCV. Se trata de un adaptador de bajo rango (network dim/alpha 8) que se carga sobre el modelo base `stable-diffusion-v1-5/stable-diffusion-v1-5` y se activa mediante el token disparador `tamil10`.

El modelo forma parte del conjunto "Tamil Top-10" del autor y su interes practico es acotado: permite generar retratos e ilustraciones con la identidad facial de una persona concreta dentro de pipelines de difusion existentes, sin necesidad de reentrenar el modelo base. Al ser un LoRA de dimension 8, el fichero de pesos es muy pequeno y se integra en flujos de trabajo de diffusers y ComfyUI con coste de memoria minimo adicional.

La relevancia actual es limitada: Stable Diffusion 1.5 es una arquitectura de 2022 y el repositorio no presenta descargas ni likes en el momento de la consulta. Es un ejemplo de adaptador de personaje de nicho, util como referencia tecnica de entrenamiento LoRA (kohya-ss `train_network.py`, 1500 pasos, lr 1e-4) mas que como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Stable Diffusion 1.5 (UNet + VAE + text encoder CLIP) |
| Parametros totales | No disponible (adaptador de rango 8; el modelo base SD 1.5 tiene ~860 M en UNet) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el prompt se tokeniza con CLIP, limite de 77 tokens) |
| Tipos de cuantizacion | No disponible (pesos del LoRA en safetensors; el base admite fp16 y cuantizaciones de terceros) |
| Idiomas soportados | No disponible (prompts en ingles en los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`tamil10.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de bajo rango (dim 8, alpha 8) aplicado sobre el modelo base Stable Diffusion 1.5. El entrenamiento se realizo a resolucion 512 px durante 1500 pasos, con tasa de aprendizaje 1e-4, optimizador AdamW de 8 bits, tamano de batch 2, precision fp16, gradient checkpointing y atencion SDPA, usando la herramienta `train_network.py` de kohya-ss en una GPU de Kaggle de forma completamente offline.

El dataset consta de 59 imagenes de Tamannaah verificadas con OpenCV para asegurar la deteccion facial, con un unico pie de foto uniforme ("a photo of tamil10 person"). El dataset publico asociado es `nekodeus/tamil-top10-v2`, subcarpeta `tamil10/`. No se documenta el uso de tecnicas de regularizacion como prior preservation, ni de RLHF/DPO (no aplica en difusion), ni de decodificacion especulativa.

## Capacidades

- Generacion de imagenes text-to-image de retratos e ilustraciones con la identidad facial de Tamannaah.
- Activacion mediante el token disparador `tamil10`, que debe incluirse en el prompt.
- Compatible con el ecosistema diffusers (`load_lora_weights`) y con ComfyUI (nodo LoRA loader).
- Integrable en pipelines de Stable Diffusion 1.5 existentes sin reentrenar el modelo base.
- Soporte de prompts en ingles segun los ejemplos de la model card.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de texto, audio o video.
- No se documentan capacidades multilingues ni modo de razonamiento.

## Casos de uso

- Generacion de retratos de personaje en proyectos creativos: cargando el LoRA con `pipe.load_lora_weights` sobre SD 1.5, se obtienen imagenes 512x512 con la identidad facial entrenada usando prompts como "tamil10 Tamannaah, portrait photo, studio lighting".
- Prototipado de flujos de difusion en ComfyUI: el fichero `tamil10.safetensors` se coloca en `models/loras/` y se conecta a un nodo LoRA loader, lo que permite iterar sobre prompts y pesos del adaptador sin tocar el grafo base.
- Estudio tecnico de entrenamiento LoRA: el repositorio documenta hiperparametros completos (1500 pasos, dim/alpha 8, lr 1e-4, AdamW 8-bit, batch 2), lo que lo convierte en una referencia reproducible para quien quiera entrenar adaptadores de personaje similares con kohya-ss.
- Generacion de variaciones de estilo sobre una identidad fija: al ser un LoRA de rango bajo, se puede combinar con otros LoRA o con prompts de estilo para producir retratos con iluminacion, encuadre o ambientacion distintos manteniendo el rostro.
- Integracion en aplicaciones de generacion de imagenes bajo demanda: el peso reducido del adaptador permite cargarlo y descargarlo en memoria por peticion en un servicio basado en diffusers, con un coste adicional minimo frente al modelo base.
- Experimentacion con el conjunto Tamil Top-10: el dataset publico `nekodeus/tamil-top10-v2` y la subcarpeta `tamil10/` permiten reproducir o ampliar el entrenamiento del adaptador para otros personajes del mismo conjunto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base SD 1.5 en fp16 requiere aproximadamente 4-6 GB de VRAM; el LoRA anade una cantidad despreciable de memoria (dim 8).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM, como RTX 3060, RTX 4060, RTX 4070, RTX 4090, A100 o H100; el entrenamiento original se realizo en una GPU de Kaggle.
- Cabe en GPU de consumo: si, en tarjetas consumer con 6 GB o mas de VRAM en fp16.
- Opciones de despliegue: diffusers (ejemplo oficial de la model card), ComfyUI (nodo LoRA loader); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros del adaptador | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| neko-tamil10-sd15-v1 | LoRA de personaje | SD 1.5 | dim/alpha 8 | 512 px | Apache 2.0 | Hugging Face, 0 descargas |
| Otros LoRA de personaje para SD 1.5 | LoRA de personaje | SD 1.5 | Variable (tipicamente 8-128) | 512 px | Variable segun autor | Amplia en Civitai y Hugging Face |
| SDXL LoRA de personaje | LoRA de personaje | SDXL | Variable | 1024 px | Variable segun autor | Amplia en Civitai y Hugging Face |

No se dispone de datos de rendimiento ni de comparativas cuantitativas publicadas para este adaptador en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: el dataset de 59 imagenes de una unica persona puede introducir sesgos de iluminacion, angulo y estilo de las fotos de entrenamiento; no se documenta analisis de sesgo.
- Riesgo de alucinacion: como modelo de difusion, puede generar rasgos faciales inexactos o artefactos, especialmente con prompts fuera de la distribucion de entrenamiento.
- Limitaciones de contexto o idioma: el prompt se limita a la ventana de CLIP (77 tokens) y los ejemplos estan en ingles; no se documenta soporte multilingue.
- Restricciones de licencia: el adaptador se publica bajo Apache 2.0, pero el modelo base SD 1.5 tiene su propia licencia que debe respetarse; el uso comercial del LoRA depende tambien de los derechos de imagen de la persona representada (Tamannaah), no cubiertos por la licencia del modelo.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, sin validacion de la comunidad; el tamano del repo figura como 0.0 GB, lo que sugiere que los pesos pueden no estar subidos o ser muy pequenos; no se documentan evaluaciones de calidad ni de fidelidad facial.
- El adaptador solo funciona sobre Stable Diffusion 1.5; no es compatible con SDXL, SD 2.x ni otros modelos base.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-tamil10-sd15-v1
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Dataset publico asociado: `nekodeus/tamil-top10-v2` (subcarpeta `tamil10/`), referenciado en la model card sin URL directa.
