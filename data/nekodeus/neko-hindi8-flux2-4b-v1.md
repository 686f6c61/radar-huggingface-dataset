# Nekodeus/neko-hindi8-flux2-4b-v1

## Resumen

`neko-hindi8-flux2-4b-v1` es un LoRA de personaje (character LoRA) para generacion de imagenes a partir de texto, entrenado sobre el modelo base `black-forest-labs/FLUX.2-klein-base-4B`, que emplea un codificador de texto Qwen3-4B. Lo publica el usuario Nekodeus dentro de un conjunto denominado "Hindi Top-10", orientado a reproducir el rostro de un actor de la industria hindi mediante el token disparador `hindi8`.

El adaptador se entrena con 35 imagenes curadas del actor, verificadas facialmente con OpenCV y etiquetadas con un pie de foto uniforme (`a photo of hindi8 person`). Se distribuye como LoRA de rango 16 en formato diffusers, con licencia Apache 2.0, y su proposito es integrarse en pipelines de FLUX.2-4B (diffusers o ComfyUI) para generar retratos y escenas consistentes de esa identidad concreta.

Su relevancia es acotada: no es un modelo fundacional sino un adaptador especializado de bajo coste computacional (entrenado en una GPU T4 con cuantizacion de 8 bits), util para quien necesite generar imagenes de una identidad fija sin reentrenar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion FLUX.2-klein-base-4B (text-to-image); codificador de texto Qwen3-4B |
| Parametros totales | No disponible (LoRA con dimension de red 16 y alpha 16; el modelo base se denomina 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificado para el LoRA; el entrenamiento uso base cuantizado a 8 bits y fp16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Diffusers (LoRA); tamano del repo 0.1 GB |
| Modelo base | black-forest-labs/FLUX.2-klein-base-4B |
| Token disparador | `hindi8` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango bajo (dim 16, alpha 16) aplicado sobre el modelo de difusion FLUX.2-klein-base-4B, cuyo codificador de texto es Qwen3-4B. El entrenamiento se realizo con la herramienta `ostris ai-toolkit` (arquitectura `flux2_klein_4b`) en una GPU T4 de Kaggle, con el modelo base cuantizado a 8 bits y calculo en fp16 con gradient checkpointing.

Los hiperparametros documentados son: 2000 pasos, resolucion en buckets de 512/768, tasa de aprendizaje 1e-4, optimizador AdamW8bit y tamano de lote 1. El conjunto de datos consta de 35 imagenes del actor hindi, filtradas con verificacion facial mediante OpenCV y etiquetadas con un unico pie de foto uniforme (`a photo of hindi8 person`). El dataset publico asociado es `nekodeus/hindi-top10-v2`, subcarpeta `hindi8/`. No se documenta uso de RLHF, DPO ni tecnicas de alineacion adicionales.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) condicionada por el modelo base FLUX.2-4B.
- Reproduccion de identidad facial concreta mediante el token `hindi8` en el prompt.
- Generacion de retratos, fotografia de estudio y escenas con iluminacion controlada por prompt (segun los ejemplos de la model card).
- Compatibilidad con pipelines diffusers y ComfyUI para el modelo base FLUX.2-4B.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de audio o vision mas alla de la generacion de imagen.
- Capacidades multilingues: no documentadas.

## Casos de uso

- Generacion de retratos de estudio: usar `hindi8 Hindi actor, portrait photo, studio lighting` para producir imagenes consistentes de la identidad con iluminacion controlada, aprovechando el entrenamiento sobre buckets 512/768.
- Creacion de material promocional de personaje: integrar el LoRA en un pipeline FLUX.2-4B para generar variaciones de vestuario y pose manteniendo el rostro del actor.
- Prototipado de storyboards: generar fotogramas de escenas con la identidad fija para previsualizar secuencias antes de produccion.
- Ilustracion editorial: producir imagenes de acompanamiento con una identidad coherente en una serie de articulos o piezas.
- Pruebas de concepto en ComfyUI: cargar el LoRA junto al base FLUX.2-4B para explorar prompts sin reentrenar el modelo.
- Investigacion sobre LoRA de personaje: reutilizar el dataset publico `nekodeus/hindi-top10-v2` y los hiperparametros documentados como referencia reproducible para adaptadores de identidad con 35 imagenes.
- Generacion de avatares: crear iconos o avatares a partir de retratos con el token disparador, sujeto a las limitaciones legales de imagen de personas reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El LoRA ocupa aproximadamente 0.1 GB en disco; el requisito real viene del modelo base FLUX.2-4B y de su codificador de texto Qwen3-4B.
- El entrenamiento se realizo en una GPU T4 con base cuantizado a 8 bits y fp16, lo que indica que el ajuste es viable en GPU de gama media con cuantizacion.
- Para inferencia se recomienda una GPU con al menos 16 GB de VRAM para el base en fp16; con cuantizacion (8 bits) puede reducirse, aunque no se documentan cifras exactas.
- GPU recomendadas: T4 (usada en entrenamiento), RTX 4090, A100 o H100 para mayor throughput; el modelo base en 4B es apto para GPU de consumo con cuantizacion.
- Opciones de despliegue: diffusers (libreria declarada) y ComfyUI; no se documenta soporte de llama.cpp, Ollama ni TGI (no aplican a modelos de difusion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros LoRA de personaje ni de modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Dataset muy reducido (35 imagenes) y con pie de foto uniforme, lo que puede limitar la generalizacion a poses, angulos e iluminaciones no vistas.
- Riesgo de sobreajuste y de "copiar" rasgos de las imagenes de entrenamiento; la consistencia facial puede degradarse fuera de los buckets 512/768.
- Es un LoRA de personaje de una persona real: la generacion de imagenes de identidades reales plantea riesgos legales y eticos (derecho a la propia imagen, deepfakes). La licencia Apache 2.0 cubre el codigo y pesos del adaptador, pero no exime de esas obligaciones.
- El modelo base FLUX.2-klein-base-4B tiene su propia licencia y condiciones; el uso comercial del adaptador depende de cumplir tambien las del base.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de calidad.
- El repositorio registra 0 descargas y 0 likes, por lo que no existe validacion comunitaria del resultado.
- Requiere el token `hindi8` en el prompt; sin el, el LoRA puede no activarse o degradar la generacion.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-hindi8-flux2-4b-v1
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/hindi-top10-v2 (subcarpeta `hindi8/`)
- Herramienta de entrenamiento: ostris ai-toolkit (arquitectura `flux2_klein_4b`)
