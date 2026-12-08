# Microm1966/heike

## Resumen

heike es un adaptador LoRA de tipo DreamBooth para el modelo de difusion text-to-image Krea 2, desarrollado por el usuario Microm1966 y publicado en Hugging Face bajo licencia Apache 2.0. El adaptador se entrena sobre los pesos del modelo base Krea-2-Raw (krea/Krea-2-Raw) y esta pensado para invocarse sobre la variante Krea-2-Turbo, que permite generar imagenes en 8 pasos de inferencia. Su funcion es introducir un concepto concreto, identificado por el token de activacion `heike, a woman`, en el espacio latente del modelo base sin necesidad de reentrenar la red completa.

El repositorio ocupa 0,6 GB y contiene unicamente los pesos del adaptador LoRA en formato compatible con la libreria diffusers, no el modelo base. Esto implica que para utilizarlo es necesario descargar por separado el checkpoint de Krea 2 (Turbo o Raw) desde el repositorio oficial de Krea. El adaptador se distribuye con la plantilla sd-lora y la etiqueta krea2, lo que facilita su integracion en flujos de trabajo habituales de Stable Diffusion y diffusers.

Por su naturaleza, no es un modelo de lenguaje ni un sistema multimodal general: es un componente de personalizacion visual orientado a la generacion de imagenes de un sujeto especifico. Su relevancia es limitada y experimental, dado que no registra descargas ni interacciones en el momento de la consulta, y no se han publicado resultados cuantitativos de calidad ni comparativas con otros LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (DreamBooth) sobre modelo de difusion text-to-image Krea 2 |
| Parametros totales | no disponible (adaptador; el repo ocupa 0,6 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos LoRA en precision de entrenamiento, presumiblemente bfloat16) |
| Idiomas soportados | no disponible (prompts en lenguaje natural, sin lista declarada) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors compatible con diffusers (load_lora_weights) |

## Arquitectura y entrenamiento

El adaptador sigue el esquema clasico de DreamBooth-LoRA: se congelan los pesos del modelo base Krea-2-Raw y se entrenan matrices de baja dimensionalidad inyectadas en las capas de atencion del UNet o del transformer de difusion, segun la implementacion de Krea 2. El resultado es un fichero de pesos ligero que modifica el comportamiento del modelo base para asociar el token `heike, a woman` a un concepto visual concreto. La model card no detalla el rango del LoRA, el numero de pasos de entrenamiento, el tamano del dataset de imagenes ni la composicion de los datos utilizados, por lo que estos datos deben considerarse no disponibles.

El entrenamiento se realizo sobre Krea-2-Raw, pero las muestras publicadas se generaron con Krea-2-Turbo en 8 pasos y guidance_scale 0.0, lo que sugiere que el adaptador es compatible con la variante destilada para inferencia rapida. No se documentan tecnicas adicionales como decodificacion especulativa, atencion lineal ni procesos de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Generacion de imagenes text-to-image condicionada por el token de activacion `heike, a woman`.
- Personalizacion de un sujeto concreto (presumiblemente una persona) dentro del espacio latente de Krea 2.
- Compatibilidad con la variante Krea-2-Turbo para inferencia en 8 pasos.
- Integracion con la libreria diffusers mediante `load_lora_weights`.
- Composicion de escenas guiada por prompt de texto (por ejemplo, "on a wooden table indoors").
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo linguistico.
- Capacidades multilingues no documentadas; el prompt de ejemplo esta en ingles.

## Casos de uso

- Generacion de retratos personalizados: el adaptador permite producir imagenes consistentes de un sujeto concreto a partir de descripciones textuales, util para ilustracion editorial o prototipado visual.
- Creacion de avatares y personajes recurrentes: al fijar el concepto con el token `heike, a woman`, se puede mantener la identidad visual del sujeto en distintas escenas y encuadres.
- Pruebas de concepto en diseno de producto: generar variaciones de una escena (por ejemplo, un sujeto sobre una mesa de madera en interior) para evaluar composiciones antes de una sesion fotografica real.
- Prototipado rapido en pipelines de difusion: integrar el LoRA en scripts de diffusers para experimentar con estilos y escenas sin reentrenar el modelo base.
- Educacion y demos tecnicas: ilustrar como funciona un DreamBooth-LoRA sobre un modelo de difusion moderno en talleres o articulos.
- Generacion de material para moodboards: producir imagenes de referencia con un sujeto fijo para equipos creativos, combinando el LoRA con prompts de estilo.
- Investigacion sobre personalizacion: analizar el comportamiento del adaptador ante prompts fuera de distribucion o con el token de activacion ausente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente incluye una muestra cualitativa (sample_0.png) generada con Krea-2-Turbo en 8 pasos y guidance_scale 0.0, sin metricas objetivas como FID, CLIP score ni comparativas con otros LoRA.

## Requisitos de hardware

- VRAM estimada: depende del modelo base Krea 2, no del adaptador. El LoRA anade una sobrecarga minima (inferior a 1 GB en la mayoria de configuraciones).
- GPU recomendadas: no disponibles de forma especifica para este adaptador; se remite a los requisitos de Krea-2-Turbo, que no se detallan en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el adaptador en si es ligero (0,6 GB) y podria cargarse en GPUs con VRAM suficiente para el modelo base.
- Opciones de despliegue: diffusers (metodo documentado en la model card con `Krea2Pipeline` y `load_lora_weights`). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput: no disponibles; la model card menciona generacion en 8 pasos con Krea-2-Turbo, pero sin tiempos medidos.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros LoRA comparables para Krea 2 ni datos de rendimiento que permitan una comparacion rigurosa con adaptadores alternativos. Como referencia estructural, podria compararse con cualquier LoRA DreamBooth para modelos de difusion (por ejemplo, adaptadores para Stable Diffusion XL), pero no se dispone de metricas de este adaptador para establecer una comparativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al tratarse de un LoRA entrenado sobre un sujeto concreto, puede heredar sesgos del dataset de entrenamiento y del modelo base Krea 2.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar detalles anatomicos o contextuales incoherentes, especialmente con prompts alejados del dominio de entrenamiento.
- Limitaciones de contexto e idioma: no se declara lista de idiomas soportados; el prompt de ejemplo esta en ingles y no hay evidencia de buen rendimiento en castellano.
- Restricciones de licencia: el adaptador se publica bajo Apache 2.0, pero el uso comercial depende tambien de la licencia del modelo base Krea-2-Raw y Krea-2-Turbo, que no se detalla en la informacion proporcionada.
- Caveat para produccion: el repositorio no registra descargas ni likes y no incluye documentacion sobre el dataset, el rango del LoRA ni validacion cuantitativa; su uso en produccion requeriria una evaluacion propia de calidad y consistencia.
- El token de activacion `heike, a woman` es obligatorio para invocar el concepto; su ausencia puede producir resultados no deseados.
- No es un modelo de lenguaje: no admite tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/Microm1966/heike
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Variante Turbo (referenciada en la model card): https://huggingface.co/krea/Krea-2-Turbo
- Libreria diffusers: https://github.com/huggingface/diffusers
