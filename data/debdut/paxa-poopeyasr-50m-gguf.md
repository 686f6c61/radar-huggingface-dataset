# debdut/paxa-poopeyasr-50m-gguf

## Resumen

Paxa PoopeyASR-50M (GGUF F16) es una conversion sin cuantizar a formato GGUF del modelo de reconocimiento automatico del habla `paxalabs/paxa-poopeyasr-50m`, publicado por el usuario debdut en Hugging Face. Se trata de un modelo ASR de 50,5 millones de parametros disenado para transcribir audio en tailandes e ingles, con soporte explicito para code-switching entre ambos idiomas, variante isan y transcripcion en streaming con marcas de tiempo.

El modelo emplea una arquitectura propia denominada `paxa` en los metadatos GGUF, con un frontend mel embebido (16 kHz, n_fft 400, hop_length 160, 128 bandas mel) y un vocabulario de 100 caracteres que cubre el bloque Unicode tailandes, el alfabeto latino en minusculas, espacio y apostrofo. Su relevancia practica radica en el bajo coste computacional (50M de parametros, fichero de 101,42 MB) y en el soporte de streaming por chunks de 640 ms, lo que lo hace apto para despliegues en dispositivos con recursos limitados.

Es importante senalar que, segun la propia model card, el runtime `transcribe-cpp` todavia no implementa la arquitectura `paxa`, por lo que la inferencia GGUF no esta disponible actualmente en esa herramienta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `paxa` (ASR con frontend mel embebido; no se detalla si es transformer, conformer o hibrida) |
| Parametros totales | 50.557.915 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio por chunks de 640 ms en streaming) |
| Tipos de cuantizacion | F16 sin cuantizar (unico fichero publicado: `paxa-poopeyasr-50m-f16.gguf`) |
| Idiomas soportados | tailandes (th), ingles (en); variante isan; code-switching th-en |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | GGUF (274 tensores, 101,42 MB) |

Metadatos adicionales del fichero GGUF:

| Campo | Valor |
|---|---|
| `general.architecture` | `paxa` |
| `stt.variant` | `f16` |
| `stt.capability.streaming` | `true` |
| `stt.capability.timestamps` | `true` |
| `stt.paxa.chunk_ms` | 640 |
| `stt.paxa.back_chunks` | 12 |
| `stt.paxa.slots` | 8 |
| `stt.paxa.cut_hidden` | [1024, 512] |
| `stt.frontend.type` | `mel` |
| Frecuencia de muestreo | 16000 Hz |
| `n_fft` | 400 |
| `hop_length` | 160 |
| `num_mels` | 128 |
| Vocabulario | 100 caracteres (`<blank>`, `<unk>`, espacio, apostrofo, `a-z`, bloque Unicode tailandes) |

## Arquitectura y entrenamiento

La arquitectura registrada en los metadatos GGUF es `paxa`, una arquitectura propia del autor original (paxalabs). El modelo integra un frontend de extraccion de caracteristicas mel (filtro mel y ventana embebidos en F32 dentro del propio GGUF), lo que permite procesar audio a 16 kHz sin dependencias externas de preprocesado. Los parametros `cut_hidden = [1024, 512]` y `slots = 8` sugieren un mecanismo de atencion o memoria con ranuras limitadas para el modo streaming, aunque la model card no describe en detalle la topologia interna.

No se dispone de informacion sobre el numero de tokens de audio utilizados en el entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras optimizaciones. Tampoco se documentan innovaciones tecnicas mas alla del soporte de streaming por chunks de 640 ms con 12 chunks de historial (`back_chunks = 12`) y marcas de tiempo.

## Capacidades

- Reconocimiento automatico del habla (ASR) en tailandes e ingles.
- Code-switching tailandes-ingles dentro de una misma locucion.
- Soporte de la variante dialectal isan.
- Transcripcion en streaming con procesamiento por chunks de 640 ms.
- Generacion de marcas de tiempo (timestamps) por segmento.
- Salida a nivel de caracter con vocabulario de 100 simbolos (incluye script tailandes y latino).
- Inferencia de bajo coste (50M de parametros) apta para entornos con recursos limitados.
- No se documenta soporte de tool calling, agentes, vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripcion de reuniones y llamadas bilingues tailandes-ingles: el modelo gestiona code-switching de forma nativa, por lo que puede transcribir conversaciones donde los hablantes alternan ambos idiomas sin segmentacion manual previa.
- Subtitulado en tiempo real: el soporte de streaming con chunks de 640 ms y marcas de tiempo permite generar subtitulos incrementales en aplicaciones de video o retransmisiones.
- Atencion al cliente en tailandes: con 50M de parametros puede desplegarse en servidores modestos o en el borde para transcribir llamadas de soporte y alimentar sistemas de analitica posterior.
- Procesamiento de audio en dispositivos con recursos limitados: el fichero de 101,42 MB en F16 cabe en memoria de sistemas embebidos o moviles, lo que facilita la transcripcion offline.
- Analisis de contenido en dialecto isan: util para archivado o indexacion de material audiovisual regional en Tailandia.
- Pipelines de accesibilidad: generacion de transcripciones para personas con discapacidad auditiva en contenido en tailandes o ingles.
- Extraccion de texto para busqueda y mineria de datos: transcripcion masiva de podcasts o archivos de audio para indexacion y recuperacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 101,42 MB para los pesos en F16, mas overhead del runtime y buffers de audio; en la practica, menos de 500 MB en total.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU y dispositivos embebidos.
- Opciones de despliegue: GGUF es compatible nominalmente con llama.cpp y derivados, pero la model card advierte de que `transcribe-cpp` todavia no implementa la arquitectura `paxa` (`load failed: unsupported architecture`), por lo que la inferencia GGUF no esta disponible actualmente en esa herramienta. El modelo original `paxalabs/paxa-poopeyasr-50m` en formato nativo seria la via de despliegue operativa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto / streaming | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Paxa PoopeyASR-50M (GGUF F16) | 50,5M | th, en (isan, code-switching) | Streaming por chunks de 640 ms, timestamps | CC-BY-SA-4.0 | GGUF en HF; runtime GGUF aun no soportado en `transcribe-cpp` |
| Whisper tiny | 39M | Multilingue (~99 idiomas) | Ventana de 30 s, sin streaming nativo | MIT | Ampliamente soportado en multiples runtimes |
| Whisper base | 74M | Multilingue (~99 idiomas) | Ventana de 30 s, sin streaming nativo | MIT | Ampliamente soportado en multiples runtimes |
| Modelos ASR tailandeses especificos | no disponible | th | no disponible | no disponible | no disponible |

La comparativa con Whisper se ofrece como referencia de categoria (ASR de ~50-75M de parametros), pero no se dispone de datos de rendimiento comparativo para Paxa PoopeyASR-50M.

## Limitaciones y advertencias

- La arquitectura `paxa` no esta implementada en `transcribe-cpp`, por lo que el fichero GGUF no puede cargarse en ese runtime actualmente.
- Solo se publica una variante F16 sin cuantizar; no hay versiones Q4, Q8 u otras que reduzcan aun mas el tamano.
- La licencia CC-BY-SA-4.0 exige atribucion y compartir bajo la misma licencia las obras derivadas, lo que puede condicionar el uso comercial y la redistribucion.
- El modelo cubre unicamente tailandes e ingles (con variante isan); no se documenta soporte para otros idiomas.
- No se han publicado benchmarks, por lo que no es posible evaluar la calidad de transcripcion frente a alternativas.
- No se documenta el dataset de entrenamiento ni posibles sesgos, lo que limita la evaluacion de robustez ante acentos, ruido o dominios especificos.
- Riesgo de alucinacion en ASR: no se dispone de informacion sobre tasas de error o comportamiento ante audio silencioso o ruidoso.
- El chunk de streaming es de 640 ms con 12 chunks de historial; la latencia minima y el comportamiento en tiempo real no estan documentados.
- El numero de descargas y likes es 0 en el momento de la consulta, lo que indica un modelo recien publicado y sin validacion comunitaria.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/debdut/paxa-poopeyasr-50m-gguf
- Modelo original: https://huggingface.co/paxalabs/paxa-poopeyasr-50m
