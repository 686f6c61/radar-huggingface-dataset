# MLXBits/Qwen4-35B-A3B-Uncensored-oQ2.5e-mlx

## Resumen

Qwen4-35B-A3B-Uncensored-oQ2.5e-mlx es una cuantizacion de 2 bits (con expertos enrutados a 2,6 bits por peso) del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, publicada por MLXBits para su ejecucion en Apple Silicon mediante la libreria MLX y el cuantizador oMLX. El modelo base es un Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con capacidades de vision-lenguaje, al que se le han eliminado los rechazos mediante ablacion direccional (abliterated). Esta version reduce el peso de 113,7 GB en BF16 a 27,8 GB, manteniendo el codificador de vision y la cabeza MTP.

La relevancia de esta publicacion radica en que permite ejecutar un modelo MoE de gran tamano (56.823.261.843 parametros totales segun safetensors) en equipos Apple Silicon de gama alta, e incluso en un Mac mini de 24 GB con las tecnicas de offload a SSD que ofrece oMLX. La cuantizacion oQ2.5e es la mas agresiva de la familia de builds publicada por el autor, y el propio autor advierte que es la que mas se aleja del modelo BF16 original.

El modelo es de tipo image-text-to-text, con soporte para conversacion multi-turno, y esta etiquetado como uncensored y abliterated, lo que implica que responde a peticiones que el modelo original rechazaria. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con vision encoder y cabeza MTP |
| Parametros totales | 56.823.261.843 |
| Parametros activos | 35B (A3B, segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ2.5e (2 bits en expertos enrutados, 2,6 bits por peso efectivos; grupo de 64; down projection a 3 bits en 16 de 40 capas) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas y 256 expertos enrutados por capa, segun se desprende de la composicion del build (40 layers x 256 expertos enrutados). Incluye ademas expertos compartidos, routers, normas y un codificador de vision en BF16 sin cuantizar, asi como una cabeza MTP (multi-token prediction) que permite activar decodificacion especulativa Lightning MTP en oMLX. La cuantizacion se realizo con oMLX 0.8.5 en modo oQe (importance-matrix), calibrando capa a capa sobre los pesos BF16 originales, sin sustitutos de menor precision.

El proceso de cuantizacion recogio una matriz de importancia a partir de 1.024 secuencias de 512 tokens, aplicada a 744 tensores. Tres tensores (lm_head, input_mix_weight_down, input_mix_weight_up) no tenian datos de importancia y se redondearon con el metodo oQ estandar. Doce de 31.488 slots de experto no vieron tokens de calibracion y carecen de datos de importancia. El paso de refinamiento de error de salida se aplico a 722 tensores y redujo su error ponderado de salida un 9,5% adicional respecto a las capas BF16. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento con modo thinking (la model card distingue ajustes de muestreo con thinking on y off, y menciona etiquetas think).
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al codificador de vision incluido en BF16.
- Decodificacion especulativa mediante la cabeza MTP (Lightning MTP en oMLX).
- Respuestas sin rechazos a peticiones que el modelo original rechazaria, por ablacion direccional.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo cabe en memoria en un MacBook Pro de 64 GB (pico de 27,5 GB con prompt de 4K) y permite ejecutar un MoE de 56.800 millones de parametros sin GPU dedicada, usando MLX y oMLX.
- Despliegue en equipos de 24 GB: con MoE Expert Offload y SSD N-gram Offload activados, el build funciona en un Mac mini M4 Pro de 24 GB con un pico de 12,5 GB y 26-38 t/s por peticion, adecuado para prototipado y uso personal.
- Procesamiento de imagenes y texto: al conservar el codificador de vision, puede emplearse en tareas de descripcion de imagenes, respuesta a preguntas visuales y analisis de documentos escaneados en flujos conversacionales.
- Generacion de texto sin restricciones de contenido: para investigacion sobre alineacion, estudios de seguridad y evaluacion de modelos abliterated, donde se necesita comparar el comportamiento con y sin rechazos.
- Evaluacion de cuantizacion extrema: util como referencia para medir la degradacion de un MoE a 2,6 bits por peso frente a los builds oQ3e y oQ3.5e del mismo autor, en experimentos de compresion.
- Decodificacion especulativa: la cabeza MTP incluida permite probar y medir el rendimiento de Lightning MTP en oMLX sobre hardware Apple, con fines de investigacion en optimizacion de inferencia.
- Asistente conversacional local con contexto de imagen: para aplicaciones de escritorio en Mac que requieran privacidad total, sin enviar datos a la nube.

## Benchmarks y rendimiento

La model card incluye benchmarks de oMLX 0.8.5 (engine Auto, una ejecucion por fila, prompt de 1.024 o 4.096 tokens y 128 tokens generados). La tabla de la seccion de MacBook Pro con M5 Pro y 64 GB aparece truncada en la informacion disponible, por lo que solo se pueden reproducir los datos completos del Mac mini.

| Equipo | Build | Memoria pico | Generacion (t/s) | Notas |
|---|---|---|---|---|
| Mac mini M4 Pro, 24 GB | oQ2.5e | 12,5 GB | 26-38 | Con MoE Expert Offload y SSD N-gram Offload; offload del n-gram estimado en ~2,5x mas lento |
| MacBook Pro M5 Pro, 64 GB | oQ2.5e | 27,5 GB (prompt 4K) | no disponible (tabla truncada) | Fully in memory, Lightning MTP on |

No se han publicado en la informacion disponible resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) para este build.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 27,5 GB de pico con prompt de 4K y 128 tokens generados, fully in memory, sin offload.
- Equipos recomendados: MacBook Pro con M5 Pro y 64 GB (probado), Mac mini M4 Pro con 24 GB (probado con offload).
- Cabe en consumer hardware Apple Silicon: si, en equipos con al menos 32 GB de memoria unificada para ejecucion completa; en 24 GB requiere offload a SSD.
- Opciones de despliegue: oMLX 0.8.5 (probado); otras aplicaciones MLX necesitan soporte propio de qwen4_moe y no han sido probadas por el autor. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 26-38 t/s en Mac mini M4 Pro de 24 GB con offload; el resto de cifras de generacion y tiempo al primer token no estan disponibles por el truncamiento de la tabla.
- Almacenamiento: el repo ocupa 27,8 GB; la tabla n-gram de 12,8 GB puede residir en SSD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (oQ2.5e) | 56,8B totales / 35B activos | no disponible | 2,6 bits/peso, 27,8 GB | apache-2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B-Uncensored-oQ3e (mismo autor) | 56,8B totales / 35B activos | no disponible | 3,5 bits/peso, 30,9 GB | apache-2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B-Uncensored-oQ3.5e (mismo autor) | 56,8B totales / 35B activos | no disponible | 3,8 bits/peso, 31,7 GB | apache-2.0 | Hugging Face, MLX |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (BF16) | 56,8B totales / 35B activos | no disponible | BF16, 113,7 GB | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre builds en la informacion proporcionada; el autor solo indica que oQ2.5e es el que mas se aleja del BF16.

## Limitaciones y advertencias

- Modelo uncensored: la ablacion direccional elimina los rechazos, por lo que puede generar contenido danino o inapropiado; el usuario es responsable de su uso.
- Cuantizacion extrema: con expertos enrutados a 2,6 bits por peso, es el build con mayor deriva respecto al BF16; se espera degradacion de calidad frente a oQ3e y oQ3.5e.
- Solo ingles declarado; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Longitud de contexto no disponible en la informacion proporcionada.
- Doce de 31.488 slots de experto no recibieron datos de calibracion, lo que puede afectar a la precision en esos expertos.
- El rendimiento con offload a SSD es sensiblemente menor: el propio autor estima ~2,5x mas lento en decodificacion con SSD N-gram Offload.
- Compatibilidad limitada: solo probado en oMLX 0.8.5; otras aplicaciones MLX requieren soporte de qwen4_moe no verificado.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplicable el riesgo general de los modelos de lenguaje.
- Licencia Apache 2.0 permite uso comercial, pero las implicaciones legales y eticas del contenido sin filtros recaen sobre el desplegador.
- El tokenizer incluido es el de compatibilidad de Qwen; la codificacion nativa de chat requiere el codigo remoto, que este build evita.

## Enlaces

- Hugging Face: https://huggingface.co/MLXBits/Qwen4-35B-A3B-Uncensored-oQ2.5e-mlx
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Build oQ3e: https://huggingface.co/MLXBits/Qwen4-35B-A3B-Uncensored-oQ3e-mlx
- Build oQ3.5e: https://huggingface.co/MLXBits/Qwen4-35B-A3B-Uncensored-oQ3.5e-mlx
- Repositorio oMLX: https://github.com/jundot/omlx
- Licencia del modelo base Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
