# ElohimElElyon/Qwen4-35B-A3B-FP4-QAD-GGUF

## Resumen

Qwen4-35B-A3B-FP4-QAD-GGUF es una conversion directa a GGUF del modelo nvidia/Qwen4-35B-A3B-FP4-Local, un modelo multimodal de tipo MoE (mezcla de expertos) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos, segun la nomenclatura A3B. El modelo original procede del linaje Qwen4 y ha sido entrenado con QAD (quantization-aware distillation), e incluye de forma nativa una cabeza MTP (multi-token prediction) y un codificador de vision para tareas image-text-to-text.

El trabajo lo publica el usuario ElohimElElyon y su valor practico es que preserva los pesos cuantizados en NVFP4 de NVIDIA (expertos MoE con group size 16) y la tabla PLE n-gram en NVFP4 sin recuantizacion, almacenando las capas densas MXFP8 y residuales en Q8_0 para mantener compatibilidad con el formato estandar GGUF. El repositorio pesa 67,4 GB y los metadatos del Hub reportan 56.376.752.769 parametros totales.

Es relevante porque permite ejecutar un modelo multimodal MoE de gran tamano con su cabecera de prediccion multi-token intacta sobre herramientas como llama.cpp, y ademas el autor ofrece el motor el-diablo, afinado para GPU antiguas como NVIDIA Tesla P100 y Quadro GP100 mediante ejecucion half2. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con cabeza MTP y tabla PLE n-gram nativa; cuantizacion NVFP4/MXFP8/Q8_0 |
| Parametros totales | 56.376.752.769 (metadatos del Hub); 35B segun la nomenclatura A3B del nombre |
| Parametros activos | ~3B (según la denominacion A3B; no detallado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (gs=16) en expertos MoE y PLE n-gram; Q8_0 en capas densas/MTP/residuales; BF16 en el codificador de vision (mmproj) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards principales + mmproj BF16) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE multimodal dentro de la familia Qwen4. Los pesos originales han sido entrenados con QAD (quantization-aware distillation) por NVIDIA, lo que permite cuantizaciones nativas NVFP4 (formato de punto flotante de 4 bits) aplicadas a los expertos MoE con group size 16 y a la tabla PLE n-gram, sin recuantizacion posterior. Esta conversion concretamente conserva esos tensores en NVFP4 tal cual y almacena las capas densas MXFP8 y residuales en Q8_0 para que el fichero sea consumible por llama.cpp.

Se mantiene la cabeza MTP nativa (multi-token prediction), util para decodificacion especulativa, y se incluye por separado el codificador de vision en BF16 (mmproj de 903 MB) que habilita el pipeline image-text-to-text. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento en formato multimodal image-text-to-text.
- Comprension de imagenes y texto combinados mediante el encoder de vision BF16 separado (mmproj).
- Razonamiento multi-paso y encadenamiento de prompts, con soporte para la cabeza MTP para prediccion multi-token.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de codigo y matematicas: no disponibles explicitamente en la model card.
- Capacidades multilingues: no disponibles; los idiomas soportados no estan documentados.
- Ejecucion en llama.cpp y en el motor el-diablo del autor, este ultimo optimizado para GPU NVIDIA Tesla P100 y Quadro GP100 con half2.

## Casos de uso

- Inferencia local en GPU antiguas tipo Tesla P100 o Quadro GP100: el autor proporciona el motor el-diablo especificamente afinado para la ejecucion half2 sobre estas tarjetas, aprovechando los pesos NVFP4 nativos y los Q8_0 en capas densas.
- Procesamiento de imagenes y texto en pipelines de accesibilidad o catalogacion: el codificador de vision BF16 junto con el modelo de lenguaje permite generar descripciones, resumenes o etiquetas de imagenes en una unica pasada image-text-to-text.
- Integracion en llama.cpp como servidor GGUF: los dos shards principales (18,6 GB + 14,6 GB) y el mmproj se cargan en llama.cpp estandar, habilitando endpoints compatibles (tag endpoints_compatible) para pruebas conversacionales.
- Experimentacion en investigacion sobre tecnicas NVFP4/QAD: al conservar sin recuantizar los expertos NVFP4 y la tabla PLE n-gram, sirve para medir calidad y comportamiento de esos formatos en un MoE multimodal real.
- Decodificacion especulativa con la cabeza MTP: al preservarse la MTP nativa, es posible emplear estrategias de prediccion multi-token para acelerar la generacion, aunque el benchmark concreto no se reporta.
- Pruebas de cuantizacion comparativa: el modelo permite comparar la salida del GGUF NVFP4+Q8_0 frente al modelo base nvidia/Qwen4-35B-A3B-FP4-Local en tareas de vision y texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo principal ocupa 18,6 GB + 14,6 GB = 33,2 GB en disco, mas 0,9 GB del mmproj BF16; con la carga en memoria el requisito minimo ronda los 34-36 GB de VRAM si se ejecuta todo en GPU, y algo mas si se añaden buffers/KV cache.
- GPU recomendadas: NVIDIA Tesla P100 (16 GB, ejecucion half2 con el-diablo del autor), Quadro GP100, y tarjetas con 40 GB o mas como A100/H100 para cargar los dos shards completos.
- Cabe en consumer GPU de 24 GB solo si se tira de offload a RAM o de una cuantizacion adicional no incluida en el repo; con los shards tal cual es necesario repartir entre GPU y host.
- Opciones de despliegue: llama.cpp (soportado oficialmente) y el motor el-diablo del autor (https://github.com/ElohimElElyon/el-diablo); vLLM, Ollama y TGI no constan como soportados en la informacion disponible.
- Latencia y throughput estimados: no disponibles; dependen fuertemente del backend (llama.cpp frente a el-diablo), del hardware y del reparto GPU/CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Activacion | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| ElohimElElyon/Qwen4-35B-A3B-FP4-QAD-GGUF | 56,38B en metadatos (nombre ~35B) | ~3B (segun A3B) | no disponible | Apache 2.0 | GGUF (NVFP4 + Q8_0 + mmproj BF16) | Hugging Face, 0 descargas al momento de la ficha |
| nvidia/Qwen4-35B-A3B-FP4-Local | modelo base del que procede | no disponible en la ficha | no disponible | no disponible en la ficha | no disponible en la ficha | Hugging Face (modelo base referenciado) |
| Otros modelos MoE de ~30-70B con contexto multimodal | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la informacion proporcionada, por lo que no se puede hacer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos en la model card; hereda los sesgos del modelo base nvidia/Qwen4-35B-A3B-FP4-Local y del linaje Qwen4.
- Riesgo de alucinacion: propio de modelos de generacion multimodal; no hay evaluaciones publicadas que lo cuantifiquen.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; los idiomas soportados tampoco.
- Restricciones de licencia: Apache 2.0 con las salvaguardas habituales del modelo base; conviene revisar las condiciones de NVIDIA sobre el modelo original antes de uso comercial.
- La conversion mantiene formatos NVFP4 nativos, por lo que el rendimiento real depende de que el backend soporte NVFP4; en llama.cpp las capas densas se convierten a Q8_0 y los expertos NVFP4 quedan preservados, lo que puede limitar la velocidad comparada con un backend nativo de NVIDIA.
- Sin descargas ni likes al momento de la ficha (0 descargas, 0 likes), por lo que no existe validacion comunitaria publicada.
- No se proporcionan benchmarks, tamaño de contexto ni detalles de entrenamiento en la model card; cualquier integracion en produccion deberia validarse con tests propios.
- Los parametros reportados presentan ambiguedad: el Hub indica 56.376.752.769 parametros totales mientras el nombre del modelo dice 35B-A3B; conviene confirmar la cifra real antes de dimensionar hardware.

## Enlaces

- Hugging Face: https://huggingface.co/ElohimElElyon/Qwen4-35B-A3B-FP4-QAD-GGUF
- Modelo base: https://huggingface.co/nvidia/Qwen4-35B-A3B-FP4-Local
- Motor el-diablo del autor: https://github.com/ElohimElElyon/el-diablo
