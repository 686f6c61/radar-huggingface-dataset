# AEmotionStudio/foundation1-models

## Resumen

Foundation-1 es un modelo de generacion de audio texto-a-audio especializado en la creacion de bucles musicales (loops) y samples con control fino sobre estructura musical, timbre y efectos. Desarrollado originalmente por RoyalCities y afinado a partir de stabilityai/stable-audio-open-1.0 de Stability AI, este repositorio concreto es un espejo no restringido (ungated mirror) publicado por AEmotionStudio para su uso con la extension ComfyUI-FFMPEGA.

El modelo resuelve un problema concreto en produccion musical: generar loops listos para produccion con control explicito de BPM, compases, tonalidad, familia de instrumento y etiquetas de timbre y efectos, en lugar de generacion de audio generica. Su relevancia radica en la precision del control condicional y en la fidelidad de los bucles (seamless, sincronizados en tempo), pensados para apilarse en sesiones de produccion.

La arquitectura subyacente es la de Stable Audio Open 1.0 (modelo de difusion para audio), con pesos en formato safetensors FP16 de aproximadamente 3 GB y un repositorio total de 4,9 GB. No se dispone de datos sobre longitud de contexto ni parametros totales en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para audio (derivado de Stable Audio Open 1.0) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (checkpoint principal); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de audio; prompts en texto segun ejemplos en ingles) |
| Licencia | Stability AI Community License |
| Formato de pesos | safetensors (Foundation_1.safetensors, ~3 GB) + model_config.json (~1 KB) |

## Arquitectura y entrenamiento

Foundation-1 es un fine-tune de stabilityai/stable-audio-open-1.0, un modelo de difusion texto-a-audio. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de alineacion como RLHF o DPO. La innovacion principal documentada es el sistema de prompts por capas que permite condicionar la generacion en funcion de familia de instrumento, subfamilia, etiquetas de timbre, etiquetas de efectos, BPM, numero de compases y tonalidad.

El modelo esta disenado especificamente para generar bucles musicales sin cortes (seamless) sincronizados al tempo, con soporte para mas de 30 familias de instrumentos y mas de 100 etiquetas de timbre. La estructura de prompt recomendada es: `[Instrument Family], [Sub-Family], [Timbre Tags], [FX Tags], [BPM], [Bars], [Key]`.

## Capacidades

- Generacion de audio musical texto-a-audio orientada a loops y samples.
- Control de estructura musical: BPM, compases, compas y tonalidad/modo.
- Control de identidad instrumental: mas de 30 familias de instrumentos (sintetizador, cuerdas, viento metal, guitarra, etc.).
- Control timbrico: mas de 100 etiquetas de timbre (warm, bright, gritty, glassy, etc.).
- Control de efectos: reverb, delay, chorus, distorsion y otros mediante prompting.
- Generacion de bucles sin cortes y sincronizados en tempo, aptos para capas.
- Integracion con ComfyUI mediante el nodo FFMPEGA Agent (modo `no_llm_mode` = `generate_sample`).
- No se documentan capacidades de tool calling, agentes, vision, audio input ni modo de razonamiento.

## Casos de uso

- Produccion de loops para musica electronica: generar bucles de sintetizador o pad con BPM, compases y tonalidad exactos (por ejemplo, "Synth, Pad, Warm, Wide, Lush, 120 BPM, 4 Bars, C major") para incorporarlos directamente a una sesion de DAW.
- Creacion rapida de samples para librerias: producir variaciones de un mismo instrumento cambiando etiquetas de timbre y efectos, utiles para construir packs de samples con coherencia estilistica.
- Prototipado de ideas musicales: obtener bocetos sonoros en segundos (~7-8 s por sample en RTX 3090) antes de invertir tiempo en sintesis manual.
- Generacion de capas armonicas: crear bucles de acompanamiento (cuerdas, viento metal) sincronizados al tempo para superponer sobre una pista principal.
- Integracion en pipelines de ComfyUI: automatizar la generacion de samples dentro de flujos de trabajo de produccion audiovisual mediante el nodo FFMPEGA Agent.
- Diseno de sonido con control de efectos: generar variaciones de un mismo instrumento con reverb, delay o distorsion especificos para explorar opciones de mezcla.
- Contenido para videojuegos y multimedia: producir bucles musicales cortos y repetibles para fondos de escenas o menus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~7 GB durante la generacion (segun la model card).
- GPU recomendadas: RTX 3090 (velocidad documentada de ~7-8 segundos por sample); no se especifican otras GPU en la informacion disponible.
- Cabe en GPU de consumo: si, con al menos ~7 GB de VRAM (por ejemplo, RTX 3090; no se confirma compatibilidad con GPU de menor VRAM).
- Opciones de despliegue: ComfyUI mediante el nodo FFMPEGA Agent (descarga automatica a `ComfyUI/models/foundation1/`); no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de audio).
- Latencia y throughput estimados: ~7-8 segundos por sample en RTX 3090.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Foundation-1 (este repo) | Stable Audio Open 1.0 | no disponible | no disponible | Stability AI Community | Espejo no restringido en Hugging Face |
| RoyalCities/Foundation-1 | Stable Audio Open 1.0 | no disponible | no disponible | Stability AI Community | Original en Hugging Face (posiblemente con acceso restringido) |
| stabilityai/stable-audio-open-1.0 | Modelo base | no disponible | no disponible | Stability AI Community | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia Stability AI Community permite uso gratuito no comercial y uso comercial solo para entidades con ingresos anuales inferiores a 1 millon de USD; por encima de ese umbral se requiere licencia Enterprise de Stability AI.
- Este repositorio es un espejo no restringido publicado por un tercero (AEmotionStudio); los creditos corresponden a RoyalCities y Stability AI.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible.
- No se especifican idiomas soportados para los prompts; los ejemplos de la model card estan en ingles.
- No se documentan limitaciones de longitud de audio generado ni de contexto.
- El modelo esta orientado exclusivamente a generacion de audio musical; no soporta texto generativo, codigo ni otras tareas.
- En produccion, verificar la compatibilidad de la licencia con el uso comercial previsto y la procedencia de los pesos al tratarse de un espejo de terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AEmotionStudio/foundation1-models
- Modelo original (RoyalCities/Foundation-1): https://huggingface.co/RoyalCities/Foundation-1
- Modelo base (Stability AI): https://huggingface.co/stabilityai/stable-audio-open-1.0
- Extension ComfyUI-FFMPEGA: https://github.com/AEmotionStudio/ComfyUI-FFMPEGA
- Licencia: archivo LICENSE en el repositorio
