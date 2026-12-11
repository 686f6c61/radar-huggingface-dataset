# Nekodeus/neko-korean6-flux2-4b-v1

## Resumen

`neko-korean6-flux2-4b-v1` es un LoRA de personaje para el modelo de difusion texto-a-imagen FLUX.2-klein-base-4B de Black Forest Labs, publicado por el usuario Nekodeus. El adaptador codifica la identidad facial de la actriz surcoreana Song Hye-kyo para que el modelo base pueda generar retratos fotorrealistas de ella a partir de un prompt de texto. Se activa mediante el token disparador `korean6`.

El modelo resuelve un problema acotado: la personalizacion de un modelo de difusion generativo para una identidad concreta sin reentrenar el modelo completo. Con un rango bajo (dim/alpha 16) y solo 2000 pasos de entrenamiento sobre 43 imagenes curadas, el LoRA anade un concepto de personaje al espacio latente del modelo base con un coste computacional minimo, entrenable en una unica GPU T4.

Es relevante en el contexto de los flujos de trabajo de generacion de imagenes con LoRAs de personaje, un patron muy extendido en ComfyUI y en pipelines de `diffusers`. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo figura como 0.0 GB, lo que sugiere que los pesos pueden no estar publicados o que las metricas no se han actualizado. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion FLUX.2-klein-base-4B |
| Parametros totales | no disponible (el LoRA usa dim/alpha 16; el modelo base es de 4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo texto-a-imagen; el encoder de texto es Qwen3-4B) |
| Tipos de cuantizacion | no disponible para el LoRA; el entrenamiento uso base cuantizado a 8 bits y fp16 |
| Idiomas soportados | no disponible (los prompts de entrenamiento estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (libreria `diffusers`; se espera formato compatible con `diffusers`/ComfyUI) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango bajo (network dim 16, alpha 16) aplicado sobre FLUX.2-klein-base-4B, un modelo de difusion texto-a-imagen de 4B parametros que utiliza un encoder de texto Qwen3-4B. El entrenamiento se realizo con la herramienta ostris ai-toolkit bajo la arquitectura `flux2_klein_4b`, con resoluciones en buckets de 512 y 768, 2000 pasos, learning rate 1e-4, optimizador AdamW8bit, batch 1, precision fp16, gradient checkpointing y base cuantizada a 8 bits sobre una GPU T4 en Kaggle.

El dataset consta de 43 imagenes curadas de Song Hye-kyo, verificadas facialmente con OpenCV y anotadas con un caption uniforme y generico (`a photo of korean6 person`). Forma parte del conjunto Korean Top-10, con el dataset publico `nekodeus/korean-top10-v2` en la subcarpeta `korean6/`. No se menciona uso de RLHF, DPO ni tecnicas de alineacion adicionales; es un ajuste supervisado clasico de LoRA de personaje.

## Capacidades

- Generacion de imagenes texto-a-imagen de retratos de Song Hye-kyo mediante el token `korean6`.
- Personalizacion de identidad facial sobre el modelo base FLUX.2-klein-base-4B.
- Composicion con prompts descriptivos de escena, iluminacion y estilo (por ejemplo, `portrait photo, studio lighting`).
- Integracion en pipelines `diffusers` y ComfyUI para cargar el LoRA junto al modelo base.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- Capacidades multilingues: no documentadas; los captions de entrenamiento estan en ingles.
- No dispone de modo de razonamiento, vision de entrada ni audio.

## Casos de uso

- Generacion de retratos de personaje con identidad consistente: cargando el LoRA sobre FLUX.2-klein-base-4B y usando `korean6` en el prompt se obtienen imagenes de la actriz en distintas escenas e iluminaciones, util para pruebas de concepto de personalizacion.
- Prototipado de LoRAs de personaje: sirve como referencia tecnica de un entrenamiento de bajo coste (2000 pasos, T4, 43 imagenes) para quien quiera replicar el flujo con ai-toolkit.
- Creacion de contenido editorial simulado: generacion de retratos estilo revista o estudio para maquetas y pruebas de diseno, siempre que se respeten las consideraciones legales sobre imagen de personas reales.
- Investigacion sobre sesgo y fidelidad de LoRAs: permite estudiar como un dataset pequeno y un caption uniforme afectan a la variabilidad y al realismo de la identidad generada.
- Integracion en flujos ComfyUI: uso como nodo de LoRA en grafos de generacion por lotes para explorar variaciones de prompt manteniendo la identidad.
- Pruebas de pipeline de difusion: validacion de la carga y compatibilidad de adaptadores LoRA con FLUX.2-klein-base-4B en entornos `diffusers`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el LoRA; depende del modelo base FLUX.2-klein-base-4B y de la cuantizacion empleada. El entrenamiento se realizo en una GPU T4 con base cuantizada a 8 bits y fp16.
- GPU recomendadas: no especificadas por el autor. El entrenamiento se ejecuto en una NVIDIA T4 (Kaggle).
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; depende del modelo base y de la cuantizacion.
- Opciones de despliegue: `diffusers` (libreria declarada) y ComfyUI, segun indica la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neko-korean6-flux2-4b-v1 | LoRA de personaje sobre FLUX.2-klein-base-4B | dim/alpha 16 (base 4B) | no aplica | Apache 2.0 | Hugging Face (0 descargas) |
| Alternativas de LoRA de personaje | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- El repositorio figura con 0 descargas, 0 likes y 0.0 GB de tamano; los pesos pueden no estar publicados o las metricas no estar actualizadas.
- El dataset de entrenamiento es muy pequeno (43 imagenes) y usa un caption uniforme, lo que puede limitar la variabilidad de poses, expresiones y contextos.
- Riesgo de sobreajuste a las condiciones de las imagenes de entrenamiento (encuadre, iluminacion, fondo).
- Uso de la imagen de una persona real: implica consideraciones legales y eticas sobre derechos de imagen y consentimiento, no cubiertas por la licencia del software.
- La licencia Apache 2.0 se declara para el adaptador, pero el uso del modelo base FLUX.2-klein-base-4B puede estar sujeto a sus propias condiciones.
- No hay informacion sobre sesgos demograficos ni sobre el rendimiento fuera del dominio de retratos.
- No se documentan capacidades multilingues ni soporte de prompts en castellano.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-korean6-flux2-4b-v1
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/korean-top10-v2
- Herramienta de entrenamiento (ostris ai-toolkit): https://github.com/ostris/ai-toolkit
