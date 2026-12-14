# lopi999/Wan2.2-I2V_General-NSFW-LoRA

## Resumen

Wan2.2-I2V_General-NSFW-LoRA es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario lopi999 para el modelo base Wan-AI/Wan2.2-I2V-A14B, un modelo de difusion de generacion de video imagen-a-video (I2V) desarrollado por Alibaba. El LoRA modifica el comportamiento del modelo base para especializarlo en la generacion de contenido explicito para adultos, un ambito que el modelo original no cubre de forma directa.

El repositorio se distribuye como espejo en Hugging Face de una publicacion original en Civitai (ID 1307155) y se entrena sobre un conjunto de datasets de contenido NSFW alojados en Hugging Face, entre ellos vBogdan/blowjob_dataset, d14945921/wan_blowjob-dataset, Deenchik/blowjob_1, yesidobyte/nsfw1024 y Amberamberamber/LoraNsfwRedLSP_extracted_lora_full_rank. El adaptador se activa mediante la palabra disparadora "nsfwsks" y se integra en flujos de trabajo con la libreria diffusers.

Con 525.115 descargas y 273 likes en el momento de la consulta, es un adaptador de nicho con traccion considerable dentro de su categoria. Su relevancia practica es limitada a pipelines de generacion de video para adultos; no aporta mejoras de capacidades generales sobre el modelo base y su uso esta restringido por consideraciones legales y de moderacion en la mayoria de plataformas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion Wan2.2-I2V-A14B |
| Parametros totales | no disponible (el repo pesa 1,2 GB; el LoRA en si es de rango bajo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a difusion; depende del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en precision de entrenamiento; el modelo base admite cuantizaciones propias) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (formato diffusers; repo de 1,2 GB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de difusion que se inyecta en las capas del modelo base Wan2.2-I2V-A14B, un transformer de difusion para generacion de video condicionada por imagen. El LoRA no modifica la arquitectura subyacente: ajusta matrices de bajo rango en las capas de atencion y proyeccion para desplazar la distribucion de salida hacia contenido explicito. La model card no detalla el rango, el alpha, la tasa de aprendizaje ni el numero de pasos de entrenamiento, por lo que estos hiperparametros no estan disponibles.

El entrenamiento se realizo sobre una mezcla de datasets de contenido NSFW alojados en Hugging Face, listados en los metadatos del repositorio. No se especifica el numero de imagenes o clips, la composicion exacta ni si se aplicaron tecnicas de regularizacion o captions automaticos. La model card tampoco documenta el proceso de curacion, filtrado o consentimiento de las fuentes, un punto relevante para evaluar riesgos legales.

## Capacidades

- Generacion de video imagen-a-video (I2V) especializada en contenido explicito para adultos, partiendo de una imagen de referencia.
- Activacion mediante la palabra disparadora "nsfwsks" en el prompt.
- Integracion con la libreria diffusers y con el ecosistema del modelo base Wan2.2-I2V-A14B.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un adaptador de difusion, no un modelo de lenguaje.
- Capacidades multilingues limitadas al ingles en los prompts (idioma declarado: en).
- No incorpora modo thinking, vision comprensiva ni audio.

## Casos de uso

- Generacion de video para adultos en estudios independientes: el LoRA se aplica sobre Wan2.2-I2V-A14B para producir clips a partir de imagenes de referencia, con la palabra "nsfwsks" en el prompt para activar el estilo entrenado.
- Prototipado de pipelines de difusion de video: util para desarrolladores que evaluan como un LoRA de bajo rango modifica el comportamiento de un modelo I2V de gran tamano sin reentrenar el base.
- Investigacion sobre moderacion y deteccion de contenido: sirve como caso de estudio para construir clasificadores o filtros que detecten salidas NSFW en pipelines de generacion de video.
- Experimentacion artistica en entornos controlados: creadores que trabajan con contenido adulto y necesitan un adaptador especifico sobre un modelo I2V open source.
- Benchmarking de adaptadores LoRA: comparar la fidelidad de activacion por palabra disparadora frente a otros LoRA de la misma categoria.
- Pruebas de integracion con diffusers: validar la carga de adaptadores y la gestion de memoria en GPUs consumer con el modelo base cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa 1,2 GB, pero requiere cargar el modelo base Wan2.2-I2V-A14B (14B parametros en la variante A14B), lo que domina el consumo de VRAM.
- VRAM estimada para el modelo base en BF16: del orden de 28-30 GB solo en pesos, mas activaciones y cache de atencion para video; en FP8 o cuantizaciones de 8 bits se reduce aproximadamente a la mitad.
- GPU recomendadas: A100 80 GB, H100 80 GB o multiples RTX 4090 para el modelo base completo; una RTX 4090 de 24 GB puede ejecutar variantes cuantizadas del base con resoluciones y duraciones de clip reducidas.
- No cabe en GPUs consumer de gama media (8-16 GB) sin cuantizacion agresiva y recorte de resolucion o frames.
- Opciones de despliegue: diffusers (flujo nativo del adaptador), ComfyUI con nodos de Wan, y pipelines personalizados; llama.cpp y Ollama no aplican porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del modelo base, la resolucion, el numero de frames y la GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| lopi999/Wan2.2-I2V_General-NSFW-LoRA | LoRA sobre 14B | I2V NSFW | MIT | Hugging Face, Civitai |
| Wan-AI/Wan2.2-I2V-A14B (base) | 14B | I2V general | no disponible en la informacion | Hugging Face |
| Otros LoRA NSFW para Wan 2.2 | no disponible | I2V NSFW | variable | Civitai, Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos adaptadores en la informacion proporcionada.

## Limitaciones y advertencias

- Contenido exclusivamente para adultos: el modelo genera material explicito y no debe desplegarse en entornos accesibles a menores.
- Riesgo legal y de cumplimiento: la generacion de contenido NSFW puede infringir los terminos de servicio de plataformas de alojamiento, CDNs y proveedores cloud; ademas, pueden aplicarse obligaciones de verificacion de edad y normativas locales.
- Procedencia de los datos de entrenamiento no documentada: la model card no detalla consentimiento, licencias de las imagenes fuente ni filtrado, lo que introduce riesgo de derechos de imagen y de contenido no consentido.
- Sesgos: al entrenarse sobre datasets de nicho, el adaptador puede reproducir sesgos de representacion de los datasets fuente.
- Alucinacion visual: como todo modelo de difusion, puede generar anatomias incorrectas, artefactos temporales y flickering entre frames.
- Idioma: prompts efectivos solo en ingles segun los metadatos.
- Licencia MIT declarada, pero la licencia del modelo base Wan2.2-I2V-A14B debe verificarse por separado antes de uso comercial.
- Sin benchmarks ni evaluaciones de calidad publicadas: no hay evidencia cuantitativa de fidelidad o estabilidad del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/lopi999/Wan2.2-I2V_General-NSFW-LoRA
- Civitai (original): https://civitai.com/models/1307155
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- Datasets referenciados: https://huggingface.co/datasets/vBogdan/blowjob_dataset, https://huggingface.co/datasets/d14945921/wan_blowjob-dataset, https://huggingface.co/datasets/d14945921/blowjob, https://huggingface.co/datasets/Deenchik/blowjob_1, https://huggingface.co/datasets/Amberamberamber/LoraNsfwRedLSP_extracted_lora_full_rank, https://huggingface.co/datasets/yesidobyte/nsfw1024, https://huggingface.co/datasets/Intuit-GenSRF/sexting-nsfw-adultconten
