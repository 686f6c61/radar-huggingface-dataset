# DerTraurigeHund/qwen-image-2.1-explicit-stage1

## Resumen

DerTraurigeHund/qwen-image-2.1-explicit-stage1 es un ajuste fino completo (full rank finetune) del modelo de generacion de imagenes Qwen/Qwen-Image-2.1, publicado por el usuario DerTraurigeHund el 23 de diciembre de 2026. El modelo resuelve la generacion de imagenes en dominios de contenido explicito y arte antropomorfo, un nicho que los modelos base suelen restringir o rechazar. Su proposito principal es disponer de un pipeline text-to-image e image-to-image afinado sobre un corpus especifico de 40.287 imagenes (e621-explicit-wave1) sin censura incorporada.

Tecnicamente es un modelo de difusion con prediccion por flow matching, disenado para ejecutarse con la libreria diffusers bajo el pipeline QwenImage. Los pesos ocupan 7.121.425.920 parametros y el repositorio completo pesa 57,0 GB, lo que indica pesos en BF16 de precision completa. Solo se entreno el modulo de difusion (500 pasos); el text encoder no fue entrenado y debe reutilizarse del modelo base.

Es relevante porque ejemplifica el ecosistema de ajustes comunitarios sobre modelos de difusion de gran escala, entrenados con herramientas como simpletuner y con datos de dominios muy especializados. La licencia "other" y la etiqueta not-for-all-audiences restringen su uso a contextos adultos y exigen revisar los terminos exactos del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (pipeline QwenImage) con prediccion por flow matching |
| Parametros totales | 7.121.425.920 (pesos completos segun metadatos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | No disponible (prompts en ingles en los ejemplos de la model card) |
| Licencia | other (etiqueta not-for-all-audiences) |
| Formato de pesos | safetensors (compatible con diffusers) |

## Arquitectura y entrenamiento

La arquitectura corresponde al pipeline QwenImage-2.1: un modelo de difusion que predice mediante flow matching, con scheduler FlowMatchEulerDiscreteScheduler. Este ajuste concreto es un full rank finetune, es decir, no emplea LoRA ni adaptadores de bajo rango, sino que actualiza los pesos completos del modulo de difusion. El text encoder queda congelado y se reutiliza del modelo base Qwen/Qwen-Image-2.1.

El entrenamiento se realizo con simpletuner durante 500 pasos, con tasa de aprendizaje de 1e-5 y schedule constant_with_warmup (200 pasos de warmup), grad norm maximo de 1.0, batch efectivo de 64 (micro-batch 4, acumulacion de gradientes 16), una sola GPU, gradient checkpointing activado, optimizador adamw_bf16 con precision pura BF16 y dropout de caption del 10 %. El dataset principal, e621-explicit-wave1, contiene 40.287 imagenes a una resolucion de 0,262144 megapixeles distribuidas en 30 aspect buckets sin recorte. Se anaden tres datasets de regularizacion (reg-qwen21-512x512, reg-qwen21-384x672 y reg-qwen21-672x384) con 512 imagenes cada uno.

Durante el entrenamiento no se uso prompt de validacion. Los ajustes de validacion reportados son CFG 1.0, CFG rescale 0.0, 40 pasos, scheduler FlowMatchEulerDiscreteScheduler, semilla 42 y resoluciones 512x512 y 1024x1024.

## Capacidades

- Generacion de imagenes text-to-image con prompts descriptivos y negative prompts.
- Transformacion image-to-image (el tag image-to-image figura en los metadatos).
- Estilos especializados: ilustracion anime, arte digital, pintura fantastica, fotografia documental y personajes antropomorfos.
- Generacion de contenido adulto explicito sin filtros incorporados (etiqueta not-for-all-audiences).
- Control fino mediante negative prompts (los ejemplos usan 'blurry, cropped, ugly').
- Mayor fidelidad a prompts largos y detallados con atributos de personaje, iluminacion y composicion.
- No soporta texto generativo, tool calling ni capacidades de vision o audio al tratarse de un modelo de difusion.

## Casos de uso

- Ilustracion de personajes antropomorfos para proyectos narrativos: el tag image-to-image y el corpus de e621 permiten generar y refinar personajes furry/protogen en estilos anime y sci-fi, util en webcomics, juegos indie o encargos de arte.
- Generacion de arte explicito para editoriales y creadores adultos: la licencia "other" y la etiqueta not-for-all-audiences orientan el uso a plataformas con verificacion de edad, redes de generacion de contenido para publicaciones especializadas (novelas graficas, visual novels).
- Estilizacion de imagenes existentes: por su soporte image-to-image, se puede usar para redibujar bocetos o fotografias hacia un estilo anime o pictorico coherente con un proyecto visual.
- Prototipado rapido de concept art: con resoluciones 512x512 y 1024x1024 y flow matching, es adecuado para iterar conceptualizaciones de escenarios y personajes antes de pasar a produccion artistica manual.
- Automatizacion de pipelines de generacion masiva en entornos self-hosted: cargando el modelo con diffusers en BF16 en GPU de datacenter, se pueden orquestar lotes con prompts y negative prompts fijos.
- Investigacion sobre ajustes finos de diffusion models: el repositorio documenta en detalle el proceso de entrenamiento con simpletuner, los datasets de regularizacion y los hiperparametros, sirviendo como referencia para replicar finetunes sobre Qwen-Image-2.1 en otros dominios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra oficial; con 7.121 millones de parametros en BF16 los pesos ocupan aproximadamente 14,2 GB, por lo que se espera inferencia viable en GPUs consumer de gama alta con 16-24 GB al reutilizar el text encoder del modelo base.
- El repositorio completo ocupa 57,0 GB, lo que sugiere que incluye pesos en varias precisiones; debe extraerse solo la precision necesaria para ahorrar disco.
- GPU recomendadas: no confirmadas en la model card; el entrenamiento se realizo en una sola GPU con batch efectivo de 64 mediante gradient checkpointing, lo que indica que el autor uso equipamiento con VRAM elevada, aunque no especifica el modelo exacto.
- Cabe en GPU consumer: probable en RTX 4090 (24 GB) o RTX 3090 (24 GB) cargando directamente en BF16; con precision FP16 reduciendo requisitos, podria entrar en 16 GB.
- Opciones de despliegue: diffusers (metodo documentado), con ConversionPipeline a bf16; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a modelos de difusion de esta arquitectura).
- Latencia y throughput: no disponibles. Los ajustes de validacion son 40 pasos con FlowMatchEulerDiscreteScheduler y CFG 1.0, lo que sugiere tiempos de generacion significativos por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DerTraurigeHund/qwen-image-2.1-explicit-stage1 | 7.121.425.920 | No disponible (validacion en 512x512 y 1024x1024) | Sin benchmarks publicados | other | Hugging Face (0 descargas) |
| Qwen/Qwen-Image-2.1 (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Otros finetunes comunitarios de Qwen-Image | No disponible | No disponible | No disponible | Variable | Hugging Face |

Nota: no se dispone de datos comparativos detallados de modelos equivalentes en la informacion proporcionada; la comparacion se limita al modelo base declarado en los metadatos.

## Limitaciones y advertencias

- Contenido adulto explicito: la etiqueta not-for-all-audiences indica que las salidas pueden incluir material sexualmente explicito; no es apto para uso general ni para productos accesibles a menores.
- Licencia "other": no se detallan los terminos exactos; es imprescindible revisar la licencia del modelo base Qwen/Qwen-Image-2.1 y las condiciones del autor antes de cualquier uso comercial.
- Modelo base restringido: las restricciones de licencia del modelo original (Qwen-Image-2.1) pueden trasladarse a este finetune.
- Sesgos del dataset: entrenado sobre e621-explicit-wave1, un corpus especializado en arte antropomorfo y contenido explicito; las salidas en dominios generales pueden degradarse respecto al modelo base.
- Riesgo de alucinacion: como modelo de difusion, puede generar anatomias incorrectas, texto ilegible en imagenes y detalles incoherentes en composiciones complejas, especialmente en prompts fuera del dominio de entrenamiento.
- Resolucion de entrenamiento: 0,262144 megapixeles (512x512) con 30 aspect buckets; generaciones de mayor resolucion no fueron validadas en entrenamiento.
- Sin text encoder entrenado: el modelo depende obligatoriamente del text encoder de Qwen/Qwen-Image-2.1; su ausencia impide la inferencia completa.
- Entrenamiento corto: solo 500 pasos, sin validacion durante el proceso; no se garantiza convergencia optima ni capacidad de generalizacion.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni validacion independiente del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DerTraurigeHund/qwen-image-2.1-explicit-stage1
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Libreria diffusers: no se proporciona enlace especifico en la informacion disponible
- simpletuner: no se proporciona enlace especifico en la informacion disponible
