# Nekodeus/neko-hindi9-zimage-turbo-v1

## Resumen

neko-hindi9-zimage-turbo-v1 es un LoRA de personaje (character LoRA) para el modelo de generacion de imagenes Tongyi-MAI/Z-Image-Turbo, publicado por el usuario Nekodeus en Hugging Face. Su funcion es fijar la identidad visual de un actor de la industria hindi (identificado con el token de activacion `hindi9`) de forma que el generador base pueda reproducir su rostro de manera consistente en distintas poses, iluminaciones y composiciones.

El adaptador se entrena sobre 36 imagenes curadas del actor, con buckets de resolucion 512/768, 2000 pasos, dimension y alpha de red de 16 y una tasa de aprendizaje de 1e-4. El repositorio ocupa 0.1 GB e incluye muestras del conjunto de entrenamiento. Es relevante como ejemplo de flujo de trabajo de bajo coste: el entrenamiento se realizo en una GPU T4 de Kaggle con cuantizacion de 8 bits sobre el modelo base, usando ostris ai-toolkit con la arquitectura `zimage`.

La licencia declarada es Apache 2.0, lo que facilita su reutilizacion, aunque el uso comercial del LoRA debe evaluarse tambien frente a los derechos de imagen del actor representado. El modelo no tiene descargas ni likes en el momento de la consulta y no declara idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion Tongyi-MAI/Z-Image-Turbo; arquitectura `zimage` en ai-toolkit |
| Parametros totales | no disponible (adaptador LoRA con dim/alpha 16; el modelo base no se distribuye en este repo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image; no hay ventana de contexto textual) |
| Tipos de cuantizacion | no disponible para el LoRA; el entrenamiento uso base cuantizada a 8 bits y precision fp16 |
| Idiomas soportados | no disponible (el prompt se redacta en ingles en los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible explicitamente; libreria `diffusers`, repo de 0.1 GB, compatible con pipelines diffusers y ComfyUI |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango bajo (dim 16, alpha 16) acoplado al modelo base Tongyi-MAI/Z-Image-Turbo, un generador text-to-image. El LoRA no modifica la arquitectura del modelo base: inyecta matrices de bajo rango en las capas del transformer de difusion para especializarlo en un concepto concreto, en este caso el rostro de un actor hindi.

El entrenamiento se realizo con ostris ai-toolkit (arquitectura `zimage`) en una GPU T4 de Kaggle, con 2000 pasos, buckets de resolucion 512/768, learning rate 1e-4, optimizador AdamW8bit, batch size 1, precision fp16, gradient checkpointing y el modelo base cuantizado a 8 bits. El dataset consta de 36 imagenes curadas del actor, verificadas facialmente con OpenCV y etiquetadas con un caption uniforme (`a photo of hindi9 person`). El conjunto publico asociado es `nekodeus/hindi-top10-v2`, subcarpeta `hindi9/`. No se documenta el uso de RLHF, DPO ni tecnicas de preferencia, algo esperable en un adaptador de generacion de imagenes.

## Capacidades

- Generacion text-to-image condicionada por el token de activacion `hindi9`: permite renderizar al actor en retratos, planos de estudio y otras composiciones descritas en el prompt.
- Especializacion en identidad facial: el LoRA esta pensado para mantener la consistencia del rostro entre generaciones.
- Compatibilidad con pipelines `diffusers` y con ComfyUI, segun indica la model card.
- Control de estilo y composicion mediante el prompt de texto (iluminacion, tipo de plano, ambientacion), siempre que se incluya el trigger.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un adaptador de generacion de imagenes, no un modelo de lenguaje.
- No dispone de modo thinking, vision de entrada ni procesamiento de audio.

## Casos de uso

- Generacion de retratos de estudio: usar el prompt `hindi9 Hindi actor, portrait photo, studio lighting` para producir retratos consistentes del actor con iluminacion controlada, aprovechando que el LoRA fue entrenado con buckets 512/768.
- Creacion de material promocional: generar variaciones del actor en distintos planos y ambientaciones para carteles, banners o piezas de redes sociales, manteniendo la identidad facial gracias al trigger `hindi9`.
- Prototipado de storyboards: integrar el LoRA en ComfyUI para previsualizar escenas con el actor antes de una produccion real, reduciendo costes de casting o de sesion fotografica.
- Pruebas de concepto de personajes: emplear el adaptador como referencia para evaluar como se comporta Z-Image-Turbo con un concepto de personaje concreto antes de entrenar adaptadores mas grandes.
- Investigacion sobre LoRA de bajo rango: el repo documenta un pipeline reproducible (ai-toolkit, 2000 pasos, dim 16, T4 en Kaggle) util como linea base para experimentos de entrenamiento de personajes con presupuesto reducido.
- Generacion de datasets sinteticos etiquetados: producir imagenes del actor con el trigger para ampliar conjuntos de datos de identidad facial en tareas de verificacion o reconocimiento, siempre que se respeten los derechos de imagen.
- Demostraciones y tutoriales: servir como ejemplo didactico de entrenamiento de un character LoRA sobre un modelo de difusion moderno con cuantizacion de 8 bits en hardware consumer/cloud de gama baja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, similitud facial u otras) ni comparaciones con adaptadores similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Depende del modelo base Z-Image-Turbo, no del LoRA (0.1 GB). Como referencia orientativa, un modelo de difusion de este tipo suele requerir entre 8 y 16 GB en fp16, y menos con cuantizacion, pero este dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponible. El entrenamiento se realizo en una NVIDIA T4 (16 GB) de Kaggle con el base cuantizado a 8 bits, lo que sugiere que la inferencia es viable en GPUs de gama media.
- Cabe en GPU consumer: no confirmado; la T4 usada para entrenar es una GPU de centro de datos de gama baja, por lo que es razonable esperar que quepa en GPUs consumer con VRAM suficiente, aunque no hay datos verificados.
- Opciones de despliegue: pipelines `diffusers` y ComfyUI, segun la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de adaptadores comparables en la informacion proporcionada. La comparacion se limita a caracteristicas estructurales conocidas:

| Modelo | Tipo | Modelo base | Licencia | Disponibilidad |
|---|---|---|---|---|
| neko-hindi9-zimage-turbo-v1 | LoRA de personaje | Tongyi-MAI/Z-Image-Turbo | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Otros LoRA de personaje sobre Z-Image-Turbo | LoRA de personaje | Tongyi-MAI/Z-Image-Turbo | no disponible | no disponible |
| LoRA de personaje sobre SDXL / Flux | LoRA de personaje | SDXL, Flux | variable | no disponible |

No hay benchmarks publicados que permitan comparar calidad, fidelidad facial o velocidad frente a alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al tratarse de un LoRA entrenado con 36 imagenes de una unica persona, la diversidad de poses, iluminaciones y expresiones queda limitada al dataset.
- Riesgo de alucinacion: en generacion de imagenes el riesgo se traduce en artefactos faciales o deriva de identidad cuando el prompt se aleja de las condiciones de entrenamiento (resoluciones fuera de 512/768, estilos muy distintos).
- Limitaciones de contexto o idioma: no hay ventana de contexto; los ejemplos de prompt estan en ingles y no se declaran idiomas soportados. El trigger `hindi9` es obligatorio para activar el concepto.
- Restricciones de licencia: el LoRA se publica bajo Apache 2.0, pero el uso comercial de imagenes generadas con la identidad de una persona real puede estar sujeto a derechos de imagen y publicidad, no cubiertos por la licencia del adaptador. Debe revisarse tambien la licencia del modelo base Tongyi-MAI/Z-Image-Turbo.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el mismo dia, por lo que no hay validacion comunitaria. No se documentan metricas de calidad ni evaluaciones de fidelidad facial. El caption de entrenamiento es un stub uniforme (`a photo of hindi9 person`), lo que puede limitar la capacidad de control fino mediante texto.
- El modelo base no se incluye en el repositorio (0.1 GB); es necesario descargarlo por separado para usar el LoRA.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-hindi9-zimage-turbo-v1
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Dataset publico de entrenamiento: https://huggingface.co/datasets/nekodeus/hindi-top10-v2 (subcarpeta `hindi9/`)
- Herramienta de entrenamiento: ostris ai-toolkit (arquitectura `zimage`); no se proporciona URL en la informacion disponible.
