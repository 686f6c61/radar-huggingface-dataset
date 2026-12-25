# fastgpu/edo-prints-z-image-turbo-lora

## Resumen

Edo Prints es un LoRA de estilo para el modelo de generacion de imagenes Z-Image Turbo, publicado por fastgpu. Convierte cualquier prompt en una estampa xilografica japonesa del siglo XIX (ukiyo-e), inspirada en las obras de Utagawa Hiroshige, y se activa anteponiendo la palabra clave `edoprint` al prompt. No es un modelo autonomo: es un adaptador de bajo rango que se carga sobre `Tongyi-MAI/Z-Image-Turbo` mediante la libreria diffusers.

El adaptador se entrena con diez grabados de dominio publico de "One Hundred Famous Views of Edo" y un rango de 32, en un total de 1.000 pasos. El repositorio ocupa 0,7 GB y se distribuye con licencia Apache 2.0. Su interes practico es doble: por un lado, ofrece un estilo artistico muy especifico sin necesidad de reentrenar el modelo base; por otro, incluye checkpoints intermedios (250, 500 y 750 pasos) que permiten aplicar la estilizacion con distinta intensidad segun el caso.

Dado que el modelo base Z-Image Turbo funciona en modo destilado con muy pocos pasos de inferencia (9 en el ejemplo de la model card) y `guidance_scale=0.0`, la ficha se orienta a desarrolladores que quieran integrar un filtro estetico rapido en pipelines de generacion de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango, rango 32) sobre Z-Image Turbo (modelo de difusion text-to-image) |
| Parametros totales | no disponible (repositorio de 0,7 GB; el LoRA rango 32 sobre el backbone del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; la model card no especifica longitud de prompt) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion del modelo base no se detalla) |
| Idiomas soportados | no disponible (los prompts del ejemplo estan en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (edo-prints-z-image-turbo.safetensors), compatible con diffusers y ComfyUI |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 entrenado con AI Toolkit 0.14.6 sobre el modelo base Z-Image Turbo, usando los ajustes que la herramienta aplica por defecto para este backbone. El entrenamiento consistio en 1.000 pasos, un dataset de diez imagenes de dominio publico de la serie "One Hundred Famous Views of Edo" de Utagawa Hiroshige, con captions asociadas (publicado como `fastgpu/edo-prints-lora-training-set`), y resoluciones de 512, 768 y 1024 pixeles. Se ejecuto con un unico RTX 4090 alquilado, y el proceso completo, incluyendo la descarga del modelo y 20 imagenes de prueba, tardo 26 minutos.

La model card documenta la evolucion del entrenamiento con comparativas "antes y despues" en 250, 750 y 1.000 pasos: los sujetos propios de las estampas japonesas (calles, mercados, puentes) se transforman antes, mientras que contenidos ajenos al estilo original (por ejemplo, una sala de servidores) tardan mas en estilizarse y conservan mas rasgos de la imagen de partida. Como consecuencia, los checkpoints intermedios de 250, 500 y 750 pasos se incluyen en la carpeta `steps` para aplicar un efecto mas suave o parcial.

No se indica que se haya aplicado RLHF, DPO ni ninguna tecnica de ajuste adicional mas alla del entrenamiento del LoRA. Tampoco se describe ninguna innovacion arquitectonica propia del adaptador: el valor anadido reside en el estilo capturado, no en cambios estructurales.

## Capacidades

- Generacion de imagenes text-to-image con estetica de estampa xilografica japonesa del siglo XIX, activada con la palabra clave `edoprint`.
- Estilizacion de escenas contemporaneas (mercados nocturnos, tranvias, salas de servidores) reinterpretadas como grabados, segun los ejemplos de la model card.
- Compatibilidad con prompts en ingles (todos los widgets y ejemplos usan ingles).
- Integracion con diffusers mediante `pipe.load_lora_weights` sobre `ZImagePipeline`.
- Integracion con ComfyUI mediante un nodo Load LoRA en el flujo de trabajo de Z-Image Turbo.
- Inferencia rapida en 9 pasos con `guidance_scale=0.0`, aprovechando el modo destilado del modelo base.
- Intensidad de estilo ajustable mediante la seleccion de checkpoints (250, 500, 750 o 1.000 pasos).
- No se describen capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso, al ser un modelo de generacion de imagenes.
- La model card no menciona etiquetas think ni modo de razonamiento.

## Casos de uso

- Ilustracion editorial con estetica ukiyo-e: la portada de un libro o de un reportaje cultural puede generarse con prompts en ingles y la palabra clave `edoprint`, aplicando el checkpoint de 750 pasos si se busca un efecto moderado.
- Prototipado rapido de conceptos visuales: con 9 pasos de inferencia y `guidance_scale=0.0`, se pueden generar varias propuestas de una escena en segundos, lo que agiliza la seleccion de direccion artistica.
- Creacion de fondos y decoracion tematica: escenas como paisajes costeros con faros o puentes de hierro bajo la lluvia, tal y como ilustran los widgets, sirven para murales digitales, escaparates o material promocional de ambientacion japonesa.
- Experimentacion artistica con estilizacion de imagenes contemporaneas: el propio autor muestra la conversion de una sala de servidores en grabado, un caso util para proyectos de arte generativo que mezclan tecnologia y tradicion.
- Ajuste controlado de estilo en pipelines de produccion: la carpeta `steps` permite elegir intensidad baja (250 pasos) o definida (1.000) segun el gusto del proyecto, sin reentrenar.
- Investigacion sobre adaptadores de bajo rango: el repositorio, el dataset y la configuracion (AI Toolkit 0.14.6, rango 32, 1.000 pasos, tres resoluciones) sirven como caso de estudio reproducible de LoRA de estilo.
- Experimentos de coste/rendimiento en entrenamiento: los datos publicados (26 minutos en un RTX 4090 con 10 imagenes) permiten comparar la eficiencia de distintas GPU para entrenar adaptadores de este tipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye comparativas visuales de evolucion del entrenamiento (antes y despues a 250, 750 y 1.000 pasos) y no reporta metricas numericas como FID, CLIP score u otras.

## Requisitos de hardware

- VRAM estimada para el LoRA: no disponible de forma aislada; el adaptador pesa 0,7 GB y se suma al modelo base Z-Image Turbo, cuyo requisito de memoria no se detalla en la informacion proporcionada.
- GPU de entrenamiento documentadas: un RTX 4090 alquilado, con un tiempo de 26 minutos para el proceso completo (descarga del modelo y 20 imagenes de prueba incluidas).
- GPU recomendadas para inferencia: no disponible; el ejemplo de la model card envia el pipeline a `cuda` sin especificar tarjeta.
- Capacidad en GPU de consumo: no confirmada; el autor no indica si la inferencia funciona en tarjetas de gama media o baja.
- Opciones de despliegue: diffusers (`ZImagePipeline` con `load_lora_weights`), ComfyUI (carpeta `models/loras` con nodo Load LoRA en el flujo de Z-Image Turbo).
- Latencia y throughput: no disponibles; la model card no publica tiempos de inferencia por imagen.
- Precision: el ejemplo usa `torch_dtype=torch.bfloat16`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| fastgpu/edo-prints-z-image-turbo-lora | LoRA sobre Z-Image Turbo | no disponible (repo de 0,7 GB, rango 32) | no aplica | sin benchmarks publicados; evidencia visual a 250/750/1.000 pasos | Apache 2.0 | Hugging Face, 0 descargas y 0 likes a fecha de la ficha |
| Tongyi-MAI/Z-Image-Turbo | Modelo base text-to-image | no disponible | no aplica | no disponible | no disponible en la informacion | Hugging Face (modelo base) |
| Alternativas de LoRA ukiyo-e sobre otros backbones | LoRA de estilo | no disponible | no aplica | no disponible | no disponible | no disponible |

La informacion proporcionada no permite una comparativa cuantitativa con otros LoRA de estilo ukiyo-e: no hay benchmarks, parametros ni datos de rendimiento de los modelos alternativos. La unica referencia solida es que este adaptador depende del modelo base `Tongyi-MAI/Z-Image-Turbo` y debe cargarse sobre el.

## Limitaciones y advertencias

- Sesgo de dominio: el LoRA se entreno con solo diez grabados de Hiroshige, por lo que el estilo aprendido es muy estrecho y puede generalizar mal a estilos ukiyo-e distintos (de otras escuelas o epocas).
- Alucinacion: como todo modelo de difusion, puede generar composiciones incoherentes, detalles anatomicos incorrectos o texto ilegible en la imagen; la model card no documenta incidencias al respecto.
- Sujetos fuera del dominio: la model card admite que contenidos ajenos al repertorio de estampas japonesas (como una sala de servidores) tardan mas en estilizarse y conservan mas del aspecto original, por lo que el efecto es menos fiable en escenas contemporaneas.
- Idioma: los ejemplos y captions estan en ingles; no hay datos sobre calidad con prompts en castellano u otros idiomas.
- Dependencia del modelo base: los pesos son un adaptador LoRA, no un modelo completo; su uso requiere cargar `Tongyi-MAI/Z-Image-Turbo` aparte y respetar la licencia de este.
- Licencia del adaptador: Apache 2.0, permisiva para uso comercial, pero conviene verificar la licencia del modelo base y de los datos de entrenamiento (los grabados son de dominio publico segun la model card).
- Adopcion muy baja: en la fecha de la ficha el repositorio registra 0 descargas y 0 likes, sin validacion externa de la comunidad.
- Sin benchmarks ni pruebas de produccion: no hay metricas de calidad, latencia ni estabilidad que permitan garantizar su comportamiento en entorno comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastgpu/edo-prints-z-image-turbo-lora
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Dataset de entrenamiento: https://huggingface.co/datasets/fastgpu/edo-prints-lora-training-set
- AI Toolkit (repositorio GitHub): https://github.com/ostris/ai-toolkit
- FastGPU (web del autor): https://huggingface.co/fastgpu
- Coste de entrenamiento de LoRA en distintas GPU: https://fastgpu.co/lora-training-cost?utm_source=huggingface&utm_medium=model
