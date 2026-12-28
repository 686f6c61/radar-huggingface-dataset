# DerTraurigeHund/qwen-image-2.1-curated-v2-lora

## Resumen

qwen-image-2.1-curated-v2-lora es un adaptador LoRA (PEFT) entrenado sobre el modelo de difusion Qwen/Qwen-Image-2.1, publicado por el usuario DerTraurigeHund. No es un modelo completo, sino un conjunto de pesos incrementales que modifican el comportamiento generativo del modelo base para especializarlo en ilustracion anime, personajes antropomorficos y pintura digital de estilo fantastico, con un sesgo declarado hacia contenido no apto para todos los publicos.

El adaptador se entrena con SimpleTuner sobre un corpus propio de mas de 26.000 imagenes repartidas en tres datasets (anime SFW, antropomorfo SFW y antropomorfo NSFW) mas tres conjuntos de regularizacion derivados del propio modelo base. El objetivo practico es desplazar la distribucion de salida del modelo Qwen-Image-2.1 hacia ese estilo sin necesidad de reentrenar la red completa.

Es relevante por su caracter de ejemplo de fine-tuning ligero para modelos de difusion de nueva generacion: el LoRA ocupa 1,9 GB, se carga con una unica llamada a `load_lora_weights()` en diffusers y no requiere reentrenar el codificador de texto. Su adopcion es practicamente nula hoy (1 descarga, 0 likes), de modo que debe considerarse un artefacto experimental de autor individual mas que un modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo de difusion Qwen/Qwen-Image-2.1; prediccion flow matching |
| Parametros totales | No disponible (el LoRA tiene rango 64 y alfa 64,0; el tamano del repo es de 1,9 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (modelo de difusion texto-a-imagen, no de lenguaje) |
| Tipos de cuantizacion | No disponible (la model card sugiere cuantizar el transformer del modelo base a qint8 con Optimum Quanto como opcion de inferencia) |
| Idiomas soportados | No disponibles (los prompts de ejemplo estan en ingles) |
| Licencia | Other (licencia no estandar; hereda las restricciones del modelo base Qwen/Qwen-Image-2.1) |
| Formato de pesos | Pesos diffusers/PEFT cargables con `load_lora_weights()`; tamano de repo 1,9 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen-Image-2.1, un modelo de generacion de imagenes con prediccion de tipo flow matching y muestreo con `FlowMatchEulerDiscreteScheduler`. El LoRA es de tipo Standard, con rango 64, alfa 64,0 y dropout 0,0, inicializacion `default` y modo de parametros entrenables en BF16 puro. El codificador de texto del modelo base no se entreno: la model card indica explicitamente que puede reutilizarse el del modelo base para inferencia.

El entrenamiento se hizo con SimpleTuner durante 2500 pasos (epochs registrados como 0), tasa de aprendizaje 5e-05 con planificador coseno y 100 pasos de warmup, norma de gradiente maxima 1,0, batch efectivo 8 (micro-batch 2 y 4 pasos de acumulacion de gradientes) sobre una unica GPU, con gradient checkpointing activado, optimizador AdamW en bf16 y una probabilidad de caption dropout del 5 %. Los datos se reparten en seis conjuntos: `curated-anime-sfw` (12.000 imagenes), `curated-anthro-sfw` (4.534), `curated-anthro-nsfw` (9.332) y tres conjuntos de regularizacion generados con el modelo base a 1024x1024, 768x1344 y 1344x768 (834, 833 y 833 imagenes respectivamente). Todos los conjuntos se entrenaron a 1,048576 megapixeles por imagen, sin recorte y con 43 buckets de aspecto en los conjuntos de datos. La model card indica que no se uso ningun prompt de validacion durante el entrenamiento; los ajustes de validacion publicados (CFG 1,0, CFG rescale 0,0, 40 pasos, semilla 42, 1024x1024) son independientes de los de entrenamiento.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) en el estilo anime, pintura digital fantastica y personajes antropomorficos, con el modelo base Qwen/Qwen-Image-2.1.
- Edicion de imagen a imagen (image-to-image) con el pipeline de diffusers.
- Soporte de prompt negativo: los ejemplos del autor usan sistematicamente `blurry, cropped, ugly`.
- Muestreo configurable con `FlowMatchEulerDiscreteScheduler`, CFG y CFG rescale.
- Carga ligera mediante LoRA/PEFT sin reentrenar el codificador de texto.
- No disponible: tool calling, razonamiento multi-paso, agentes, vision, audio o cualquier capacidad de modelo de lenguaje. Se trata de un modelo de difusion.

## Casos de uso

- Ilustracion de portada para ficcion fantastica y anime: el adaptador desplaza la salida del modelo base hacia cel shading, rim light calido y composiciones de personaje, util para generar bocetos de portada con prompts largos y detallados en una sola pasada.
- Diseno de personajes antropomorficos consistentes: los datasets de fauna antropomorfa (conejo, zorro, dragon, lobo protogen) permiten generar variaciones de un personaje con rasgos descriptivos repetibles (color de pelaje, ojos, vestuario) para fichas de juego de rol o novelas.
- Ilustracion para proyectos de juego indie: al ser un LoRA de 1,9 GB, puede cargarse sobre el modelo base en un servidor de generacion compartido y cambiar de estilo activando o desactivando el adaptador, sin duplicar los pesos completos del modelo.
- Generacion de assets para prototipado rapido de producto: escenas de cafe parisino, panaderia o paisajes en estilo pintura digital sirven como placeholders de alta calidad en maquetas de interfaz o presentaciones.
- Investigacion sobre personalizacion de modelos de difusion: el repositorio documenta configuracion de SimpleTuner, conjuntos de regularizacion y ajustes de validacion, util como referencia para reproducir entrenamientos de LoRA de rango 64 sobre modelos con flow matching.
- Experimentos de control de sesgo y estilo: los conjuntos separados por categoria (anime, antropomorfo, NSFW) permiten estudiar como el LoRA modifica las preferencias esteticas del modelo base y como los datos de regularizacion a multiples resoluciones limitan el sobreajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El LoRA pesa 1,9 GB, pero la inferencia requiere cargar el modelo base Qwen/Qwen-Image-2.1 completo en BF16, ademas del codificador de texto.
- GPU recomendadas: no disponibles en la model card. El entrenamiento se realizo en 1 GPU con gradient checkpointing, micro-batch 2 y BF16 puro, lo que apunta a una tarjeta de gama alta con al menos 24-40 GB de VRAM.
- Opcion de ahorro de memoria documentada: cuantizar el transformer del modelo base a qint8 con Optimum Quanto antes de crear el pipeline, segun el comentario incluido en el snippet de inferencia. La model card advierte de que el modelo no se cuantizo durante el entrenamiento, por lo que la cuantizacion no es necesaria en inferencia.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; depende por completo del modelo base Qwen/Qwen-Image-2.1.
- Opciones de despliegue: diffusers con `DiffusionPipeline.from_pretrained()` y `load_lora_weights()`; el adaptador proviene de SimpleTuner, pero no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion).
- Latencia y throughput: no disponibles. Los ajustes de validacion publicados usan 40 pasos a 1024x1024 con CFG 1,0 y CFG rescale 0,0, semilla 42.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| DerTraurigeHund/qwen-image-2.1-curated-v2-lora | LoRA sobre Qwen/Image-2.1 | 1,9 GB (repo) | No aplica | Other | Hugging Face, 1 descarga, 0 likes | Modelo experimental de autor, 2026-12-28 |
| Qwen/Qwen-Image-2.1 | Modelo base de difusion texto-a-imagen | No disponible | No aplica | No disponible | Hugging Face | El adaptador hereda sus requisitos de inferencia y licencia |
| Otros adaptadores LoRA anime para modelos de difusion | LoRA | No disponible | No aplica | Variables | Hugging Face | No disponible comparativa concreta en la informacion proporcionada |

No se dispone de resultados de rendimiento ni de modelos comparables con datos verificables en la informacion proporcionada; la unica comparacion solida es frente al modelo base, del que este LoRA es un complemento, no un sustituto.

## Limitaciones y advertencias

- El repositorio incluye la etiqueta `not-for-all-audiences` y el conjunto `curated-anthro-nsfw` (9.332 imagenes): el modelo puede producir contenido sexualmente explicito. No esta filtrado para un publico general.
- La licencia `other` remite a la licencia del modelo base Qwen/Qwen-Image-2.1, que no se detalla en la informacion disponible. Antes de un uso comercial hay que revisar los terminos de Qwen/Qwen-Image-2.1; no se puede asumir redistribucion libre.
- No se uso prompt de validacion durante el entrenamiento y la model card no publica metricas objetivas: no hay evidencia cuantitativa de calidad ni de fidelidad al estilo.
- No se reportan sesgos conocidos, idiomas soportados ni comportamiento con prompts en castellano. Los ejemplos publicados estan exclusivamente en ingles.
- La cuantizacion a qint8 se menciona como opcion para el modelo base, pero no se han validado sus efectos sobre la calidad con este LoRA.
- El modelo tiene 1 descarga y 0 likes, con fecha de creacion y actualizacion el mismo dia (2026-12-28): no existe validacion comunitaria ni soporte del autor mas alla de la model card.
- No apto para pipelines que requieran garantias de moderacion de contenido, atribucion de licencia clara o reproducibilidad: los ajustes de validacion (CFG 1,0, 40 pasos, semilla 42) no coinciden necesariamente con los de entrenamiento.

## Enlaces

- Pagina del modelo: https://huggingface.co/DerTraurigeHund/qwen-image-2.1-curated-v2-lora
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
