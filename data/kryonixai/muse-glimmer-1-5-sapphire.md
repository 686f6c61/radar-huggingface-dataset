# KryonixAI/Muse-Glimmer-1.5-Sapphire

## Resumen

Muse-Glimmer-1.5-Sapphire es una cuantizacion en formato GGUF del modelo Muse Glimmer 1.5 30B de Meta, realizada por KryonixAI con cuantizacion IQ3_XXS e importance matrix. El resultado es un unico archivo de pesos de 11,1 GB que permite ejecutar un modelo de aproximadamente 27.850 millones de parametros con una ventana de contexto de hasta 1.048.576 tokens en una GPU de 16 GB.

El modelo es multimodal (entrada de texto e imagen, salida de texto) y tiene el razonamiento siempre activado en cuatro niveles configurables mediante `reasoning_effort`: `low`, `medium`, `high` y `xhigh`. Ademas soporta decodificacion especulativa mediante un drafter DFlash externo y un proyector de imagenes separado, ambos distribuidos por ggml-org.

Su relevancia radica en que concentra una ventana de contexto de un millon de tokens y capacidad multimodal en un archivo apto para hardware de consumo, con licencia Apache 2.0, lo que facilita el despliegue local mediante llama.cpp sin necesidad de GPUs de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo `muse-glimmer`, 52 capas, hidden size 6.656 |
| Parametros totales | 27.854.794.240 (repo base de 30B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens |
| Tipos de cuantizacion | IQ3_XXS con importance matrix (unico archivo de pesos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

Datos adicionales del archivo de pesos:

| Parametro | Valor |
|---|---|
| Archivo | `Muse-Glimmer-1.5-Sapphire.gguf` |
| Tamano | 11.142.406.208 bytes (11,1 GB) |
| SHA-256 | `f90be5c9f20af8d1d7f53c57bc1c31496f9227eb7c6de8ee05180f6e018ecbe9` |
| Tamano del repo | 11,1 GB |
| Entrada | texto e imagenes (con archivo proyector) |
| Salida | texto |
| Razonamiento | siempre activado, cuatro niveles |

## Arquitectura y entrenamiento

La ficha del cuantizador no documenta el entrenamiento del modelo base. Los datos disponibles indican que Muse Glimmer 1.5 30B usa una arquitectura transformer identificada como `muse-glimmer`, con 52 capas y un tamano de estado oculto de 6.656. El modelo es multimodal: mediante el proyector `mmproj-Muse-Glimmer-1.5-30B-Q8_0.gguf` (2,1 GB) acepta imagenes como entrada y produce texto como salida.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Si esta documentado el mecanismo de razonamiento: el modelo "piensa" antes de responder con un presupuesto de razonamiento controlado por `reasoning_effort`, con valores numericos de 8 (`low`), 32 (`medium`), 256 (`high`) y 512 (`xhigh`, valor por defecto). El razonamiento no se puede desactivar y otros valores son rechazados por la plantilla de chat. Con la configuracion `--reasoning-format deepseek` de llama.cpp, el razonamiento se devuelve en el campo `reasoning_content`, separado de la respuesta final. Also se soporta decodificacion especulativa con un drafter DFlash (`dflash-Muse-Glimmer-1.5-30B-Q4_0.gguf`, 1,6 GB) que acelera la generacion con `--spec-draft-n-max 7`.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de hasta 1.048.576 tokens.
- Comprension de imagenes (image-text-to-text) con el archivo proyector `mmproj`.
- Razonamiento siempre activado en cuatro niveles de esfuerzo configurable.
- Separacion del contenido de razonamiento (`reasoning_content`) respecto de la respuesta.
- Servidor compatible con la API de OpenAI en llama.cpp (endpoints chat completions).
- Decodificacion especulativa mediante drafter DFlash para reducir latencia.
- Soporte de cache KV cuantizado (q8_0, q4_0) para reducir VRAM.
- Compatibilidad con tool calling no documentada en la informacion disponible.
- Idiomas soportados no disponibles.

## Casos de uso

- Analisis de documentos largos e imagenes: el modelo acepta texto e imagenes y mantiene hasta 1.048.576 tokens de contexto, lo que permite cargar informes extensos o manuales completos junto a capturas, diagramas o paginas escaneadas y hacer preguntas sobre el conjunto sin fragmentacion previa.
- Asistentes de codigo locales: con 27.850 millones de parametros, el modelo se ajusta a una GPU de 16 GB en formato IQ3_XXS; mediante llama-server se expone una API compatible con OpenAI que se puede integrar en editores e IDEs sin salida a la nube.
- Servicio de chat con varios usuarios concurrentes: segun las mediciones del cuantizador, con el drafter DFlash sobre una RTX 5080 (16 GB) se obtienen unos 97 tokens/s en un chat y unos 187 tokens/s agregados con tres chats simultaneos, lo que permite desplegar un endpoint local para equipos pequenos.
- Pipelines de evaluacion con API OpenAI: al exponer `/v1/chat/completions`, se puede conectar el servidor a frameworks de agentes y orquestacion existentes sin cambiar el codigo cliente, ajustando el nivel de razonamiento con `chat_template_kwargs`.
- Procesamiento de consultas de lectura intensiva: el rendimiento medido de unos 2.570 tokens/s leyendo un prompt de 8K indica que es adecuado para tareas de comprehension sobre contextos grandes con prefill rapido.
- Soporte a investigacion sobre razonamiento: los cuatro niveles de `reasoning_effort` permiten estudiar el compromiso entre coste computacional y calidad de respuesta, y el campo `reasoning_content` facilita registrar y auditar cadenas de razonamiento.

## Benchmarks y rendimiento

Resultados publicados por el cuantizador (ejecucion propia, no oficial ni independiente; temperatura 1.0, top-p 0.95, top-k 64, razonamiento `xhigh`, un chat a la vez y con el drafter DFlash):

| Test | Resultado | Preguntas | Notas |
|---|---:|---:|---|
| GPQA Diamond | 88,4 % | 175 de 198 | Verificado a mano |
| IFEval (prompt-level, strict) | 96,9 % | 524 de 541 | Puntuacion automatica: 95,6 % (517 de 541), revisada a mano |

Condiciones adicionales: todas las respuestas de GPQA y las primeras 203 de IFEval usaron cache KV Q4_0; el resto, Q8_0. No se ejecutaron otros benchmarks.

Rendimiento medido en una RTX 5080 (16 GB) con llama.cpp modificado y drafter DFlash:

| Escenario | Tokens por segundo |
|---|---:|
| Un chat, escritura | ~97 |
| Tres chats simultaneos, escritura (total) | ~187 |
| Lectura de un prompt de 8K | ~2.570 |

El mismo entorno sirvio tres chats de 229.376 tokens cada uno con cache KV Q4_0 y el lector de imagenes en una segunda GPU. Las cifras con llama.cpp oficial y otro hardware seran distintas.

No se han publicado resultados de benchmarks del modelo base en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 11,1 GB solo para los pesos IQ3_XXS; hay que anadir la cache KV. Con `-c 131072` y cache K/V `q8_0` se recomienda una GPU de 16 GB, segun las indicaciones del autor. Para contexto de hasta 1.048.576 tokens habria que reducir el tipo de cache a `q4_0` o ampliar la VRAM.
- Proyector de imagenes: 2,1 GB adicionales (`mmproj-Muse-Glimmer-1.5-30B-Q8_0.gguf`); el autor lo cargo en una segunda GPU en su configuracion de referencia.
- Drafter DFlash opcional: 1,6 GB (`dflash-Muse-Glimmer-1.5-30B-Q4_0.gguf`).
- GPU recomendadas: el autor midio sobre RTX 5080 (16 GB). Otras GPUs con 16 GB o mas (RTX 4090, RTX 5090, A100, H100) son compatibles por capacidad, aunque las cifras de rendimiento no se han publicado para ellas.
- Cabe en GPU de consumo de 16 GB (serie RTX 4080/5080/4090) y similares, un 30B cuantizado a IQ3_XXS.
- Opciones de despliegue: llama.cpp (llama-server), con API compatible con OpenAI; vLLM, Ollama y TGI no aparecen documentados en la informacion disponible. Los tags del repositorio indican `endpoints_compatible` y `llama.cpp`.
- Latencia y throughput: ~97 tokens/s en un chat y ~187 tokens/s con tres chats en RTX 5080 (16 GB); prefill de ~2.570 tokens/s sobre un prompt de 8K; cifras obtenidas con llama.cpp modificado y drafter DFlash.

## Comparativa con modelos similares

No hay datos de modelos comparables en la informacion disponible (no se publican resultados de referencia de otros modelos en esta ficha). Solo se conoce el modelo base del que deriva:

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-Sapphire | 27.854.794.240 | hasta 1.048.576 | GGUF IQ3_XXS (11,1 GB) | Apache 2.0 | Cuantizacion por KryonixAI |
| meta-models/Muse-Glimmer-1.5-30B | ~30B (base) | no disponible | no disponible | Apache 2.0 | Modelo base de Meta |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | Sin datos |

## Limitaciones y advertencias

- IQ3_XXS es una compresion agresiva: las respuestas pueden diferir del modelo en precision completa y solo se han medido los dos tests indicados.
- La comprension de imagenes no ha sido evaluada.
- Riesgo de alucinacion: como cualquier modelo de lenguaje, puede afirmar con seguridad cosas incorrectas; conviene verificar hechos importantes y revisar el codigo antes de ejecutarlo.
- El razonamiento no se puede desactivar y siempre consume tokens; la plantilla de chat rechaza valores de `reasoning_effort` fuera de la tabla documentada.
- El rendimiento publicado proviene de ejecuciones propias del cuantizador con un llama.cpp modificado y el drafter DFlash; no es una evaluacion oficial ni independiente.
- Idiomas soportados no documentados; sesgos conocidos no documentados.
- Licencia Apache 2.0, compatible con uso comercial, pero el autor pide leer ademas la politica de uso publicada con el modelo base.
- Los archivos de drafter y proyector proceden de ggml-org y se distribuyen aparte; hay que verificar sus propias licencias y avisos.
- Ambiguedad de parametros: el repo declara 27.854.794.240 parametros para un modelo descrito como de 30B en el modelo base; se desconoce la causa (posible diferencia entre parametros del checkpoint y redondeo comercial).
- Requiere una version reciente de llama.cpp con soporte para la arquitectura `muse-glimmer`; versiones antiguas no cargaran el archivo.
- Se recomienda fijar temperatura 1.0, top-p 0.95 y top-k 64 (guardados en el archivo) para reproducir los resultados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KryonixAI/Muse-Glimmer-1.5-Sapphire
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Archivos de proyector y drafter (ggml-org): https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Servicio Sapphire: https://ai.kryonix.be
