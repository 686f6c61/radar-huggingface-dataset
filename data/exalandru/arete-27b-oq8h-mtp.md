# exalandru/Arete-27B-oQ8h-mtp

## Resumen

Arete-27B-oQ8h-mtp es una cuantización mixta del modelo NousResearch/Arete-27B, publicada por el usuario exalandru mediante la herramienta oQ (oMLX v0.8.4). El resultado es un checkpoint en formato MLX pensado para ejecución en Apple Silicon, con un promedio efectivo de 23,628 bits por peso y un tamaño en disco de 29,3 GB. El modelo conserva el cabezal MTP (multi-token prediction) restaurado desde Qwen 3.8 27B, lo que permite decodificación especulativa nativa en el ecosistema MLX.

La relevancia de esta ficha es doble. Por un lado, documenta un caso real de cuantización mixta de precisión: solo el 29,4 % de los pesos lógicos se almacenan en 8 bits afín con grupo de 64, mientras que el 61,5 % permanece en U32 y un 9,1 % en BF16. Por otro, evidencia una discrepancia importante entre el nombre comercial del repositorio ("27B") y el recuento real de parámetros en safetensors (9.902.379.760), dato que cualquier evaluador debe tener en cuenta antes de planificar el despliegue.

La información disponible es limitada: no hay model card del modelo base, no se publican idiomas, pipeline ni resultados de benchmarks. Todo lo que sigue se limita a lo verificable en los metadatos y en la model card del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cabezal MTP (multi-token prediction); familia Qwen 3.5 segun tags |
| Parametros totales | 9.902.379.760 (9,902B) segun safetensors |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 8-bit grupo 64 (2,915B pesos), BF16 (0,900B), U32 (6,088B); promedio 23,628 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |
| Tamano del repositorio | 29,3 GB (27,239 GiB de pesos) |
| Modelo base | NousResearch/Arete-27B |
| Herramienta de cuantizacion | oQ / oMLX v0.8.4 |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion, no un entrenamiento nuevo. La model card indica que se aplico cuantizacion mixta de precision con oQ (oMLX v0.8.4) sobre NousResearch/Arete-27B, y que el cabezal MTP se restauro desde Qwen 3.8 27B. Los tags del repositorio incluyen `qwen3_5`, lo que sugiere que la arquitectura subyacente pertenece a la familia Qwen 3.5, aunque no se detalla la configuracion de capas, atencion ni dimensiones ocultas.

El desglose de almacenamiento es el dato tecnico mas relevante. El modelo de lenguaje concentra 9,017B pesos logicos en 27,825 GB (25,914 GiB); la torre de vision aporta 0,461B en 0,921 GB (0,858 GiB); y el cabezal MTP suma 0,425B en 0,500 GB (0,466 GiB). La distribucion por formato muestra que la mayor parte del almacenamiento (22,678 GiB) corresponde a tensores U32 a 32 bits por peso, lo que explica que el checkpoint pese mas que una cuantizacion de 8 bits convencional. No se documentan tokens de entrenamiento, composicion del dataset ni fases de RLHF o DPO, ni para el modelo base ni para la cuantizacion.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base NousResearch/Arete-27B, sin detalle publicado en la informacion disponible.
- Vision: el checkpoint incluye una torre de vision de 0,461B parametros, por lo que se infiere soporte de entrada de imagenes, aunque la model card no describe la interfaz.
- Decodificacion especulativa: el cabezal MTP restaurado desde Qwen 3.8 27B habilita prediccion multi-token, orientada a acelerar la generacion en MLX.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el repositorio no declara idiomas.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y la cuantizacion mixta permiten ejecutar el modelo en Macs con memoria unificada amplia (a partir de 32 GB), usando la libreria mlx y el runtime oMLX. Es el caso de uso principal del checkpoint.
- Aceleracion de generacion con MTP: el cabezal de prediccion multi-token permite implementar decodificacion especulativa en pipelines MLX, reduciendo el numero de pasos autorregresivos en tareas de generacion larga.
- Prototipado de asistentes multimodales: la presencia de torre de vision permite experimentar con entrada de imagenes en local antes de comprometer infraestructura GPU, siempre que se valide el comportamiento real del modelo base.
- Evaluacion de tecnicas de cuantizacion: el desglose por formatos (8-bit afín, BF16, U32) sirve como referencia para comparar calidad frente a cuantizaciones uniformes de 4 u 8 bits en el mismo modelo base.
- Investigacion sobre decodificacion especulativa: al conservar el cabezal MTP, el checkpoint es util para medir la tasa de aceptacion de tokens especulados en distintos dominios sin reentrenar el modelo.
- Despliegue de bajo volumen en estaciones de trabajo macOS: para equipos que ya trabajan en el ecosistema Apple y necesitan un modelo de ~10B parametros con vision y licencia Apache 2.0, sin depender de CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 29,3 GB de pesos en disco; en memoria unificada se requiere al menos ese tamano mas overhead de runtime, por lo que se recomienda un minimo de 32 GB y, para contexto largo, 48-64 GB.
- GPU recomendadas: Apple Silicon con memoria unificada (series M2 Pro/Max/Ultra, M3 Pro/Max/Ultra, M4 Pro/Max). El formato MLX no esta pensado para CUDA.
- GPU consumer: cabe en Macs con 32 GB o mas de memoria unificada; no es desplegable en GPUs NVIDIA consumer mediante MLX.
- Opciones de despliegue: libreria mlx y runtime oMLX (oQ); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en el repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Arete-27B-oQ8h-mtp | 9,902B | no disponible | MLX safetensors, cuantizacion mixta | Apache 2.0 | Cabezal MTP y vision incluidos |
| NousResearch/Arete-27B | no disponible | no disponible | no disponible | no disponible | Modelo base sin cuantizar |
| Qwen 3.8 27B | no disponible | no disponible | no disponible | no disponible | Origen del cabezal MTP restaurado |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Discrepancia de nomenclatura: el nombre indica "27B" pero el recuento real de safetensors es de 9,902B parametros logicos; conviene verificar el modelo base antes de asumir capacidades.
- Cuantizacion no uniforme: el 61,5 % de los pesos logicos se almacenan en U32 (32 bits), lo que eleva el peso del checkpoint a 29,3 GB y reduce la ventaja de memoria frente a una cuantizacion de 8 bits homogenea.
- Sesgos: no documentados; al no publicarse la composicion del dataset del modelo base, no es posible evaluar sesgos conocidos.
- Alucinacion: riesgo no cuantificado; no hay benchmarks ni evaluaciones publicadas en el repositorio.
- Idioma: no se declaran idiomas soportados, por lo que el rendimiento en castellano no esta verificado.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base NousResearch/Arete-27B y del origen del cabezal MTP (Qwen 3.8 27B) antes de produccion.
- Ecosistema restringido: el checkpoint es exclusivo de MLX; no hay pesos GGUF ni safetensors estandar para CUDA.
- Madurez: repositorio con 63 descargas, 0 likes y creado y actualizado el mismo dia, sin historial de validacion por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exalandru/Arete-27B-oQ8h-mtp
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
