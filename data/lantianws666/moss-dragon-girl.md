# lantianws666/moss-dragon-girl

## Resumen

MOSS Dragon Girl (v3) es un LoRA de personaje para el modelo de generacion de imagenes MOSS-Image, desarrollado por el usuario lantianws666 y publicado bajo licencia Apache 2.0. Concretamente, adapta el modelo base OpenMOSS-Team/MOSS-Image-Base para generar de forma consistente un personaje anime original denominado "GPT Dragon Girl" (GPT 龙娘), una figura con estetica de dragon de hielo: pelo largo blanco plateado, cuernos cristalinos azul hielo, alas translucidas, cola escamada y un vestido ceremonial blanco y plata con motivos de nudo entrelazado.

El modelo resuelve un problema muy concreto: la generacion reproducible de un personaje consistente en un pipeline text-to-image. Se trata de un adaptador de bajo rango (rank 32, alpha 32) entrenado sobre 25 imagenes curadas durante 1500 pasos a resolucion 1024, en precision BF16 y con un schedule de learning rate coseno de 1e-4 a 1e-6. La version v3 se reentreno desde cero a plena potencia y reduce la norma del LoRA de 3.94 a 2.07, lo que mejora la composicion con otros LoRAs de estilo y en escenas multijugador.

Es relevante ahora porque MOSS-Image es un modelo de difusion reciente de la familia OpenMOSS, y este LoRA demuestra el flujo de trabajo tipico de la comunidad: adaptar un modelo base potente a un personaje concreto con pocos recursos (el checkpoint pesa 141.8 MiB) y publicarlo en Hugging Face. No es un modelo fundacional, sino un adaptador especializado que solo funciona con MOSS-Image.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion MOSS-Image; rank 32, alpha 32 |
| Parametros totales | no disponible (adaptador; checkpoint de 141.8 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a text-to-image) |
| Tipos de cuantizacion | BF16 (entrenado y publicado en BF16); el modelo base admite otras precisiones |
| Idiomas soportados | no disponible (los prompts de ejemplo estan en ingles; la model card incluye descripcion en chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 32 aplicado sobre el modelo de difusion MOSS-Image-Base. El entrenamiento se realizo en BF16 tanto para el modelo base como para el text encoder (Qwen3.5-9B), sin cuantizacion int8, a resolucion 1024, con 1500 pasos (60 epocas) sobre un dataset de 25 imagenes curadas. Se uso un schedule de learning rate coseno de 1e-4 a 1e-6, un caption_dropout_rate de 0.05 y el sampler FlowMatch. Las captions se generaron con wd-eva02-large-tagger-v3 con umbral 0.35, ancladas al trigger word moss_dragongirl.

La innovacion principal de la v3 respecto a la v2 es el reentrenamiento completo a plena precision y la reduccion de la norma del LoRA (de 3.94 a 2.07), lo que permite apilarlo con LoRAs de estilo (por ejemplo Chenbin V6 a 0.75) y en escenas con multiples personajes sin introducir ruido de borde ni lavado de color. El modelo base recomendado para inferencia es MOSS-Image-SFT, aunque tambien es compatible con MOSS-Image-Base; el VAE recomendado es flux2-vae con decodificacion en fp32.

## Capacidades

- Generacion text-to-image de un personaje anime consistente: cuernos de dragon, alas translucidas simetricas, cola escamada y vestido ceremonial blanco y plata.
- Fuerte vinculacion al trigger word: la v3 genera el personaje completo incluso con el trigger desnudo moss_dragongirl, sin necesidad de un parrafo entero de tags.
- Composicion con LoRAs de estilo: se apila limpiamente con otros adaptadores (peso recomendado 0.80 cuando se combina con un LoRA de estilo a 0.75).
- Escenas multijugador: admite combinacion con otros LoRAs de personaje de MOSS, con peso 0.80 por personaje o mediante masking regional de LoRA en el DiT.
- Control de proporciones: admite modificadores como petite, short stature, small body para siluetas mas pequenas.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de vision o audio: es exclusivamente un adaptador de generacion de imagen.

## Casos de uso

- Ilustracion de personaje para proyectos de ficcion: generar arte consistente de GPT Dragon Girl para portadas, fichas de personaje o material promocional, manteniendo los rasgos clave (cuernos, alas, cola, vestido) gracias a la fuerte vinculacion del trigger en v3.
- Creacion de contenido para comunidades de anime y mascotas corporativas: el personaje tiene estetica de mascota de marca (nudo OpenAI en el broche), util para fan art o material divulgativo estilizado.
- Composicion de escenas narrativas: combinando el LoRA con LoRAs de estilo (por ejemplo Chenbin V6) se pueden generar ilustraciones con acabado pictorico coherente para webcomics o novelas ligeras.
- Escenas multijugador: usar el LoRA junto a otros LoRAs de personaje MOSS con peso 0.80 y masking regional permite ilustrar interacciones entre varios personajes en una misma imagen.
- Exploracion de variaciones de vestuario y pose: el modelo permite modificar proporciones (petite) y poses complejas (sentada, piernas cruzadas) ajustando SLG a [24], util para hojas de referencia de personaje.
- Prototipado rapido de concept art: con 30-50 pasos, CFG 3.0 y resoluciones de 1024x1024 a 1216x1712, se obtienen bocetos de alta calidad en pocos segundos en GPU consumer, adecuado para iterar ideas antes de un render final.
- Pruebas de pipeline de difusion: sirve como caso de estudio reproducible de entrenamiento de LoRA sobre MOSS-Image con ai-toolkit, util para equipos que quieran replicar el flujo con sus propios personajes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base MOSS-Image (no del LoRA, que solo anade 141.8 MiB). El text encoder Qwen3.5-9B en BF16 requiere aproximadamente 18 GB solo para los pesos, por lo que se recomienda GPU de 24 GB o superior para ejecucion comoda a resolucion 1024.
- GPU recomendadas: A100, H100 o RTX 4090 para BF16 completo; el autor recomienda encarecidamente evitar int8 en el text encoder.
- GPU consumer: previsiblemente viable en RTX 4090 (24 GB) con BF16; en GPUs de 16 GB o menos sera necesario cuantizar o descargar el text encoder, con posible perdida de calidad.
- Opciones de despliegue: pipeline nativo MOSSImagePipeline de diffusers, o ai-toolkit para carga del LoRA.
- Latencia y throughput: no disponibles. Los ajustes recomendados son 30-50 pasos, CFG 3.0, sampler flowmatch con shift 5.0 y SLG [22] (o [24] para poses complejas).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS Dragon Girl v3 | LoRA de personaje sobre MOSS-Image | adaptador de 141.8 MiB | no aplica | Apache 2.0 | Hugging Face |
| MOSS-Image-Base | Modelo base text-to-image | no disponible | no aplica | no disponible | Hugging Face (OpenMOSS-Team) |
| LoRAs de personaje para SDXL / FLUX | Adaptadores de personaje | variable | no aplica | variable | Hugging Face / Civitai |

La comparativa directa con otros LoRAs de personaje no es posible sin datos de benchmarks; la diferencia clave es la dependencia exclusiva de MOSS-Image (no compatible con SDXL, SD1.5 ni FLUX), lo que limita su ecosistema pero garantiza coherencia con el modelo base de OpenMOSS.

## Limitaciones y advertencias

- Solo es compatible con MOSS-Image; no funciona con SDXL, SD1.5 ni FLUX.
- Requiere el trigger word moss_dragongirl; sin el, el personaje no aparece de forma fiable.
- El dataset de entrenamiento es muy pequeno (25 imagenes), lo que puede limitar la diversidad de poses y expresiones y favorecer el sobreajuste a las composiciones vistas.
- Riesgo de deriva de color en el vestido: el autor recomienda especificar siempre pure white and silver ceremonial dress para evitar tonos azul oscuro no deseados.
- En escenas multijugador es necesario bajar el peso a 0.80 o usar masking regional para evitar mezcla de rasgos entre personajes.
- El text encoder debe usarse en BF16 completo; el int8 degrada la calidad segun el autor.
- Licencia Apache 2.0 permite uso comercial, pero el personaje incorpora motivos visuales asociados a la marca OpenAI (nudo entrelazado); conviene revisar implicaciones de marca antes de un uso comercial.
- No se dispone de informacion sobre sesgos, alucinacion o evaluacion etica del adaptador; al ser un LoRA de personaje, los sesgos heredados provienen del modelo base MOSS-Image.

## Enlaces

- Hugging Face: https://huggingface.co/lantianws666/moss-dragon-girl
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Repositorio de ai-toolkit (mencionado para carga): no disponible en la informacion proporcionada
- Paper o blog de MOSS-Image: no disponible en la informacion proporcionada
