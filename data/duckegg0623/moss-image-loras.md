# duckegg0623/moss-image-loras

## Resumen

`duckegg0623/moss-image-loras` es una coleccion de adaptadores LoRA de tipo text-to-image entrenados por el usuario duckegg0623 para el modelo base MOSS Image, en sus variantes 2.5D SFT y SFT. El repositorio agrupa ocho ficheros `safetensors`: un LoRA de estilo (`better_texture_MOSS.safetensors`) y siete LoRA de personaje orientados a ilustracion anime (Roxy Migurdia, Sunna, Sparxie, Dracaene Sunbringer, Wakaba Mutsumi, Silver Wolf y Kasugano Sora).

El objetivo de estos adaptadores es fijar identidades de personaje y una estetica de textura concreta sobre el modelo base sin reentrenar pesos completos, de modo que el usuario pueda encadenarlos en ComfyUI con el pipeline wpm y obtener imagenes de alta resolucion (hasta 5120x7680 tras upscale) con coherencia de personaje. El repo ocupa 1,2 GB y declara licencia Apache 2.0 para los pesos LoRA.

La relevancia practica es acotada: se trata de un recurso comunitario de nicho, con 0 descargas y 1 like en el momento de la consulta, pensado para flujos de generacion de ilustracion anime y no para tareas de lenguaje. No es un modelo fundacional ni publica benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango sobre atencion y MLP) aplicados a MOSS Image, modelo base de difusion text-to-image |
| Parametros totales | no disponible (LoRA rank 32 sobre atencion y MLP; no se indica el numero de parametros) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de generacion de imagen) |
| Tipos de cuantizacion | no disponible (los LoRA se distribuyen en `safetensors`; el base se usa en `bf16` o `int8`) |
| Idiomas soportados | no disponible (captioning de entrenamiento en ingles natural) |
| Licencia | Apache 2.0 para los pesos LoRA; los disenos de personaje pertenecen a sus creadores originales |
| Formato de pesos | `safetensors` (8 ficheros LoRA) |

## Arquitectura y entrenamiento

Los adaptadores son LoRA de rango 32 aplicados a las capas de atencion y MLP del modelo base MOSS Image. El entrenamiento se realizo con la herramienta KohakuMossTrainer sobre la variante MOSS SFT en `int8`. Los LoRA de personaje se entrenaron durante 1200 pasos cada uno, mientras que el LoRA de estilo `better_texture_MOSS.safetensors` se entreno durante 4000 pasos.

Las captions de entrenamiento son descripciones en ingles natural, cada una comenzando por la trigger word correspondiente (`roxy migurdia`, `sunna`, `sparxie`, `dracaene sunbringer`, `wakaba mutsumi`, `silver wolf`, `kasugano sora`). El LoRA de estilo no tiene trigger word. El autor recomienda el pipeline wpm en ComfyUI con el text encoder `qwen3.5_9b_int8_convrot.safetensors` (tipo `moss_image`), el VAE `flux2-vae_small.safetensors` y una cadena de LoRA concreta: Better Texture @1.0, personaje @0.8, Age slider @-1, Detail @0.5 y Turbo @1.0. El muestreo sugerido es de 8 pasos con CFG 1.5, sampler `er_sde` y scheduler `simple`, con una segunda pasada de denoise 0.5, y resolucion 1280x1920 (2:3) seguida de upscale 4x-AnimeSharp hasta 5120x7680.

## Capacidades

- Generacion text-to-image de ilustraciones de estilo anime y 2.5D mediante el modelo base MOSS Image.
- Reproduccion de identidades de personaje concretas mediante trigger words: Roxy Migurdia, Sunna, Sparxie, Dracaene Sunbringer, Wakaba Mutsumi, Silver Wolf y Kasugano Sora.
- Aplicacion de un estilo de textura y materiales mas suave y refinado mediante el LoRA `better_texture_MOSS`.
- Encadenamiento de multiples LoRA en ComfyUI con pesos diferenciados (estilo, personaje, age slider, detail, turbo).
- Generacion a resolucion alta (1280x1920 nativo, hasta 5120x7680 con upscale 4x-AnimeSharp).
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso ni procesamiento de lenguaje natural: es un adaptador de generacion de imagen.

## Casos de uso

- Ilustracion de personajes anime para proyectos personales: cargando el LoRA de personaje con su trigger word en ComfyUI se obtienen imagenes consistentes de ese personaje sin reentrenar el modelo base, gracias al ajuste de rango 32 sobre atencion y MLP.
- Generacion de fan art de alta resolucion: la receta recomendada (1280x1920 con upscale 4x-AnimeSharp hasta 5120x7680) permite producir laminas imprimibles o fondos de pantalla de gran formato con detalle fino.
- Creacion de retratos y avatares para comunidades de videojuegos y anime: los LoRA de personajes de Honkai: Star Rail, Zenless Zone Zero, Mushoku Tensei y BanG Dream! cubren nichos concretos con identidades reconocibles.
- Aplicacion de estilo consistente en series de imagenes: el LoRA `better_texture_MOSS` a peso 1.0 unifica la sensacion de materiales y texturas en lotes de ilustraciones generadas con distintos personajes.
- Prototipado de concept art para proyectos indie: la cadena de LoRA con Detail @0.5 y Turbo @1.0 permite iterar rapido con 8 pasos y CFG 1.5 antes de refinar con una segunda pasada de denoise 0.5.
- Experimentacion con pipelines ComfyUI y el ecosistema MOSS: el repo documenta una configuracion completa (text encoder `qwen3.5_9b_int8_convrot`, VAE `flux2-vae_small`, sampler `er_sde`) que sirve como plantilla reproducible para otros usuarios del modelo base.
- Generacion de variaciones de personaje con control de edad: el uso del Age slider @-1 en la cadena de LoRA permite ajustar la apariencia etaria del personaje generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repo LoRA ocupa 1,2 GB en disco; el modelo base MOSS Image en `bf16` y el text encoder `qwen3.5_9b_int8_convrot` requieren VRAM adicional no cuantificada en la informacion proporcionada.
- GPU recomendadas: no disponible. El autor no indica GPU de referencia; el uso de `int8` en el text encoder y `bf16` en el base sugiere GPUs con al menos 16-24 GB de VRAM, aunque este dato no esta confirmado.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; el pipeline wpm en ComfyUI con cuantizacion `int8` del text encoder apunta a que puede ejecutarse en GPUs de consumo de gama alta, pero no se especifica.
- Opciones de despliegue: ComfyUI con el pipeline wpm (configuracion documentada por el autor). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un LoRA de difusion.
- Latencia y throughput estimados: no disponible. El muestreo recomendado es de 8 pasos con CFG 1.5 y una segunda pasada de denoise 0.5, lo que reduce el numero de pasos frente a configuraciones tipicas, pero no se publican tiempos.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia estructural, se trata de LoRA de rango 32 para MOSS Image, una categoria equivalente a los adaptadores LoRA de estilo y personaje publicados para otros modelos de difusion (por ejemplo, familias SDXL o Flux), pero no se aportan datos de rendimiento ni comparativas directas.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `duckegg0623/moss-image-loras` | LoRA text-to-image (8 adaptadores) | no disponible (rank 32) | no aplica | Apache 2.0 (pesos LoRA) | Hugging Face, 0 descargas, 1 like |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Repositorio de nicho con 0 descargas y 1 like: no hay evidencia de uso comunitario ni validacion externa de la calidad de los LoRA.
- Los disenos de personaje pertenecen a sus creadores originales (Mushoku Tensei, Zenless Zone Zero, Honkai: Star Rail, BanG Dream!, Yosuga no Sora); la licencia Apache 2.0 cubre los pesos LoRA, no los derechos sobre los personajes, lo que restringe el uso comercial de las imagenes generadas con identidades protegidas.
- Riesgo de sobreajuste o de reproduccion de rasgos del dataset de entrenamiento: los LoRA de personaje se entrenaron solo 1200 pasos sobre un conjunto curado de ilustraciones, sin datos sobre tamano ni composicion del dataset.
- Dependencia estricta del modelo base y del pipeline: la receta exige MOSS Image 2.5D SFT o SFT, el text encoder `qwen3.5_9b_int8_convrot` y el VAE `flux2-vae_small`; fuera de esa combinacion el comportamiento de los LoRA no esta garantizado.
- Las captions de entrenamiento estan en ingles, por lo que las trigger words y descripciones deben formularse en ese idioma.
- No se documentan sesgos, tasas de alucinacion visual ni evaluaciones de fidelidad de personaje; no hay benchmarks publicados.
- El LoRA de estilo `better_texture_MOSS` no tiene trigger word, lo que puede dificultar su control fino cuando se combina con otros adaptadores.
- La fecha de creacion y actualizacion del repo (diciembre de 2026) y la ausencia de historial de versiones no permiten evaluar su mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/duckegg0623/moss-image-loras
- Civitai Better Texture: https://civitai.com/models/3082481
- Civitai Wakaba Mutsumi: https://civitai.com/models/3086928
- Civitai Silver Wolf: https://civitai.com/models/3087801
- Civitai Kasugano Sora: https://civitai.com/models/3088753
