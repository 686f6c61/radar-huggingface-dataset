# Nekodeus/neko-korean3-zimage-turbo-v1

## Resumen

Neko Korean3 Z-Image-Turbo v1 es un LoRA de personaje entrenado sobre el modelo de difusion text-to-image Tongyi-MAI/Z-Image-Turbo, publicado por el usuario Nekodeus en Hugging Face. No se trata de un modelo base completo, sino de un adaptador de bajo rango (rank 16) que especializa al modelo subyacente en la generacion de imagenes de una persona concreta, identificada en la model card como Kim Soo-hyun, activada mediante el token disparador `korean3`.

El adaptador forma parte de un conjunto mayor denominado Korean Top-10, una coleccion de LoRAs de personajes surcoreanos, y se ha entrenado con un dataset reducido de 21 imagenes curadas y verificadas facialmente con OpenCV. El entrenamiento se realizo con la herramienta ostris ai-toolkit (arquitectura `zimage`) sobre una GPU T4 en Kaggle, con 2000 pasos, resoluciones en buckets de 512 y 768, y cuantizacion de 8 bits del modelo base en fp16.

Su relevancia es acotada: es un artefacto de personalizacion de un modelo de difusion, util para quien ya trabaje con Z-Image-Turbo y quiera generar retratos consistentes de este personaje concreto. No aporta capacidades nuevas al modelo base ni compite en la categoria de modelos fundacionales; su interes es practico y de nicho dentro de flujos de generacion de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion Tongyi-MAI/Z-Image-Turbo |
| Parametros totales | No disponible (adaptador LoRA, tamano de repo 0,1 GB); rango de red dim 16, alpha 16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | Base entrenado en fp16 con cuantizacion de 8 bits; cuantizaciones del adaptador no especificadas |
| Idiomas soportados | No disponible (el prompt se procesa via el text encoder del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos compatibles con diffusers y ComfyUI (formato exacto del fichero no detallado) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 16 aplicado sobre el modelo de difusion Z-Image-Turbo de Tongyi-MAI. La arquitectura subyacente es la del modelo base (un modelo de difusion text-to-image), y el LoRA inyecta matrices de bajo rango en las capas del modelo para especializarlo en el concepto del personaje. No se especifica en la informacion disponible sobre que modulos exactos del transformer de difusion se aplican las matrices.

El entrenamiento se realizo con ostris ai-toolkit usando la arquitectura `zimage`, durante 2000 pasos, con buckets de resolucion 512 y 768, learning rate 1e-4, optimizador AdamW8bit con batch 1, precision fp16, gradient checkpointing y el modelo base cuantizado a 8 bits sobre una GPU T4 en Kaggle. El dataset consta de 21 imagenes de Kim Soo-hyun verificadas facialmente con OpenCV y etiquetadas con un caption uniforme (`a photo of korean3 person`). No se menciona uso de RLHF, DPO ni tecnicas de preferencia; es un fine-tuning supervisado clasico de LoRA para difusion.

## Capacidades

- Generacion de imagenes text-to-image de un personaje concreto (Kim Soo-hyun) al incluir el token `korean3` en el prompt.
- Consistencia de identidad facial dentro de los limites del dataset de entrenamiento (21 imagenes).
- Integracion con pipelines diffusers y ComfyUI del modelo base Z-Image-Turbo.
- Composicion de escenas controlada por prompt (por ejemplo, retratos con iluminacion de estudio), heredando la capacidad del modelo base.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues propias mas alla del text encoder del modelo base.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Generacion de retratos consistentes de personaje: usar el token `korean3` junto con la descripcion del personaje para producir retratos con identidad estable en distintas poses e iluminaciones, apoyandose en el modelo base Z-Image-Turbo.
- Creacion de storyboards o ficcion visual: mantener el mismo rostro a lo largo de varias imagenes de una narrativa, algo util para prototipado de comics o guiones graficos.
- Pruebas de concepto para produccion audiovisual: generar referencias visuales rapidas de un personaje antes de un casting o diseno de vestuario.
- Fine-tuning encadenado o experimentacion: servir como ejemplo reproducible de entrenamiento de LoRA con ai-toolkit sobre Z-Image-Turbo para quien quiera replicar el flujo con otros personajes.
- Personalizacion de contenido para fans o divulgacion: generar ilustraciones de tematica K-drama o cultura pop surcoreana dentro de un contexto editorial.
- Evaluacion de pipelines de difusion: usar el adaptador como banco de pruebas para medir la fidelidad de identidad y la calidad de generacion de un pipeline diffusers o ComfyUI concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: dominada por el modelo base Z-Image-Turbo, no por el LoRA (repo de 0,1 GB); la VRAM concreta del modelo base no esta disponible en la informacion proporcionada.
- GPU recomendadas: el entrenamiento se realizo en una T4 (16 GB) con el base cuantizado a 8 bits, lo que sugiere que la inferencia es viable en GPUs de gama media; no se detallan recomendaciones oficiales.
- Cabe en GPU de consumo: probable segun el hardware de entrenamiento (T4), pero no confirmado explicitamente para todas las configuraciones.
- Opciones de despliegue: pipelines diffusers y ComfyUI (mencionados en la model card).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neko Korean3 Z-Image-Turbo v1 | LoRA de personaje sobre Z-Image-Turbo | No disponible (rank 16, repo 0,1 GB) | No aplica | Apache 2.0 | Hugging Face |
| Tongyi-MAI/Z-Image-Turbo | Modelo base text-to-image | No disponible | No aplica | No disponible en la informacion | Hugging Face |
| Otros LoRA del set Korean Top-10 (Nekodeus) | LoRA de personaje | No disponible | No aplica | No disponible | Hugging Face |
| Alternativas genericas de LoRA de personaje | LoRA de personaje | Variable | No aplica | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Dataset de entrenamiento muy reducido (21 imagenes), lo que puede provocar sobreajuste y escasa generalizacion a poses, angulos o expresiones no vistas.
- Riesgo de que la identidad generada no sea fiel fuera de las condiciones de las imagenes de entrenamiento.
- Caption uniforme (`a photo of korean3 person`) que limita el control fino sobre atributos del personaje.
- Posibles sesgos derivados de la seleccion de imagenes del dataset, no documentados.
- Riesgo de alucinacion visual: el modelo puede generar rasgos inconsistentes o artefactos propios del modelo base.
- Dependencia total del modelo base Z-Image-Turbo; su calidad y licencia condicionan el uso del adaptador.
- Licencia Apache 2.0 declarada, pero conviene verificar la licencia del modelo base para uso comercial.
- Generacion de imagenes de una persona real: considerar implicaciones de derecho de imagen y uso responsable.
- No es un modelo de lenguaje: no soporta texto, codigo, razonamiento ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nekodeus/neko-korean3-zimage-turbo-v1
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Dataset publico de entrenamiento: https://huggingface.co/datasets/nekodeus/korean-top10-v2 (subcarpeta `korean3/`)
- Herramienta de entrenamiento: https://github.com/ostris/ai-toolkit
