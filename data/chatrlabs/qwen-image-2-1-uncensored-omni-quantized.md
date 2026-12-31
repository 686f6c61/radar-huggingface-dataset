# chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized

## Resumen

Qwen-Image-2.1-Uncensored-Omni-Quantized es una familia de pesos cuantizados del modelo de difusión Qwen/Qwen-Image-2.1, publicada por ChatR Labs (chatrlabs). El repositorio no contiene un entrenamiento desde cero: distribuye únicamente el transformer cuantizado resultante de fusionar un adaptador LoRA de rango 128 ("Omni") sobre el modelo base con fuerza 1.0 y, a continuación, aplicar cuantización en varios formatos. El text encoder, el processor y el VAE no están incluidos y deben tomarse del repositorio base.

El objetivo es doble: generación texto-a-imagen y edición de imagen en un mismo transformer, con un adaptador que elimina los mecanismos de rechazo (uncensored) y que, según el autor, mejora la adherencia a palabras clave y la naturalidad de la anatomía en la versión Omni v0.2. La relevancia práctica está en que ofrece 13 builds cuantizados (GGUF desde BF16 hasta Q4_0, FP8, INT8 ConvRot, NVFP4 y variantes para Diffusers con torchao, NF4 y bitsandbytes) junto con LoRAs Turbo de 8 y 4 pasos que reducen el coste de inferencia frente a los 35 pasos con CFG 5.0.

El repo ocupa 187,0 GB y acumula 2.060.608 descargas y 2.689 likes en el momento de la consulta. La información disponible no detalla el número de parámetros del transformer, la arquitectura interna, la longitud de prompt ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para texto-a-imagen y edicion de imagen (detalle interno no disponible) |
| Parametros totales | no disponible (el recuento de parametros del repo esta sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (desde BF16 hasta Q4_0), FP8, INT8 ConvRot, NVFP4, y en Diffusers FP8 (torchao), NF4 e INT8 (bitsandbytes) |
| Idiomas soportados | no disponible |
| Licencia | other (qwen-research) |
| Formato de pesos | safetensors, GGUF |
| Modelo base | Qwen/Qwen-Image-2.1 |
| Relacion con el base | quantized (adaptador Omni rank 128 fusionado a fuerza 1.0 y cuantizado) |
| Libreria | diffusers |
| Pipeline | text-to-image |
| Tamano del repo | 187,0 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen-Image-2.1, un modelo de difusion para generacion de imagen, con un transformer que actua como denoiser y que recibe embeddings de texto procedentes de un text encoder independiente (no incluido en este repositorio). Sobre ese transformer se ha fusionado un adaptador LoRA de rango 128 denominado Omni, aplicado a fuerza 1.0, lo que produce un unico juego de pesos que cubre tanto texto-a-imagen como edicion de imagen. Los pesos fusionados se han cuantizado posteriormente en los formatos anteriormente indicados.

El autor publica resultados de evaluacion para los pasos de entrenamiento 32.000 y 90.000, y menciona la disponibilidad de LoRAs Turbo de 8 pasos y 4 pasos (CFG 1.0) que complementan los pesos base. No hay informacion sobre el numero de tokens de imagen, la composicion del dataset, si se emplearon tecnicas de RLHF, DPO o preferencia, ni sobre innovaciones tecnicas concretas mas alla de la fusion del adaptador y las variantes de cuantizacion. La licencia declarada por el modelo base es qwen-research, heredada por esta derivacion.

## Capacidades

- Generacion de imagenes a partir de descripciones textuales (text-to-image) en un unico transformer cuantizado.
- Edicion de imagenes usando el mismo conjunto de pesos, segun el autor.
- Version "uncensored": el adaptador omite el entrenamiento de rechazo del modelo base, lo que cambia el comportamiento ante determinadas peticiones.
- Compatibilidad con ComfyUI mediante workflows proporcionados (text-to-image BF16, edicion de imagen, Turbo de 8 pasos y una version de 35 pasos).
- Compatibilidad con Diffusers mediante cuantizacion FP8 con torchao, NF4 e INT8 con bitsandbytes.
- Inferencia acelerada con LoRAs Turbo: 8 pasos con CFG 1.0 (el autor indica aproximadamente 6-7x mas rapido que 35 pasos con CFG 5.0) y 4 pasos con CFG 1.0.
- Distribucion en varios formatos de peso (safetensors y GGUF), lo que facilita ejecucion en backend llama.cpp/ComfyUI para GGUF y en pipelines Diffusers para safetensors.
- No se indica soporte de tool calling, function calling, agentes, razonamiento multi-paso ni entrada de audio o video; al tratarse de un modelo de difusion, esas capacidades no aplican.

## Casos de uso

- Generacion de ilustraciones y conceptos en pipelines creativos: los pesos cuantizados en FP8 o INT8 permiten ejecutar el transformer en GPUs de gama alta sin mantener el coste de memoria del BF16, especialmente con los LoRAs Turbo de 8 pasos para iteracion rapida.
- Edicion de imagenes en produccion editorial: al combinar generacion y edicion en un mismo transformer, el mismo modelo puede retocar una imagen existente sin cambiar de pipeline ni de pesos.
- Prototipado en ComfyUI: los workflows incluidos permiten a disenadores y desarrolladores probar el modelo sin escribir codigo, usando los builds GGUF en caso de disponer de menos VRAM.
- Investigacion sobre robustez y seguridad de modelos de difusion: la variante "uncensored" permite estudiar el efecto de eliminar el rechazo a nivel de adaptador en un modelo base conocido, comparando con los pesos originales de Qwen-Image-2.1.
- Despliegue en entornos con presupuesto de memoria limitado: la disponibilidad de NF4 e INT8 con bitsandbytes y de GGUF hasta Q4_0 permite servir el modelo en GPUs consumer, a costa de la perdida de calidad asociada a la cuantizacion.
- Generacion de material visual a partir de descripciones controladas en investigacion de generacion de imagen: la adherencia a palabras clave se ha trabajado en Omni v0.2, lo que resulta util en estudios de fidelidad al prompt.
- Integracion en productos de creacion de contenido de terceros: el modelo se puede cargar con la libreria diffusers y sustituir los pesos del transformer en un pipeline existente de text-to-image.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona una evaluacion (General SFW, GEdit-Bench de edicion y una medida de identidad) y un leaderboard comparando una version de 8 pasos con otros modelos abiertos que hacen texto-a-imagen y edicion, pero los valores numericos no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa. El repositorio ocupa 187,0 GB en total, pero el autor advierte que el recuento de parametros del repo no esta verificado y no debe inferirse el tamano de los pesos ni la VRAM a partir de esa cifra. Los builds cuantizados individuales (GGUF Q4_0, FP8, INT8, NVFP4) tienen requisitos distintos y no se detallan.
- GPU recomendadas: no disponibles. Por el tipo de cuantizaciones (FP8, INT8, NVFP4) y por la mencion de ComfyUI, se espera compatibilidad con GPUs de datacenter y consumer modernas, pero la informacion no especifica modelos concretos.
- Cabe en GPU consumer: no confirmado en la informacion. Se recomienda consultar los tamanos de cada build en la carpeta correspondiente antes de planificar despliegues.
- Opciones de despliegue: ComfyUI (workflows incluidos para texto-a-imagen BF16, edicion, Turbo de 8 y 35 pasos), Diffusers con torchao (FP8) y bitsandbytes (NF4, INT8), y GGUF para los builds compatibles.
- Latencia y throughput: el autor indica que la inferencia con Turbo de 8 pasos, CFG 1.0 es aproximadamente 6-7x mas rapida que 35 pasos con CFG 5.0. No se publican valores absolutos de latencia ni de imagenes por segundo.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos cuantitativos de modelos comparables (parame tros, contexto, benchmarks o licencias de terceros) que permitan construir una tabla fiable. El autor referencia enlaces a su propio leaderboard de modelos abiertos que hacen texto-a-imagen y edicion de imagen y a Qwen/Qwen-Image-2.1 como base, pero no se incluyen los resultados. Cualquier comparacion detallada requeriria consultar esas fuentes.

## Limitaciones y advertencias

- Licencia qwen-research (licencia "other"): es una licencia de investigacion, no una licencia comercial permisiva; conviene revisar el archivo LICENSE del repositorio antes de cualquier uso en produccion o comercial.
- El repositorio contiene solo los pesos cuantizados del transformer: el text encoder, el processor y el VAE deben obtenerse del repositorio base Qwen/Qwen-Image-2.1, cuyas condiciones licencia tambien aplican.
- Se trata de una derivacion "uncensored": el adaptador elimina el comportamiento de rechazo del modelo base, por lo que la generacion puede producir contenidos que el modelo original bloquearia. En entornos de produccion esto exige moderacion adicional y criterios claros de uso.
- La cuantizacion (incluidos Q4_0 en GGUF, NF4 e INT8) introduce perdida de calidad frente al BF16, especialmente con los formatos mas agresivos.
- Los LoRAs Turbo de 4 y 8 pasos priorizan velocidad y pueden afectar a la fidelidad creativa frente al pipeline de 35 pasos con CFG 5.0.
- El recuento de parametros del repositorio esta sin verificar, por lo que no debe usarse para dimensionar requisitos de inferencia; hay que consultar los tamanos reales de cada build.
- No se dispone de informacion sobre sesgos, idiomas soportados ni sobre el conjunto de entrenamiento del adaptador LoRA, lo que dificulta evaluar sus efectos fuera de los casos que el autor ha probado.
- El tamaño total de 187,0 GB indica que los descargados individuales pueden ser grandes; planificar el almacenamiento antes de lanzar una descarga completa.
- No se ha verificado rendimiento en todos los backends; los resultados en ComfyUI, Diffusers y GGUF pueden diferir en velocidad y calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Carpeta Omni v0.2: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized/tree/main/omni_v0.2
- Repositorio companion (LoRA Omni v0.1): https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/tree/main/omni_v0.2
- Playground: https://thechatr.ai/playground
- Sitio de Chatr AI: https://thechatr.ai
- Codigo de evaluacion y estandar de benchmark: https://github.com/chatrlabs/omni-eval
- Metodologia de benchmark: https://github.com/chatrlabs/omni-eval/blob/main/STANDARD.md
- Leaderboard: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized/blob/main/LEADERBOARD.md
- Metodo de benchmark del autor: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized/blob/main/BENCHMARK_METHOD.md
- Turbo LoRA de 8 pasos: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/blob/main/chatrlabs-omni-turbo-8step-fp32.safetensors
- Turbo LoRA de 4 pasos: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized/blob/main/chatrlabs-omni-turbo-4step-fp32.safetensors
- Modelo companion LLM: https://huggingface.co/chatrlabs/Qwen4-35B-A3B-Uncensored-GGUF
- Segundo modelo companion LLM: https://huggingface.co/chatrlabs/Muse-Glimmer-1.5-30B-Uncensored-GGUF
