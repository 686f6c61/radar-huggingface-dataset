# exa-quants/Gemma-4-26B-A4B-IT-Uncensored-oQ8e-mtp

## Resumen

Gemma-4-26B-A4B-IT-Uncensored-oQ8e-mtp es una cuantizacion de 8 bits en formato MLX del modelo Gemma 4 26B-A4B IT, un transformer de mezcla de expertos (MoE) de 26.000 millones de parametros totales y 4.000 millones activos por token, con ventana de contexto de 256.000 tokens y torre de vision. El modelo base ha sido modificado mediante Arbitrary-Rank Ablation (Heretic v1.2.0) para eliminar los rechazos del asistente original, y esta version anade el cabezal MTP (multi-token prediction) del asistente de Google fusionado como decodificacion especulativa integrada.

La ficha la publica el usuario exa-quants y esta pensada para ejecucion local en Apple Silicon a traves de oMLX v0.8.7. El repositorio ocupa 28,4 GB en disco (26,46 GiB) e incluye la torre de vision, la plantilla de chat y el cabezal MTP, de modo que no hace falta descargar el asistente por separado. La cuantizacion es oQ8e, de precision mixta y calibrada con imatrix sobre el dataset `oqe_code_multilingual` (256 muestras de 512 tokens). Su relevancia practica radica en ofrecer un VLM MoE de contexto muy largo con decodificacion especulativa y sin filtros de rechazo, en un tamano manejable para equipos de escritorio con memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con torre de vision y cabezal MTP integrado |
| Parametros totales | 26,23B (segun desglose de la model card) |
| Parametros activos | 4B (8 de 128 expertos por token, 30 capas MoE) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | oQ8e (8 bits, affine group 64, calibracion imatrix); variantes oQ6e y oQ4e publicadas aparte |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de Gemma 4) |
| Formato de pesos | safetensors (MLX), con `model-mtp.safetensors` para el cabezal MTP |
| Tamano en disco | 28,4 GB (26,46 GiB) |
| Bits por peso (media) | 8,67 |
| Libreria de inferencia | mlx (oMLX v0.8.7) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de 30 capas con 128 expertos enrutados por capa y 8 activos por token, lo que da 22,84B de parametros en expertos enrutados frente a 4B activos en inferencia. A esto se suman 1,11B en atencion, 0,54B en MLP denso, 0,74B en embeddings (con cabezal de salida atado), 0,42B en el cabezal MTP y 0,57B en la torre de vision y su proyector. Los pesos del lenguaje y del MTP se almacenan a 8 bits (affine, grupo 64); la torre de vision queda en BF16 con proyector a 8 bits, y los routers y normas en BF16.

El modelo base se obtuvo aplicando Arbitrary-Rank Ablation con Heretic v1.2.0 sobre las capas 11 a 30 del Gemma 4 26B-A4B IT original, reduciendo los rechazos de 99/100 a 0/100 en una bateria de 100 prompts daninos con una divergencia KL de 0,0799 respecto al original (medido en pesos BF16). La cuantizacion oQ8e se calibro con imatrix sobre `oqe_code_multilingual`. El cabezal MTP proviene de `google/gemma-4-26B-A4B-it-assistant` (revision `6e5aaaf4`) y permite decodificacion especulativa verificada por el modelo objetivo, de modo que solo afecta a la velocidad y no a la distribucion de salida. El proceso de cuantizacion arrastro 189 claves duplicadas aplanadas que se eliminaron para permitir la carga estricta como VLM; los 189 tensores `.linear.weight` restaurados de la torre de vision se conservan identicos.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 256.000 tokens.
- Razonamiento con modo thinking opcional: desactivado por defecto, se activa anteponiendo la etiqueta think al system prompt.
- Entrada de imagen (image-text-to-text) mediante torre de vision y proyector en BF16/8 bits.
- Generacion de codigo y matematicas, apoyada en el calibrado imatrix sobre un dataset multilingue de codigo.
- Decodificacion especulativa con cabezal MTP integrado; alternativa DFlash mutuamente excluyente.
- Capacidades multilingues: el modelo base las soporta, pero la model card no detalla la lista de idiomas.
- Comportamiento sin rechazos (abliterated) para prompts que el asistente original rechazaria.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Asistencia local en Apple Silicon: cargar el repo en oMLX y usarlo como asistente conversacional con vision y contexto de 256K, aprovechando el cabezal MTP para reducir la latencia de generacion en equipos con memoria unificada.
- Analisis de documentos largos con imagenes: combinar la ventana de 256K con la entrada de imagen para procesar informes escaneados, capturas o diagramas junto a texto extenso en una sola pasada.
- Investigacion de seguridad y red teaming: el modelo con rechazos eliminados sirve para evaluar respuestas ante prompts daninos sin la interferencia de negativas del asistente, dentro de un entorno controlado.
- Generacion de codigo en local: el calibrado imatrix sobre `oqe_code_multilingual` y los 4B activos hacen viable la generacion de codigo en portatiles con memoria unificada de 32 GB o superior.
- Prototipado de pipelines VLM: al incluir torre de vision, plantilla de chat y MTP en un unico repositorio, simplifica la integracion en aplicaciones de image-text-to-text sin dependencias externas de asistente.
- Evaluacion de cuantizacion: comparar oQ8e frente a oQ6e y oQ4e del mismo modelo permite medir el impacto de la precision en tareas de razonamiento y vision antes de fijar un nivel para produccion.
- Despliegue con decodificacion especulativa: usar el MTP integrado o cambiar a DFlash (Gemma-4-26B-A4B-IT-DFlash-MLX-8bit) segun el perfil de latencia deseado, teniendo en cuenta que ambos metodos son excluyentes.

## Benchmarks y rendimiento

La model card solo publica metricas del proceso de abliteration, medidas sobre los pesos BF16 del modelo upstream, no sobre esta cuantizacion:

| Metrica | Gemma 4 26B-A4B IT | Heretic ARA v2 |
|---|---|---|
| Rechazos (100 prompts daninos) | 99 / 100 | 0 / 100 |
| Divergencia KL respecto al original | 0 | 0,0799 |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor indica que las pruebas realizadas en oMLX 0.8.7 fueron de correctitud (carga VLM, generacion de texto con MTP activado y desactivado, entrada de imagen), no de velocidad, y que el emparejamiento y la velocidad de DFlash no se midieron en esta release.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 26,46 GiB en disco; para inferencia hay que sumar la cache KV de 256K tokens, que no se cuantifica en la model card.
- Entorno objetivo: Apple Silicon con MLX y oMLX v0.8.7; no se documenta soporte para CUDA, vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Cabe en equipos consumer de Apple Silicon con memoria unificada de 32 GB o superior; con 16 GB no hay margen para los 26,46 GiB de pesos.
- GPU recomendadas: no disponibles; el formato MLX esta orientado a chips Apple M-series.
- Latencia y throughput: no disponibles; el autor no publico mediciones de velocidad, solo una prueba de correctitud.
- Opciones de despliegue: aplicacion oMLX (cargando la carpeta de modelos) con MTP activado por defecto segun la configuracion incluida; DFlash como alternativa desactivando MTP.
- Niveles alternativos de cuantizacion: oQ6e y oQ4e reducen el espacio en disco a costa de precision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Gemma-4-26B-A4B-IT-Uncensored-oQ8e-mtp | 26,23B totales / 4B activos | 256K | Si | Apache 2.0 | MLX safetensors 8 bits | Sin rechazos, MTP integrado, 26,46 GiB |
| Gemma-4-26B-A4B-IT-Uncensored-oQ6e-mtp | 26B / 4B activos | 256K | Si | Apache 2.0 | MLX safetensors 6 bits | Mismo modelo, menor precision y tamano |
| Gemma-4-26B-A4B-IT-Uncensored-oQ4e-mtp | 26B / 4B activos | 256K | Si | Apache 2.0 | MLX safetensors 4 bits | Mismo modelo, menor precision y tamano |
| trohrbaugh/gemma-4-26B-A4B-it-heretic-ara-v2 | 26B / 4B activos | 256K | Si | Apache 2.0 | BF16 | Modelo upstream sin cuantizar; mayor huella de memoria |
| google/gemma-4-26B-A4B-it-assistant | 0,42B | no disponible | No | Apache 2.0 | BF16 | Cabezal MTP usado como asistente de decodificacion especulativa |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido abliterated para eliminar rechazos (0/100 frente a 99/100); puede generar contenido danino o inapropiado y no es apto para despliegues de cara al publico sin moderacion adicional.
- La divergencia KL de 0,0799 respecto al original implica cambios medibles en la distribucion de respuestas, no solo en los rechazos.
- Los rechazos no se volvieron a medir sobre esta cuantizacion de 8 bits; las cifras corresponden a los pesos BF16 upstream.
- La cuantizacion a 8 bits puede degradar la calidad respecto al BF16 original, especialmente en tareas de razonamiento o vision; no hay benchmarks que lo cuantifiquen.
- La lista de idiomas soportados no esta documentada en la model card.
- El formato es exclusivamente MLX: no hay pesos GGUF ni safetensors estandar para vLLM, llama.cpp u Ollama en la informacion disponible.
- El modelo fue creado el 20 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria.
- La decodificacion especulativa MTP y DFlash son mutuamente excluyentes; la velocidad de DFlash no se ha medido.
- La model card advierte de que las pruebas realizadas fueron de correctitud, no de rendimiento; no hay datos de latencia ni throughput en produccion.
- Licencia Apache 2.0 heredada de Gemma 4; conviene revisar el archivo LICENSE del repositorio y los terminos de Gemma 4 antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exa-quants/Gemma-4-26B-A4B-IT-Uncensored-oQ8e-mtp
- Modelo base (uncensored): https://huggingface.co/trohrbaugh/gemma-4-26B-A4B-it-heretic-ara-v2
- Gemma 4 26B-A4B IT original: https://huggingface.co/google/gemma-4-26B-A4B-it
- Asistente MTP de Google: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Variante oQ6e: https://huggingface.co/exa-quants/Gemma-4-26B-A4B-IT-Uncensored-oQ6e-mtp
- Variante oQ4e: https://huggingface.co/exa-quants/Gemma-4-26B-A4B-IT-Uncensored-oQ4e-mtp
- Alternativa DFlash: https://huggingface.co/exa-quants/Gemma-4-26B-A4B-IT-DFlash-MLX-8bit
- oMLX (cuantizador y runtime): https://github.com/jundot/omlx
- Heretic (abliteration): https://github.com/p-e-w/heretic
- Pull request de Arbitrary-Rank Ablation: https://github.com/p-e-w/heretic/pull/211
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
