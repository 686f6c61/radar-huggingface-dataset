# davanstrien/internvl3_5-4b-iconclass-calib

## Resumen

`davanstrien/internvl3_5-4b-iconclass-calib` es un adaptador LoRA (PEFT) sobre el modelo vision-lenguaje `OpenGVLab/InternVL3_5-4B-HF`, publicado por el usuario davanstrien en Hugging Face. No se trata de un modelo base nuevo, sino de un ajuste fino especializado en clasificación de imagenes segun la taxonomia Iconclass, un sistema de clasificacion iconografica usado en bibliotecas, museos y archivos para describir el contenido tematico de obras de arte y material visual.

El adaptador se entrena con ms-swift sobre el dataset `davanstrien/iconclass-vlm-brillfull` (2000 filas de entrenamiento, configuracion `sft`), con una unica epoca y la torre de vision congelada. El resultado es un modelo de 4B de parametros que hereda la arquitectura y capacidades del InternVL3.5 base y anade un comportamiento especializado en la asignacion de codigos Iconclass a imagenes.

Su relevancia es acotada pero practica: demuestra un flujo de trabajo reproducible de ajuste fino de un VLM sobre una GPU de gama media (A10G) en poco mas de 20 minutos, usando recetas de uv-scripts y Hugging Face Jobs. Es util para instituciones culturales y proyectos de catalogacion automatizada que necesiten un modelo ligero y desplegable en infraestructura modesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer vision-lenguaje (InternVL3.5-4B) |
| Parametros totales | 4B (modelo base); adaptador LoRA de rango 8 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (max length de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) |
| Tamano del repo | 0.1 GB |
| Rango / alpha LoRA | 8 / 32 |
| Resolucion de imagen (pixels) | 1.003.520 |
| Dataset de entrenamiento | davanstrien/iconclass-vlm-brillfull (2000 filas, config sft) |
| Epocas | 1.0 |
| Learning rate | 0.0001 |
| Batch efectivo | 16 |
| Loss de entrenamiento final | 0.8623 |
| Loss de evaluacion | 1.1367 |
| Tiempo de entrenamiento | 21.5 min |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `OpenGVLab/InternVL3_5-4B-HF`, un modelo vision-lenguaje de la familia InternVL3.5 que combina una torre de vision con un modelo de lenguaje transformer. En este ajuste la torre de vision permanece congelada, de modo que el entrenamiento solo actualiza los modulos LoRA insertados en el modelo de lenguaje. El rango LoRA es 8 y el alpha 32, con un batch efectivo de 16 (batch size 4 y acumulacion de gradiente 4), longitud maxima de 2048 tokens y un limite de 1.003.520 pixeles por imagen.

El entrenamiento se realizo con ms-swift en una unica epoca sobre 2000 filas del dataset `davanstrien/iconclass-vlm-brillfull`, con una tasa de aprendizaje de 0.0001. La loss de entrenamiento final fue de 0.8623 y la de evaluacion de 1.1367, una brecha que sugiere cierto sobreajuste dado el tamano reducido del conjunto y la unica epoca. El proceso completo se ejecuto en Hugging Face Jobs sobre una instancia `a10g-large` en 21,5 minutos, usando la receta `swift-vlm-sft.py` de uv-scripts, lo que hace el experimento completamente reproducible.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre imagenes, heredado del modelo base InternVL3.5-4B.
- Clasificacion de imagenes segun la taxonomia Iconclass, especialidad del adaptador.
- Descripcion de contenido iconografico de obras de arte y material visual.
- Procesamiento de imagenes de alta resolucion (hasta 1.003.520 pixeles en entrenamiento).
- Conversacion multi-turno con contexto de hasta 2048 tokens.
- Capacidades multilingues del modelo base (no documentadas en esta ficha).
- Soporte de tool calling y agentes: no documentado para este adaptador.

## Casos de uso

- Catalogacion automatizada en museos y archivos: el adaptador asigna codigos Iconclass a imagenes de la coleccion, reduciendo el trabajo manual de documentacion iconografica.
- Enriquecimiento de metadatos en bibliotecas digitales: dado un lote de imagenes escaneadas, el modelo propone codigos tematicos que luego revisa un documentalista.
- Investigacion en humanidades digitales: permite analizar grandes corpus visuales y estudiar la distribucion de temas iconograficos a escala.
- Prototipado rapido de clasificadores visuales especializados: sirve como punto de partida para ajustes sobre otras taxonomias con el mismo flujo de ms-swift.
- Educacion y demostraciones: al ser un adaptador de 0.1 GB sobre un base de 4B, se puede desplegar en una unica GPU para talleres y pruebas.
- Filtrado y busqueda visual en repositorios: clasificar imagenes por tema para habilitar busquedas por contenido iconografico en lugar de solo por metadatos textuales.
- Experimentacion reproducible: la receta publicada permite replicar el ajuste en una A10G en menos de media hora, util para validar pipelines de fine-tuning de VLMs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento: loss final de 0.8623 y loss de evaluacion de 1.1367.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base es de 4B parametros; en precision completa (bf16) requiere aproximadamente 8-10 GB solo para pesos, mas overhead de la torre de vision y del contexto visual. Con cuantizacion de 4 bits podria situarse en torno a 4-6 GB, aunque no se documentan cuantizaciones oficiales para este adaptador.
- GPU recomendadas: A10G (flavor usado en el entrenamiento), A100, H100 para produccion; RTX 4090 y RTX 3090 como opciones consumer viables en bf16.
- Cabe en GPU consumer: probablemente si en RTX 4090 (24 GB) y RTX 3090 (24 GB); en GPUs de 16 GB requeriria cuantizacion.
- Opciones de despliegue: ms-swift (`swift infer`), vLLM y TGI para el modelo base; llama.cpp y Ollama no soportan directamente adaptadores PEFT de VLMs sin conversion.
- Latencia y throughput: no disponibles. El entrenamiento de 2000 muestras en una A10G en 21,5 minutos da una idea del orden de magnitud del coste computacional, pero no se reportan metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| davanstrien/internvl3_5-4b-iconclass-calib | 4B (base) + LoRA r8 | 2048 | Clasificacion Iconclass | no disponible | Hugging Face |
| OpenGVLab/InternVL3_5-4B-HF | 4B | no disponible en esta ficha | VLM generalista | no disponible | Hugging Face |
| Qwen2.5-VL-3B | 3B | 32k (segun modelo base) | VLM generalista | no disponible en esta ficha | Hugging Face |

La comparativa con alternativas especializadas en Iconclass no esta disponible. Frente a los VLMs generalistas, este adaptador sacrifica generalidad a cambio de un comportamiento afinado en una taxonomia concreta, con un coste de almacenamiento minimo (0.1 GB) sobre el modelo base.

## Limitaciones y advertencias

- Entrenado con solo 2000 muestras y una unica epoca: riesgo alto de sobreajuste, coherente con la brecha entre loss de entrenamiento (0.8623) y de evaluacion (1.1367).
- La torre de vision esta congelada, lo que limita la adaptacion a dominios visuales muy distintos del dataset de entrenamiento.
- Especializado en Iconclass: su rendimiento en tareas generales de vision-lenguaje puede degradarse respecto al modelo base.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar la licencia del modelo base y del adaptador.
- Idiomas soportados no documentados; el comportamiento multilingue heredado del base no esta verificado tras el ajuste.
- Riesgo de alucinacion en la asignacion de codigos: el modelo puede generar codigos Iconclass plausibles pero incorrectos, por lo que se recomienda validacion humana en produccion.
- Contexto limitado a 2048 tokens en entrenamiento, lo que restringe conversaciones largas o imagenes con muchas anotaciones.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en la tarea objetivo mas alla de la loss de evaluacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davanstrien/internvl3_5-4b-iconclass-calib
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-4B-HF
- Dataset de entrenamiento: https://huggingface.co/datasets/davanstrien/iconclass-vlm-brillfull
- ms-swift (repositorio): https://github.com/modelscope/ms-swift
- Receta de entrenamiento (uv-scripts): https://huggingface.co/datasets/uv-scripts/finetune/raw/main/swift-vlm-sft.py
- Documentacion de Hugging Face Jobs: https://huggingface.co/docs/huggingface_hub/guides/jobs
- Repositorio uv-scripts: https://huggingface.co/uv-scripts
