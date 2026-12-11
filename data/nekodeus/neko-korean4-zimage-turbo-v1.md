# Nekodeus/neko-korean4-zimage-turbo-v1

## Resumen

Neko-korean4-zimage-turbo-v1 es un LoRA (Low-Rank Adaptation) de personaje para el modelo de difusion texto-a-imagen Tongyi-MAI/Z-Image-Turbo, desarrollado por el usuario Nekodeus. Su funcion es incorporar al modelo base la identidad visual de una persona concreta (identificada en la model card como Lee Min-ho) mediante un token disparador especifico, `korean4`, que se inserta en el prompt para activar el concepto aprendido. No se trata de un modelo autonomo, sino de un adaptador de bajo rango que se carga sobre el checkpoint base y que, por tanto, requiere Z-Image-Turbo para funcionar.

El adaptador se entrena con 58 imagenes curadas y verificadas facialmente con OpenCV, con un pie de foto uniforme y un total de 2000 pasos sobre buckets de 512 y 768 pixeles. Forma parte de un conjunto mayor denominado Korean Top-10, cuyo dataset publico es nekodeus/korean-top10-v2 (subcarpeta `korean4/`). El repositorio es muy ligero (0,1 GB), lo que es coherente con la naturaleza de un LoRA de dimension de red 16.

Su relevancia es acotada: es un adaptador de nicho, con cero descargas y un like en el momento de la consulta, orientado a la generacion de retratos consistentes de un personaje concreto dentro de flujos de trabajo con diffusers o ComfyUI. No aporta capacidades nuevas de razonamiento ni de lenguaje; su unico proposito es la personalizacion visual del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion texto-a-imagen (Z-Image-Turbo) |
| Parametros totales | no disponible (adaptador LoRA; dimension de red 16, alpha 16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen; sin ventana de contexto textual especificada) |
| Tipos de cuantizacion | no disponible para el adaptador; el base se entreno con cuantizacion de 8 bits |
| Idiomas soportados | no disponible (los prompts se procesan en el idioma que acepte el modelo base) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (repositorio diffusers; pesos LoRA, presumiblemente safetensors, no confirmado) |

## Arquitectura y entrenamiento

El adaptador emplea la tecnica LoRA sobre el modelo de difusion Z-Image-Turbo, con una dimension de red (rank) de 16 y alpha de 16, lo que da una escala de adaptacion de 1. El entrenamiento se realizo con la herramienta ostris ai-toolkit, bajo la arquitectura identificada como `zimage`, sobre buckets de resolucion 512 y 768 pixeles, durante 2000 pasos, con learning rate 1e-4, optimizador AdamW8bit y batch de tamano 1. Se uso precision fp16 con gradient checkpointing y el modelo base cuantizado a 8 bits, todo ello sobre una GPU T4 en Kaggle.

El dataset consta de 58 imagenes seleccionadas del personaje, verificadas facialmente con OpenCV y etiquetadas con un pie de foto uniforme del tipo "a photo of korean4 person". Esta estrategia de captioning minima concentra el aprendizaje en la identidad del sujeto y en el token disparador, en lugar de en atributos contextuales. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de refinamiento posteriores, algo esperable en un adaptador de difusion de este tipo.

## Capacidades

- Generacion de retratos e imagenes del personaje asociado al token `korean4` cuando se usa junto al modelo base Z-Image-Turbo.
- Personalizacion de identidad visual: permite reproducir rasgos faciales consistentes del sujeto entrenado en distintas composiciones e iluminaciones.
- Integracion con pipelines de diffusers y ComfyUI para texto-a-imagen.
- Control mediante prompt: el token disparador activa el concepto; el resto del prompt define escena, estilo y encuadre.
- No dispone de tool calling ni function calling (no es un modelo de lenguaje).
- No soporta razonamiento multi-paso ni modo de pensamiento (thinking mode).
- No ofrece capacidades de vision, audio ni comprension; solo sintesis de imagen.
- Capacidades multilingues: no disponibles; dependen del codificador de texto del modelo base.

## Casos de uso

- Generacion de retratos de personaje consistentes: usar `korean4 Lee Min-ho, portrait photo, studio lighting` para producir retratos con identidad estable en distintas sesiones, aprovechando que el LoRA fija los rasgos del sujeto.
- Creacion de storyboards o ficcion visual: mantener el mismo personaje a lo largo de multiples escenas variando solo el prompt de contexto, lo que resulta util en narrativa grafica o prototipado de guiones.
- Pruebas de concepto en diseno de personajes: iterar rapidamente sobre variaciones de estilo e iluminacion de un sujeto concreto antes de invertir en un entrenamiento mayor.
- Integracion en ComfyUI para flujos de trabajo por nodos: cargar el LoRA sobre Z-Image-Turbo y encadenarlo con nodos de upscaling o postprocesado para produccion de imagenes finales.
- Experimentacion en investigacion sobre personalizacion: servir como caso de estudio de LoRA de bajo rango (dim 16) entrenado con un dataset pequeno (58 imagenes) para analizar el equilibrio entre fidelidad de identidad y sobreajuste.
- Generacion de material de referencia para artistas: producir imagenes de referencia del personaje en poses y angulos variados que sirvan como base para ilustracion manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; el adaptador en si es minimo (repositorio de 0,1 GB), por lo que el requisito dominante es el del modelo base Z-Image-Turbo.
- GPU recomendadas: no disponibles en la informacion proporcionada para el modelo base; el entrenamiento del LoRA se realizo en una NVIDIA T4 con cuantizacion de 8 bits.
- Cabe en GPU de consumo: el adaptador por si solo no determina esto; depende enteramente de Z-Image-Turbo, cuyo requisito de VRAM no se detalla en la informacion disponible.
- Opciones de despliegue: diffusers y ComfyUI (mencionados en la model card); otros entornos como llama.cpp, Ollama, vLLM o TGI no aplican a un modelo de difusion texto-a-imagen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neko-korean4-zimage-turbo-v1 | LoRA de personaje sobre Z-Image-Turbo | no disponible (dim 16) | no aplica | apache-2.0 | Hugging Face |
| Otros LoRA de personaje de Nekodeus (conjunto Korean Top-10) | LoRA de personaje | no disponible | no aplica | no disponible | Hugging Face (nekodeus/korean-top10-v2) |
| Modelo base Tongyi-MAI/Z-Image-Turbo | Difusion texto-a-imagen | no disponible | no aplica | no disponible | Hugging Face |

No se dispone en la informacion proporcionada de datos de rendimiento ni de parametros de modelos comparables de terceros, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- Dependencia total del modelo base: el LoRA no funciona de forma autonoma y requiere Tongyi-MAI/Z-Image-Turbo.
- Dataset muy pequeno (58 imagenes): riesgo elevado de sobreajuste y de escasa generalizacion a poses, angulos o condiciones de iluminacion no vistas.
- Captioning uniforme y minimo: el adaptador puede arrastrar sesgos de composicion o de estilo presentes en las imagenes de entrenamiento.
- Token disparador obligatorio: sin `korean4` en el prompt, el concepto de personaje probablemente no se active.
- Uso de la identidad de una persona real: la generacion de imagenes de personas identificables plantea riesgos de suplantacion, deepfakes y derechos de imagen; la licencia apache-2.0 no exime del cumplimiento de la normativa aplicable ni de los derechos de terceros.
- Licencia apache-2.0 en el adaptador, pero las condiciones del modelo base deben verificarse por separado antes de uso comercial.
- Sin datos publicados de benchmarks, evaluacion de fidelidad ni tasas de exito; no hay evidencia cuantitativa de calidad.
- Cero descargas y adopcion practicamente nula: no existe validacion por parte de la comunidad.
- Idiomas soportados no especificados; el comportamiento con prompts en castellano depende del codificador de texto del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nekodeus/neko-korean4-zimage-turbo-v1
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Dataset publico de entrenamiento: https://huggingface.co/datasets/nekodeus/korean-top10-v2
- Herramienta de entrenamiento (ostris ai-toolkit): https://github.com/ostris/ai-toolkit
