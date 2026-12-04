# lantianws666/moss-whale-girl

## Resumen

MOSS-Whale-Girl es un LoRA de personaje para el modelo de generación de imágenes MOSS-Image, desarrollado por el usuario lantianws666 y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un adaptador de bajo rango (rank 32) entrenado sobre el modelo base OpenMOSS-Team/MOSS-Image-Base para reproducir un personaje original de estilo anime: la "DeepSeek Whale Girl", una chica con rasgos de ballena (orejas de aleta, cola de cetáceo) y vestuario de sirvienta navy.

El modelo resuelve un problema muy concreto: la consistencia de identidad de un personaje en la generación texto-a-imagen. En lugar de describir el personaje completo en cada prompt, basta con invocar el token disparador `moss_whalegirl` para obtener los rasgos característicos (pelo degradado azul, ahoge en bucle, orejas de aleta horizontales, ojos zafiro, cola lisa navy, uniforme de maid con delantal bordado). La versión v3 se reentrenó desde cero en BF16 completo, con una norma de pesos de 2,33 frente a 4,59 de la v2, lo que reduce la sobresaturación al apilar otros LoRAs.

Es relevante para desarrolladores e investigadores que trabajen con pipelines de difusión personalizados, ya que ilustra un flujo de entrenamiento de LoRA de personaje con captions automáticos (wd-eva02-large-tagger-v3), text encoder de gran tamaño (Qwen3.5-9B) y VAE flux2-vae. El repositorio ocupa 0,3 GB y acumula 446 descargas desde su creación en octubre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión MOSS-Image |
| Parametros totales | no disponible (adaptador LoRA, rank 32 / alpha 32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 recomendado; el autor desaconseja int8 en el text encoder |
| Idiomas soportados | no disponible (prompts en inglés en los ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`moss_whale_v3_1500.safetensors`) |
| Modelo base | OpenMOSS-Team/MOSS-Image-Base (compatible con MOSS-Image-SFT) |
| Text encoder | Qwen3.5-9B BF16 |
| VAE | flux2-vae (decodificación fp32 recomendada) |
| Resolución de entrenamiento | 1024 |
| Pasos de entrenamiento | 1500 (60 épocas) |
| Dataset | 25 imágenes curadas |
| Norma de pesos LoRA | 2,33 (v2: 4,59) |
| Tamaño del repo | 0,3 GB |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 32 inyectado en el modelo de difusión MOSS-Image, que emplea un text encoder Qwen3.5-9B y el VAE flux2-vae. El entrenamiento se realizó con el sampler FlowMatch a resolución 1024, con un scheduler de learning rate coseno de 1e-4 a 1e-6 durante 1500 pasos (60 épocas sobre un dataset de 25 imágenes). Se usó `caption_dropout_rate: 0.05` para mejorar la robustez ante prompts variados.

Las captions se generaron automáticamente con wd-eva02-large-tagger-v3 a umbral 0,35, añadiendo el token disparador `moss_whalegirl` como ancla de identidad. La innovación principal de la v3 es el reentrenamiento completo en BF16 (tanto base como text encoder, sin cuantización int8) y la reducción de la norma de pesos a 2,33, lo que permite apilar el LoRA con otros de estilo (por ejemplo, Chenbin V6 a 0,75) y en escenas multijugador sin artefactos de borde ni sobresaturación.

## Capacidades

- Generación de imágenes texto-a-imagen de un personaje anime concreto con identidad consistente mediante el token `moss_whalegirl`.
- Reproducción fiel de rasgos: pelo degradado azul-cian, ahoge en bucle, orejas de aleta de ballena horizontales, ojos zafiro, cola lisa navy con aleta caudal en media luna.
- Reproducción de vestuario detallado: uniforme de maid navy, blusa blanca con botones, pajarita, delantal con emblema de ballena escupiendo agua, medias blancas y zapatos Mary Jane.
- Intercambio de vestuario manteniendo la identidad del personaje (bloque de identidad fijo y solo cambia la ropa).
- Composición de escenas con fondo (terraza marina, dormitorio, etc.) y poses complejas (sentada, piernas cruzadas).
- Compatibilidad con LoRAs de estilo y escenas multijugador (trio group con regional LoRA).
- No soporta tool calling, agentes ni razonamiento multi-paso: es un adaptador de imagen, no un modelo de lenguaje.

## Casos de uso

- Ilustración de personaje para proyectos de fan art o mascotas corporativas: invocando `moss_whalegirl` se obtiene una identidad estable en todas las ilustraciones, útil para webcómics o avatares de comunidad.
- Generación de variaciones de vestuario: manteniendo el bloque de identidad (pelo, orejas, cola, ojos) y cambiando solo la descripción de la ropa, se producen versiones alternativas del personaje para merchandising.
- Escenas narrativas multijugador: combinado con un LoRA regional y otro de estilo a 0,75, permite componer grupos de personajes en una misma imagen sin que la identidad se degrade.
- Pruebas de pipelines de difusión personalizados: sirve como caso de estudio para validar integración de LoRA con text encoder Qwen3.5-9B y VAE flux2-vae en entornos diffusers.
- Creación de fondos temáticos: con prompts de terraza marina o dormitorio costero, el LoRA genera escenas coherentes para banners o ilustraciones de blog.
- Investigación sobre apilado de LoRAs: la menor norma de pesos (2,33) lo convierte en un sujeto adecuado para estudiar interacciones entre adaptadores de personaje y de estilo.
- Prototipado rápido de personajes para videojuegos o novelas visuales: la resolución 1216x1712 y 1024x1536 permite generar assets verticales listos para maquetación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas como FID, CLIP score ni comparativas numéricas con otros LoRAs.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de un LoRA sobre un modelo de difusión con text encoder Qwen3.5-9B en BF16, se requiere una GPU con memoria suficiente para el modelo base completo más el adaptador (el repo del LoRA ocupa solo 0,3 GB).
- GPU recomendadas: el autor no especifica modelos concretos; por el tamaño del text encoder (9B en BF16) se orienta a GPUs de gama alta tipo A100, H100 o RTX 4090.
- GPU de consumo: no se confirma compatibilidad con GPUs de consumo; el uso de BF16 completo y la recomendación de evitar int8 sugieren que no cabe en tarjetas de gama baja.
- Opciones de despliegue: librería diffusers (pipeline text-to-image), con sampler flowmatch (shift 5.0) o Euler Simple.
- Latencia y throughput: no disponibles en la información proporcionada.
- Configuración recomendada: LoRA a 0,85 en solitario (0,80 al apilar con estilo a 0,75), 30-50 pasos, CFG 3.0, SLG `[22]` (o `[24]` para poses complejas).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-Whale-Girl (este) | LoRA de personaje sobre MOSS-Image | rank 32 / alpha 32 | no aplica | Apache 2.0 | Hugging Face, 446 descargas |
| LoRA de personaje genérico sobre Stable Diffusion | LoRA de personaje | variable (rank 8-128) | no aplica | variable | Hugging Face / Civitai |
| Chenbin V6 (LoRA de estilo) | LoRA de estilo | no disponible | no aplica | no disponible | citado como compatible en la model card |

No se dispone de datos de rendimiento comparativo entre estos adaptadores en la información proporcionada.

## Limitaciones y advertencias

- El modelo es un LoRA de personaje, no un modelo de lenguaje: no genera texto, código ni razonamiento; cualquier expectativa en ese sentido es errónea.
- Riesgo de deriva semántica en prompts: el autor advierte que la palabra "flukes" puede hacer que la cola se confunda con hojas azules; conviene describirla como "smooth rounded crescent two-lobed tail fin".
- Dependencia fuerte del token disparador `moss_whalegirl`: sin él, la identidad del personaje no se reproduce de forma fiable.
- El autor desaconseja el uso de int8 en el text encoder; usar cuantización degrada la calidad, lo que limita el despliegue en hardware modesto.
- Dataset de entrenamiento muy pequeño (25 imágenes), lo que puede reducir la diversidad de poses y expresiones fuera de las vistas en el set.
- No hay información sobre sesgos demográficos ni sobre el comportamiento del modelo con prompts en idiomas distintos del inglés.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero el modelo base MOSS-Image-Base tiene su propia licencia que debe verificarse por separado.
- No se han publicado benchmarks ni evaluaciones cuantitativas de fidelidad de identidad.

## Enlaces

- Hugging Face: https://huggingface.co/lantianws666/moss-whale-girl
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Repositorio de la librería diffusers: https://github.com/huggingface/diffusers
