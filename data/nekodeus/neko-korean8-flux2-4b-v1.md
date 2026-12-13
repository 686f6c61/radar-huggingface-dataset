# Nekodeus/neko-korean8-flux2-4b-v1

## Resumen

Neko-korean8-flux2-4b-v1 es un adaptador LoRA de tipo character para el modelo de difusion texto-a-imagen FLUX.2-klein-base-4B de Black Forest Labs. Lo desarrolla el usuario Nekodeus y su funcion es permitir la generacion de imagenes consistentes de la actriz surcoreana Bae Suzy a partir de un token disparador especifico, `korean8`. No es un modelo base autonomo: requiere cargarse sobre FLUX.2-klein-base-4B mediante la libreria diffusers o ComfyUI.

El adaptador se ha entrenado sobre 93 imagenes curadas de la actriz, verificadas facialmente con OpenCV y etiquetadas con un caption uniforme. Forma parte de un conjunto mayor denominado Korean Top-10, con un dataset publico asociado. El repositorio tiene un tamano de 0.0 GB en el momento de la consulta, lo que sugiere que los pesos pueden no estar completamente subidos o que el LoRA es de dimension reducida.

Por su naturaleza, es relevante para desarrolladores que necesiten generar retratos consistentes de un personaje concreto con FLUX.2-4B sin reentrenar el modelo base, aprovechando la licencia Apache 2.0 y el bajo coste de un LoRA de rango 16. No obstante, la ausencia de descargas, likes y benchmarks publicados limita su validacion objetiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion FLUX.2-klein-base-4B (text encoder Qwen3-4B) |
| Parametros totales | no disponible (LoRA con network dim/alpha 16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | base entrenado en fp16 con cuantizacion 8-bit; cuantizaciones del LoRA no especificadas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 0.0 GB; se espera safetensors para diffusers) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 (network dim 16, alpha 16) aplicado sobre FLUX.2-klein-base-4B, un modelo de difusion texto-a-imagen que emplea un text encoder Qwen3-4B. El entrenamiento se realizo con la herramienta ostris ai-toolkit bajo la arquitectura `flux2_klein_4b`, con resoluciones en buckets de 512 y 768, 2000 pasos, learning rate 1e-4, optimizador AdamW8bit, batch 1, precision fp16 con gradient checkpointing y base cuantizada a 8 bits. Todo el entrenamiento se ejecuto en una GPU T4 en Kaggle.

El dataset consta de 93 imagenes de Bae Suzy verificadas con OpenCV para asegurar la presencia del rostro y etiquetadas con un caption uniforme (`a photo of korean8 person`). El dataset publico asociado es `nekodeus/korean-top10-v2`, subcarpeta `korean8/`. No se documenta el numero de tokens de entrenamiento ni el uso de RLHF o DPO, algo esperable en un LoRA de difusion. La innovacion principal es el uso de un token disparador unico y un caption estandarizado para maximizar la consistencia del personaje.

## Capacidades

- Generacion de imagenes texto-a-imagen de un personaje concreto (Bae Suzy) mediante el token `korean8`.
- Retratos fotorrealistas con control de iluminacion y estilo via prompt (por ejemplo, "studio lighting").
- Integracion con pipelines diffusers y ComfyUI sobre FLUX.2-4B.
- Composicion de escenas variadas manteniendo la identidad del personaje entrenado.
- No soporta tool calling ni function calling (es un modelo de generacion de imagenes).
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el prompt de ejemplo esta en ingles.
- No dispone de modo thinking, vision de entrada ni audio.

## Casos de uso

- Generacion de retratos de personaje consistente: usar el token `korean8` junto con descripciones de vestuario e iluminacion para producir variaciones coherentes de Bae Suzy en sesiones de estudio.
- Prototipado de arte conceptual para producciones audiovisuales: generar bocetos de personaje con identidad estable antes de contratar fotografia real.
- Creacion de avatares y material promocional: producir imagenes de perfil o carteles con el personaje entrenado usando el LoRA sobre FLUX.2-4B en ComfyUI.
- Pruebas de pipelines de difusion: validar flujos diffusers/ComfyUI con un LoRA de rango 16 y bajo coste computacional en GPUs consumer.
- Investigacion sobre personalizacion de modelos de difusion: estudiar el efecto de 2000 pasos y captions uniformes en la fidelidad del personaje.
- Generacion de datasets sinteticos de personaje: crear variaciones controladas para aumentar datos de entrenamiento de otros sistemas.
- Demostraciones educativas de LoRA: ilustrar como un adaptador pequeno modifica el comportamiento de un modelo base de 4B sin reentrenarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al tratarse de un LoRA sobre FLUX.2-klein-base-4B, la VRAM dependera del modelo base y de la cuantizacion empleada.
- GPU recomendadas: el autor entreno en una T4 (16 GB) con base cuantizada a 8 bits y fp16, por lo que una T4 es un minimo viable para entrenamiento.
- GPU consumer: probablemente cabe en GPUs de 16 GB o mas si se usa el base cuantizado; no confirmado.
- Opciones de despliegue: diffusers y ComfyUI, segun la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neko-korean8-flux2-4b-v1 | LoRA de personaje sobre FLUX.2-4B | dim 16 | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| FLUX.2-klein-base-4B | Modelo base texto-a-imagen | 4B | no disponible | no disponible en esta ficha | Hugging Face |
| Otros LoRA de personaje de la serie Korean Top-10 | LoRA de personaje | dim 16 | no disponible | Apache 2.0 | dataset `nekodeus/korean-top10-v2` |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre imagenes de una persona concreta puede reproducir sesgos de iluminacion, encuadre y apariencia del dataset.
- Riesgo de alucinacion: en difusion se traduce en artefactos faciales o perdida de identidad cuando el prompt se aleja de las condiciones de entrenamiento (512/768 buckets, retratos).
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; el caption de entrenamiento esta en ingles, por lo que prompts en otros idiomas pueden degradar el resultado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base FLUX.2-klein-base-4B y los derechos de imagen de la persona representada.
- Caveat de produccion: el repo aparece con 0.0 GB y 0 descargas, por lo que la integridad y disponibilidad de los pesos no estan confirmadas.
- Uso etico: la generacion de imagenes de personas reales exige consentimiento y cumplimiento de normativa de imagen y deepfakes.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-korean8-flux2-4b-v1
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/korean-top10-v2
- Herramienta de entrenamiento: https://github.com/ostris/ai-toolkit
- Libreria diffusers: https://github.com/huggingface/diffusers
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
