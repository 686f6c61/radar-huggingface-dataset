# Jialuo21/Imago-4B

## Resumen

Imago-4B es un modelo de generacion de imagenes texto-a-imagen desarrollado por el usuario Jialuo21, obtenido mediante post-entrenamiento con aprendizaje por refuerzo (RL) de parametros completos sobre el modelo base black-forest-labs/FLUX.2-klein-base-4B. Se trata de un transformer DiT (Diffusion Transformer) de 3.875.544.576 parametros, publicado en Hugging Face bajo la libreria diffusers y con pipeline text-to-image.

El modelo aborda el problema de la alineacion entre prompt e imagen en generacion visual: parte de un modelo base de difusion y lo refina con una receta de RL por etapas (curriculum de dos fases) que utiliza una recompensa zero-shot basada en probabilidades de un modelo Qwen3.5-9B, sin classifier-free guidance ni penalizacion KL. El resultado, segun la model card, mejora de forma consistente al modelo base en un conjunto amplio de benchmarks de texto-a-imagen.

Es relevante porque demuestra que el RL post-entrenamiento sobre DiT puede aplicarse a modelos de 4B de parametros con recetas relativamente contenidas (500 pasos por etapa) y producir ganancias medibles en composicion, adherencia al prompt y estilos artisticos diversos, incluyendo relaciones de aspecto extremas de 21:9 a 9:21.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT), derivada de FLUX.2-klein-base-4B |
| Parametros totales | 3.875.544.576 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; no aplica contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; la model card usa bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (diffusion_pytorch_model.safetensors + config.json) |

## Arquitectura y entrenamiento

La arquitectura es un Diffusion Transformer (DiT) de 4B de parametros, inicializado desde FLUX.2-klein-base-4B. El repositorio contiene unicamente los pesos del transformer afinado (config.json y diffusion_pytorch_model.safetensors), que se cargan dentro del Flux2KleinPipeline de diffusers junto con el resto de componentes del modelo base. El entrenamiento es un post-entrenamiento RL de parametros completos, no un fine-tuning supervisado.

La receta de entrenamiento descrita en la model card incluye: recompensa zero-shot Qwen3.5-9B ProbScore; curriculum secuencial de dos etapas (Jialuo21/Imago-Short y despues Jialuo21/Imago-Long); algoritmo DiffusionNFT con Tree Sampling, DAVE y NormReg, sin CFG y sin penalizacion KL; learning rate de 1e-6; 500 pasos sobre Imago-Short seguidos de 500 pasos sobre Imago-Long; Tree Sampling con t en [0.8, 1.0]; DAVE en los bloques 14/25; y NormReg con beta=0.07. La innovacion principal es la aplicacion de RL directo sobre un DiT con muestreo en arbol y regularizacion de norma, evitando el coste computacional del classifier-free guidance durante el entrenamiento.

## Capacidades

- Generacion de imagenes texto-a-imagen a partir de prompts descriptivos, con soporte de resoluciones como 1024x1024 y relaciones de aspecto variadas (de 21:9 a 9:21 segun la model card).
- Adherencia al prompt mejorada respecto al modelo base, medida en benchmarks de composicion (T2I-CompBench) y de fidelidad prompt-imagen (TIIF-Bench).
- Generacion de escenas con composicion espacial (SpatialGenEval) y razonamiento composicional (T2I-CoReBench).
- Soporte de estilos artisticos diversos, segun las comparaciones cualitativas publicadas.
- Generacion con prompts largos y detallados (LongBench-T2I), gracias a la etapa de curriculum Imago-Long.
- Control de semilla reproducible mediante torch.Generator.
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo thinking; es un modelo exclusivamente de generacion de imagen.

## Casos de uso

- Generacion de ilustraciones editoriales: el modelo produce imagenes a partir de prompts descriptivos largos y detallados, adecuado para articulos y publicaciones que requieren escenas concretas con objetos y ambientacion especificos.
- Creacion de assets para videojuegos y concept art: las relaciones de aspecto extremas (21:9 a 9:21) permiten generar fondos panoramicos, banners y composiciones verticales para moviles sin recortes.
- Prototipado rapido de diseno grafico: con 50 pasos de inferencia y guidance_scale 4.0 se obtienen muestras de 1024x1024 utiles para iterar conceptos visuales antes de produccion final.
- Generacion de imagenes para marketing y redes sociales: la mejora en adherencia al prompt reduce la necesidad de reintentos cuando se requiere un objeto o composicion concreta.
- Investigacion en RL para generacion visual: la receta publicada (DiffusionNFT, Tree Sampling, DAVE, NormReg) sirve como referencia reproducible para experimentos de post-entrenamiento sobre DiT.
- Benchmarking de modelos texto-a-imagen: al estar disponible como pesos diffusers compatibles con Flux2KleinPipeline, se puede integrar en pipelines de evaluacion automatizada junto al modelo base para comparar ganancias de RL.
- Generacion de escenas con composicion espacial controlada: util para tareas donde la posicion relativa de objetos es critica (interiores, diagramas ilustrados, escenas narrativas).

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados con Kimi-K2.6 Judge:

| Modelo | Mean | T2I-CompBench | TIIF-Bench | SpatialGenEval | T2I-CoReBench | LPD-Bench | Arena-T2I-Hard | LongBench-T2I | DrawBench PickScore |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Imago-4B | 82.7 | 4.09 | 84.7 | 80.9 | 88.7 | 93.0 | 80.0 | 3.50 | 22.8 |
| FLUX.2-Klein-Base (4B) | 73.8 | 3.84 | 77.1 | 71.6 | 77.2 | 88.8 | 67.7 | 2.88 | 22.4 |

La mejora media es de 8.9 puntos. Las mayores ganancias se observan en Arena-T2I-Hard (+12.3), T2I-CoReBench (+11.5) y SpatialGenEval (+9.3); la menor, en DrawBench PickScore (+0.4).

## Requisitos de hardware

- El transformer en bfloat16 ocupa aproximadamente 7.75 GB (3.875.544.576 parametros x 2 bytes); el repo completo pesa 16.1 GB, que incluye componentes adicionales.
- Para inferencia completa con Flux2KleinPipeline hay que sumar los componentes del modelo base (VAE, text encoders, scheduler), por lo que se recomienda una GPU con al menos 16-24 GB de VRAM para 1024x1024 en bfloat16.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para ejecucion comoda; GPUs consumer de 16 GB pueden requerir offloading o cuantizacion.
- Cabe en GPUs consumer de gama alta (RTX 4090, RTX 3090) en bfloat16 con los componentes del pipeline; en GPUs de 12-16 GB es probable necesitar enable_model_cpu_offload o cuantizacion, no documentada en la model card.
- Opciones de despliegue: diffusers con Flux2KleinPipeline (metodo documentado); vLLM, llama.cpp, Ollama y TGI no estan documentados para este modelo y no aplican de forma estandar a modelos de difusion.
- Latencia y throughput: no disponibles. La model card usa num_inference_steps=50 y guidance_scale=4.0 como configuracion de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Mean benchmark) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Imago-4B | 3.875.544.576 | no aplica | 82.7 | no disponible | Hugging Face (diffusers) |
| FLUX.2-Klein-Base-4B | 4B (aprox.) | no aplica | 73.8 | no disponible | Hugging Face (modelo base) |
| Otros modelos texto-a-imagen de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos publicados es frente a su modelo base, FLUX.2-Klein-Base-4B, sobre el que mejora 8.9 puntos de media. No se dispone de comparaciones con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta declarada en la informacion disponible; antes de uso comercial hay que verificar la licencia del modelo base FLUX.2-klein-base-4B y la del repositorio.
- El modelo es un fine-tune RL del transformer; requiere descargar y cargar el pipeline completo del modelo base, lo que anade dependencias y peso en disco.
- No se documentan sesgos especificos, pero al heredar el modelo base y entrenarse con una recompensa derivada de un LLM (Qwen3.5-9B), puede reproducir sesgos presentes en esos sistemas.
- Riesgo de alucinacion visual: como todo modelo generativo de imagen, puede producir elementos incoherentes o no solicitados, especialmente en escenas complejas con muchos objetos.
- Los benchmarks se evaluaron con un juez automatico (Kimi-K2.6 Judge); los resultados pueden no correlacionar perfectamente con la preferencia humana.
- Solo se publican pesos del transformer, no el pipeline completo; no hay informacion sobre cuantizaciones oficiales ni sobre rendimiento en GPUs de gama baja.
- No hay informacion sobre idiomas soportados en los prompts; se desconoce si el text encoder del modelo base cubre el castellano con la misma calidad que el ingles.
- El numero de descargas (61) y likes (0) es bajo, por lo que la validacion por parte de la comunidad es limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jialuo21/Imago-4B
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Etapa de curriculum corta: https://huggingface.co/Jialuo21/Imago-Short
- Etapa de curriculum larga: https://huggingface.co/Jialuo21/Imago-Long
- Paper de referencia citado en la model card: "Imago: Maturing Visual Generation with RL" (no se proporciona URL en la informacion disponible)
