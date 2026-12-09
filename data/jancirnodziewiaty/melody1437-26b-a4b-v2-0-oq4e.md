# jancirnodziewiaty/Melody1437-26B-A4B-v2.0-oQ4e

## Resumen

Melody1437-26B-A4B-v2.0-oQ4e es una cuantizacion mixta de precision del modelo ReadyArt/Melody1437-26B-A4B-v2.0, publicada por el usuario jancirnodziewiaty. El checkpoint original es un modelo de aproximadamente 25.806 millones de parametros con arquitectura de mezcla de expertos (MoE), dado que su nombre incluye el sufijo "A4B" (4 mil millones de parametros activos) y el tag "gemma4" sugiere una base derivada de la familia Gemma. Esta version concreta aplica la herramienta oQ (oMLX v0.7.1rc1) para producir un checkpoint cuantizado en formato MLX, pensado para ejecucion en hardware Apple Silicon.

El interes de esta publicacion es fundamentalmente practico: reduce el peso del modelo a 15,8 GB en disco con un promedio efectivo de 4,899 bits por peso, lo que permite cargar un modelo de 26B en equipos con memoria unificada moderada. La distribucion de bits es no uniforme: el 93,4% de los pesos se almacena a 4 bits, mientras que un 3,2% se mantiene a 8 bits y un 2,25% en BF16, una estrategia de cuantizacion mixta que busca preservar la calidad en capas sensibles.

La informacion disponible es escasa: no hay model card del modelo base, no se declaran idiomas, licencia ni pipeline, y no se han publicado benchmarks. La ficha se limita, por tanto, a los datos tecnicos verificables del checkpoint cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada de la familia Gemma (tag "gemma4"); detalles no disponibles |
| Parametros totales | 25.805.936.206 (25,806B) |
| Parametros activos | Aproximadamente 4B (inferido del sufijo "A4B"); no confirmado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ mixta: affine 4-bit (grupo 64), 5-bit, 6-bit, 8-bit y BF16; 4,899 bits/peso efectivos |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |
| Tamano en disco | 15,803 GB (14,718 GiB) |
| Componentes | Lenguaje: 25,236B (13,657 GiB); vision: 0,570B (1,061 GiB) |
| Fecha de publicacion | 20 de septiembre de 2026; actualizado el 19 de octubre de 2026 |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo ReadyArt/Melody1437-26B-A4B-v2.0, del que no se dispone de model card ni de documentacion tecnica en la informacion proporcionada. El nombre indica una arquitectura de mezcla de expertos con unos 26 mil millones de parametros totales y aproximadamente 4 mil millones activos por token, un patron habitual en modelos MoE eficientes en inferencia. El tag "gemma4" apunta a una base de la familia Gemma de Google, aunque no se puede confirmar el grado de derivacion ni si hubo ajuste fino adicional.

La cuantizacion se realizo con oQ (oMLX v0.7.1rc1), una herramienta de cuantizacion de precision mixta para el ecosistema MLX. La tabla del autor detalla la asignacion: 24,103B de pesos a 4 bits (93,402%), 0,255B a 5 bits, 0,053B a 6 bits, 0,814B a 8 bits y 0,581B en BF16. El checkpoint incluye un componente de vision de 0,570B de parametros, lo que confirma que el modelo base es multimodal. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento: el checkpoint conserva la funcionalidad del modelo base, aunque no se documentan capacidades especificas.
- Procesamiento de vision: el checkpoint incluye un modulo de vision de 0,570B de parametros, por lo que se espera soporte de entrada de imagenes.
- Mezcla de expertos con activacion dispersa: aproximadamente 4B de parametros activos por token, lo que reduce el coste computacional frente a un modelo denso del mismo tamano.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Ejecucion en Apple Silicon mediante la libreria MLX.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el checkpoint de 14,7 GiB cabe en equipos Apple Silicon con 24 GB o 32 GB de memoria unificada, lo que permite ejecutar un modelo de 26B en un portatil o Mac Studio sin GPU dedicada.
- Prototipado de asistentes multimodales: el modulo de vision integrado permite experimentar con tareas de descripcion de imagenes y respuesta a preguntas visuales en entornos de desarrollo con MLX.
- Evaluacion comparativa de cuantizacion: el checkpoint sirve para medir la perdida de calidad de una cuantizacion mixta a 4,9 bits frente al modelo base en BF16, util para investigacion sobre compresion de modelos.
- Despliegue de bajo coste en entornos de investigacion: al reducir el requisito de memoria a unos 15 GB, permite ejecutar un MoE de 26B en estaciones de trabajo sin aceleradores de datacenter.
- Generacion de texto asistida en local con privacidad de datos: al ejecutarse en hardware propio, es adecuado para tareas de redaccion o resumen sobre documentos sensibles que no deben salir del equipo.
- Base para ajuste fino ligero o experimentacion con MLX: el formato safetensors y la integracion con MLX facilitan su uso como punto de partida en flujos de trabajo de investigacion en Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada para inferencia: aproximadamente 15-16 GB solo para los pesos; se recomienda al menos 24 GB de memoria unificada para dejar margen a la cache KV y al contexto.
- GPU recomendadas: hardware Apple Silicon (M1 Pro/Max, M2 Pro/Max/Ultra, M3 Pro/Max/Ultra, M4 Pro/Max) por la dependencia de la libreria MLX. No es compatible de forma nativa con CUDA sin conversion previa.
- Cabe en GPU de consumo: si, en equipos Apple con 24 GB o mas de memoria unificada. En GPUs NVIDIA de consumo (RTX 4090 con 24 GB) requeriria conversion del formato MLX a otro formato.
- Opciones de despliegue: MLX y oMLX para Apple Silicon; para otros entornos seria necesaria una conversion a GGUF (llama.cpp, Ollama) o a safetensors estandar (vLLM, TGI), no documentada en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Melody1437-26B-A4B-v2.0-oQ4e | 25,8B | ~4B | no disponible | no disponible | MLX safetensors (4,9 bits) |
| ReadyArt/Melody1437-26B-A4B-v2.0 | 25,8B | ~4B | no disponible | no disponible | safetensors (BF16) |
| Modelos MoE de ~26B de otras familias | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a esta cuantizacion.

## Limitaciones y advertencias

- La cuantizacion a 4,899 bits/peso introduce perdida de precision respecto al modelo base en BF16; no se han publicado evaluaciones que cuantifiquen esa degradacion.
- El 93,4% de los pesos esta a 4 bits, lo que puede afectar a tareas sensibles a la precision numerica, como matematicas o generacion de codigo.
- No se dispone de informacion sobre sesgos del modelo base ni sobre su composicion de datos de entrenamiento.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido. Es imprescindible verificar la licencia del modelo base antes de cualquier despliegue en produccion.
- Idiomas soportados no declarados; no se puede garantizar un rendimiento adecuado en castellano.
- Dependencia del ecosistema MLX: el checkpoint no es directamente utilizable en vLLM, TGI o llama.cpp sin conversion.
- Modelo con pocas descargas (24) y sin likes: no hay validacion comunitaria ni informes de calidad independientes.
- El autor indica que la version actual fue recuantizada el 19 de octubre de 2026 y recomienda volver a descargar copias anteriores; conviene verificar la integridad del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/jancirnodziewiaty/Melody1437-26B-A4B-v2.0-oQ4e
- Modelo base: https://huggingface.co/ReadyArt/Melody1437-26B-A4B-v2.0
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
