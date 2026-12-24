# mrrtmob/kiri-asr-medium

## Resumen

Kiri ASR Medium es una coleccion de modelos de reconocimiento automatico de voz (ASR) en streaming, desarrollados por mrrtmob y publicados en Hugging Face bajo el identificador `mrrtmob/kiri-asr-medium`. Su objetivo es ofrecer transcripcion incremental en tiempo real enteramente en el dispositivo, sin necesidad de GPU ni conexion a internet una vez descargado el modelo. Se distribuye como modelos independientes por idioma (khmer-ingles, ingles, chino simplificado y vietnamita), cada uno con ficheros ONNX en precision completa y cuantizacion INT8.

El modelo principal, khmer-ingles, emplea una arquitectura Zipformer transducer causal de 66,5 millones de parametros, disenada para inferencia streaming con chunks configurables. Ademas de transcribir, genera puntuacion y mayusculas en ingles directamente durante la decodificacion, sin modelo auxiliar de restauracion de puntuacion. Funciona aproximadamente 10 veces mas rapido que el tiempo real en la CPU de un portatil.

Es relevante ahora porque cubre una combinacion de idiomas poco frecuente en ASR open source (khmer junto a ingles, chino y vietnamita) con despliegue sencillo en Python, JavaScript, Node.js y navegador, y porque la edicion Community esta disponible para uso personal e investigacion bajo licencia CC BY-NC 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Streaming Zipformer Transducer (codificador causal Zipformer, decodificador stateless y joiner) |
| Parametros totales | 66,5 millones (66.475.102 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (streaming por chunks configurables; audio de entrada a 16 kHz mono, 80 bins log-mel, 100 frames/s) |
| Tipos de cuantizacion | Precision completa y INT8 (ficheros ONNX) |
| Idiomas soportados | Khmer, ingles, chino simplificado y vietnamita (la model card declara km y en como idiomas principales; los tags incluyen km, en, zh y vi) |
| Licencia | CC BY-NC 4.0 |
| Formato de pesos | ONNX y safetensors |

Detalles adicionales del codificador Zipformer: 6 stacks con 2, 2, 3, 4, 3 y 2 capas respectivamente, dimensiones de 192, 256, 384, 512, 384 y 256, y dimensiones feed-forward de 512, 768, 1024, 1536, 1024 y 768.

## Arquitectura y entrenamiento

El modelo khmer-ingles usa una arquitectura Zipformer transducer causal optimizada para inferencia streaming. El codificador procesa las caracteristicas acusticas de forma incremental manteniendo informacion contextual de chunks anteriores; un decodificador stateless y un joiner predicen los tokens siguientes sin requerir la secuencia completa de audio. Esta combinacion permite transcripcion en tiempo real con tamano de chunk configurable y un compromiso ajustable entre precision y latencia.

La entrada acustica son caracteristicas log-mel de 80 bins a 100 frames por segundo desde audio mono a 16 kHz. Cada directorio de idioma contiene un modelo independiente completo (arquitectura, tamano y rendimiento pueden variar por idioma). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Reconocimiento de voz en streaming con resultados incrementales a medida que llega el audio.
- Transcripcion de ficheros completos (WAV, FLAC, OGG y MP3 a distintas frecuencias de muestreo) y de audio en directo (microfono, llamadas, WebSockets).
- Generacion de puntuacion y mayusculas en ingles integrada en la decodificacion en el modelo khmer-ingles, incluidos signos khmer (`។`, `៕`, `៖`) y signos comunes (`?`, `!`, `,`, `.`).
- Inferencia en CPU sin GPU y funcionamiento offline tras la descarga inicial.
- Despliegue en Python, JavaScript, Node.js y navegadores web con procesamiento local del audio.
- Modelos dedicados por idioma (km, en, zh, vn) con descarga y cache selectivas.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla del ASR.

## Casos de uso

- Subtitulado en directo de reuniones y videollamadas: el modo streaming con `create_stream()` y `feed()` permite emitir transcripciones parciales mientras se habla, con chunks de audio a 16 kHz.
- Actas automaticas de entrevistas o clases en khmer e ingles: el modelo khmer-ingles genera puntuacion y mayusculas durante la decodificacion, lo que reduce el postprocesado necesario en documentos finales.
- Dictado offline en aplicaciones de escritorio o moviles: al ejecutarse en CPU y sin red, es adecuado para entornos con requisitos de privacidad donde el audio no puede salir del dispositivo.
- Transcripcion en navegador con `kiri-asr-js`: el audio se procesa localmente y se actualiza la interfaz con `onPartial`, util para formularios web o herramientas de accesibilidad.
- Procesado por lotes de grabaciones historicas: `transcribe()` admite WAV, FLAC, OGG y MP3, lo que permite digitalizar archivos existentes sin infraestructura GPU.
- Atencion al cliente en vietnamita o chino simplificado: los modelos dedicados `vn` y `zh` permiten transcribir llamadas o mensajes de voz con un error de caracter del 10,79% y 10,68% respectivamente en FLEURS con beam search.
- Investigacion en ASR de bajos recursos para khmer: el codigo fuente y los pesos ONNX permiten reproducir y adaptar el pipeline Zipformer transducer.

## Benchmarks y rendimiento

| Modelo | Conjunto de evaluacion | Metrica | Resultado |
|---|---|---|---|
| Kiri ASR Medium (en) | FLEURS English test | CER (greedy) | 5,89% |
| Kiri ASR Medium (en) | FLEURS English test | CER (beam search) | 5,53% |
| Kiri ASR Medium (zh) | FLEURS test | CER (beam search) | 10,68% |
| Kiri ASR Medium (vn) | FLEURS test | CER (beam search) | 10,79% |

La model card indica que el modelo khmer-ingles corre aproximadamente 10 veces mas rapido que el tiempo real en la CPU de un portatil. No se han publicado resultados de benchmarks para el modelo khmer-ingles en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo esta disenado para ejecutarse sin GPU; la model card no especifica requisitos minimos de CPU ni de RAM.
- VRAM estimada: no disponible; al ser inferencia en CPU, no requiere VRAM dedicada.
- GPU recomendadas: no disponibles; no se documenta uso de GPU.
- Compatibilidad con GPU de consumo: irrelevante por diseno, ya que el objetivo es CPU y on-device.
- Opciones de despliegue: paquete Python `kiri-asr` (instalacion desde GitHub), paquete JavaScript `kiri-asr-js` para Node.js y navegador, y ficheros ONNX directamente (precision completa e INT8).
- Latencia y throughput: aproximadamente 10 veces mas rapido que el tiempo real en la CPU de un portatil para el modelo khmer-ingles; no se proporcionan cifras de latencia por chunk ni throughput absoluto.
- Tamano del repositorio: 1,6 GB (incluye los modelos de todos los idiomas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kiri ASR Medium | 66,5 M | Streaming por chunks (Zipformer transducer causal) | km, en, zh, vi | CC BY-NC 4.0 | Hugging Face y GitHub (Python/JS) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos sobre modelos alternativos de la misma categoria para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial sin licencia adicional; el autor remite a KiriTTS para soluciones de produccion y licencia comercial del modelo khmer-ingles.
- La puntuacion es fiable en finales de frase, pero las comas, el habla informal y algunas emisiones en ingles presentan puntuacion menos consistente.
- Riesgo de alucinacion y errores de transcripcion inherente a modelos ASR, especialmente en audio ruidoso o acentos no representados en el entrenamiento; no se documentan tasas de error para el modelo khmer-ingles.
- Cada idioma requiere un modelo independiente; no hay un unico modelo multilingue con conmutacion automatica de idioma documentada.
- No se especifican sesgos conocidos, composicion del dataset de entrenamiento ni cobertura de acentos o dialectos.
- El modelo esta orientado a streaming causal, lo que puede implicar menor precision que modelos no causales de mayor tamano.
- La descarga inicial requiere conexion a internet; el funcionamiento offline es posterior al cacheo local.

## Enlaces

- Hugging Face: https://huggingface.co/mrrtmob/kiri-asr-medium
- Codigo fuente: https://github.com/mrrtmob/kiri-asr
- Paquete JavaScript: https://github.com/mrrtmob/kiri-asr-js
- Sitio web y licencias comerciales: https://kiritts.com
