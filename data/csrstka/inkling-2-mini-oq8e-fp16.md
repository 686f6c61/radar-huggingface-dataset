# csrstka/Inkling-2-Mini-oQ8e-fp16

## Resumen

Inkling-2-Mini-oQ8e-fp16 es una version cuantizada del modelo Inkling-2-Mini, publicada por el usuario csrstka en Hugging Face. Se trata de un checkpoint de aproximadamente 26.400 millones de parametros (26,388B en el modelo de lenguaje, mas 0,318B en un modulo de vision), convertido a un formato de cuantizacion de precision mixta mediante la herramienta oQ (oMLX v0.8.3). El resultado es un checkpoint de 19,4 GB con un promedio efectivo de 5,810 bits por peso, disenado para su uso con la libreria MLX en hardware Apple Silicon.

El modelo combina varias estrategias de cuantizacion en un mismo checkpoint: la mayor parte de los pesos (76,3%) se almacena en NVFP4 con grupo de 16, una porcion menor en MXFP8 (15,3%) y Affine 8-bit (5,9%), y un residuo en BF16, FP16 y FP32. Esta distribucion mixta busca preservar la calidad en las capas mas sensibles mientras reduce el peso total del checkpoint. La etiqueta `inkling2_loop` sugiere una arquitectura con algun tipo de bucle o recurrencia, aunque la model card no proporciona detalles sobre la arquitectura original.

La relevancia de esta publicacion es practica: permite ejecutar un modelo de ~26B parametros en equipos con memoria unificada limitada (a partir de unos 19-20 GB) usando MLX, el framework de Apple para inferencia en chips M-series. No obstante, la informacion disponible es escasa: no se documentan datos de entrenamiento, licencia, idiomas ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la etiqueta `inkling2_loop` sugiere un transformer con bucle/recurrencia, sin confirmar) |
| Parametros totales | 26.388.646.400 (modelo de lenguaje); 26.707B incluyendo vision |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta: NVFP4 (grupo 16), MXFP8 (grupo 32), Affine 8-bit (grupo 64), BF16, FP16, FP32; promedio 5,810 bits/peso |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (formato MLX), cuantizacion oQ |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo original Inkling-2-Mini ni su proceso de entrenamiento. La unica informacion tecnica disponible se refiere al proceso de cuantizacion: se uso oQ (oMLX v0.8.3), una herramienta de cuantizacion de precision mixta. El checkpoint resultante asigna distintos formatos segun la sensibilidad de cada tensor: los pesos mas voluminosos (20,384B, el 76,3%) se comprimen a NVFP4 con grupo de 16, mientras que 4,077B se mantienen en MXFP8 y 1,572B en Affine 8-bit. Un pequeno residuo (0,672B en total) permanece en BF16, FP16 o FP32, probablemente correspondiente a capas de normalizacion, embeddings o modulos criticos para la estabilidad numerica.

El modulo de vision (0,318B parametros, 1,186 GiB de almacenamiento) se mantiene integramente en BF16, lo que indica que el modelo original es multimodal. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto: el modelo de lenguaje de 26,4B parametros permite generacion de texto general.
- Procesamiento de vision: incluye un modulo de vision de 0,318B parametros, lo que sugiere capacidades multimodales (entrada de imagenes), aunque no se detalla su alcance.
- Razonamiento multi-paso: no confirmado en la informacion disponible.
- Tool calling / function calling: no disponible.
- Capacidades de agente: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint de 19,4 GB cabe en equipos con memoria unificada de 24 GB o mas (por ejemplo, Mac con M2 Pro/Max o superior), permitiendo ejecutar un modelo de ~26B parametros en local con MLX.
- Prototipado de aplicaciones multimodales: el modulo de vision integrado permite experimentar con tareas de imagen a texto en un entorno local sin depender de APIs externas.
- Investigacion sobre cuantizacion: el checkpoint sirve como caso de estudio de precision mixta (NVFP4 + MXFP8 + Affine 8-bit) para evaluar el impacto de cada formato en la calidad de salida.
- Evaluacion comparativa de tecnicas de compresion: util para comparar oQ frente a otras herramientas (GGUF, AWQ, GPTQ) en terminos de tamano y fidelidad.
- Desarrollo de asistentes conversacionales offline: al ejecutarse en local, es adecuado para escenarios con requisitos de privacidad donde no se quiere enviar datos a la nube.
- Docencia y experimentacion: permite a estudiantes e investigadores probar un modelo de gran tamano en hardware de consumo Apple sin infraestructura de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~19,4 GB para cargar el checkpoint completo; se recomienda al menos 24 GB de memoria unificada para margen de trabajo.
- GPU recomendadas: exclusivamente Apple Silicon (M1/M2/M3/M4 en variantes Pro, Max o Ultra con 24 GB o mas), dado que el formato es MLX.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada suficiente; no es compatible con GPUs NVIDIA o AMD en su formato actual.
- Opciones de despliegue: MLX (libreria nativa), mlx-lm para generacion de texto; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin conversion previa.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Inkling-2-Mini-oQ8e-fp16 | 26,4B (+0,3B vision) | No disponible | MLX safetensors (5,81 bits/peso) | No disponible | Apple Silicon |
| Modelos de ~27B en GGUF Q4 | ~27B | Variable | GGUF | Variable | CPU/GPU (llama.cpp) |
| Modelos de ~24B en MLX 4-bit | ~24B | Variable | MLX | Variable | Apple Silicon |

No se dispone de informacion suficiente para establecer una comparativa rigurosa con modelos concretos de la misma categoria.

## Limitaciones y advertencias

- La model card no especifica la licencia, por lo que no se puede confirmar si el uso comercial esta permitido.
- No se documentan los idiomas soportados ni la composicion del entrenamiento, lo que impide evaluar sesgos.
- Al ser una cuantizacion de 5,81 bits/peso promedio, es esperable cierta degradacion de calidad respecto al modelo original en BF16, especialmente en tareas de razonamiento complejo o generacion de codigo.
- El uso de NVFP4 en la mayoria de los pesos puede afectar a la precision numerica en tareas sensibles.
- El checkpoint esta atado al ecosistema MLX y a hardware Apple Silicon; no es portable a otras plataformas sin reconversion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- El autor del checkpoint (csrstka) no es necesariamente el desarrollador original del modelo Inkling-2-Mini; conviene verificar la procedencia antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/csrstka/Inkling-2-Mini-oQ8e-fp16
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
