# CronusOnly/eva2

## Resumen

Eva2 (identificador `CronusOnly/eva2`) es un adaptador LoRA de tipo DreamBooth para el modelo de difusion texto-a-imagen Krea 2, entrenado sobre los pesos Krea 2 RAW y pensado para invocarse sobre Krea 2 Turbo. Lo publica el usuario CronusOnly en Hugging Face bajo licencia Apache 2.0. El repositorio ocupa aproximadamente 0,8 GB y se distribuye en formato diffusers, por lo que se carga mediante `pipe.load_lora_weights` sobre una pipeline `Krea2Pipeline`.

El adaptador ensena un unico concepto personalizado que se activa con el token `vxl_Eva2`, tal y como indica la model card. No se trata de un modelo base autonomo ni de un modelo de lenguaje: es un complemento ligero que modifica el comportamiento del modelo Krea 2 para reproducir ese concepto en las imagenes generadas.

La relevancia es acotada: se publico el 12 de diciembre de 2026, cuenta con cero descargas y cero likes en el momento de la consulta, y la informacion disponible se limita a la model card y a los metadatos de Hugging Face. No hay datos sobre el dataset de entrenamiento, hiperparametros, benchmarks ni evaluaciones cualitativas mas alla de las tres imagenes de muestra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (DreamBooth) sobre un modelo de difusion texto-a-imagen; arquitectura del modelo base no disponible |
| Parametros totales | no disponible (el repo pesa 0,8 GB, pero no se desglosa el numero de parametros del adaptador) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de imagen); no disponible la longitud maxima del prompt |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los prompts de muestra estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | diffusers (adaptador LoRA cargable con `load_lora_weights`) |
| Modelo base | krea/Krea-2-Raw (entrenamiento); muestras generadas sobre krea/Krea-2-Turbo |
| Token de activacion | `vxl_Eva2` |
| Pasos de inferencia en las muestras | 8 (sobre Turbo) |
| Guidance scale en las muestras | 0.0 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de DreamBooth que se aplica sobre Krea 2, un modelo de difusion texto-a-imagen. Segun la model card, el entrenamiento se realizo sobre los pesos Krea 2 RAW y las muestras se generaron con el adaptador aplicado sobre Krea 2 Turbo en 8 pasos de inferencia y con `guidance_scale=0.0`. La arquitectura interna del modelo base (tipo de UNet o transformer de difusion, dimensiones, mecanismo de atencion) no se detalla en la informacion disponible.

No se especifican el numero de imagenes de entrenamiento, la composicion del dataset, el numero de pasos, la tasa de aprendizaje ni si se aplicaron tecnicas adicionales como regularizacion por clase o aumentado de datos. Tampoco hay informacion sobre el proceso de curacion del concepto `vxl_Eva2`. La unica innovacion tecnica declarada es el uso del esquema DreamBooth-LoRA combinado con el modo Turbo del modelo base, que permite generar con muy pocos pasos.

## Capacidades

- Generacion de imagenes texto-a-imagen condicionada por el concepto `vxl_Eva2`, aplicando el adaptador sobre la pipeline Krea 2.
- Inyeccion de un concepto personalizado concreto mediante el token de activacion en el prompt.
- Compatibilidad con el modo Turbo del modelo base, que permite inferencia en 8 pasos con `guidance_scale=0.0`.
- Composicion de escenas: las muestras incluyen interiores (mesa de madera), exteriores (hierba) y primer plano sobre fondo liso, lo que sugiere cierta capacidad de integrar el concepto en contextos variados.
- Carga mediante la libreria diffusers con `Krea2Pipeline` y `load_lora_weights`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada, audio ni modo thinking, ya que no es un modelo de lenguaje.
- Capacidades multilingues: no disponibles; los prompts de ejemplo estan en ingles.

## Casos de uso

- Prototipado de personajes o productos personalizados: usar el token `vxl_Eva2` en prompts para generar variaciones del concepto en distintos entornos (interior, exterior, fondo neutro) y evaluar su consistencia antes de invertir en un entrenamiento propio.
- Generacion rapida de material visual para maquetas: al funcionar sobre Krea 2 Turbo en 8 pasos, permite iterar bocetos con baja latencia en una GPU de consumo.
- Prueba de concepto de integracion en pipelines de diffusers: sirve como ejemplo minimo de como cargar un LoRA de terceros con `load_lora_weights` y combinarlo con un modelo base Turbo.
- Experimentacion con DreamBooth-LoRA: util para estudiar como se comporta un adaptador entrenado sobre RAW cuando se aplica sobre Turbo, comparando fidelidad del concepto y calidad visual.
- Composicion de escenas controladas: los prompts de muestra demuestran que el adaptador responde a indicaciones de contexto (mesa de madera, hierba, fondo liso), lo que permite generar un pequeno set de imagenes coherentes para un storyboard.
- Base para fine-tuning posterior: al ser Apache 2.0, el adaptador puede servir como punto de partida o referencia para entrenar variantes del mismo concepto con mas datos o distintos hiperparametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, similitud de concepto) ni comparaciones numericas con otros adaptadores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El adaptador pesa aproximadamente 0,8 GB, pero la VRAM total depende del modelo base Krea 2, cuyo tamano no se detalla en la informacion proporcionada.
- GPU recomendadas: no disponibles. Dado que las muestras se generaron en 8 pasos sobre Turbo, es plausible que el modelo base quepa en GPUs de consumo, pero no hay confirmacion en la informacion.
- GPU de consumo: no confirmado; no se indica si cabe en RTX 4090, RTX 3090 u otras.
- Opciones de despliegue: diffusers con `Krea2Pipeline` y `load_lora_weights` (unico metodo documentado). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a modelos de difusion de imagen.
- Latencia y throughput: no disponibles. Solo se sabe que las muestras usan 8 pasos de inferencia y `guidance_scale=0.0`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CronusOnly/eva2 | LoRA DreamBooth sobre Krea 2 | no disponible | no aplica | Apache 2.0 | Hugging Face, 0 descargas |
| Adaptadores LoRA de la comunidad para Krea 2 | LoRA sobre Krea 2 | no disponible | no aplica | variable | no disponible en la informacion |
| Adaptadores LoRA para otros modelos de difusion (p. ej. SDXL) | LoRA sobre SDXL | no disponible | no aplica | variable | no disponible en la informacion |

No se dispone de datos de rendimiento ni de alternativas directamente comparables en la informacion proporcionada. La comparativa se limita a categoria y licencia.

## Limitaciones y advertencias

- Informacion muy escasa: la model card no documenta dataset, hiperparametros ni evaluaciones, lo que impide valorar la calidad o robustez del adaptador.
- Sin validacion externa: cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso por terceros.
- Riesgo de sobreajuste al concepto: al ser un DreamBooth-LoRA con un unico token, puede reproducir el concepto de forma rigida y fallar en composiciones complejas o prompts alejados de los ejemplos.
- Sesgos: no documentados; al desconocerse el dataset de entrenamiento no se pueden evaluar sesgos de genero, etnia o estilo.
- Alucinacion visual: como todo modelo de difusion, puede generar detalles anatomicos o fisicos incoherentes, especialmente con prompts ambiguos.
- Dependencia del modelo base: el comportamiento final depende de Krea 2 RAW/Turbo; cambios en el modelo base pueden alterar los resultados.
- Idioma: los prompts de ejemplo estan en ingles; no hay informacion sobre el rendimiento con prompts en castellano.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Krea 2, que no se detallan en la informacion.
- Caveat de produccion: no se recomienda su uso en produccion sin una evaluacion propia de calidad y consistencia del concepto.

## Enlaces

- Hugging Face: https://huggingface.co/CronusOnly/eva2
- Modelo base (entrenamiento): https://huggingface.co/krea/Krea-2-Raw
- Modelo base (inferencia Turbo): https://huggingface.co/krea/Krea-2-Turbo
- Libreria diffusers: https://github.com/huggingface/diffusers
