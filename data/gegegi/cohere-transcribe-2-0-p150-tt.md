# gegegi/cohere-transcribe-2.0-p150-tt

## Resumen

cohere-transcribe-2.0-p150-tt es un port independiente del modelo de reconocimiento automático de voz Cohere Transcribe 2.0 publicado por Cohere Labs, empaquetado y publicado por gegegi para ejecutarse sobre hardware Tenstorrent p150 (malla P150). El checkpoint y los tokenizadores no se han modificado respecto al modelo original: es un 2B-parametros que combina un encoder FastConformer con un decoder autorregresivo.

El modelo transcribe grabaciones en 14 idiomas y ofrece dos funcionalidades principales: transcripción completa (en modo verbatim o clean, con marcas de tiempo por palabra) y alineación de un texto de transcripción externo contra el audio suministrado. Su relevancia actual radica en que demuestra la ejecución de un modelo ASR de 2B parámetros en aceleradores Tenstorrent, con un rendimiento medido de 346,32× tiempo real en inferencia warmed, lo que lo hace adecuado para pipelines de transcripción por lotes.

El paquete se distribuye como contenedor HTTP con modelo precargado sobre Tenstorrent p150, gestionado mediante tt-model-manager 0.1.0 (esquema de manifiesto 5.1) y bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder FastConformer + decoder autorregresivo |
| Parametros totales | 2B (según model card del port) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (alineación limitada a 4096 caracteres de texto) |
| Tipos de cuantizacion | no disponible (checkpoint FP32 de referencia) |
| Idiomas soportados | 14: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible explícitamente; checkpoint de 4,3 GB descargado en formato Hugging Face cache |

## Arquitectura y entrenamiento

El modelo es un sistema ASR compuesto por un encoder FastConformer (familia Conformer con reducción de secuencia) seguido de un decoder autorregresivo. La arquitectura transcribe audio y puede producir marcas de tiempo por palabra, además de alinear una transcripción externa contra el audio. No se dispone de información sobre los datos de entrenamiento originales (número de tokens, composición del dataset, procesos de RLHF/DPO) en la información proporcionada. El port para Tenstorrent no modifica el checkpoint ni los tokenizadores originales de Cohere Transcribe 2.0; únicamente reempaqueta el modelo para su ejecución sobre hardware P150 mediante tt-model-manager. La inferencia evaluada por el autor usa decodificación greedy, con el idioma especificado y un audio por petición.

## Capacidades

- Transcripción automática de audio a texto en 14 idiomas (códigos ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh).
- Selección automática de idioma si se omite el campo `language`.
- Dos modos de transcripción: verbatim y clean.
- Formato de respuesta configurable: `json`, `text` o `verbose_json`; este último incluye segmentos, indicadores de truncado y marcas de tiempo por palabra en segundos.
- Alineación de transcripciones externas al audio (endpoint `/v1/audio/alignments`), con texto de hasta 4096 caracteres, devolviendo duración y tiempos por palabra.
- API HTTP propia del modelo, no compatible con la API de chat de OpenAI.
- Procesamiento de una grabación por petición; el servicio mantiene el modelo cargado entre solicitudes.
- Endpoints de salud (`/health`) y catálogo (`GET /v1/models`).

## Casos de uso

- Transcripción de archivos completos en 14 idiomas: el modelo procesa cada grabación mediante `POST /v1/audio/transcriptions` y devuelve el texto; con `verbose_json` se obtienen segmentos y marcas de tiempo por palabra, lo que permite construir subtítulos SRT/VTT de forma directa.
- Generación de borradores de subtítulos: el modo `verbose_json` aporta marcas de tiempo en segundos y flag de truncado, útil para pipelines de localización de vídeo que necesitan un borrador revisable por editores humanos.
- Alineación de transcripciones existentes: usando el endpoint `/v1/audio/alignments` con un texto de hasta 4096 caracteres, se obtienen los tiempos por palabra contra el audio, útil para sincronizar guiones de locución o subtítulos manuales con la grabación real.
- Procesamiento por lotes de archivo de audio en servidor: el servicio mantiene el modelo cargado y procesa un archivo por petición; con 976,8 s de audio en 4,341 s agregados (225,02× tiempo real medido sobre HTTP), es adecuado para transcripción masiva offline en entornos industriales.
- Evaluación de ASR en calidad de producción: el port reproduce 56/56 transcripciones y 1.883 marcas de tiempo exactas frente al runtime FP32 de referencia en 28 grabaciones públicas en dos modos, lo que permite usar esta implementación como sustituto fiel del modelo original cuando el objetivo es consistencia de salida.
- Transcripción de audio en tiempo casi real sobre hardware Tenstorrent: los 346,32× tiempo real en inferencia warmed (2936,70 s de audio en 8,480 s) permiten enfoques de transcripción de archivos largos sin esperas prolongadas, siempre que el P150 esté libre y el cliente envíe un archivo por petición.
- Integración en sistemas de actas y notas por reuniones grabadas: el soporte de 14 idiomas y de alineación permite transcribir y posteriormente cotejar la transcripción contra un documento de referencia con marcas de tiempo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks oficiales en la información disponible. El autor sí publica mediciones de rendimiento y verificación de fidelidad del port sobre Tenstorrent p150:

| Metric | P150 | Referencia FP32 |
|---|---:|---:|
| FLEURS evaluación separada, CER normalizada (256 clips) | 2,0422 % | 2,0379 % |
| Coincidencia exacta de transcripción frente a FP32 en 28 grabaciones en dos modos | 53/56 | Referencia |
| Throughput warmed en inferencia (256 clips, 2936,70 s de audio en 8,480 s) | 346,32× tiempo real | — |
| Throughput HTTP sobre loopback (976,8 s de audio en 4,341 s) | 225,02× tiempo real | — |
| Latencia mediana por petición HTTP | 73,99 ms | — |

## Requisitos de hardware

- Hardware objetivo exclusivo: Tenstorrent p150 (malla P150, grid completo de 11 × 10 workers), con driver funcional y 1 GiB de hugepages.
- Memoria: el checkpoint ocupa 4,3 GB, más un kernel cache y la imagen Docker (aproximadamente 846 MB comprimida).
- GPU recomendadas: no aplica; este paquete no está pensado para GPU NVIDIA/AMD, sino para Tenstorrent p150.
- Cabe en GPU consumer: no, el artefacto solo sirve para hardware Tenstorrent P150.
- Opciones de despliegue: `tt serve gegegi/cohere-transcribe-2.0-p150-tt` (a través de tt-cli) o `tt-model serve gegegi/cohere-transcribe-2.0-p150-tt` (a través de tt-model-manager). Requiere Docker y tt-model-manager con soporte `http-server` (versión fijada en el commit 16abb22d9a167c31a9082f4baeae079e9d0fea44).
- Primera ejecución: compila kernels para el dispositivo, con varios minutos de latencia hasta que el servidor registra `"event": "ready"`. El servicio escucha en el puerto 20000 (o el siguiente libre).
- Latencia y throughput: 73,99 ms de latencia mediana por petición HTTP en loopback; 225,02× tiempo real por HTTP; 346,32× tiempo real en inferencia warmed sin HTTP. El rendimiento varía con la carga de CPU del host, el audio y la red.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Se puede señalar únicamente que el paquete deriva del checkpoint oficial CohereLabs/cohere-transcribe-2.0, cuyo rendimiento en P150 (2,0422 % CER en FLEURS) se compara con la propia implementación FP32 de referencia (2,0379 %), con una diferencia de 0,0043 puntos.

## Limitaciones y advertencias

- El modelo solo funciona en hardware Tenstorrent p150 con el grid completo de 11 × 10 workers; no es desplegable en GPU convencionales con este paquete.
- La API HTTP expuesta es la propia del modelo, no la API de chat de OpenAI; los clientes que esperan el contrato OpenAI fallarán.
- Procesa una grabación por petición; no hay concurrencia interna documentada.
- La alineación de transcripciones está limitada a textos de hasta 4096 caracteres por petición.
- La compilación inicial de kernels tarda varios minutos; `tt-model check` no valida la inferencia real, solo la disponibilidad del servicio.
- El puerto HTTP debe exponerse únicamente a clientes de confianza según la model card del autor.
- La model card del port no detalla datos de entrenamiento, sesgos ni comportamiento en dominios acústicos distintos del evaluado.
- Riesgo de alucinación o transcripciones incorrectas en audio con ruido, solapamiento de hablantes o idiomas fuera de los 14 soportados: no se documenta en la información disponible.
- Licencia Apache 2.0: uso comercial permitido con atribución; el checkpoint original pertenece a Cohere Labs.
- El autor no proporciona métricas de rendimiento fuera del caso de audio por petición con idioma especificado y decodificación greedy.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gegegi/cohere-transcribe-2.0-p150-tt
- Pesos P150: https://huggingface.co/gegegi/cohere-transcribe-2.0-p150
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tt-cli y prerrequisitos: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- Evaluación del runtime P150 0.3.0 (árbol de ficheros): https://huggingface.co/gegegi/cohere-transcribe-2.0-p150/tree/e6fdfc4a1818dbdc7cc3e89bcd0510dbe1778f29
