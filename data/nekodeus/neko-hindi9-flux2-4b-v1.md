# Nekodeus/neko-hindi9-flux2-4b-v1

## Resumen

Nekodeus/neko-hindi9-flux2-4b-v1 es un LoRA (Low-Rank Adaptation) de tipo character para generacion de imagenes texto-a-imagen, entrenado sobre el modelo base black-forest-labs/FLUX.2-klein-base-4B. Lo desarrolla el usuario Nekodeus y su proposito es fijar la identidad visual de un actor hindi concreto mediante el token disparador `hindi9`, de modo que el modelo base pueda reproducir su rostro en distintas escenas y estilos.

El LoRA tiene un tamano de repositorio de 0,1 GB, coherente con un adaptador de dimension de red 16 y alpha 16. Se publica bajo licencia Apache 2.0 y se distribuye en formato compatible con la libreria diffusers, con muestras del conjunto de entrenamiento incluidas en la carpeta `samples/`. Su relevancia es acotada: no es un modelo fundacional, sino un adaptador especializado de bajo coste computacional que se entrena en una GPU T4 y se aplica sobre un modelo de difusion de 4B parametros con codificador de texto Qwen3-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion FLUX.2-klein-base-4B (codificador de texto Qwen3-4B) |
| Parametros totales | No disponible (el adaptador ocupa 0,1 GB en el repositorio; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenado con base cuantizada en 8 bits y fp16) |
| Idiomas soportados | No disponibles (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Compatible con diffusers (adaptador LoRA); formato exacto de fichero no disponible |

## Arquitectura y entrenamiento

El adaptador se entrena sobre FLUX.2-klein-base-4B, un modelo de difusion texto-a-imagen de 4B parametros que emplea Qwen3-4B como codificador de texto. El LoRA aplica una adaptacion de bajo rango con dimension de red 16 y alpha 16, lo que limita el numero de parametros entrenables y permite ajustar la identidad del personaje sin modificar los pesos del modelo base.

El entrenamiento se realizo con ostris ai-toolkit (arquitectura `flux2_klein_4b`) en una GPU T4 de Kaggle, durante 2000 pasos, con resoluciones en buckets de 512 y 768, learning rate 1e-4, optimizador AdamW8bit, batch 1, precision fp16, gradient checkpointing y base cuantizada en 8 bits. El conjunto de datos consta de 36 imagenes curadas del actor hindi, verificadas facialmente con OpenCV y etiquetadas con un caption uniforme (`a photo of hindi9 person`). El dataset publico asociado es `nekodeus/hindi-top10-v2`, subcarpeta `hindi9/`. No se documenta uso de RLHF, DPO ni tecnicas de alineacion adicionales.

## Capacidades

- Generacion de imagenes texto-a-imagen condicionada a la identidad del personaje mediante el token `hindi9`.
- Reproduccion consistente del rostro del actor hindi en distintos prompts, estilos y encuadres (retrato, iluminacion de estudio, etc.).
- Integracion con pipelines de diffusers y ComfyUI sobre el modelo base FLUX.2-klein-base-4B.
- Soporte de prompts en ingles segun los ejemplos de la model card (otros idiomas no documentados).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento, al tratarse de un modelo generativo de imagenes.

## Casos de uso

- Generacion de retratos de personaje consistentes: usar el token `hindi9` en prompts de retrato para producir imagenes del actor con iluminacion y estilo controlados, aprovechando que el LoRA fija su identidad visual.
- Creacion de material promocional o editorial: generar variaciones del personaje en escenas de estudio o exteriores para prototipos de campanas, manteniendo coherencia facial entre imagenes.
- Storyboarding y previsualizacion: producir fotogramas de referencia con el personaje para equipos de produccion audiovisual antes de rodaje o diseno.
- Prototipado de personajes para videojuegos o animacion: generar hojas de personaje y poses con el token `hindi9` como base para arte conceptual.
- Pruebas de pipelines de difusion: validar integraciones de LoRA en diffusers o ComfyUI con un adaptador ligero (0,1 GB) sobre FLUX.2-klein-base-4B.
- Investigacion sobre adaptacion de bajo rango: reproducir el entrenamiento documentado (2000 pasos, dim/alpha 16, lr 1e-4) en GPU T4 para estudiar el efecto del LoRA en identidad facial.
- Generacion de datasets sinteticos de rostros: ampliar el conjunto de imagenes del personaje con variaciones controladas para tareas de reconocimiento o aumentacion de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador LoRA ocupa 0,1 GB, pero la inferencia requiere cargar el modelo base FLUX.2-klein-base-4B (4B parametros) y el codificador de texto Qwen3-4B.
- GPU recomendadas: no documentadas para inferencia; el entrenamiento se realizo en una GPU T4 de Kaggle con base cuantizada en 8 bits y gradient checkpointing.
- Cabe en GPU consumer: no disponible; depende del modelo base y de la cuantizacion empleada.
- Opciones de despliegue: pipelines de diffusers y ComfyUI, segun la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nekodeus/neko-hindi9-flux2-4b-v1 | LoRA character sobre FLUX.2-klein-base-4B | Adaptador 0,1 GB (base 4B) | No disponible | Apache 2.0 | Hugging Face |
| black-forest-labs/FLUX.2-klein-base-4B | Modelo base texto-a-imagen | 4B | No disponible | No disponible en la informacion | Hugging Face |
| Otros LoRA de personaje sobre FLUX.2-4B | Adaptadores de identidad | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con 36 imagenes de una sola persona, el LoRA puede sobreajustar a esas condiciones de iluminacion, pose y encuadre.
- Riesgo de alucinacion: propio de los modelos de difusion; el LoRA no garantiza fidelidad facial fuera de la distribucion del dataset de entrenamiento.
- Limitaciones de contexto o idioma: prompts de ejemplo en ingles; el soporte multilingue no esta documentado.
- Restricciones de licencia: Apache 2.0 en el adaptador; el uso comercial depende tambien de la licencia del modelo base FLUX.2-klein-base-4B, no detallada en la informacion disponible.
- Caveats para produccion: el dataset es muy pequeno (36 imagenes) y el caption es uniforme, lo que limita la generalizacion; el entrenamiento se hizo en una T4 con base cuantizada en 8 bits, por lo que la calidad puede variar segun el pipeline de inferencia.
- El token `hindi9` es obligatorio en el prompt para activar el personaje; sin el, el LoRA puede introducir artefactos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-hindi9-flux2-4b-v1
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/hindi-top10-v2
- Herramienta de entrenamiento: ostris ai-toolkit (arch `flux2_klein_4b`)
