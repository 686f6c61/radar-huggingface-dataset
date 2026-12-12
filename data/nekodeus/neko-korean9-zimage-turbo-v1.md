# Nekodeus/neko-korean9-zimage-turbo-v1

## Resumen

`Nekodeus/neko-korean9-zimage-turbo-v1` es un LoRA de personaje para el modelo de difusion texto-a-imagen `Tongyi-MAI/Z-Image-Turbo`, publicado por el usuario Nekodeus en Hugging Face. Su funcion es fijar en la generacion la identidad visual de la actriz surcoreana Han So-hee, activable mediante el token disparador `korean9`, de modo que el modelo base reproduzca su rostro de forma consistente en retratos y escenas generadas.

Tecnicamente se trata de un adaptador de bajo rango (LoRA) con dimension de red y alpha de 16, entrenado durante 2000 pasos sobre 39 imagenes curadas y verificadas facialmente con OpenCV, usando buckets de resolucion 512/768, optimizador AdamW8bit con batch 1 y learning rate 1e-4, en fp16 con cuantizacion de 8 bits del modelo base sobre una GPU T4 de Kaggle. El entrenamiento se realizo con la herramienta ostris ai-toolkit bajo la arquitectura `zimage`, y el repositorio ocupa aproximadamente 0,1 GB.

Es relevante para quien trabaje con generacion de personajes consistentes en pipelines de difusion: permite incorporar una identidad concreta a un modelo turbo sin reentrenar el modelo completo, con una licencia Apache 2.0 que facilita su integracion en flujos comerciales. No obstante, el modelo es muy reciente y no cuenta aun con descargas ni validacion de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion texto-a-imagen (Z-Image-Turbo) |
| Parametros totales | no disponible (dimension de red 16 y alpha 16; el repo ocupa 0,1 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | el adaptador se distribuye en fp16; el modelo base se entreno con cuantizacion de 8 bits |
| Idiomas soportados | no disponible (los prompts se procesan en el idioma del text encoder del modelo base) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors via diffusers (libreria declarada: diffusers) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 (dim/alpha = 16/16) que se inyecta en las capas del modelo base `Tongyi-MAI/Z-Image-Turbo`, un modelo de difusion texto-a-imagen de la familia turbo orientado a generacion rapida. El entrenamiento se realizo con ostris ai-toolkit bajo la arquitectura `zimage`, con resoluciones en buckets de 512 y 768, 2000 pasos, learning rate 1e-4, optimizador AdamW8bit con batch 1, precision fp16, gradient checkpointing y el modelo base cuantizado a 8 bits sobre una GPU T4 de Kaggle.

El dataset consta de 39 imagenes de Han So-hee verificadas con OpenCV y etiquetadas con un caption uniforme ("a photo of korean9 person"). Forma parte del conjunto Korean Top-10, cuyo dataset publico es `nekodeus/korean-top10-v2`, subcarpeta `korean9/`. No se documentan datos sobre tokens de entrenamiento, composicion del dataset mas alla de las 39 imagenes, ni uso de RLHF o DPO, que no aplican a un adaptador de difusion de este tipo.

## Capacidades

- Generacion de imagenes texto-a-imagen condicionada por el token `korean9` para reproducir la identidad de Han So-hee.
- Retratos y escenas fotorrealistas con control de iluminacion y estilo mediante el prompt (por ejemplo, "studio lighting").
- Integracion en pipelines diffusers y ComfyUI del modelo base Z-Image-Turbo.
- Composicion con otros prompts y estilos del modelo base, ya que el LoRA solo modifica la representacion del personaje.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- Capacidades multilingues de prompt: no disponibles; dependen del text encoder del modelo base.

## Casos de uso

- Generacion de retratos de personaje consistente: usar `korean9 Han So-hee, portrait photo` para producir retratos con la identidad fijada, util en pruebas de concepto de casting o storyboards.
- Prototipado de personajes para narrativa visual: combinar el token con descripciones de escena para mantener el mismo rostro en varias ilustraciones de un comic o novela grafica.
- Pruebas de concepto en diseno grafico: generar variaciones de un personaje bajo distintas condiciones de luz y encuadre sin reentrenar el modelo.
- Investigacion sobre LoRA de identidad: el adaptador sirve como referencia reproducible (39 imagenes, 2000 pasos, dim 16) para estudiar el efecto de hiperparametros en la fidelidad facial.
- Integracion en flujos ComfyUI: cargar el LoRA junto al modelo base para experimentar con generacion turbo en local.
- Evaluacion de sesgos y etica en generacion de rostros: permite analizar como un modelo de difusion reproduce identidades reales y que salvaguardas conviene aplicar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador ocupa aproximadamente 0,1 GB, por lo que su carga en VRAM es marginal frente al modelo base.
- El requisito real de VRAM lo determina Z-Image-Turbo: no disponible en la informacion proporcionada.
- El entrenamiento se realizo en una GPU T4 (16 GB) con el modelo base cuantizado a 8 bits, lo que sugiere que la inferencia puede ejecutarse en GPUs de gama media.
- GPU recomendadas: no disponible; por el perfil de entrenamiento, una T4 o superior es un punto de partida razonable.
- Opciones de despliegue: pipelines diffusers y ComfyUI, segun la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neko-korean9-zimage-turbo-v1 | LoRA de personaje sobre Z-Image-Turbo | no disponible (dim 16) | no aplica | apache-2.0 | Hugging Face, 0 descargas |
| Tongyi-MAI/Z-Image-Turbo | Modelo base texto-a-imagen | no disponible | no aplica | no disponible en la informacion | Hugging Face |
| Otros LoRA de personaje de la serie Korean Top-10 | LoRA de personaje | no disponible | no aplica | no disponible | Dataset publico `nekodeus/korean-top10-v2` |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo sin descargas ni likes en el momento de la consulta: no hay validacion de la comunidad sobre su calidad.
- Dataset de solo 39 imagenes con caption uniforme, lo que puede limitar la variedad de poses y expresiones y favorecer el sobreajuste.
- Riesgo de reproduccion de la identidad de una persona real: conviene revisar implicaciones legales y eticas del uso comercial de rostros de celebridades.
- La fidelidad del personaje depende del token `korean9`; sin el, el LoRA puede no activarse correctamente.
- No se documentan sesgos especificos ni limitaciones de idioma del text encoder.
- Licencia Apache 2.0 declarada, pero el uso comercial debe verificar tambien la licencia del modelo base Z-Image-Turbo, no disponible en la informacion.
- No es un modelo de lenguaje: no soporta razonamiento, codigo ni tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-korean9-zimage-turbo-v1
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/korean-top10-v2
- Herramienta de entrenamiento: ostris ai-toolkit (arquitectura `zimage`)
