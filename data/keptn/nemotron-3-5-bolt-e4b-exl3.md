# keptn/nemotron-3.5-bolt-e4b-exl3

## Resumen

Nemotron 3.5 Bolt E4B en formato KTQ-v1 para Radiance es una cuantizacion de tercera generacion del modelo multimodal `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`, publicada por el usuario `keptn` (KTQuant) el 22 de noviembre de 2026. El paquete convierte los pesos BF16 originales en contenedores híbridos `cub` + `mad` propietarios del runtime Radiance, reduciendo el peso en disco de 14,81 GiB (BF16) a 9,60 GiB (`m700`) o 9,07 GiB (`m600`) manteniendo torres multimodales completas en BF16 (vision, video y audio), embeddings de tokens sin perdida y un drafter DFlash de 5 capas empaquetado por NVIDIA.

El modelo base es un transformer multimodal con arquitectura hibrida y un cabezal de razonamiento de tipo "Bolt E4B", orientado a inferencia en GPU de consumo y estaciones de trabajo RDNA4 como la Radeon AI PRO R9700. La cuantizacion no cambia las capacidades del modelo: conserva el contexto largo, el soporte de tool calling, la decodificacion especulativa con 7 tokens anticipados (4,23x de aceleracion en decodificacion) y la cola de embeddings por capa residente en host (`ktq_hpack i8 g=256`, 0 GiB de VRAM para PLE).

Es relevante ahora porque demuestra que la cuantizacion de precision mixta con verificacion KLD exhaustiva sobre un vocabulario de 262.144 tokens puede ofrecer un error medio de 0,0023 sin tocar las torres de vision ni audio, algo critico para desplegar modelos multimodales en hardware AMD sin depender de stacks CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal hibrido con drafter DFlash de 5 capas para decodificacion especulativa; nombres internos `gemma4` y `nemotron` en los tags del repo |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens configurados en el ejemplo de despliegue del autor; verificado con una aguja no repetitiva de 19.400 tokens |
| Tipos de cuantizacion | KTQ-v1 (Knapsack Trellis Quant) con contenedores `cub` + `mad`/`hout`, activaciones puras en FP16, KV cache `i8`, embeddings de token en BF16 y PLE en `ktq_hpack i8 g=256`; dos niveles publicados: `m700` (9,60 GiB) y `m600` (9,07 GiB) |
| Idiomas soportados | no disponible |
| Licencia | `nvidia-open-model-license` (marcada como `other` en el front-matter) |
| Formato de pesos | Contenedor propietario `.rad` (Radiance); el modelo base referencia existe en BF16 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer multimodal de NVIDIA que procesa entradas `image-text-to-text` e incluye torres separadas de vision, video y audio, ademas de una cabeza de lenguaje con vocabulario completo de 262.144 tokens. Sobre la arquitectura base, la cuantizacion KTQ-v1 sustituye las proyecciones densas del decodificador por bloques `cub` cuantizados en FP16 mientras mantiene `mad`/`hout` para la cabeza de salida y `hpack i8` con grupo de 256 para los embeddings por capa (PLE), lo que permite mantenerlos en memoria host sin penalizar la VRAM.

El repo incluye tambien el drafter DFlash de NVIDIA empaquetado con `num-speculative-tokens: 7`, lo que permite decodificacion especulativa sin un modelo aparte. El autor reporta verificacion con KLD exacta sobre vocabulario completo frente al contenedor BF16 de referencia en dos conjuntos: `eval160_v2` (160 documentos, 267.823 posiciones anotadas, PPL BF16 de 29,61) y `wikitext-2-raw-v1` (488 documentos, 292.281 posiciones, PPL BF16 de 161,51). En las pruebas en vivo (`m600`, `r0.7.14`, KV `i8`, 32K de contexto) reporta 463,9 tok/s en decodificacion con `spec=7`, frente a 109,7 tok/s sin especulacion, con paridad exacta de tokens, tool calls estructurados, una prueba de aguja de 19,4K tokens sin repeticiones y OCR de vision y audio en BF16.

No se dispone de informacion sobre la composicion del dataset de entrenamiento original, los tokens consumidos, ni los procesos de alineacion (RLHF/DPO) aplicados por NVIDIA antes de la cuantizacion. Los datos de entrenamiento se limitan a la verificacion de calidad descrita, que es cuantizacion, no entrenamiento.

## Capacidades

- Generacion de texto con contexto largo: hasta 65.536 tokens configurados y prueba superada con aguja de 19.400 tokens.
- Comprension de imagenes (image-text-to-text) con torres de vision BF16 preservadas; OCR verificado en pruebas en vivo.
- Comprension de video y audio: torres audio y video en BF16 segun los tags y la descripcion del autor.
- Razonamiento multi-paso implicito en el modelo base, aunque sin benchmark publico de matematicas o logica en esta ficha.
- Tool calling estructurado: verificado con llamadas a herramientas estructuradas en pruebas en vivo.
- Decodificacion especulativa integrada: drafter DFlash de 5 capas con 7 tokens especulados, sin necesidad de cargar un modelo borrador separado.
- KV cache `i8` y embeddings por capa en host (`0 GiB` de VRAM para PLE), util en GPUs de 16 GB.

## Casos de uso

- Asistente de atencion al cliente multimodo: el modelo acepta texto e imagen por la capa `image-text-to-text` y gestiona conversaciones de varias vueltas con hasta 65.536 tokens de contexto, adecuado para soportes tecnicos que reciben capturas de pantalla o fotos de hardware.
- Procesado de documentos escaneados con OCR y audio: con las torres BF16 de vision y audio intactas, se puede pasar una imagen mas una transcripcion en la misma peticion y pedir extraccion estructurada con tool calling.
- Automatizacion de agentes en GPU de consumo: el drafter DFlash permite 463,9 tok/s en Radeon R9700 con 32K de contexto, suficiente para bucles de agente con varias llamadas por minuto en estaciones de trabajo con una sola GPU.
- Despliegue en servidores con hardware AMD RDNA4: al usar el runtime Radiance y contenedores `.rad` con `radiance-ktq`, no se depende de CUDA ni de kernels NVIDIA, cubriendo un nicho que normalmente limita a este tipo de modelos a CUDA.
- Transcripcion y analisis de reuniones: la torre de audio en BF16 permite pasar flujo de audio y obtener resumenes o structured outputs sin un pipeline ASR externo, manteniendo un solo modelo en 9-9,6 GiB.
- Asistente de programacion local con tool calling: las pruebas en vivo reportan llamadas a herramientas estructuradas correctas, por lo que se puede usar en plugins tipo IDE con ejecucion de comandos o consultas a APIs controladas.
- Analisis de video corto o clips: la torre de video permite preguntas sobre contenido visual sin recodificar a frames manualmente.

## Benchmarks y rendimiento

No se han publicado en la informacion disponible benchmarks academicos estandar (MMLU, HumanEval, GSM8K) del modelo base ni del paquete cuantizado. El autor publica una verificacion de fidelidad frente al BF16 de referencia usando KLD exacta sobre el vocabulario completo (262.144 tokens), que mide cuanto se aparta la distribucion cuantizada de la original. Se reproduce a continuacion.

Conjunto `eval160_v2` (160 documentos, 267.823 posiciones anotadas, PPL BF16 de referencia 29,61):

| Modelo / nivel | Tamano | KLD medio | Mediana | p99 | p99.9 | Maximo | Top-1 | PPL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 de referencia | 14,81 GiB | 0,000000 | 0,000000 | 0,0000 | 0,0000 | 0,000 | 100,00% | 29,61 |
| `m700.rad` | 9,60 GiB | 0,002332 | 0,000186 | 0,0251 | 0,1615 | 6,735 | 98,50% | 29,64 |
| `m600.rad` | 9,07 GiB | 0,004653 | 0,000384 | 0,0507 | 0,2961 | 26,106 | 97,90% | 29,55 |

Conjunto `wikitext-2-raw-v1` (488 documentos, 292.281 posiciones, PPL BF16 de 161,51):

| Modelo / nivel | Tamano | KLD medio | Mediana | p99 | p99.9 | Maximo | Top-1 | PPL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 de referencia | 14,81 GiB | 0,000000 | 0,000000 | 0,0000 | 0,0000 | 0,000 | 100,00% | 161,51 |
| `m700.rad` | 9,60 GiB | 0,003072 | 0,000648 | 0,0306 | 0,1834 | 14,328 | 98,01% | 161,31 |
| `m600.rad` | 9,07 GiB | 0,006092 | 0,001351 | 0,0633 | 0,3243 | 10,746 | 97,10% | 160,01 |

El autor no publica comparaciones con otros modelos cuantizados, solo contra su propia referencia BF16. Los valores de PPL por debajo de la referencia en algunas filas no implican mejor calidad: reflejan una distribucion desplazada con la misma tendencia (el KLD positivo lo confirma).

## Requisitos de hardware

- VRAM estimada: aproximadamente 9,1 GiB para `m600.rad` y 9,6 GiB para `m700.rad` solo en pesos; con KV cache `i8` a 32K-65K de contexto, la huella total cae en el rango de 12-16 GiB segun el numero de secuencias concurrentes (`max-num-seqs: 8` en el ejemplo del autor).
- GPU objetivo: el autor valida en 1x AMD Radeon AI PRO R9700 (`gfx1201`, RDNA4, TP1, 16-32 GB). El runtime Radiance apunta a GPUs AMD RDNA4; no se indica soporte para NVIDIA en esta ficha.
- GPU de consumo: el `m600` cabe teoricamente en tarjetas AMD de 16 GB, pero la disponibilidad y rendimiento en GPUs consumer AMD no estan documentados. Para NVIDIA o Apple, el formato `.rad` no es usable y habria que convertir a GGUF u otra ruta.
- Despliegue: `radiance-ktq` (r0.7.14+) junto con `stilldeadcode/radiance:2.13.0`, con la variable `RADIANCE_KTQ_PREFILL=f16` en el entorno para mantener precision FP16 en el prefill de `cub`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 463,9 tok/s en decodificacion con `spec=7` y 109,7 tok/s sin especulacion, medidos en una R9700 con `m600`, KV `i8` y 32K de contexto. Latencia de prefill no documentada de forma explicita.
- Requisitos de disco: 9,07-9,60 GiB por archivo `.rad`; el repo total ocupa 37,0 GiB porque incluye todas las variantes y utilidades.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron 3.5 Bolt E4B KTQ-v1 `m600`/`m700` (este modelo) | no disponible | 65.536 | KTQ-v1 (9,07-9,60 GiB) | NVIDIA Open Model License | Hugging Face, runtime Radiance en AMD RDNA4 |
| NVIDIA Nemotron 3.5 Bolt E4B BF16 (base) | no disponible | no disponible | BF16 (14,81 GiB) | NVIDIA Open Model License | Hugging Face (`nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`) |
| Alternativas cuantizadas GGUF de modelos E4B similares | no disponible | no disponible | no disponible | depende del modelo | no disponible |

No se dispone de otras alternativas documentadas en la informacion proporcionada. Los datos del modelo base son los unicos con los que se puede comparar directamente, porque el autor usa el BF16 de NVIDIA como referencia de KLD y tamano.

## Limitaciones y advertencias

- Licencia `nvidia-open-model-license`: es una licencia de NVIDIA, no una licencia OSI y con restricciones de uso comercial y de redistribucion. Debe revisarse antes de un despliegue en produccion; el prefijo `other` en el front-matter indica que no es una licencia comun.
- Formato propietario `.rad`: los pesos solo son utilizables con Radiance y `radiance-ktq`, y practicamente solo con GPUs AMD RDNA4. Nada garantiza su uso en CUDA, Apple o CPU.
- No hay informacion de sesgos, idiomas soportados, datos de entrenamiento ni evaluaciones academicas del modelo base. Aplican, por tanto, las limitaciones del modelo original, que el autor de la cuantizacion no documenta.
- Riesgo de alucinacion: no se ha medido en el paquete cuantizado. La cuantizacion `m600` agrava la cola de errores (KLD maximo 26,106 en `eval160_v2`), por lo que en tareas de alta precision conviene `m700`.
- Verificacion limitada a perplejidad y KLD: los benchmarks publicados son de fidelidad de cuantizacion, no de razonamiento, codigo, matematicas ni OCR cuantificado.
- Las capacidades multimodales (vision, video, audio) se conservan en BF16, pero las pruebas publicadas solo mencionan OCR de vision y audio, sin metricas cuantitativas para video.
- El drafter DFlash consume 7 tokens de especulacion por paso; si el hardware no soporta el mismo regimen, hay que ajustar `num-speculative-tokens` y perder parte del 4,23x reportado.
- Se recomienda leer `SHA256SUMS` antes de descargar y verificar integridad del archivo `.rad`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/keptn/nemotron-3.5-bolt-e4b-exl3
- Modelo base (BF16): https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-services/nvidia-open-model-license/
- Runtime Radiance: https://git.stilldeadco.de/radiance/radiance-ro
- Plugin/extensions KTQ para Radiance: https://git.stilldeadco.de/ktquant/radiance-ktq
- Contacto del autor (KTQuant): mail@ktquant.org
