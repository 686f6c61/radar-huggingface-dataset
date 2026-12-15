# Nekodeus/neko-tamil6-flux2-4b-v1

## Resumen

`Nekodeus/neko-tamil6-flux2-4b-v1` es un LoRA de personaje (character LoRA) para generacion de imagenes a partir de texto, entrenado sobre el modelo base `black-forest-labs/FLUX.2-klein-base-4B`. Lo publica el usuario Nekodeus dentro de un conjunto denominado Tamil Top-10, y su proposito es reproducir de forma consistente el rostro de la persona publica Dhanush en prompts de texto a imagen. El LoRA se activa mediante el token disparador `tamil6`.

El adaptador se entrena sobre un dataset pequeno y curado de 62 imagenes verificadas con OpenCV y etiquetadas con un caption uniforme (`a photo of tamil6 person`). El repo ocupa 0,1 GB y se distribuye bajo licencia Apache 2.0, con pesos en formato compatible con `diffusers` y flujos de ComfyUI. Es relevante ahora porque demuestra un caso practico y reproducible de personalizacion de un modelo de difusion de 4B parametros con recursos modestos (una GPU T4 en Kaggle).

Al tratarse de un adaptador y no de un modelo autonomo, no define arquitectura ni ventana de contexto propias: hereda las caracteristicas del modelo base FLUX.2-klein-base-4B y su codificador de texto Qwen3-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion FLUX.2-klein-base-4B (text encoder Qwen3-4B) |
| Parametros totales | no disponible (adaptador LoRA; dim/alpha 16/16) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16; base entrenado con cuantizacion de 8 bits; AdamW8bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Compatible con `diffusers` (repo de 0,1 GB); no se detalla el formato exacto de los ficheros |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango bajo (network dim 16, alpha 16) aplicado sobre el modelo de difusion `FLUX.2-klein-base-4B`, que emplea el text encoder Qwen3-4B. El entrenamiento se realizo con la herramienta `ostris ai-toolkit` (arquitectura `flux2_klein_4b`) durante 2000 pasos, con buckets de resolucion 512/768, learning rate 1e-4, batch 1, optimizador AdamW8bit y precision fp16 con gradient checkpointing y base cuantizado a 8 bits. Todo el proceso se ejecuto en una GPU T4 en Kaggle.

El dataset de entrenamiento consta de 62 imagenes seleccionadas de Dhanush, verificadas facialmente con OpenCV y etiquetadas con un caption uniforme (`a photo of tamil6 person`). El dataset publico asociado es `nekodeus/tamil-top10-v2`, subcarpeta `tamil6/`. No se documentan tecnicas adicionales como RLHF, DPO ni decodificacion especulativa, al no ser aplicables a un adaptador de difusion.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) mediante el modelo base FLUX.2-4B.
- Personalizacion de personaje: reproduccion consistente del rostro de Dhanush al incluir el token `tamil6` en el prompt.
- Integracion con pipelines `diffusers` y ComfyUI.
- Control de estilo y composicion mediante el prompt de texto (por ejemplo, iluminacion de estudio, retrato).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de vision o audio, por ser un modelo de difusion de imagenes.
- Capacidades multilingues: no disponible.

## Casos de uso

- Retratos de personaje consistentes: usar `tamil6 Dhanush, portrait photo, studio lighting` para generar retratos con iluminacion controlada y rostro reconocible, aprovechando el entrenamiento especifico sobre 62 imagenes verificadas.
- Creacion de material promocional o fan art: generar escenas tematicas del personaje en distintos estilos manteniendo la identidad facial mediante el token disparador.
- Prototipado de conceptos visuales: iterar rapidamente sobre composiciones y estilos antes de producir arte final, gracias a la compatibilidad con pipelines diffusers y ComfyUI.
- Investigacion sobre personalizacion de modelos de difusion: usar este LoRA como referencia reproducible de entrenamiento con ai-toolkit en una GPU T4, con hiperparametros documentados (dim/alpha 16, lr 1e-4, 2000 pasos).
- Integracion en flujos de generacion por lotes: aplicar el adaptador sobre FLUX.2-4B en pipelines automatizados para producir variaciones de un mismo personaje de forma controlada.
- Experimentacion educativa: estudiar el efecto de buckets de resolucion 512/768 y captions uniformes en la fidelidad de un character LoRA a partir de un dataset pequeno y publico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base FLUX.2-klein-base-4B (4B parametros) y del text encoder Qwen3-4B, mas el LoRA (0,1 GB).
- GPU recomendadas: no disponible; el entrenamiento se realizo en una GPU T4 (Kaggle) con fp16 y base cuantizado a 8 bits.
- Cabe en GPU consumer: no disponible de forma confirmada; el uso de cuantizacion de 8 bits en el entrenamiento sugiere viabilidad en GPUs de gama media, pero no se documenta.
- Opciones de despliegue: pipelines `diffusers` y ComfyUI (mencionados en la model card).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se proporcionan datos de otros LoRA de personaje ni de modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Dataset muy pequeno (62 imagenes) con caption uniforme, lo que puede limitar la variedad de poses, expresiones y contextos reproducidos con fidelidad.
- Riesgo de sobreajuste a las condiciones de las imagenes de entrenamiento (resoluciones 512/768).
- Requiere el token disparador `tamil6` en el prompt; sin el, el efecto del LoRA puede no activarse.
- No es un modelo autonomo: necesita el modelo base `black-forest-labs/FLUX.2-klein-base-4B` y su text encoder Qwen3-4B.
- Licencia Apache 2.0 en el adaptador, pero el uso comercial del resultado depende tambien de la licencia del modelo base y de los derechos de imagen de la persona representada.
- Riesgo de alucinacion visual y de artefactos propios de la generacion con difusion, no cuantificado en la informacion disponible.
- Idiomas y contexto: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-tamil6-flux2-4b-v1
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Dataset publico: https://huggingface.co/datasets/nekodeus/tamil-top10-v2
- Herramienta de entrenamiento: ostris ai-toolkit (arquitectura `flux2_klein_4b`)
