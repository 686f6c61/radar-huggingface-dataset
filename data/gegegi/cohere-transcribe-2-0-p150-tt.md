# gegegi/cohere-transcribe-2.0-p150-tt

## Resumen

`gegegi/cohere-transcribe-2.0-p150-tt` es un paquete de despliegue para hardware Tenstorrent p150 del modelo de reconocimiento automático del habla Cohere Transcribe 2.0, desarrollado originalmente por Cohere Labs y portado de forma independiente por el usuario gegegi. El modelo subyacente es un reconocedor de voz de 2.000 millones de parámetros que combina un codificador FastConformer con un decodificador autorregresivo, capaz de transcribir audio en 14 idiomas y de devolver marcas de tiempo por palabra o alinear una transcripción existente con el audio.

El repositorio no contiene pesos nuevos: según la model card, el checkpoint y los tokenizadores son los originales de Cohere Labs, y el paquete se limita a empaquetar el modelo para su ejecución en la malla P150 de Tenstorrent mediante `tt-model-manager` 0.1.0 (esquema de manifiesto 5.1). Expone el servidor HTTP propio del modelo en el puerto 20000, con endpoints de transcripción y alineación, y no una API de chat compatible con OpenAI.

Su relevancia es acotada pero específica: permite ejecutar un ASR de 2B parámetros sobre aceleradores Tenstorrent en lugar de GPU, con un rendimiento medido de 225× tiempo real en respuestas JSON por loopback y una tasa de error de caracteres normalizada del 2,0422 % en FLEURS, prácticamente idéntica a la referencia en FP32 (2,0379 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador FastConformer + decodificador autorregresivo |
| Parametros totales | 2B (según model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la alineación acepta texto de hasta 4096 caracteres) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 14: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | apache-2.0 |
| Formato de pesos | Checkpoint de 4,3 GB descargado desde `gegegi/cohere-transcribe-2.0-p150` (commit `e6fdfc4a1818dbdc7cc3e89bcd0510dbe1778f29`); formato concreto no disponible |

## Arquitectura y entrenamiento

El modelo base es un sistema híbrido de reconocimiento del habla: un codificador FastConformer procesa el audio y un decodificador autorregresivo genera la secuencia de tokens de texto. Esta combinación es habitual en ASR moderno porque el codificador convolucional-aumentado con atención captura dependencias locales y globales del espectro, mientras que el decodificador autorregresivo modela el lenguaje de salida y permite condicionar por idioma y por modo de transcripción (`verbatim` o `clean`).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original de Cohere Labs. Tampoco se documentan innovaciones de decodificación especulativa ni mecanismos de atención lineal. El paquete de gegegi no modifica el checkpoint ni los tokenizadores; su aportación es el empaquetado para Tenstorrent p150 y el servidor HTTP que expone las capacidades del modelo.

## Capacidades

- Transcripción de audio completo en 14 idiomas, con selección automática de idioma si se omite el parámetro `language`.
- Dos modos de transcripción: `verbatim` (literal) y `clean` (limpio).
- Formatos de respuesta: `json` (texto), `text` (texto plano) y `verbose_json` (segmentos, indicadores de truncamiento y marcas de tiempo por palabra en segundos).
- Alineación de una transcripción externa con el audio mediante `POST /v1/audio/alignments`, aceptando hasta 4096 caracteres de texto.
- Devolución de duración del audio y tiempos por palabra.
- Procesamiento de un archivo cada vez, con el modelo cargado de forma persistente en el servicio.
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades de visión o audio generativo.

## Casos de uso

- Subtitulado y generación de borradores de caption: el endpoint `POST /v1/audio/transcriptions` con `response_format=verbose_json` devuelve segmentos y marcas de tiempo por palabra en segundos, lo que permite construir ficheros de subtítulos con sincronización fina sin post-procesado adicional.
- Alineación de transcripciones existentes: `POST /v1/audio/alignments` acepta un texto de hasta 4096 caracteres y devuelve los tiempos por palabra, útil para sincronizar guiones, entrevistas transcritas manualmente o locuciones de doblaje.
- Transcripción multilingüe de reuniones y grabaciones: los 14 idiomas cubiertos (incluido español, alemán, francés, japonés, coreano y chino) permiten procesar grabaciones corporativas sin cambiar de modelo, y la detección automática de idioma simplifica el enrutado cuando el idioma no se conoce a priori.
- Archivado y búsqueda de audio: el servicio mantiene el modelo cargado y procesa archivos secuencialmente, con una latencia mediana de 73,99 ms por petición en loopback, adecuado para pipelines de indexación por lotes donde el throughput importa más que la concurrencia.
- Evaluación comparativa de hardware: al reproducir exactamente los 56 transcripts y las 1883 marcas de tiempo del port standalone 0.3.0, sirve como referencia de validación para medir el rendimiento de la malla P150 frente a la implementación en FP32.
- Procesamiento de audio en entornos con aceleradores Tenstorrent: cuando la infraestructura disponible es un P150 y no hay GPU, este paquete ofrece una vía de despliegue con `tt serve gegegi/cohere-transcribe-2.0-p150-tt` y un servidor HTTP accesible en el puerto 20000.
- Limpieza de transcripciones: el parámetro `transcript_mode=clean` permite obtener salidas sin muletillas ni artefactos de habla espontánea, útil para generar actas o documentos a partir de audio.

## Benchmarks y rendimiento

| Test | P150 | Referencia FP32 |
|---|---:|---:|
| FLEURS, evaluación separada, tasa de error de caracteres normalizada (256 clips) | 2,0422 % | 2,0379 % |
| Coincidencias exactas de transcripción frente a FP32 en 28 grabaciones y dos modos | 53/56 | Referencia |

Datos adicionales de rendimiento publicados en la model card:

- En 256 clips, el runtime procesó 2936,70 segundos de audio en 8,480 segundos (346,32× tiempo real), usando la mediana de tiempo por archivo.
- En respuestas JSON de texto plano por loopback, 976,8 segundos de audio se procesaron en 4,341 segundos en agregado (225,02× tiempo real), con latencia mediana de 73,99 ms por petición.
- La evaluación del runtime P150 0.3.0 usó decodificación greedy, idioma especificado y una grabación por petición; los tiempos en Python excluyen HTTP, compilación y arranque.
- El servicio HTTP reprodujo los 56 transcripts y las 1883 marcas de tiempo del port standalone 0.3.0 sobre 28 grabaciones públicas en 14 idiomas y ambos modos de transcripción, verificando también recuentos de tokens, límites de segmento y truncamiento.

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent p150 (malla `P150`), con la rejilla completa de 11 × 10 workers, driver operativo y 1 GiB de hugepages.
- VRAM: no aplica; el modelo se ejecuta sobre el acelerador Tenstorrent, no sobre GPU.
- GPU recomendadas: no aplica para este paquete. El modelo base podría ejecutarse en GPU con otras implementaciones, pero este repositorio está empaquetado exclusivamente para p150.
- Almacenamiento: imagen Docker de aproximadamente 846 MB comprimida, checkpoint de 4,3 GB y caché de kernels; el repositorio ocupa 0,8 GB.
- Despliegue: `tt serve gegegi/cohere-transcribe-2.0-p150-tt` (requiere Tenstorrent CLI, `uv tool install tenstorrent`) o `tt-model serve gegegi/cohere-transcribe-2.0-p150-tt` con `tt-model-manager` en el commit `16abb22d9a167c31a9082f4baeae079e9d0fea44` o posterior con soporte de `http-server`.
- Puerto: 20000 por defecto, o el siguiente libre; el servicio debe restringirse a clientes de confianza.
- Arranque: la primera ejecución compila kernels para el dispositivo y tarda varios minutos; el servicio está listo cuando registra `"event": "ready"`.
- Throughput y latencia: 225,02× tiempo real en respuestas JSON por loopback y 346,32× tiempo real en la evaluación del runtime en Python; la latencia mediana por petición es de 73,99 ms. El rendimiento varía con la carga de CPU, el audio y la red.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gegegi/cohere-transcribe-2.0-p150-tt` | 2B | No disponible | FLEURS CER 2,0422 % (P150) | apache-2.0 | Solo Tenstorrent p150 |
| `CohereLabs/cohere-transcribe-2.0` | 2B | No disponible | FLEURS CER 2,0379 % (FP32) | apache-2.0 | Checkpoint original en Hugging Face |
| `gegegi/cohere-transcribe-2.0-p150` | 2B | No disponible | Runtime standalone 0.3.0, 346,32× tiempo real | apache-2.0 | Port standalone para p150 |

La comparativa se limita a las variantes del mismo modelo base, ya que la información disponible no incluye otros sistemas ASR comparables con datos verificables. Frente al checkpoint original de Cohere Labs, el paquete `-tt` añade el empaquetado y el servidor HTTP para p150 con una degradación mínima en la métrica de error (0,0043 puntos porcentuales en FLEURS). Frente al port standalone `-p150`, añade la capa de servicio HTTP y la gestión mediante `tt-model-manager`.

## Limitaciones y advertencias

- El paquete está restringido a hardware Tenstorrent p150; no funciona en GPU ni en CPU sin otra implementación del modelo base.
- El servidor HTTP expone la API propia del modelo, no una API de chat compatible con OpenAI; los clientes que esperen el esquema de OpenAI fallarán.
- Procesa un solo archivo cada vez; no hay concurrencia ni batching documentado.
- `tt-model check` solo verifica la disponibilidad del servicio de reconocimiento del habla, no la corrección de la inferencia; hay que usar los ejemplos de audio para probar el funcionamiento real.
- La alineación acepta como máximo 4096 caracteres de texto por petición.
- No se documentan sesgos conocidos del modelo base ni tasas de alucinación específicas para ASR.
- El rendimiento medido se obtuvo con la CPU del host compartida con otra carga y excluyendo arranque y compilación; el throughput real puede variar.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `CohereLabs/cohere-transcribe-2.0` y del runtime de Tenstorrent.
- El puerto HTTP debe quedar accesible solo a clientes de confianza; no se documenta autenticación.
- No hay información sobre cuantización ni sobre el formato exacto de los pesos más allá del tamaño del checkpoint (4,3 GB).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gegegi/cohere-transcribe-2.0-p150-tt
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Pesos del port p150: https://huggingface.co/gegegi/cohere-transcribe-2.0-p150
- Evaluación del runtime P150 0.3.0: https://huggingface.co/gegegi/cohere-transcribe-2.0-p150/tree/e6fdfc4a1818dbdc7cc3e89bcd0510dbe1778f29
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tt-model-manager (commit probado): https://github.com/tenstorrent/tt-model-manager/tree/16abb22d9a167c31a9082f4baeae079e9d0fea44
- Tenstorrent CLI y prerrequisitos: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
