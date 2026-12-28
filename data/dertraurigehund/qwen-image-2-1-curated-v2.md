# DerTraurigeHund/qwen-image-2.1-curated-v2

## Resumen

`DerTraurigeHund/qwen-image-2.1-curated-v2` es un ajuste fino (finetune) de rango completo del modelo de difusion texto-a-imagen Qwen/Qwen-Image-2.1, publicado por el usuario DerTraurigeHund el 27 de diciembre de 2026. El modelo conserva la arquitectura y el codificador de texto del modelo base y modifica unicamente el modulo de difusion mediante un entrenamiento de 250 pasos con SimpleTuner (libreria de entrenamiento de modelos de difusion).

El objetivo del ajuste es desplazar la distribucion generativa del modelo base hacia estilos de ilustracion anime, personajes antropomorficos (incluido contenido para adultos, segun la etiqueta `not-for-all-audiences`) y fotografia documental, utilizando un dataset propio de unas 25.866 imagenes combinadas mas 2.500 imagenes de regularizacion del modelo base. El repositorio ocupa 113,9 GB en safetensors y se distribuye en formato diffusers.

Su relevancia practica es limitada pero concreta: sirve como ejemplo reproducible de un flujo de ajuste fino completo sobre un modelo de difusion moderno con prediccion `flow_matching`, y como caso de estudio de las implicaciones de licencia y moderacion que conlleva publicar variantes de modelos base con restricciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-imagen con prediccion flow matching (identificador de arquitectura `qwen_image`, formato diffusers) |
| Parametros totales | No disponible (el recuento de parametros del Hub figura como no verificado y no debe inferirse) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; el ejemplo oficial carga en `bfloat16` |
| Idiomas soportados | No disponible (los prompts de ejemplo estan en ingles) |
| Licencia | `other` (remite a la licencia del modelo base Qwen/Qwen-Image-2.1; condiciones concretas no detalladas) |
| Formato de pesos | `safetensors`, formato `diffusers` (pipeline completo, 113,9 GB en repositorio) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen-Image de Qwen/Qwen-Image-2.1: un pipeline de difusion para generacion de imagen condicionada por texto, con prediccion de tipo `flow_matching` y un codificador de texto congelado. La model card indica de forma explicita que **el codificador de texto no se entreno** y que puede reutilizarse el del modelo base para inferencia. No se dispone de detalles sobre el esquema de atencion, el VAE ni el numero de parametros del transformer de difusion.

El ajuste se realizo con SimpleTuner en una unica GPU, con los siguientes hiperparametros: 250 pasos de entrenamiento, `learning_rate` 4e-6 con planificador coseno y 100 pasos de warmup, `max grad norm` 1.0, batch efectivo de 32 (micro-batch 2, 16 pasos de acumulacion), gradient checkpointing activado, optimizador `adamw_bf16` con parametros entrenables en BF16 puro y precision del modelo base sin cambios. Se aplico `caption dropout` del 10 %. El valor de epocas se registra como 0 (entrenamiento basado en pasos, no en epocas).

Los datos de entrenamiento se dividen en tres conjuntos propios —`curated-anime-sfw` (12.000 imagenes), `curated-anthro-sfw` (4.534 imagenes) y `curated-anthro-nsfw` (9.332 imagenes)— mas tres conjuntos de regularizacion extraidos del modelo base en resoluciones 1024x1024, 768x1344 y 1344x768 (834, 833 y 833 imagenes respectivamente). Todas las imagenes se usan a 1,048576 megapixeles con 43 cubos de relacion de aspecto y sin recorte. No se empleo prompt de validacion durante el entrenamiento. Ajustes de validacion: CFG 1.0, CFG Rescale 0.0, 36 pasos, sampler `FlowMatchEulerDiscreteScheduler`, semilla 42 y resolucion 1024x1024.

## Capacidades

- Generacion de imagen a partir de texto (text-to-image) con prompts descriptivos en ingles y prompt negativo (el ejemplo usa `blurry, cropped, ugly`).
- Edicion o transformacion de imagen a imagen (image-to-image), segun las etiquetas del repositorio.
- Estilos especializados por el ajuste: ilustracion digital anime, personajes antropomorficos (protogen, zorro, lobo, dragon), pintura digital de fantasia y fotografia documental realista.
- Soporte de prompts negativos en el pipeline `diffusers`.
- Resolucion de entrenamiento y validacion de 1024x1024 (1,048576 megapixeles), con 43 cubos de relacion de aspecto en entrenamiento.
- Generacion con `FlowMatchEulerDiscreteScheduler` a 36 pasos y `guidance_scale` 1.0.
- Capacidades NSFW: el modelo incluye 9.332 imagenes para adultos en su dataset y lleva la etiqueta `not-for-all-audiences`.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento; es un modelo puramente generativo de imagen.

## Casos de uso

- Generacion de arte conceptual para videojuegos y proyectos de fantasia: el ajuste refuerza la estetica anime y de pintura digital, por lo que sirve para producir hojas de personaje, criaturas antropomorficas y escenarios con coherencia de estilo a 1024x1024.
- Creacion de imagenes de perfil y avatares para comunidades de arte antropomorfico: la combinacion de los conjuntos `curated-anthro-sfw` y `curated-anthro-nsfw` (13.866 imagenes en total) desplaza la distribucion hacia personajes con rasgos animales consistentes.
- Prototipado de proyectos de ilustracion personal con flujo local en `diffusers`: el pipeline oficial se carga en `bfloat16` con 36 pasos y `guidance_scale` 1.0, lo que permite iterar con prompt y prompt negativo en una sola GPU.
- Experimentacion academica sobre ajuste fino de modelos de difusion: la model card documenta hiperparametros completos (250 pasos, lr 4e-6, batch efectivo 32, grad checkpointing) y volmenes de cada conjunto de datos, lo que facilita reproducir o criticar la metodologia.
- Evaluacion de riesgos de publicacion de adaptaciones de modelos licenciados: el repositorio es un caso concreto para estudiar como una licencia `other` heredada del modelo base interactua con contenido NSFW y con etiquetas de moderacion.
- Generacion de imagenes de documental y fotografia realista: el conjunto de prompts de ejemplo incluye una fotografia de panadero con estetica de pelicula de 35 mm, lo que indica que el ajuste no destruye la capacidad fotografica del modelo base.
- Investigacion sobre regularizacion en finetunes: los tres conjuntos `reg-qwen21-*` (2.500 imagenes en tres relaciones de aspecto) sirven de referencia para disenar estrategias de retencion de conocimiento del modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente proporciona imagenes de validacion generadas con CFG 1.0, 36 pasos, semilla 42 y resolucion 1024x1024, sin metricas cuantitativas (FID, CLIP score, etc.) ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio pesa 113,9 GB en safetensors y el ejemplo oficial carga el pipeline completo en `bfloat16`, lo que implica un requisito de memoria sustancial; no se debe inferir el tamano de los pesos a partir del recuento de parametros del Hub.
- GPU recomendadas: no especificadas por el autor. El entrenamiento se realizo con 1 GPU y micro-batch de 2 con gradient checkpointing activado, lo que sugiere un despliegue de entrenamiento pensado para un unico acelerador de gran memoria; el tipo concreto no se indica.
- Cabe en GPU de consumo: no hay datos confirmados. Dado el volumen del repositorio (113,9 GB), la ejecucion completa en `bfloat16` no es viable en GPU de consumo de 24 GB sin tecnicas de descarga por etapas o cuantizacion; no se publica ninguna receta de cuantizacion.
- Opciones de despliegue: `diffusers` con `DiffusionPipeline` (flujo oficial, con respaldo en `cuda`, `mps` y `cpu`), formato compatible con SimpleTuner para reentrenamiento. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El unico dato operativo es el numero de pasos de inferencia recomendado (36) con `FlowMatchEulerDiscreteScheduler`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DerTraurigeHund/qwen-image-2.1-curated-v2 | No disponible | 1024x1024 en entrenamiento y validacion; sin contexto de texto publicado | Sin benchmarks publicados | `other` (heredada del base, no detallada) | Hugging Face, diffusers, 0 descargas y 0 likes en la fecha de la ficha |
| Qwen/Qwen-Image-2.1 (modelo base) | No disponible | No disponible | No disponible en esta ficha | Licencia propia de Qwen (la del base) | Hugging Face |
| Alternativas de difusion texto-a-imagen (Flux, SDXL, etc.) | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible |

La unica comparativa sustentada por los datos es con el modelo base Qwen/Qwen-Image-2.1: la variante `curated-v2` mantiene intacto el codificador de texto, anade especializacion estilistica en anime y antropomorfia y no aporta metricas objetivas frente al base. No hay informacion suficiente para comparar con otros modelos de difusion.

## Limitaciones y advertencias

- Riesgo de alucinacion y artefactos: es un modelo de difusion sin evaluacion cuantitativa publicada; los prompts de ejemplo incluyen un prompt negativo (`blurry, cropped, ugly`), lo que indica que los artefactos de baja calidad son esperables si se omite.
- Contenido para adultos: el repositorio lleva la etiqueta `not-for-all-audiences` y su dataset incluye 9.332 imagenes NSFW; no debe desplegarse en entornos sin moderacion ni filtrado de prompts.
- Licencia ambigua: la licencia declarada es `other`, heredada del modelo base. No se detallan los terminos concretos, por lo que el uso comercial queda sujeto a la licencia de Qwen/Qwen-Image-2.1, que debe consultarse antes de cualquier despliegue en produccion.
- Sin validacion: el autor indica que no se uso prompt de validacion durante el entrenamiento, lo que reduce la evidencia de calidad objetiva.
- Entrenamiento muy corto: 250 pasos y un learning rate de 4e-6 indican un ajuste ligero; el grado de especializacion frente al base no esta medido.
- Codificador de texto congelado: el modelo depende de que el prompt se suministre en un formato compatible con el codificador de texto del base; no se documentan idiomas soportados.
- Fecha de creacion muy reciente (27 de diciembre de 2026) con 0 descargas y 0 likes: no existe evidencia comunitaria de estabilidad ni de reproducibilidad.
- Resoluciones fuera de 1024x1024 (o del rango de los 43 cubos de aspect ratio usados) pueden degradar la calidad; no hay datos sobre generalizacion a otras resoluciones.
- Requisitos de memoria elevados (repositorio de 113,9 GB) sin recetas de cuantizacion publicadas, lo que limita el despliegue en infraestructura pequena.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DerTraurigeHund/qwen-image-2.1-curated-v2
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Repositorio de SimpleTuner (libreria de entrenamiento usada): no disponible en la informacion proporcionada
- Paper, blog, demo o repositorio adicionales: no disponibles en la informacion proporcionada
