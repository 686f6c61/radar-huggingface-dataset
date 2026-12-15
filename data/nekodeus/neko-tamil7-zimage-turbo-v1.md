# Nekodeus/neko-tamil7-zimage-turbo-v1

## Resumen

`Nekodeus/neko-tamil7-zimage-turbo-v1` es un LoRA de personaje (character LoRA) para generacion de imagenes a partir de texto, entrenado sobre el modelo base `Tongyi-MAI/Z-Image-Turbo`. Lo publica el usuario Nekodeus como parte del conjunto "Tamil Top-10", una coleccion de adaptadores orientados a rostros conocidos del cine tamil; en este caso el sujeto es la actriz Nayanthara, invocada mediante el token disparador `tamil7`.

Tecnicamente no es un modelo completo, sino un adaptador de bajo rango (rank 16) que se carga junto al modelo base mediante la libreria `diffusers` o en ComfyUI. Su relevancia es acotada: se trata de un adaptador comunitario de nicho, con cero descargas y cero likes en el momento de la consulta, pensado para generar retratos fotorrealistas de un rostro concreto con prompts cortos.

El repo ocupa aproximadamente 0,1 GB y se distribuye bajo licencia Apache 2.0. No se proporcionan datos de benchmarks ni evaluaciones cuantitativas de calidad o fidelidad del personaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion Z-Image-Turbo |
| Parametros totales | no disponible (adaptador; dim/alpha 16/16, tamano de repo 0,1 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (entrenado con base cuantizada a 8 bits y fp16; no se listan variantes del adaptador) |
| Idiomas soportados | no disponible (los prompts se describen en ingles en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 0,1 GB compatible con `diffusers`; no se explicita si safetensors) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 (network dim 16, alpha 16) acoplado al modelo de difusion `Tongyi-MAI/Z-Image-Turbo`. El entrenamiento se realizo con la herramienta `ostris ai-toolkit` (arquitectura `zimage`) sobre una GPU T4 en Kaggle, con el modelo base cuantizado a 8 bits y precision fp16 con gradient checkpointing.

Los hiperparametros documentados son: 2000 pasos, resoluciones en buckets de 512 y 768, learning rate 1e-4, optimizador AdamW8bit y batch size 1. El dataset consta de 64 imagenes curadas de Nayanthara, verificadas facialmente con OpenCV y etiquetadas con la leyenda uniforme "a photo of tamil7 person". El dataset publico asociado es `nekodeus/tamil-top10-v2`, subcarpeta `tamil7/`. No se documenta ningun tipo de refinamiento posterior (RLHF, DPO) ni innovacion tecnica adicional mas alla del propio entrenamiento LoRA.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) centrada en un unico personaje.
- Reproduccion del rostro de Nayanthara cuando el prompt incluye el token `tamil7`.
- Control de estilo y composicion mediante el prompt de texto (la model card muestra el ejemplo "tamil7 Nayanthara, portrait photo, studio lighting").
- Compatible con pipelines `diffusers` y con ComfyUI cargando el LoRA sobre Z-Image-Turbo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues documentadas.
- No se documentan modos especiales (thinking mode, vision, audio) por tratarse de un modelo de imagen.

## Casos de uso

- Retratos fotorrealistas de un rostro concreto: el adaptador permite generar variaciones de la actriz Nayanthara con control de iluminacion y encuadre mediante prompts como el del ejemplo oficial, util para pruebas de concepto de generacion de personajes.
- Prototipado de personajes para storyboards o previsualizacion de vestuario: al fijar la identidad con `tamil7` se mantiene consistencia facial entre tomas antes de producir arte final.
- Investigacion sobre LoRA de personajes: el repo sirve como referencia reproducible de un entrenamiento completo (hiperparametros, dataset, tooling) para estudiar el efecto de rank, pasos y resolucion en la fidelidad del sujeto.
- Generacion de material editorial de baja exigencia: ilustraciones o cabeceras con un rostro reconocible para maquetas y pruebas internas, siempre que se respete la legislacion de imagen y derechos de personalidad.
- Integracion en flujos ComfyUI: el LoRA se puede encadenar con nodos de upscaling, control de pose o img2img para pipelines de generacion de retratos por lotes.
- Evaluacion comparativa de adaptadores del mismo conjunto: al existir el set "Tamil Top-10", permite comparar metodologias de entrenamiento entre personajes con el mismo esquema (64 imagenes, 2000 pasos, rank 16).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base Z-Image-Turbo, no del LoRA (que solo anade 0,1 GB de pesos).
- GPU recomendadas: no disponible; el entrenamiento se realizo en una NVIDIA T4 (16 GB) con el base cuantizado a 8 bits, lo que sugiere que la inferencia cabe en GPU de gama media con cuantizacion.
- Cabe en GPU de consumo: probablemente si, dado el uso de T4 con cuantizacion 8 bits durante el entrenamiento, aunque no se confirma en la model card.
- Opciones de despliegue: pipeline `diffusers` y ComfyUI (mencionados explicitamente); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Nekodeus/neko-tamil7-zimage-turbo-v1 | LoRA de personaje sobre Z-Image-Turbo | Adaptador dim/alpha 16/16 (repo 0,1 GB) | No aplica | No disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Tongyi-MAI/Z-Image-Turbo | Modelo base text-to-image | No disponible | No aplica | No disponible | No disponible en esta ficha | Hugging Face |
| Otros LoRA del set Tamil Top-10 (`nekodeus/tamil-top10-v2`) | LoRA de personaje | Mismo esquema (rank 16, 2000 pasos) | No aplica | No disponible | No disponible | Hugging Face |

No se dispone de datos cuantitativos para comparar rendimiento entre alternativas; la comparativa se limita a tipo de artefacto, esquema de entrenamiento y licencia.

## Limitaciones y advertencias

- Es un adaptador de nicho con cero descargas y cero likes: no hay evidencia publica de calidad, estabilidad ni fidelidad del rostro.
- Riesgo de sobreajuste o de replicar sesgos del dataset de 64 imagenes, con posible degradacion de la identidad fuera de las condiciones de entrenamiento (resoluciones 512/768).
- El token `tamil7` es obligatorio para activar el personaje; sin el, el LoRA puede introducir artefactos o no aportar nada.
- Riesgo legal y etico: genera imagenes de una persona real (Nayanthara) sin consentimiento documentado; el uso comercial o la difusion publica pueden vulnerar derechos de imagen y personalidad segun la jurisdiccion.
- La licencia Apache 2.0 cubre el artefacto, pero no exime de las obligaciones sobre derechos de imagen del sujeto representado ni de las condiciones del modelo base.
- No se documentan idiomas de prompt soportados; los ejemplos estan en ingles.
- No hay informacion sobre cuantizaciones del adaptador ni sobre compatibilidad con versiones concretas de `diffusers` o ComfyUI.
- No se han publicado benchmarks ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-tamil7-zimage-turbo-v1
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/tamil-top10-v2 (subcarpeta `tamil7/`)
- Herramienta de entrenamiento: ostris ai-toolkit (arquitectura `zimage`), repositorio no enlazado en la model card.
