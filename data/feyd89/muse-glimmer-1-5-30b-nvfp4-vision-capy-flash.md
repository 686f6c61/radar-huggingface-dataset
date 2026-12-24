# Feyd89/Muse-Glimmer-1.5-30B-NVFP4-Vision-capy-flash

## Resumen

Muse-Glimmer-1.5-30B-NVFP4-Vision-capy-flash es un artefacto listo para servir de Muse Glimmer 1.5 (Meta Superintelligence Labs) en formato NVFP4 para el runtime capy-flash, con soporte multimodal de texto e imagenes. Lo publica el usuario Feyd89 y es un derivado cuantizado del modelo base meta-models/Muse-Glimmer-1.5-30B, al que anade la torre de vision BF16 (3,84 GB) sin cuantizar. El objetivo es ejecutar un modelo de 30.000 millones de parametros y hasta 1.048.576 tokens de contexto sobre dos GPUs consumer de 16 GB (probado en dos RTX 5070 Ti).

El modelo resuelve el problema de desplegar un LLM multimodal de gran contexto en hardware de gama media mediante cuantizacion NVFP4 (4 bits en punto flotante) generada con ModelOpt, junto a un borrador DFlash2 para decodificacion especulativa. El pipeline es image-text-to-text: acepta texto e imagenes y devuelve texto.

Es relevante ahora porque demuestra viabilidad practica de inferencia de un modelo de 30B con contexto de un millon de tokens en dos tarjetas de 16 GB, con una velocidad de decodificacion de 193,6 tok/s en las pruebas del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLM + torre de vision con proyector), no disponible el detalle interno |
| Parametros totales | 30B (segun nombre del modelo base; no disponible el desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1.048.576 tokens (786.432 por defecto en el launcher) |
| Tipos de cuantizacion | NVFP4 (4 bits) para el modelo de texto; BF16 para la torre de vision y el proyector; BF16 para el borrador DFlash2 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0, sujeta ademas a la Muse Glimmer Usage Policy de Meta |
| Formato de pesos | .ninfer (formato propietario de capy-flash), 21.413.666.048 bytes |

## Arquitectura y entrenamiento

El artefacto combina dos componentes: los pesos de texto en NVFP4 tal como se liberaron (copiados byte a byte del artefacto de texto Feyd89/Muse-Glimmer-1.5-30B-NVFP4-capy-flash, junto con el borrador DFlash2 y el tokenizador) y la torre de vision con su proyector en BF16 procedente de meta-models/Muse-Glimmer-1.5-30B. La torre de vision ocupa 3,84 GB y no esta cuantizada. No se ha reentrenado ni recuantizado ningun peso.

Los ajustes realizados por el convertidor de capy-flash incluyen: empaquetado de todos los pesos en un unico archivo .ninfer, adicion de 192 filas vacias a la cabeza de salida, escritura de cada escala por tensor como su reciproco en FP32 y reordenacion de columnas de la primera capa del proyector. El borrador DFlash2 habilita decodificacion especulativa. No hay informacion disponible sobre los datos de entrenamiento, numero de tokens, composicion del dataset ni si se empleo RLHF o DPO; son datos del modelo base no incluidos en la model card.

## Capacidades

- Generacion de texto con razonamiento de contexto muy largo (hasta 1.048.576 tokens).
- Comprension de imagenes: lectura de texto en imagenes, interpretacion de graficos y diagramas, posiciones, transparencia, imagenes anchas y multiples imagenes en un mismo mensaje.
- Entrada image-text-to-text con API compatible con OpenAI (endpoint /v1/chat/completions) y endpoint Anthropic (las imagenes tambien se aceptan en resultados de herramientas).
- Decodificacion especulativa mediante el borrador DFlash2 integrado.
- Control de esfuerzo de razonamiento (reasoning effort), segun remite la model card del artefacto de texto.
- Soporte multilingue: no disponible.
- Sin soporte de video (la version original de Meta si lo admite).

## Casos de uso

- Extraccion de informacion de documentos escaneados: el modelo puede transcribir paginas completas de texto con hasta 4.096 tokens por imagen; en las pruebas del autor transcribio una pagina de 593 palabras sin errores.
- Analisis de graficos y diagramas tecnicos: la torre de vision procesa graficos (486 tokens por imagen, primer token en 0,39 s) y diagramas (1.833 tokens, 0,84 s), lo que permite consultar valores y relaciones en informes.
- Atencion al cliente con imagenes: un asistente puede recibir capturas de pantalla o documentos y responder en conversaciones multi-turno aprovechando la ventana de contexto de hasta 1 millon de tokens para mantener historial extenso.
- Asistentes sobre repositorios y grandes bases documentales: el contexto de 1.048.576 tokens permite cargar codebases o manuales completos y hacer preguntas sobre ellos con entrada de imagenes adicionales.
- Procesamiento por lotes de imagenes en pipelines internos: mediante la API compatible con OpenAI, se pueden encolar peticiones de vision en un servicio local sobre dos GPUs de 16 GB.
- Inferencia local en estacion de trabajo con dos RTX 5070 Ti: ejecucion de un modelo de 30B multimodal sin GPUs de datacenter, con 193,6 tok/s de decodificacion de texto.
- Razonamiento multimodal en tareas de control de calidad o inspeccion visual asistida, validando imagenes frente a texto de referencia con esfuerzo de razonamiento configurable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que las mediciones presentadas son comprobaciones funcionales, no benchmarks de precision sobre imagenes.

Mediciones funcionales del autor en dos RTX 5070 Ti, Ryzen 9 9900X, 96 GB DDR5-5600, con rama de desarrollo de capy-flash v0.20.0:

| Solicitud | Tokens de la imagen | Primer token tras |
|---|---|---|
| Solo texto | - | 0,07 s |
| Un grafico | 486 | 0,39 s |
| Un diagrama | 1.833 | 0,84 s |
| Una pagina de texto | 2.728 | 1,22 s |
| La imagen mas grande | 4.056 | 1,87 s |

- Velocidad de decodificacion de texto: 193,6 tok/s con `--vision` y 193,7 tok/s sin el.
- Comprobaciones funcionales: 15 de 15 preguntas respondidas correctamente; transcripcion de 593 palabras sin errores.
- Fidelidad de la torre de vision: en 12 imagenes, su salida esta a 0,945 veces la distancia respecto a una referencia FP32 (media) y 1,076 veces en el peor caso, comparable al BF16 de Meta.

## Requisitos de hardware

- GPU: dos GPUs NVIDIA sm_120 con 16 GB de VRAM cada una (probado en dos RTX 5070 Ti); no se requiere peer-to-peer.
- Driver: NVIDIA con soporte CUDA 13.1 (R580 o superior), Linux x86_64.
- RAM adicional para la torre: 3,6 GiB ademas de lo que ocupa el modelo de texto.
- Disco: 25 GB.
- Software: capy-flash v0.20.0 o superior.
- La torre de vision reside en RAM paginada y pasa por una GPU por cada imagen nueva; la codificacion de una imagen bloquea otras peticiones durante 0,4 s (grafico) hasta 1,5 s (imagen maxima).
- Sin `--vision` el artefacto sirve solo texto, como el artefacto de texto.
- Opciones de despliegue: exclusivamente capy-flash con el script `serve-muse-glimmer.sh` y la opcion `--vision-device`; no se documentan vLLM, llama.cpp, Ollama ni TGI para este formato .ninfer.
- Latencia y throughput medidos: primer token desde 0,07 s (texto) hasta 1,87 s (imagen maxima); decodificacion a ~193,6 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| Feyd89/Muse-Glimmer-1.5-30B-NVFP4-Vision-capy-flash | 30B | 1.048.576 | Si | Apache 2.0 + Policy de Meta | .ninfer / capy-flash |
| Feyd89/Muse-Glimmer-1.5-30B-NVFP4-capy-flash | 30B | 1.048.576 | No (solo texto) | Apache 2.0 + Policy de Meta | .ninfer / capy-flash |
| meta-models/Muse-Glimmer-1.5-30B | 30B | no disponible | Si (ademas de video) | Apache 2.0 + Policy de Meta | BF16 / safetensors (no disponible detalle) |

El artefacto de texto de Feyd89 es 3,8 GB mas pequeno y comparte los mismos bytes de pesos de texto. El modelo original de Meta en BF16 incluye video pero no esta cuantizado a NVFP4. No hay datos de benchmarks en la informacion disponible para comparar rendimiento numerico.

## Limitaciones y advertencias

- Solo acepta imagenes; no soporta video, aunque la version original de Meta si lo permite.
- Maximo de 4.096 tokens por imagen; las imagenes mayores se redimensionan, lo que puede perder detalle.
- La codificacion de imagenes bloquea otras peticiones en cola (hasta 1,5 s en la imagen mas grande).
- Riesgo de alucinacion: no disponible informacion especifica; el autor no ha medido precision sobre imagenes.
- Sesgos e idiomas: no disponible informacion; los idiomas soportados no se documentan.
- Licencia: Apache 2.0, con sujecion adicional a la Muse Glimmer Usage Policy de Meta, que prohibe su uso por personas menores de 18 anos, entre otras restricciones; revisar antes de uso en produccion.
- Hardware muy especifico: requiere GPUs sm_120 (RTX 50xx o similar), Linux x86_64, CUDA 13.1 (driver R580+), dos tarjetas de 16 GB y el runtime capy-flash v0.20.0 o superior; no hay soporte en vLLM, llama.cpp ni Ollama.
- Repositorio no afiliado a Meta.
- Formato propietario (.ninfer) con un unico archivo: la portabilidad esta ligada al proyecto capy-flash.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; validacion limitada a pruebas funcionales del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Feyd89/Muse-Glimmer-1.5-30B-NVFP4-Vision-capy-flash
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Artefacto de solo texto: https://huggingface.co/Feyd89/Muse-Glimmer-1.5-30B-NVFP4-capy-flash
- Repositorio capy-flash: https://github.com/ValerioDolci/capy-flash
- Muse Glimmer Usage Policy: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md
