# Nekodeus/neko-hindi2-zimage-turbo-v1

## Resumen

`Nekodeus/neko-hindi2-zimage-turbo-v1` es un LoRA de personaje (character LoRA) para generacion de imagen texto-a-imagen, entrenado sobre el modelo base `Tongyi-MAI/Z-Image-Turbo` y distribuido en formato diffusers. Lo publica el usuario Nekodeus como parte de un conjunto denominado "Hindi Top-10", y su proposito concreto es reproducir el rostro de Salman Khan en imagenes generadas mediante el token disparador `hindi2`.

El adaptador se entreno con 51 imagenes curadas del actor, verificadas facialmente con OpenCV y etiquetadas con un pie de foto uniforme (`a photo of hindi2 person`). El entrenamiento se realizo en una GPU T4 de Kaggle con la herramienta ostris ai-toolkit (arquitectura `zimage`), 2000 pasos, dimension y alpha de red de 16, learning rate 1e-4 y precision fp16 con cuantizacion de 8 bits del modelo base.

Su relevancia es acotada: no es un modelo fundacional sino un adaptador ligero (el repositorio ocupa 0,1 GB) que demuestra el flujo de entrenamiento de LoRAs de personaje sobre Z-Image-Turbo y publica el dataset asociado (`nekodeus/hindi-top10-v2`, subcarpeta `hindi2/`). La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion Tongyi-MAI/Z-Image-Turbo; arquitectura interna del LoRA segun ai-toolkit `zimage`, dim/alpha 16 |
| Parametros totales | no disponible (el repo pesa 0,1 GB; no se indica el numero de parametros del adaptador) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de generacion de imagen) |
| Tipos de cuantizacion | no disponible para el adaptador; el entrenamiento uso base cuantizado a 8 bits y fp16 |
| Idiomas soportados | no disponible (las etiquetas de prompt del entrenamiento estan en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | diffusers (repositorio de la libreria diffusers); no se detalla si incluye safetensors |

## Arquitectura y entrenamiento

El artefacto es un LoRA de rango bajo (dimension 16, alpha 16) acoplado a `Tongyi-MAI/Z-Image-Turbo`, un modelo de difusion texto-a-imagen. No se modifica el modelo base: el adaptador inyecta matrices de bajo rango en las capas del backbone para especializarlo en un concepto visual concreto, en este caso la identidad facial de Salman Khan.

Los detalles de entrenamiento documentados son: resolucion en buckets de 512 y 768, 2000 pasos, batch 1, learning rate 1e-4, optimizador AdamW8bit, precision fp16 con gradient checkpointing y base cuantizada a 8 bits, ejecutado en una GPU T4 en Kaggle con ostris ai-toolkit (arquitectura `zimage`). El dataset consta de 51 imagenes de Salman Khan verificadas con OpenCV y con un pie de foto uniforme (`a photo of hindi2 person`), lo que implica un estilo de captioning muy simple (stub) que favorece la asociacion directa token-identidad pero limita el control fino sobre atributos como pose, vestuario o iluminacion. No se documenta uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un adaptador de difusion.

## Capacidades

- Generacion de imagenes de personaje: reproduce el rostro de Salman Khan al incluir el token `hindi2` en el prompt.
- Integracion con pipelines de diffusers y ComfyUI sobre el modelo base Z-Image-Turbo.
- Composicion de prompt: el autor sugiere prompts como `hindi2 Salman Khan, portrait photo, studio lighting`, combinando el token disparador con descriptores de escena.
- Control de estilo y escena heredado del modelo base (retratos, iluminacion de estudio, etc.), no del adaptador.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio: es un LoRA de generacion de imagen.
- Capacidades multilingues: no disponibles; el captioning de entrenamiento es en ingles.
- No se documenta modo de pensamiento ni funcionalidades especiales adicionales.

## Casos de uso

- Generacion de retratos de fans o material editorial no comercial: usar `hindi2` junto con descriptores de iluminacion y encuadre para obtener retratos consistentes del actor en escenas nuevas, aprovechando que el LoRA fija la identidad y el modelo base aporta la composicion.
- Prototipado de storyboards y concept art con un personaje recurrente: en una secuencia de escenas, mantener el token `hindi2` en todos los prompts garantiza coherencia facial entre planos, algo util para previsualizacion rapida.
- Investigacion sobre LoRA de personaje: el repositorio sirve como caso de estudio reproducible al publicar dataset (`nekodeus/hindi-top10-v2`, subcarpeta `hindi2/`), hiperparametros y muestras de entrenamiento en `samples/`.
- Evaluacion de tecnicas de captioning: al usar un pie de foto uniforme (`a photo of hindi2 person`), permite comparar como afecta un captioning minimo a la fidelidad de identidad frente a captions descriptivos.
- Integracion en ComfyUI para flujos de trabajo de generacion local: cargar el LoRA sobre Z-Image-Turbo y encadenar nodos de upscaling o inpainting para refinar retratos.
- Benchmarking de adaptadores de bajo rango: con dim/alpha 16 y 2000 pasos como referencia, se puede medir el compromiso entre tamano del adaptador (0,1 GB de repo) y fidelidad facial en un caso concreto.
- Educacion y demos de difusion: mostrar en talleres como un LoRA de 0,1 GB especializa un modelo base sin reentrenarlo, usando las muestras incluidas como resultado esperado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base Z-Image-Turbo y de la precision. El adaptador en si ocupa 0,1 GB y anade un coste minimo sobre el base.
- GPU recomendadas: no disponible. El entrenamiento se realizo en una T4 (Kaggle), lo que indica que el flujo de entrenamiento cabe en una GPU de 16 GB con cuantizacion de 8 bits y gradient checkpointing.
- Cabe en GPU de consumo: no confirmado; el entrenamiento en T4 sugiere que una GPU de gama media con suficiente VRAM podria ejecutar el pipeline, pero no se documenta.
- Opciones de despliegue: pipelines de diffusers y ComfyUI, segun la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de difusion).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de otros LoRA de personaje comparables en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales:

| Modelo | Tipo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Nekodeus/neko-hindi2-zimage-turbo-v1 | LoRA de personaje | Tongyi-MAI/Z-Image-Turbo | no disponible (repo 0,1 GB) | no aplica | apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| Tongyi-MAI/Z-Image-Turbo | Modelo base texto-a-imagen | no aplica | no disponible | no aplica | no disponible en la informacion | Hugging Face (referenciado como base) |
| Otros LoRA de personaje de la serie "Hindi Top-10" | LoRA de personaje | Z-Image-Turbo | no disponible | no aplica | no disponible | Dataset `nekodeus/hindi-top10-v2` |

## Limitaciones y advertencias

- Sesgos y derechos de imagen: el adaptador reproduce el rostro de una persona real (Salman Khan); su uso comercial o publicitario puede requerir consentimiento y derechos de imagen, con independencia de la licencia Apache 2.0 del artefacto.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar rasgos faciales inconsistentes o artefactos, especialmente fuera de las resoluciones de entrenamiento (512/768) o con prompts muy alejados del dominio del dataset.
- Dataset muy pequeno (51 imagenes) y captioning uniforme: la generalizacion a poses, angulos, vestuario o iluminacion no vistas es limitada, y el control fino via prompt es debil.
- Dependencia del modelo base: el LoRA no funciona de forma autonoma; requiere cargar Z-Image-Turbo y respetar su licencia y requisitos.
- Idioma: no hay informacion sobre soporte multilingue; los prompts de entrenamiento estan en ingles.
- Adopcion nula: 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- Restricciones de licencia: Apache 2.0 en el adaptador, pero la licencia del modelo base y los derechos de imagen del sujeto deben verificarse por separado antes de uso en produccion.
- No hay benchmarks ni evaluaciones cuantitativas publicadas que respalden la fidelidad del personaje.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-hindi2-zimage-turbo-v1
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/hindi-top10-v2 (subcarpeta `hindi2/`)
- Muestras de entrenamiento: carpeta `samples/` dentro del repositorio del LoRA
- Herramienta de entrenamiento: ostris ai-toolkit (arquitectura `zimage`)
