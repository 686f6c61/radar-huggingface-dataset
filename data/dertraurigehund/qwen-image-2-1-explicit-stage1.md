# DerTraurigeHund/qwen-image-2.1-explicit-stage1

## Resumen

DerTraurigeHund/qwen-image-2.1-explicit-stage1 es un ajuste fino (full rank fine-tune) del modelo generativo de imagenes de la familia Qwen Image 2.1, publicado por el usuario DerTraurigeHund en Hugging Face el 23 de diciembre de 2026. Se distribuye mediante la libreria diffusers bajo la clase QwenImage21Pipeline y esta especializado en generacion de imagenes a partir de texto (text-to-image) e imagen a imagen (image-to-image) con contenido para adultos, segun indica la etiqueta not-for-all-audiences.

El modelo emplea un pipeline de difusion con entrenamiento por flow matching (prediccion de tipo flow_matching) y cuenta con 7.115.124.736 parametros segun los metadatos del Hub. El ajuste se realizo con SimpleTuner sobre un dataset explicito de 39.706 imagenes (e621-explicit-wave3) complementado con tres datasets de regularizacion de 512 imagenes cada uno, y el codificador de texto no se entreno durante el proceso.

Su relevancia es acotada pero clara: es un ejemplo de fine-tune completo, no LoRA, de un modelo de difusion moderno, con una configuracion de entrenamiento detallada y reproducible (1500 pasos, batch efectivo de 64, BF16 puro, flow matching) que interesa a quienes investigan ajustes de modelos de difusion para dominios especificos y a quienes necesitan evaluar el coste de infraestructura que implica este tipo de adaptacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (Qwen Image 2.1) con prediccion por flow matching |
| Parametros totales | 7.115.124.736 (7,12 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusion, no de lenguaje) |
| Tipos de cuantizacion | Peso en BF16 en el repositorio; cuantizaciones adicionales no disponibles |
| Idiomas soportados | No disponibles |
| Licencia | other (licencia personalizada del autor; no detallada) |
| Formato de pesos | safetensors (compatible con diffusers) |
| Tarea | text-to-image, image-to-image |
| Modelo base | qwen_image/unknown-model |
| Tamano del repositorio | 299,8 GB |
| Etiqueta de contenido | not-for-all-audiences |

## Arquitectura y entrenamiento

El modelo es un ajuste completo (full rank) del modelo base Qwen Image 2.1 en su variante diffusers (QwenImage21Pipeline). La prediccion se realiza con flow matching y el scheduler de inferencia emplea FlowMatchEulerDiscreteScheduler. El codificador de texto quedo congelado: el autor indica expresamente que no se entreno y que puede reutilizarse el del modelo base para inferencia.

El entrenamiento se ejecuto con SimpleTuner durante 2 epocas y 1500 pasos, con tasa de aprendizaje 5e-06, schedule constant_with_warmup y 50 pasos de warmup, max grad norm de 1,0, batch efectivo de 64 (micro-batch 4 con 16 pasos de acumulacion) en una unica GPU, gradient checkpointing activado, optimizador adamw_bf16 en BF16 puro y dropout de caption del 10,0%. Los datos son un dataset explicito de 39.706 imagenes con 30 aspect buckets a 0,262144 megapixeles (512x512), acompanado de tres datasets de regularizacion de 512 imagenes cada uno en resoluciones 512x512, 384x672 y 672x384. No se uso prompt de validacion durante el entrenamiento.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con prompts en ingles, segun los ejemplos de la model card.
- Generacion a partir de una imagen de referencia (image-to-image).
- Soporte de prompt negativo (los ejemplos usan `blurry, cropped, ugly`).
- Generacion con resoluciones de 512x512 y 1024x1024 en validacion.
- Estilo orientado a ilustracion digital, anime, arte fantastico y fotografia documental, segun los ejemplos incluidos.
- Especializacion en contenido explicito para adultos, con etiqueta not-for-all-audiences.
- Soporte de tool calling, agentes, razonamiento multimodal, audio o modo de pensamiento: no disponible (es un modelo generativo de imagenes, no un modelo de lenguaje).

## Casos de uso

- Generacion de ilustracion de personajes para proyectos creativos: el modelo ha sido ajustado sobre un dataset de estetica anime y antropomorfica, por lo que produce personajes con prompts descriptivos detallados manteniendo el estilo (cel shading, iluminacion, paleta).
- Creacion de arte conceptual para videojuegos y ficcion: los ejemplos de la model card (caballero dragon, guerrera, zorro aventurero) muestran que el pipeline resuelve bien descripciones de diseno de personaje para preproduccion.
- Generacion de fondos y escenas para narrativa visual: con CFG 1.0 y scheduler FlowMatchEulerDiscreteScheduler en 40 pasos se obtienen escenas a 1024x1024 utilizables como material de ambientacion.
- Variacion de imagenes existentes (image-to-image): para refinar o cambiar estilo de ilustraciones ya producidas manteniendo la composicion.
- Investigacion sobre ajustes completos frente a LoRA: el repositorio documenta una receta completa reproducible (1500 pasos, batch efectivo 64, BF16 puro, flow matching) util para comparar costes y resultados de fine-tuning full rank en modelos de difusion.
- Evaluacion de infraestructura de entrenamiento de difusion: los metadatos permiten dimensionar el coste real de un fine-tune de 7.100 millones de parametros (gradient checkpointing, acumulacion de gradientes, una GPU) y decidir si merece la pena frente a PEFT.
- Pipelines de arranque de producto con contenido restringido: solo aplicable en despliegues con control de acceso por edad y moderacion downstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta ajustes de validacion (CFG 1.0, CFG Rescale 0.0, 40 pasos, sampler FlowMatchEulerDiscreteScheduler, semilla 42, resoluciones 512x512 y 1024x1024) y ejemplos cualitativos sin metricas.

## Requisitos de hardware

- Pesos en BF16 de 7,12 mil millones de parametros: el checkout completo del repositorio ocupa 299,8 GB, por lo que el repositorio incluye mas que el modelo unico (probablemente varios checkpoints o componentes); el modelo en BF16 ocupa del orden de 14,2 GB, y el codificador de texto del base debe cargarse aparte.
- VRAM estimada para inferencia: no disponible de forma oficial; con el modelo en BF16 y el codificador de texto adicional, la generacion a 1024x1024 requiere una GPU de al menos 24 GB en la practica habitual de pipelines de difusion de esta escala.
- GPU recomendadas: no especificadas por el autor. Por tamano de pesos, encajan A100 40/80 GB, H100, L40S y, en el limite, RTX 4090 (24 GB) para resoluciones moderadas.
- GPU de consumo: cabe en RTX 4090 y en GPU de 24 GB o superiores; en 16 GB o menos exigiria cuantizacion o tecnicas de reduccion de memoria no documentadas en el repositorio.
- Opciones de despliegue: diffusers con DiffusionPipeline (ejemplo oficial en la model card, con carga directa en BF16 y movimiento a cuda, mps o cpu). Otros servidores no estan documentados.
- Latencia y throughput: no disponibles.
- Entrenamiento documentado: una unica GPU, gradient checkpointing activado, micro-batch 4 y 16 pasos de acumulacion; no se indica el modelo de GPU empleado.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DerTraurigeHund/qwen-image-2.1-explicit-stage1 | 7,12 mil M | difusion, flow matching | other | HF (1113 descargas) | fine-tune full rank, dataset explicito |
| Qwen Image 2.1 base (qwen_image/unknown-model) | no disponible | difusion | no disponible | referenciado como base_model | codificador de texto reutilizable |
| Otros fine-tunes de difusion comparables | no disponible | difusion | — | — | no se dispone de datos para comparar |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Contenido para adultos: el modelo esta etiquetado como not-for-all-audiences y se ha entrenado con un dataset explicito; no debe exponerse a usuarios sin verificacion de edad ni usarse en entornos sin moderacion downstream.
- Licencia: la licencia declarada es "other" y no se detalla su texto en la informacion disponible; el uso comercial no esta confirmado y debe revisarse antes de produccion.
- Alucinacion y artefactos: como todo modelo de difusion, puede generar anatomia incorrecta, texto ilegible en la imagen y detalles inconsistentes con el prompt; el CFG de validacion es 1.0, lo que limita el control fino sobre la adherencia al prompt.
- Contexto y resoluciones: la validacion se hizo a 512x512 y 1024x1024; no hay datos mas alla de 0,262144 megapixeles (512x512) en el entrenamiento, por lo que resoluciones mayores no estan evaluadas.
- Idiomas: no disponibles; los ejemplos y prompts de la model card estan en ingles.
- Sesgos: el dataset de origen (e621-explicit-wave3) implica sesgos claros de estilo y tematica; el modelo puede reproducir sesgos de representacion del dataset.
- Datos incompletos: el modelo base se referencia como `qwen_image/unknown-model`, sin version concreta, y no hay evaluacion cuantitativa publicada.
- Etiquetas think: no aplica a este tipo de modelo.
- No se usaron prompts de validacion durante el entrenamiento, lo que segun el autor deja la evaluacion solo en la galeria de ejemplos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DerTraurigeHund/qwen-image-2.1-explicit-stage1
- Modelo base referenciado: https://huggingface.co/qwen_image/unknown-model
- SimpleTuner (herramienta de entrenamiento): no disponible como enlace en la informacion proporcionada
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada
