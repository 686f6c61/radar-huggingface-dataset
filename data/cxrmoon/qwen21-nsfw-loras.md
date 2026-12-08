# cxrmoon/qwen21-nsfw-loras

## Resumen

`cxrmoon/qwen21-nsfw-loras` es un repositorio de adaptadores LoRA para el modelo de difusion de imagenes Qwen-Image 2.1, publicado por el usuario cxrmoon. No se trata de un modelo completo, sino de un espejo publico de dos LoRAs alojadas originalmente en Civitai, orientadas a la generacion de contenido para adultos (NSFW) mediante text-to-image e image-to-image. El repositorio se distribuye a traves de la libreria diffusers y depende del modelo base `Qwen/Qwen-Image-2.1` de Alibaba.

El primer adaptador (`qwen21_nsfw_t2i_v2.safetensors`) esta especializado en generacion texto-a-imagen de contenido explicito, mientras que el segundo (`qwen21_nsfw_edit_v1.safetensors`) esta pensado para edicion de imagen con una unica referencia. Ambos se publican como espejo de los originales de Civitai utilizados en el stack "RED GPT Qwen-Image 2.1".

La relevancia del repositorio es limitada y muy especifica: sirve como punto de descarga alternativo para usuarios de pipelines que ya trabajan con Qwen-Image 2.1 y necesitan estos adaptadores. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, un tamano de 0,5 GB y esta marcado como `not-for-all-audiences`. No se dispone de informacion sobre arquitectura interna de los LoRAs, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre el modelo de difusion Qwen-Image 2.1 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen) |
| Tipos de cuantizacion | no disponible; pesos distribuidos en safetensors |
| Idiomas soportados | no disponible |
| Licencia | other (licencia personalizada, sin texto publicado en la informacion disponible) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los dos ficheros son adaptadores LoRA que se aplican sobre el modelo base Qwen-Image 2.1, un modelo de difusion para generacion de imagenes. El repositorio no documenta el rango de los adaptadores, el numero de parametros entrenados ni la configuracion de entrenamiento (learning rate, pasos, dataset). El autor indica que el primer LoRA se entreno mayoritariamente con un conjunto de poses y actos sexuales explicitos (los enumera en la model card), sin detallar el volumen de imagenes ni el proceso de curacion.

El segundo adaptador se entreno para text-to-image y para image-to-image con una sola referencia; el propio autor advierte que la preservacion de identidad no es su punto fuerte y recomienda usar una hoja de personaje sobre fondo blanco como entrada. No se documenta el uso de RLHF, DPO ni tecnicas de destilacion, algo por otra parte poco habitual en LoRAs de difusion. Tampoco se especifican innovaciones tecnicas mas alla del ajuste fino de bajo rango convencional.

## Capacidades

- Generacion texto-a-imagen de contenido explicito para adultos con el adaptador `qwen21_nsfw_t2i_v2`.
- Edicion de imagen con una unica referencia mediante `qwen21_nsfw_edit_v1`, incluyendo cambios de pose y escena.
- Control de fuerza del LoRA: 0,8-1,0 para el adaptador T2I y 0,5-0,7 para el de edicion.
- Parametros de muestreo recomendados por el autor: 25+ pasos, CFG 3-6, sampler `er_sde` y scheduler `beta` para el T2I; semilla 0, CFG 4,0 y 35 pasos para las previsualizaciones del adaptador de edicion.
- El autor desaconseja el sampler Euler por resultados deficientes en el adaptador T2I.
- Combinacion con el modelo base Qwen-Image 2.1 dentro de pipelines diffusers.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision general ni audio: el alcance es exclusivamente generacion y edicion de imagenes.

## Casos de uso

- Generacion de imagenes para adultos en entornos controlados: el adaptador T2I permite producir contenido explicito con Qwen-Image 2.1 usando los parametros de muestreo recomendados (25+ pasos, CFG 3-6, `er_sde` + `beta`), adecuado para plataformas que ya operan con verificacion de edad y moderacion propia.
- Edicion de personajes existentes: con `qwen21_nsfw_edit_v1` y una hoja de personaje sobre fondo blanco se pueden generar variaciones de pose o escena manteniendo cierta coherencia de identidad, aunque el autor advierte que no es su punto fuerte.
- Prototipado de pipelines de difusion: el repositorio sirve como espejo verificable (con hashes SHA256 publicados) para integrar los adaptadores en flujos de trabajo con diffusers sin depender de Civitai.
- Investigacion sobre ajuste fino de bajo rango en modelos de difusion: los dos adaptadores permiten estudiar como un LoRA especializado altera el comportamiento del modelo base en tareas T2I e I2I.
- Pruebas de moderacion y filtrado: util para equipos que construyen clasificadores o filtros de contenido NSFW y necesitan generar muestras controladas con un modelo conocido.
- Reproducibilidad de resultados: los hashes SHA256 documentados permiten verificar la integridad de los pesos descargados en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, evaluaciones humanas) ni comparaciones con otros LoRAs.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; depende del modelo base Qwen-Image 2.1 y de la precision de carga. El repositorio ocupa 0,5 GB, lo que corresponde solo a los pesos de los dos adaptadores.
- GPU recomendadas: no disponibles en la informacion proporcionada; vendran determinadas por los requisitos del modelo base Qwen-Image 2.1.
- Compatibilidad con GPU de consumo: no confirmada; depende del modelo base y de la cuantizacion aplicada.
- Opciones de despliegue: diffusers (libreria declarada en el repositorio). No se documentan vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a modelos de difusion de imagen en este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros LoRAs NSFW para Qwen-Image 2.1 ni datos comparativos de rendimiento, por lo que no es posible establecer una comparacion rigurosa con alternativas.

## Limitaciones y advertencias

- Contenido para adultos: el repositorio esta marcado como `not-for-all-audiences` y los adaptadores generan material sexual explicito; su uso requiere verificacion de edad y cumplimiento normativo en la jurisdiccion correspondiente.
- Licencia "other": no se publica el texto de la licencia, por lo que no se puede confirmar si se permite el uso comercial. Hay que contactar con el autor o consultar las condiciones originales en Civitai antes de cualquier uso en produccion.
- El autor advierte que el adaptador de edicion no preserva bien la identidad del personaje y que debe usarse a peso medio (0,5-0,7), no como LoRA de calidad global.
- El sampler Euler produce resultados deficientes segun el autor, lo que limita las opciones de muestreo del adaptador T2I.
- Riesgo de sesgos y de representaciones estereotipadas inherente al dataset de entrenamiento, no documentado ni auditado.
- Posible alucinacion visual: como todo modelo de difusion, puede generar anatomias incorrectas o artefactos, especialmente en poses complejas.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validacion por parte de la comunidad ni de mantenimiento continuo.
- Es un espejo de terceros: la responsabilidad sobre el contenido y las condiciones de uso recae en los autores originales de Civitai.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cxrmoon/qwen21-nsfw-loras
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- LoRA T2I original en Civitai: https://civitai.com/models/2958918
- LoRA de edicion original en Civitai: https://civitai.com/models/3040903
