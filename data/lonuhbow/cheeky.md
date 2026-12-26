# Lonuhbow/cheeky

## Resumen

Lonuhbow/cheeky es un adaptador LoRA de tipo DreamBooth para generacion de imagenes condicionada por texto, entrenado sobre el modelo base Krea-2-Raw y pensado para ejecutarse sobre Krea-2-Turbo. Lo publica el usuario Lonuhbow en Hugging Face el 25 de diciembre de 2026, con licencia Apache 2.0 y un repositorio de 2,5 GB que contiene los pesos en formato safetensors.

El adaptador se activa mediante la palabra de disparo `chkycut01` y sigue el flujo estandar de la libreria diffusers con el pipeline `Krea2Pipeline`. La particularidad del ecosistema Krea 2 es que se distribuye en dos checkpoints: RAW, que es la base no destilada sobre la que se entrena el LoRA, y Turbo, un checkpoint destilado a 8 pasos para inferencia rapida y de alta calidad. Los LoRA entrenados sobre RAW se expresan con fuerza sobre Turbo, de modo que la receta de uso recomendada es cargar el adaptador sobre Turbo y generar con 8 pasos y sin classifier-free guidance.

Es relevante ahora porque ilustra el patron de personalizacion ligera sobre modelos de difusion de nueva generacion: en lugar de reentrenar un modelo completo, se publica un adaptador pequeno que se superpone a un checkpoint destilado para obtener inferencia en muy pocos pasos. La model card no documenta el conjunto de datos de entrenamiento, los hiperparametros ni resultados de evaluacion, por lo que la ficha refleja unicamente la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (DreamBooth) sobre modelo de difusion Krea 2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image, sin ventana de contexto textual documentada) |
| Tipos de cuantizacion | no disponible; la model card usa `torch_dtype=torch.bfloat16` en el ejemplo |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de DreamBooth entrenado con el entrenador de Krea 2 para diffusers, segun el README del ejemplo de DreamBooth de diffusers (`examples/dreambooth/README_krea2.md`). El modelo base declarado es `krea/Krea-2-Raw`, con `krea/Krea-2-Turbo` como checkpoint de inferencia asociado. El pipeline de ejecucion es `Krea2Pipeline`, cargado desde `krea/Krea-2-Turbo` y con el adaptador añadido mediante `pipe.load_lora_weights("Lonuhbow/cheeky")`.

La model card no detalla el numero de imagenes de entrenamiento, la composicion del dataset, el numero de pasos, el rango del LoRA ni si se aplicaron tecnicas de regularizacion o aumento de datos. Tampoco se documenta ningun proceso de RLHF o DPO, algo que no aplica al paradigma de difusion. La innovacion operativa destacable es el esquema RAW/Turbo: se entrena sobre la base no destilada y se infiere sobre la destilada, lo que permite obtener resultados con 8 pasos de denoising y `guidance_scale=0.0` sin perder la expresion del adaptador.

## Capacidades

- Generacion de imagenes condicionada por texto (text-to-image) mediante el pipeline `Krea2Pipeline` de diffusers.
- Personalizacion de concepto o sujeto mediante DreamBooth, activada con la palabra de disparo `chkycut01`.
- Inferencia rapida en 8 pasos sobre Krea-2-Turbo, sin classifier-free guidance (`guidance_scale=0.0`).
- Composicion con otros adaptadores: la documentacion de diffusers referenciada permite ponderar, fusionar y combinar LoRA.
- Compatibilidad con el formato de pesos safetensors y con el ecosistema diffusers.
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades de agentes, por ser un modelo de difusion y no un modelo de lenguaje.
- Capacidades multilingues: no disponibles; no se documenta el soporte de prompts en distintos idiomas.

## Casos de uso

- Generacion de imagenes de un concepto concreto bajo demanda: cargando el LoRA sobre Krea-2-Turbo y usando la palabra `chkycut01` en el prompt se obtienen imagenes del concepto aprendido en 8 pasos, lo que lo hace adecuado para prototipado visual rapido.
- Produccion de material grafico para redes o publicaciones: el coste de inferencia en 8 pasos y sin CFG reduce el tiempo por imagen, y el adaptador se puede mezclar con otros LoRA mediante ponderacion para ajustar el estilo.
- Exploracion creativa iterativa: al ser un adaptador ligero, se puede cargar y descargar sobre el mismo pipeline sin recargar el modelo base, facilitando comparar variantes del concepto en una misma sesion.
- Integracion en pipelines de generacion por lotes con diffusers: el codigo de ejemplo del README permite automatizar la generacion de un conjunto de imagenes a partir de una lista de prompts que incluyan `chkycut01`.
- Fines de investigacion sobre personalizacion de modelos de difusion: el adaptador sirve como caso de estudio del flujo RAW/Turbo, donde se entrena sobre la base no destilada y se evalua la transferencia del concepto sobre la variante destilada.
- Demostraciones y prototipos de producto: al tener licencia Apache 2.0 y pesos en safetensors, se puede desplegar en un entorno de demo con el pipeline de diffusers para validar una experiencia de generacion de imagenes personalizada.
- Composicion de estilos en herramientas de diseno generativo: la documentacion de carga de LoRA en diffusers permite fusionar este adaptador con otros para construir combinaciones de concepto y estilo controladas por pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas, comparativas ni evaluaciones de calidad de imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio del adaptador ocupa 2,5 GB; el requisito dominante sera el del modelo base Krea-2-Turbo cargado en `bfloat16`, cuyo tamano de pesos no se detalla en la informacion proporcionada.
- GPU recomendadas: no disponibles en la model card. El ejemplo oficial asume ejecucion en CUDA (`.to("cuda")`) con `torch_dtype=torch.bfloat16`, lo que requiere una GPU con soporte de bfloat16.
- Cabida en GPU de consumo: no confirmada; depende del tamano del checkpoint base Krea-2-Turbo, no documentado aqui.
- Opciones de despliegue: diffusers con `Krea2Pipeline` es la via documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de difusion en este formato).
- Latencia y throughput estimados: no disponibles. La receta de 8 pasos con `guidance_scale=0.0` sugiere un coste de inferencia bajo respecto a un modelo no destilado, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de otros adaptadores LoRA para Krea 2 ni de metricas de este adaptador que permitan una comparacion cuantitativa. Se indica la comparativa estructural con los checkpoints base del mismo ecosistema:

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Lonuhbow/cheeky | LoRA DreamBooth sobre Krea 2 | no disponible | no aplica | no disponible | apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| krea/Krea-2-Raw | Checkpoint base no destilado | no disponible | no aplica | no disponible | no disponible en la informacion | Referenciado como base de entrenamiento |
| krea/Krea-2-Turbo | Checkpoint destilado a 8 pasos | no disponible | no aplica | no disponible | no disponible en la informacion | Referenciado como modelo de inferencia |

## Limitaciones y advertencias

- La model card esta generada automaticamente y contiene secciones sin completar (`[TODO: describe the data used to train the model]`, `[TODO: provide examples of latent issues and potential remediations]`), por lo que no hay informacion sobre sesgos, datos de entrenamiento ni mitigaciones.
- Al ser un LoRA de DreamBooth sobre un concepto concreto, el riesgo de sobreajuste y de reproducir el concepto de forma no deseada en prompts sin la palabra de disparo no esta evaluado.
- La generacion de imagenes lleva asociado el riesgo habitual de sesgos de representacion heredados del modelo base; no se documenta ningun analisis al respecto.
- No se especifican limitaciones de idioma en los prompts ni el comportamiento con prompts largos o complejos.
- Restricciones de licencia: el adaptador declara apache-2.0, pero el uso comercial efectivo depende tambien de la licencia de los modelos base Krea-2-Raw y Krea-2-Turbo, que no se detalla en la informacion disponible; conviene verificarla antes de produccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 25 de diciembre de 2026: no hay evidencia publica de validacion por parte de la comunidad.
- La receta de inferencia documentada es especifica de Turbo (8 pasos, `guidance_scale=0.0`); usar otros valores o el checkpoint RAW puede requerir ajustes no documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lonuhbow/cheeky
- Archivos del LoRA: https://huggingface.co/Lonuhbow/cheeky/tree/main
- Modelo base Krea-2-Raw: https://huggingface.co/krea/Krea-2-Raw
- Modelo base Krea-2-Turbo: https://huggingface.co/krea/Krea-2-Turbo
- DreamBooth (paper): https://dreambooth.github.io/
- Entrenador Krea 2 para diffusers: https://github.com/huggingface/diffusers/blob/main/examples/dreambooth/README_krea2.md
- Documentacion de carga de LoRA en diffusers: https://huggingface.co/docs/diffusers/main/en/using-diffusers/loading_adapters
- Repositorio diffusers: https://github.com/huggingface/diffusers
