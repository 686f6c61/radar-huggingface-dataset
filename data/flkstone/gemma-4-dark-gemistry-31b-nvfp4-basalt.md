# flkstone/Gemma-4-Dark-Gemistry-31B-NVFP4-Basalt

## Resumen
Gemma-4-Dark-Gemistry-31B-NVFP4-Basalt es una cuantizacion en dos variantes (NVFP4-F8 y FP8) del merge Nimbz/Gemma-4-Dark-Gemistry-31B, un modelo derivado de la familia Gemma 4 de Google DeepMind orientado a escritura creativa y roleplay, con capacidad de generar contenido para adultos. Lo publica el usuario flkstone en formato Basalt, un motor de inferencia con soporte para Gemma 4 y decodificacion especulativa mediante drafter.

El paquete incluye el tokenizer, la plantilla de chat, el codificador de vision y el drafter asistente de Google (gemma-4-31B-it-assistant) en un unico archivo `.basalt`. La relevancia practica es que permite ejecutar un modelo multimodal de 31B en una sola GPU de gama profesional con 20-30 GiB de pesos, frente a los 61,4 GB del repositorio original en BF16.

La variante NVFP4-F8 cuantiza las proyecciones MLP a NVFP4 con una escala por bloque de 16 pesos y la atencion a FP8 E4M3; la variante FP8 mantiene todas las proyecciones en FP8 E4M3. Ninguna de las dos usa conjunto de calibracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision), derivado de Gemma 4 31B |
| Parametros totales | 31B (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 8192 tokens en la prueba documentada (maximo nativo no disponible) |
| Tipos de cuantizacion | NVFP4 (MLP, bloque de 16) + FP8 E4M3 (atencion y lm_head); o FP8 E4M3 en todo |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Basalt (`.basalt`, archivo unico); checkpoint original en safetensors/BF16 |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de Gemma 4 31B con soporte de entrada image-text-to-text. Dark Gemistry es un merge de la familia Gemma 4 realizado por Nimbz, con una modificacion StyleTune aplicada a la cabeza de salida (de aqui que el checkpoint original separe `model-lmhead.safetensors` del resto de pesos). La conversora Basalt preserva un head de salida independiente en FP8 E4M3 con escalas por fila, mantiene los embeddings de entrada en BF16 y el tower de vision en BF16/FP32.

No hay datos publicados sobre numero de tokens de entrenamiento, composicion del dataset, RLHF/DPO ni el proceso de merge. La cuantizacion NVFP4 emplea escalas por bloque de 16 pesos sin calibracion, y las conversion se verifico comprobando las 8 secciones de hashes y 128 filas de salida contra el head original. Se recomienda consultar la model card del modelo base para los detalles del merge.

## Capacidades
- Generacion de texto y escritura creativa, con enfasis en roleplay.
- Procesamiento de imagenes como entrada (pipeline image-text-to-text) mediante el vision encoder incluido.
- Generacion de contenido para adultos (NSFW), marcada con `not-for-all-audiences`.
- Decodificacion especulativa integrada via el drafter asistente de Gemma 4 31B.
- Plantilla de chat propia heredada del modelo base.
- Soporte de tool calling, agentes, razonamiento multi-paso, matematicas y codigo: no documentado en la informacion disponible para este merge/quant.

## Casos de uso
- **Roleplay interactivo local**: el modelo puede sostener conversaciones de personaje en un contexto de 8192 tokens, suficiente para sesiones de chat con memoria de la historia reciente. Su especializacion en roleplay reduce la tendencia a romper personaje.
- **Escritura creativa asistida**: generacion de relatos, dialogos y continuaciones de ficcion en un entorno privado, ejecutandose en hardware propio sin enviar datos a APIs externas.
- **Generacion de contenido para adultos**: la variante no censurada permite producir material NSFW en aplicaciones de entretenimiento para usuarios adultos, con las consideraciones legales oportunas.
- **Escenarios multimodales**: al aceptar imagenes, puede describir ilustraciones o usarlas como contexto en narrativas interactivas (por ejemplo, seguir una partida con mapas o imagenes de personajes).
- **Prototipado con Basalt**: permite a desarrolladores probar el motor Basalt y la decodificacion especulativa con un modelo 31B ligero en GPU Blackwell o Ampere/Hopper.
- **Investigacion sobre cuantizacion NVFP4**: el modelo sirve como caso de estudio para evaluar perdida de calidad de NVFP4 frente a FP8 en un modelo real sin calibracion.
- **Generacion de codigo o asistencia tecnica**: no documentado especificamente para esta variante; las capacidades del merge base pueden incluir tareas generales de lenguaje pero no hay resultados que lo respalden.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos son las metricas del motor Basalt durante una prueba de generacion:

| Variante | Memoria de pesos en GPU | Tokens generados | Velocidad de decodificacion |
| --- | ---: | ---: | ---: |
| NVFP4-F8 | 20,55 GiB | 839 | 147,2 tokens/s |
| FP8 | 29,03 GiB | 860 | 137,2 tokens/s |

La prueba se realizo en una sola RTX PRO 6000 Blackwell Max-Q limitada a 275 W, con Basalt v0.12.0, contexto de 8192, KV cache en FP16 y el drafter incluido. El motor mantuvo ademas 2,625 GiB de embeddings en RAM del sistema. Estos datos describen una conversacion por fichero y no miden calidad de salida.

## Requisitos de hardware
- **VRAM estimada en GPU**: 20,55 GiB para los pesos NVFP4-F8 y 29,03 GiB para FP8, mas la KV cache y el runtime (a 8192 tokens y FP16 segun la prueba).
- **RAM del sistema**: al menos 2,625 GiB adicionales para los embeddings mantenidos fuera de la GPU.
- **GPU recomendadas**: NVIDIA Blackwell (RTX PRO 6000 como referenciado en la prueba). No se documenta soporte para A100, H100 ni RTX 4090, aunque los packs estan pensados para GPUs NVIDIA compatibles con Basalt y el formato NVFP4/FP8.
- **Consumer GPU**: la variante NVFP4-F8 (24,33 GiB en disco) no cabe en GPUs de 16-24 GB (por ejemplo RTX 4090 de 24 GB) si se suman KV cache y runtime; la FP8 (32,81 GiB) queda fuera de cualquier consumer topico.
- **Despliegue**: Basalt (servidor `basalt serve` con `--vision dynamic --max-context 8192`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en este formato.
- **Latencia y throughput**: 147,2 tokens/s en NVFP4-F8 y 137,2 tokens/s en FP8 en el entorno de prueba (RTX PRO 6000 Max-Q, 275 W).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| flkstone/Gemma-4-Dark-Gemistry-31B-NVFP4-Basalt (NVFP4-F8) | 31B | 8192 (probado) | Basalt | Apache 2.0 | 26,13 GB en disco, 147,2 tok/s en RTX PRO 6000 |
| flkstone/Gemma-4-Dark-Gemistry-31B-NVFP4-Basalt (FP8) | 31B | 8192 (probado) | Basalt | Apache 2.0 | 35,23 GB en disco, 137,2 tok/s |
| Nimbz/Gemma-4-Dark-Gemistry-31B | 31B | no disponible | safetensors/BF16 | Apache 2.0 (segun modelo derivado) | Pesos originales, repo de 61,4 GB, sin cuantizar |
| google/gemma-4-31B-it-assistant | no disponible | no disponible | safetensors | no disponible en la informacion | Drafter asistente incluido por el autor para decodificacion especulativa |

Las alternativas publicadas en GGUF o FP8 para vLLM no estan documentadas en esta busqueda; no disponible.

## Limitaciones y advertencias
- **Contenido para adultos**: el merge esta marcado como `not-for-all-audiences` y puede generar material NSFW; debe filtrarse o limitarse segun el entorno de produccion.
- **Sesgos**: al derivar de Gemma 4 con un merge orientado a roleplay, los sesgos del modelo base persisten y probablemente se amplifican en estilos narrativos; no hay evaluacion publicada al respecto.
- **Riesgo de alucinacion**: no se han publicado metricas de fidelidad ni benchmarks que cuantifiquen el riesgo; aplicarlo en tareas factuales requiere verificacion.
- **Contexto limitado**: la prueba solo valida 8192 tokens; el maximo nativo de Gemma 4 31B no esta documentado aqui y el merge puede verse afectado por degradaciones mas alla de esa ventana.
- **Idiomas**: no hay lista explicita de idiomas soportados; el merge esta orientado a ingles por sus etiquetas (roleplay, creative-writing).
- **Licencia y uso comercial**: Apache 2.0 cubre los pesos cuantizados, pero el uso comercial de un modelo que genera contenido NSFW puede estar sujeto a restricciones legales locales y regulatorias no cubiertas por la licencia.
- **Compatibilidad de motor**: solo Basalt soporta el formato `.basalt`; exige un build reciente con soporte Gemma 4 y, para NVFP4, el helper CUDA compilado.
- **Integridad**: hay que descargar y verificar el fichero `.sha256` (NVFP4-F8: `ed2a773b...a2ab`; FP8: `6ad3abde...ef49b`) antes de servir el modelo.
- **Reproductibilidad**: el checkpoint original tiene un head separado (`model-lmhead.safetensors`) con la modificacion StyleTune; cargar los pesos sin respetar esa separacion produce resultados incorrectos.
- **Sin calibracion NVFP4**: la cuantizacion NVFP4 se realizo sin dataset de calibracion; puede degradar mas que una cuantizacion calibrada en tareas sensibles a precision.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/flkstone/Gemma-4-Dark-Gemistry-31B-NVFP4-Basalt
- Modelo base: https://huggingface.co/Nimbz/Gemma-4-Dark-Gemistry-31B
- Checkpoint base (commit): https://huggingface.co/Nimbz/Gemma-4-Dark-Gemistry-31B/tree/69b04897274140722e326f29c9f31ecbaca637ac
- Drafter asistente: https://huggingface.co/google/gemma-4-31B-it-assistant
- Drafter (commit): https://huggingface.co/google/gemma-4-31B-it-assistant/tree/627c5ec1458b9086b841a91e0512fd31fd2fbbf1
- Motor Basalt: https://github.com/jesdga95/basalt
- Documentacion Gemma 4 en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/gemma4.md
- Conversor Basalt: https://github.com/jesdga95/basalt/tree/89b7ff4274cf54c9f1ac7411865d01102e7a831f/tools/convert
- Guia NVFP4 calibrado: https://github.com/jesdga95/basalt/blob/89b7ff4274cf54c9f1ac7411865d01102e7a831f/docs/precision/calibrated-nvfp4.md
- Fichero NVFP4-F8: https://huggingface.co/flkstone/Gemma-4-Dark-Gemistry-31B-NVFP4-Basalt/resolve/main/Gemma-4-Dark-Gemistry-31B-NVFP4-F8.basalt
- Fichero FP8: https://huggingface.co/flkstone/Gemma-4-Dark-Gemistry-31B-NVFP4-Basalt/resolve/main/Gemma-4-Dark-Gemistry-31B-F8.basalt
