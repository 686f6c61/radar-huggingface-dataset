# Nekodeus/neko-korean10-zimage-turbo-v1

## Resumen

neko-korean10-zimage-turbo-v1 es un LoRA de personaje (character LoRA) entrenado sobre el modelo de difusion Tongyi-MAI/Z-Image-Turbo, publicado por el usuario Nekodeus en Hugging Face. Su proposito es reproducir el rostro de la actriz Jung Ho-yeon en generaciones de texto a imagen, activandolo mediante el token disparador `korean10` en el prompt. Forma parte del conjunto "Korean Top-10", una serie de LoRA de personajes coreanos que el mismo autor distribuye publicamente.

El adaptador tiene un tamano de red reducido (dimensión y alpha de 16) y se entreno durante 2000 pasos sobre 52 imagenes curadas y verificadas facialmente con OpenCV, en buckets de resolucion 512/768. El repositorio ocupa aproximadamente 0,1 GB, lo que corresponde a un unico fichero de pesos LoRA de pocas decenas de megabytes junto con las muestras de entrenamiento.

Es relevante para desarrolladores que trabajen con pipelines de generacion de imagen personalizada: demuestra un flujo de entrenamiento reproducible (ai-toolkit de ostris, arquitectura `zimage`) ejecutable en una GPU T4 con cuantizacion de 8 bits, y su licencia Apache 2.0 facilita la integracion en productos comerciales, aunque con las salvedades legales propias del uso de la imagen de una persona real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion Z-Image-Turbo |
| Parametros totales | no disponible (dimension de red 16, alpha 16; no se indica el numero de parametros) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de texto a imagen) |
| Tipos de cuantizacion | el LoRA se entrena en fp16; el modelo base se entreno con cuantizacion de 8 bits. No se documentan cuantizaciones del adaptador |
| Idiomas soportados | no disponible (los prompts se procesan mediante el text encoder del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos compatibles con diffusers (repositorio de 0,1 GB); no se detalla si se incluye safetensors o GGUF |

## Arquitectura y entrenamiento

El adaptador es un LoRA de bajo rango con dimension 16 y alpha 16, entrenado sobre el modelo base Z-Image-Turbo. El entrenamiento se realizo con la herramienta ai-toolkit de ostris, usando la arquitectura `zimage`, con buckets de resolucion 512 y 768, 2000 pasos, learning rate 1e-4, optimizador AdamW8bit, batch de 1, precision fp16, gradient checkpointing y el modelo base cuantizado a 8 bits sobre una GPU T4 en Kaggle.

El dataset consta de 52 imagenes curadas de Jung Ho-yeon, verificadas facialmente con OpenCV y etiquetadas con un caption uniforme del tipo "a photo of korean10 person". El dataset publico asociado es `nekodeus/korean-top10-v2`, en la subcarpeta `korean10/`. No se documentan tecnicas adicionales como RLHF, DPO ni decodificacion especulativa, al tratarse de un adaptador de generacion de imagen y no de un modelo de lenguaje.

## Capacidades

- Generacion de imagenes de retrato con la identidad facial de Jung Ho-yeon al incluir el token `korean10` en el prompt.
- Integracion en pipelines de texto a imagen basados en diffusers y ComfyUI, segun indica la model card.
- Composicion de escenas y estilos variables mediante el prompt, manteniendo la identidad del personaje gracias al LoRA.
- Control de la fuerza del adaptador mediante el peso del LoRA en el pipeline (no documentado explicitamente, pero inherente a la tecnologia LoRA).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues propias; depende del text encoder del modelo base.
- No incluye modo thinking, vision ni audio.

## Casos de uso

- Generacion de retratos de personaje consistentes: usar el prompt "korean10 Jung Ho-yeon, portrait photo, studio lighting" para producir retratos con identidad estable en una serie de imagenes, aprovechando el entrenamiento facial especifico.
- Prototipado de contenido editorial: crear ilustraciones o articulos visuales sobre la actriz para medios, con la advertencia legal de que se trata de la imagen de una persona real.
- Pruebas de pipelines de difusion personalizados: integrar el LoRA en ComfyUI o diffusers para validar flujos de trabajo con adaptadores de personaje antes de escalar a produccion.
- Investigacion sobre LoRA de identidad: comparar el efecto de 2000 pasos con dimension 16 frente a otros hiperparametros, usando el dataset publico `nekodeus/korean-top10-v2` como referencia reproducible.
- Creacion de avatares y personajes virtuales: emplear el token disparador para mantener la coherencia visual en una coleccion de imagenes de un mismo personaje ficticio inspirado en el rostro entrenado.
- Experimentacion educativa en GPUs de consumo: reproducir el entrenamiento en una T4 o GPU equivalente con cuantizacion de 8 bits, siguiendo la configuracion documentada (ai-toolkit, AdamW8bit, fp16).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA en si ocupa una fraccion de los 0,1 GB del repositorio; el requisito real lo determina el modelo base Z-Image-Turbo.
- VRAM estimada para inferencia: no disponible para el modelo base en la informacion proporcionada; el adaptador anade una sobrecarga minima.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA T4 (16 GB) con cuantizacion de 8 bits; para inferencia se recomienda una GPU con VRAM suficiente para Z-Image-Turbo, dato no especificado.
- Cabe en GPU de consumo si el modelo base cabe; no se dispone de cifras concretas para el base.
- Opciones de despliegue: diffusers y ComfyUI, segun la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neko-korean10-zimage-turbo-v1 | LoRA de personaje sobre Z-Image-Turbo | no disponible (dim 16) | no aplica | Apache 2.0 | Hugging Face |
| Otros LoRA del set Korean Top-10 (Nekodeus) | LoRA de personaje sobre Z-Image-Turbo | no disponible | no aplica | Apache 2.0 | Hugging Face |
| LoRA de personaje genericos sobre SDXL/Flux | LoRA de personaje | variable | no aplica | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Se trata de la imagen de una persona real (Jung Ho-yeon); su uso comercial o difamatorio puede vulnerar derechos de imagen y publicidad, independientemente de la licencia Apache 2.0 del adaptador.
- El dataset es pequeno (52 imagenes) y el caption es un stub uniforme, lo que puede limitar la variedad de poses, expresiones e iluminacion y favorecer el sobreajuste.
- Riesgo de reproduccion de sesgos presentes en las imagenes de entrenamiento (encuadres, estilos, iluminacion).
- El token disparador `korean10` es obligatorio; sin el, el LoRA puede no activarse o degradar la generacion.
- No se documentan idiomas soportados ni comportamiento con prompts en castellano; depende del text encoder del modelo base.
- No hay benchmarks ni evaluaciones cuantitativas publicadas; el rendimiento real no esta validado de forma independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- La licencia Apache 2.0 cubre los pesos del adaptador, pero no exime del cumplimiento de las condiciones del modelo base Z-Image-Turbo ni de la legislacion sobre imagen de personas.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-korean10-zimage-turbo-v1
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/korean-top10-v2
- Herramienta de entrenamiento (ai-toolkit de ostris): https://github.com/ostris/ai-toolkit
