# GreenBitAI/Qwen3.8-27B-4bit

## Resumen

GreenBitAI/Qwen3.8-27B-4bit es una cuantizacion a 4 bits del modelo Qwen/Qwen3.8-27B, desarrollada por GreenBitAI para su ejecucion en Apple Silicon mediante la libreria MLX y su propio runtime `gbx_lm`. El modelo conserva la naturaleza multimodal del original (pipeline `image-text-to-text`) y anade en el propio repositorio una cabeza de prediccion multi-token (MTP) que habilita decodificacion especulativa sin descargar artefactos adicionales. Los pesos suman 27.356.728.560 parametros y el repositorio ocupa 17,6 GB, lo que permite mantener el modelo residente en memoria en equipos de gama alta.

La propuesta de valor no es tanto el modelo en si (que hereda las capacidades del Qwen3.8-27B original) como el empaquetado: cuantizacion de 4 bits optimizada para MLX, decodificacion especulativa integrada y un servidor compatible con la API de OpenAI incluido en el binario `gbx_lm`. Segun las mediciones del autor, activar la cabeza de borrador acelera la decodificacion entre 1,8x y 2,8x manteniendo exactamente la misma salida, porque cada token propuesto se verifica contra el modelo principal.

Es relevante ahora porque ofrece una via practica de ejecutar un modelo de 27B multimillonario en parametros sobre hardware de consumo Apple (MacBook Pro M4 Pro de 48 GB, Mac Studio M3 Ultra) y sobre NVIDIA DGX Spark, con latencias de decodificacion que van de 13 a 161 tok/s segun configuracion y tipo de prompt. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5, tag `qwen3_5`), con cabeza MTP para decodificacion especulativa |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible de forma explicita; se han medido rendimientos con contextos de hasta 54.000 tokens |
| Tipos de cuantizacion | 4 bits (unica variante en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `mlx`); borrador DFlash 2 en `dflash/` (1,3 GB) |
| Tamano del repositorio | 17,6 GB |
| Modalidad | texto e imagen (image-text-to-text) |
| Runtime | `gbx_lm` (binario firmado y notarizado para macOS; build Linux solo para DGX Spark) |
| API | compatible con OpenAI en el puerto 11688 |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-27B, un transformer de la familia Qwen3.5 con capacidad de procesamiento de imagenes y texto. GreenBitAI no reentrena el modelo: aplica una cuantizacion de 4 bits orientada a MLX y conserva la cabeza de prediccion multi-token (MTP) original del modelo en el subdirectorio `mtp/`. Esta cabeza permite decodificacion especulativa: propone varios tokens por paso y el modelo principal los verifica, de modo que la salida final es identica a la del modelo sin borrador; solo se ahorran pasadas sobre los pesos.

Adicionalmente, el runtime `gbx_lm` (a partir de v0.8.3) soporta un segundo borrador independiente, DFlash 2, un modelo auxiliar de cinco capas que propone siete tokens por pasada y que resulta mas rapido en codigo y matematicas, aunque mas lento en prosa y chat. El borrador DFlash 2 se descarga junto con el modelo pero solo se carga en memoria si se activa con la variable de entorno correspondiente. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre fases de RLHF o DPO en el material proporcionado.

## Capacidades

- Generacion de texto conversacional y continuacion de documentos largos.
- Comprension de imagenes: acepta entradas `image_url` (URL http(s) o data URL base64) en el formato de la API de OpenAI.
- Razonamiento y generacion de codigo, con rendimiento de decodificacion especialmente alto en prompts de codigo (hasta 161 tok/s con DFlash 2 en Mac Studio M3 Ultra).
- Razonamiento matematico (DFlash 2 ofrece 138 tok/s en prompts de matematicas).
- Modo "thinking" configurable (las pruebas de rendimiento se hicieron con thinking desactivado).
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`), lo que facilita integracion con clientes existentes.
- Decodificacion especulativa integrada mediante cabeza MTP propia o borrador DFlash 2.
- Soporte de contextos largos en la practica: se documentan respuestas correctas con documentos de 54.000 tokens en contexto.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistencia de programacion en local: con DFlash 2 activado, el modelo alcanza 161 tok/s en prompts de codigo sobre un Mac Studio M3 Ultra, lo que permite autocompletado y generacion de funciones con latencia interactiva sin enviar codigo a la nube.
- Analisis de documentos largos: la medicion con un documento de 54.000 tokens (respuesta en 53 s en DGX Spark y mensajes de seguimiento de 1,3k tokens en 2,3 s) lo hace adecuado para resumir o consultar contratos, informes o bases de codigo extensas.
- Procesamiento de imagenes en flujo conversacional: al aceptar `image_url` en el formato de OpenAI, se puede usar para descripcion de capturas, extraccion de datos de graficos o soporte a usuarios que envian imagenes, integrándolo en aplicaciones ya construidas sobre la API de OpenAI.
- Prototipado y desarrollo en estaciones de trabajo Apple: el binario firmado y notarizado para macOS y la API en el puerto 11688 permiten levantar un endpoint local en minutos, util para equipos que desarrollan sin acceso a GPUs en la nube.
- Despliegue en DGX Spark para entornos de laboratorio: el soporte Linux (arm64, glibc 2.39+, CUDA 13) con 1193 tok/s de procesamiento de prompt a 4k tokens permite servir el modelo en un equipo compacto de 128 GB.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el repositorio incluye dos borradores (MTP propio y DFlash 2) y metricas de aceptacion, lo que lo convierte en una base practica para estudiar el impacto de la decodificacion especulativa en latencia y throughput.
- Chat conversacional de baja latencia en portatil: en un MacBook Pro M4 Pro de 48 GB, con la cabeza MTP activada y contexto de 1.024 tokens, se alcanzan 33,8 tok/s con una tasa de aceptacion de 0,95, suficiente para conversacion fluida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se documentan mediciones de velocidad del autor:

| Escenario | Cabeza off | Cabeza on | DFlash 2 |
|---|---|---|---|
| MacBook Pro M4 Pro, contexto 1.024, decode | 14,7 tok/s | 33,8 tok/s | no medido |
| MacBook Pro M4 Pro, contexto 4.096, decode | 14,3 tok/s | 27,3 tok/s | no medido |
| MacBook Pro M4 Pro, contexto 16.384, decode | 13,5 tok/s | 24,8 tok/s | no medido |
| Mac Studio M3 Ultra, prompt corto de codigo | 37,9 tok/s | 106,1 tok/s | 161,2 tok/s |
| Mac Studio M3 Ultra, prompt corto de prosa | 37,9 tok/s | 67,7 tok/s | 70,2 tok/s |
| Mac Studio M3 Ultra, prompt corto de chat | 38,0 tok/s | 86,1 tok/s | 71,2 tok/s |
| Mac Studio M3 Ultra, matematicas | no medido | 119,1 tok/s | 138,0 tok/s |
| Mac Studio M3 Ultra, contexto 3.600 tokens | 37,0 tok/s | 83,9 tok/s | no medido |
| Mac Studio M3 Ultra, contexto 15.000 tokens | 34,4 tok/s | 68,6 tok/s | no medido |
| Mac Studio M3 Ultra, contexto 33.000 tokens | no medido | 58,7 tok/s | 52,8 tok/s |
| DGX Spark, prompt corto (media) | 13 tok/s | 28 tok/s | 45 tok/s (codigo) |

Tasas de aceptacion del borrador MTP en MacBook Pro M4 Pro: 0,95 con contexto de 1.024 tokens y 0,78 con contextos de 4.096 y 16.384 tokens. Procesamiento de prompt en DGX Spark: 1193 tok/s para 4k tokens y 1180 tok/s para 16k tokens.

## Requisitos de hardware

- Memoria: los pesos se mantienen residentes y ocupan aproximadamente 16 GB en un Mac Studio de 512 GB; se necesita espacio adicional para la cache de la conversacion. El repositorio completo descarga 17,6 GB.
- Mac: macOS 15.0 o superior, Apple Silicon (arm64) exclusivamente; no hay build para Intel. Probado en MacBook Pro M4 Pro de 48 GB y Mac Studio M3 Ultra de 512 GB.
- Linux: solo NVIDIA DGX Spark (GB10), arm64, glibc 2.39 o superior (DGX OS / Ubuntu 24.04), driver NVIDIA con soporte CUDA 13. No se requiere toolkit CUDA ni Python.
- GPU de consumo: el modelo no esta pensado para GPUs NVIDIA de consumo ni para CUDA generica en esta distribucion; el soporte Linux esta limitado a DGX Spark.
- Opciones de despliegue: runtime propietario `gbx_lm` (binario unico con API compatible con OpenAI en el puerto 11688). No se menciona soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: ver tabla de benchmarks. En DGX Spark, respuesta a un contexto de 54k tokens en 53 s (v0.8.3) frente a 101 s (v0.8.2); mensaje siguiente de 1,3k tokens en 2,3 s frente a 4,5 s.
- Variables de entorno relevantes: `GBX_QWEN35_MTP=on` para activar la cabeza de borrador, `GBX_QWEN35_DRAFT=dflash` para usar DFlash 2, `HF_HOME` para cambiar la ruta de cache y `HF_TOKEN` para evitar limites de descarga anonima.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| GreenBitAI/Qwen3.8-27B-4bit | 27,36B | no disponible (medido hasta 54k) | 4 bits | Apache 2.0 | gbx_lm (macOS, DGX Spark) |
| Qwen/Qwen3.8-27B (base) | 27B aprox. | no disponible | original (BF16/FP16 presumiblemente) | Apache 2.0 | MLX, transformers, otros |
| Otras cuantizaciones comunitarias de Qwen3.8-27B | 27B aprox. | depende del runtime | 4-8 bits | Apache 2.0 | llama.cpp, MLX, etc. |

No se dispone de datos de rendimiento de calidad comparables entre estas variantes en la informacion proporcionada. La diferencia principal de esta ficha frente al modelo base es el empaquetado: cuantizacion 4 bits para MLX, cabeza MTP incluida y runtime propio con API OpenAI.

## Limitaciones y advertencias

- Plataforma muy restringida: solo macOS 15+ en Apple Silicon y Linux en DGX Spark. No hay soporte para GPUs NVIDIA convencionales, AMD ni Intel.
- Dependencia de un runtime propietario (`gbx_lm`) distribuido como binario cerrado; no se puede auditar ni modificar el codigo de inferencia.
- La decodificacion especulativa con DFlash 2 es mas lenta en prosa y chat que la cabeza MTP; no es una mejora universal.
- El borrador DFlash 2 no se aplica a peticiones con imagenes: las solicitudes multimodales se sirven sin drafting.
- No hay informacion publica sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad en el material proporcionado.
- Idiomas soportados no declarados; el rendimiento multilingue no esta documentado.
- La cuantizacion a 4 bits puede degradar la calidad respecto al modelo original en tareas sensibles, aunque el autor no publica comparativas de calidad.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.8-27B y del runtime `gbx_lm`.
- El modelo tiene pocas descargas (46) y cero likes en el momento de la consulta, lo que sugiere adopcion limitada y poca validacion externa.
- No se documentan capacidades de tool calling ni de agente multi-paso, lo que limita su uso en pipelines automatizados complejos sin verificacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/GreenBitAI/Qwen3.8-27B-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio del runtime gbx-lm: https://github.com/GreenBitAI/gbx-lm
- Releases del runtime: https://github.com/GreenBitAI/gbx-lm/releases/latest
