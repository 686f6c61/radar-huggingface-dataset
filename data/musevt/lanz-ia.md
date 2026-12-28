# musevt/lanz-ia

## Resumen

Lanz IA es un par de adaptadores LoRA para el modelo de generacion de video imagen-a-video Wan-AI/Wan.2.2-I2V-A14B, publicado por el usuario musevt en Hugging Face. Su objetivo es inyectar en Wan 2.2 un estilo visual concreto y un personaje de lucha anime, activado mediante la palabra clave `vitorfight` en el prompt. No es un modelo independiente: es un conjunto de pesos LoRA que se cargan sobre el modelo base para modificar su comportamiento generativo.

La relevancia tecnica reside en que Wan 2.2 I2V-A14B emplea una arquitectura de dos expertos (high-noise y low-noise) y, por tanto, el LoRA se distribuye en dos ficheros separados que deben aplicarse cada uno a su expert correspondiente. El repositorio ocupa 0,9 GB y esta publicado bajo licencia Apache 2.0. Las descargas registradas son 113 y no tiene likes en la fecha de consulta.

La informacion disponible es limitada: no se publican datos de benchmarks, idiomas soportados ni especificaciones detalladas del entrenamiento mas alla del numero de pasos y la perdida final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Wan-AI/Wan.2.2-I2V-A14B (modelo base de difusion image-to-video con arquitectura de dos expertos high-noise/low-noise) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`lanz-ia-high-v2.safetensors` y `lanz-ia-low.safetensors`) |

## Arquitectura y entrenamiento

Lanz IA es un adaptador LoRA (Low-Rank Adaptation) pensado para el modelo base Wan 2.2 I2V-A14B. Dicho modelo base estructura la generacion en dos expertos: uno de ruido alto (high-noise) y otro de ruido bajo (low-noise). El autor ha entrenado y distribuido dos ficheros separados, uno por expert, que deben cargarse de forma conjunta con un multiplicador de 1.0 en ambos casos.

Los datos de entrenamiento disponibles en la model card son escasos: el expert high-noise (`lanz-ia-high-v2.safetensors`) se ha entrenado con 70 clips de video, 600 pasos y una perdida final de 0,394, como continuacion de una version HIGH anterior. El expert low-noise (`lanz-ia-low.safetensors`) se ha entrenado con 24 imagenes, 600 pasos y una perdida final de 0,000495. No se detalla el dataset, la composicion de los clips, ni si hubo etapas de RLHF o DPO (no aplicables en este tipo de adaptadores de difusion). El trigger es `vitorfight`.

## Capacidades

- Generacion de video a partir de imagen (image-to-video) heredada del modelo base Wan 2.2 I2V-A14B.
- Aplicacion de un estilo visual anime y de un personaje concreto de lucha mediante el trigger `vitorfight`.
- Integracion con herramientas de inferencia que soportan LoRA sobre Wan 2.2: ComfyUI, musubi-tuner y Spaces con slots High/Low.
- Soporte de carga diferenciada por expert (high-noise y low-noise).
- Tool calling: no disponible en la informacion.
- Capacidades agenticas o multi-step reasoning: no aplicables a un modelo de difusion.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: ninguna adicional documentada mas alla del estilo y personaje aprendidos.

## Casos de uso

- Animacion de escenas de lucha anime: a partir de una imagen de un personaje, el par de LoRA se aplica sobre Wan 2.2 para generar clips coherentes con el estilo y el personaje entrenados, usando `vitorfight` en el prompt.
- Prototipado de cortometrajes o teasers: el LoRA permite mantener consistencia visual entre planos, lo que resulta util para previsualizaciones de proyectos de animacion antes de produccion.
- Generacion de contenido para redes sociales: clips cortos de combate anime derivados de una imagen base, con la estetica fijada por el adaptador.
- Iteracion creativa en ComfyUI: usando `LoraLoaderModelOnly` en los expert high-noise y low-noise con fuerza 1.0, el flujo permite mezclar y ajustar el estilo del LoRA junto con otros nodos del grafo.
- Experimentacion en investigacion de adaptacion de modelos de difusion: el par sirve como caso de estudio de LoRA dual sobre arquitecturas de dos expertos.
- Integracion en Spaces de Wan 2.2 con LoRA personalizado: apuntando los slots High y Low a los dos ficheros del repositorio para que la inferencia reproduzca el comportamiento del entrenamiento.
- Uso con musubi-tuner para fine-tuning o inferencia por lotes, pasando `--lora_weight` y `--lora_weight_high_noise` con multiplicadores 1.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explicita; depende del modelo base Wan 2.2 I2V-A14B, que no se detalla en la informacion proporcionada.
- GPU recomendadas: no disponibles en la informacion.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (nodos `LoraLoaderModelOnly` para each expert con fuerza 1.0), musubi-tuner (flags `--lora_weight` y `--lora_weight_high_noise`) y Spaces de Wan 2.2 con slots High/Low personalizados.
- Latencia y throughput: no disponibles.
- Nota: el widget de Inference Providers de la pagina de Hugging Face no carga el par high/low, por lo que no sirve para evaluar el modelo tal y como fue entrenado.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Licencia | Disponibilidad |
|---|---|---|---|---|
| Lanz IA (este) | LoRA dual high/low | Wan 2.2 I2V-A14B | Apache 2.0 | Hugging Face, descargas 113 |
| LoRAs de estilo para Wan 2.2 I2V-A14B (comunidad) | LoRA | Wan 2.2 I2V-A14B | Variable | no disponible (no se han proporcionado datos concretos) |
| Adaptadores LoRA para otros modelos I2V (por ejemplo, sobre Wan 2.1) | LoRA | Wan 2.1 u otros | Variable | no disponible |

No dispongo de datos concretos de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a la categoria y a la licencia.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargar el modelo base Wan-AI/Wan.2.2-I2V-A14B y aplicar los dos ficheros LoRA a sus expert correspondientes; usar solo uno no reproduce el comportamiento entrenado.
- El widget de Inference Providers de la pagina de Hugging Face es un mapeo generico que no carga el par high/low, por lo que puede dar resultados incorrectos o no funcionales.
- La informacion de entrenamiento es escasa (70 clips y 24 imagenes, 600 pasos), lo que limita la generalizacion del estilo y del personaje fuera de las condiciones de entrenamiento.
- La perdida final del expert high-noise es 0,394, notablemente mayor que la del low-noise (0,000495), lo que puede traducirse en una calidad desigual entre ambos expertos.
- Riesgo de sobreajuste al personaje y al estilo concreto (`vitorfight`); el prompt sin el trigger probablemente no produzca el efecto deseado.
- No se documentan sesgos conocidos ni riesgo de alucinacion, pero son riesgos generales de los modelos de difusion no evaluados.
- Licencia Apache 2.0, permisiva para uso comercial, pero sujeta a las condiciones del modelo base Wan 2.2 I2V-A14B, que deben verificarse por separado.
- No se especifican idiomas soportados ni parametros del modelo base, lo que impide dimensionar requisitos de hardware con precision.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/musevt/lanz-ia
- Modelo base: https://huggingface.co/Wan-AI/Wan.2.2-I2V-A14B
- Ficheros de pesos: `musevt/lanz-ia/lanz-ia-high-v2.safetensors` y `musevt/lanz-ia/lanz-ia-low.safetensors`
- No se proporcionan otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
