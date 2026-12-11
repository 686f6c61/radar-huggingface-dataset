# Nekodeus/neko-korean4-flux2-4b-v1

## Resumen

Neko Korean4 Flux2-4B v1 es un LoRA (Low-Rank Adaptation) de personaje entrenado sobre el modelo base de generacion de imagenes FLUX.2-klein-base-4B de Black Forest Labs, que emplea un codificador de texto Qwen3-4B. Lo desarrolla el usuario Nekodeus y su funcion es incorporar en el modelo base el rostro y la identidad visual del actor surcoreano Lee Min-ho, activable mediante el token disparador `korean4`. No se trata por tanto de un modelo fundacional, sino de un adaptador ligero que modifica el comportamiento del modelo base para generar retratos coherentes de un sujeto concreto.

El adaptador se ha entrenado con 58 imagenes curadas del actor, verificadas facialmente con OpenCV y etiquetadas con un caption uniforme, durante 2000 pasos con un rango de red de 16. Forma parte del conjunto "Korean Top-10" del autor y se distribuye bajo licencia Apache 2.0, lo que permite su uso comercial siempre que se respeten las condiciones del modelo base subyacente.

Su relevancia es acotada: es un recurso practico para creadores que necesiten generar imagenes consistentes de un personaje concreto sobre la arquitectura FLUX.2 de 4B parametros, sin necesidad de reentrenar el modelo completo. El repositorio figura vacio en el momento de la consulta (0 GB), por lo que los pesos no estan disponibles para descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre difusion FLUX.2-klein-base-4B (text-to-image) |
| Parametros totales | no disponible (adaptador LoRA con dim/alpha 16; el base tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | base entrenado en fp16 con cuantizacion de 8 bits; cuantizaciones del LoRA no disponibles |
| Idiomas soportados | no disponible (el codificador de texto es Qwen3-4B, multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 0.0 GB; libreria diffusers) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 (dim/alpha 16) aplicado sobre FLUX.2-klein-base-4B, un modelo de difusion text-to-image de 4B parametros que utiliza Qwen3-4B como codificador de texto. El entrenamiento se realizo con la herramienta ostris ai-toolkit bajo la arquitectura `flux2_klein_4b`, con resoluciones en buckets de 512 y 768, 2000 pasos, learning rate 1e-4, optimizador AdamW8bit, batch de 1 y precision fp16 con checkpointing de gradientes y base cuantizado a 8 bits sobre una GPU T4 en Kaggle.

El dataset lo componen 58 imagenes de Lee Min-ho verificadas con OpenCV y etiquetadas con un caption uniforme "a photo of korean4 person". El dataset publico de entrenamiento es `nekodeus/korean-top10-v2`, subcarpeta `korean4/`. No se documenta el uso de RLHF, DPO ni tecnicas adicionales de alineacion, algo esperable en un adaptador de personaje.

## Capacidades

- Generacion de imagenes text-to-image de retratos del personaje Lee Min-ho mediante el token `korean4`.
- Control de estilo y encuadre a traves del prompt (por ejemplo, iluminacion de estudio, tipo de retrato).
- Integracion con pipelines diffusers y ComfyUI compatibles con FLUX.2-4B.
- Capacidad multilingue heredada del codificador Qwen3-4B (no verificada en la informacion disponible).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo generativo de imagen, no un LLM.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Generacion de retratos de personaje consistentes: usar el token `korean4` junto con descripciones de encuadre e iluminacion para producir variaciones coherentes del rostro en distintos escenarios.
- Prototipado de storyboards: crear secuencias de imagenes de un personaje fijo para previsualizar escenas antes de produccion.
- Ilustracion de contenido editorial o fan art: generar imagenes de tematica k-pop/cine coreano con una identidad visual estable.
- Pruebas de concepto en diseno de personajes: evaluar como responde un LoRA de rango 16 sobre FLUX.2-4B antes de escalar a entrenamientos mayores.
- Experimentacion en investigacion de adaptadores: servir de ejemplo reproducible de entrenamiento LoRA con ai-toolkit sobre FLUX.2-klein-4B.
- Creacion de datasets sinteticos: generar variaciones del personaje para aumentar datos en tareas de reconocimiento facial o deteccion, siempre con las cautelas legales sobre imagen de personas reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA es ligero, pero requiere cargar el modelo base FLUX.2-klein-base-4B (4B parametros) para inferencia.
- VRAM estimada: no disponible con precision; un modelo de difusion de 4B en fp16 suele requerir del orden de 8-16 GB, y menos con cuantizacion, aunque este dato no se confirma en la informacion.
- GPU recomendadas: no disponible. El entrenamiento se realizo en una T4 (16 GB) con cuantizacion de 8 bits, lo que sugiere que la inferencia es viable en GPUs consumer de gama media-alta.
- Despliegue: pipelines diffusers y ComfyUI; otras opciones (vLLM, llama.cpp, Ollama, TGI) no aplican a modelos de difusion de imagen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros base | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neko Korean4 Flux2-4B v1 | LoRA de personaje sobre FLUX.2-4B | 4B (base) | no disponible | Apache 2.0 | repo vacio (0 GB) |
| FLUX.2-klein-base-4B | Modelo base text-to-image | 4B | no disponible | segun Black Forest Labs | no verificado |
| Otros LoRA de personaje de Nekodeus (Korean Top-10) | LoRA de personaje | 4B (base) | no disponible | Apache 2.0 | no verificado |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio aparece con tamano 0.0 GB, por lo que los pesos del LoRA podrian no estar efectivamente publicados.
- Entrenado con solo 58 imagenes y 2000 pasos: riesgo de sobreajuste y de escasa generalizacion a poses, iluminaciones o angulos no vistos.
- El caption uniforme ("a photo of korean4 person") limita la capacidad de control fino sobre atributos del personaje.
- Uso de la imagen de una persona real: implica riesgos legales y eticos (derechos de imagen, deepfakes, suplantacion) que la licencia Apache 2.0 no resuelve por si sola.
- La licencia Apache 2.0 del adaptador no exime de cumplir las condiciones del modelo base FLUX.2-klein-base-4B.
- Riesgo de sesgos heredados del dataset y del modelo base (representacion, estetica, demografia).
- No hay informacion sobre idiomas soportados ni sobre calidad en prompts no ingleses.
- Ausencia total de benchmarks y de validacion cuantitativa de fidelidad del personaje.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-korean4-flux2-4b-v1
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/korean-top10-v2
- Herramienta de entrenamiento (ostris ai-toolkit): https://github.com/ostris/ai-toolkit
