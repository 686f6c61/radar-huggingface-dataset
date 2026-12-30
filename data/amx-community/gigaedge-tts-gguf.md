# amx-community/GigaEdge-TTS-GGUF

## Resumen

GigaEdge-TTS-GGUF es la conversion a formato GGUF del componente de sintesis de voz de ai-sage/GigaEdge-Models, una familia VITS compacta para ruso con caracteristicas de prosodia extraidas de un modelo BERT. Incluye dos voces integradas (`voice_1` femenina y `voice_2` masculina) y un modulo propio de preparacion de texto en ruso que normaliza numeros, fechas, unidades, abreviaturas, palabras en latin, acentos y homografos. La conversion la mantiene amx-community y esta integrada en audio.cpp (familia `gigaedge_tts`) desde el PR #1488, con soporte para descarga de paquetes y caches de grafo acotadas en el PR #1514.

El paquete ocupa 0,6 GB en el repositorio y ofrece tres variantes: el modelo completo en F32 (306 MB, recomendado), F16 (208 MB) y una variante solo de texto en ruso (108 MB). El modelo esta pensado para inferencia en CPU sin GPU: con 4 hilos sobre un Xeon Gold 5412U alcanza un factor de tiempo real de 0,031 (0,080 con 1 hilo), mas rapido que el SDK original de ONNX Runtime. Su relevancia actual radica en que permite ejecutar TTS ruso de calidad en hardware modesto con dependencias minimas y licencias permisivas (MIT en los pesos de voz).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (familia de sintesis extremo a extremo) con caracteristicas de prosodia BERT (primera capa de ruBert-base) |
| Parametros totales | No disponible (no se indica el recuento en la informacion proporcionada) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de TTS, no de lenguaje) |
| Tipos de cuantizacion | F32 (precisión original) y F16 (matrices F16, vectores F32) |
| Idiomas soportados | Ruso (`ru`) |
| Licencia | MIT (pesos de voz, modelo de pausas, configuracion, reglas y tablas de texto); componentes Apache-2.0 y MIT en el BERT y modelos de acento/homografos |
| Formato de pesos | GGUF (compatible con libreria audio.cpp) |
| Tamano del repositorio | 0,6 GB |
| Frecuencia de muestreo de salida | 24 kHz mono |
| Voces integradas | `voice_1` (femenina), `voice_2` (masculina) |

## Arquitectura y entrenamiento

El modelo es una sintetizador VITS (arquitectura de texto a mel-espectrograma a forma de onda en un solo paso, con flujo normalizador y decodificador de voz) que incorpora un modulo BERT para modelar la prosodia. Ese modulo usa la primera capa de `ai-forever/ruBert-base` y su vocabulario bajo licencia Apache-2.0. El backend incluye tambien tablas de texto en ruso, un modelo de pausas, reglas de interrogacion y modelos de acento y homografos procedentes de RUAccent (MIT) y Silero Stress (MIT). Los datos y pesos de voz se distribuyen bajo licencia MIT, igual que el modelo base `ai-sage/GigaEdge-Models`.

Los datos exactos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. La conversion a GGUF se realizo con `tools/gguf/gigaedge_tts_convert.py` de audio.cpp: se leyeron inicializadores ONNX sin ejecutar codigo del modelo, se nombraron los pesos anonimos por capa, se des-cuantizaron los pesos int8 de los modelos de texto y los datos textuales se almacenaron como sidecars. La validacion frente al SDK oficial de Salute Developers con ONNX Runtime mostro igualdad de duraciones en 2228 de 2228 casos por voz, error relativo L2 en audio de como maximo 4e-5 por etapa y correlacion de como minimo 0,999998 de extremo a extremo en 12 frases con 2 voces. La versión F16 difiere de F32 en un 2-3 % de error relativo L2 en el audio, con las mismas duraciones y correlacion de como minimo 0,9994, y no es mas rapida en CPU.

## Capacidades

- Sintesis de voz en ruso con dos voces integradas (`voice_1` femenina y `voice_2` masculina).
- Normalizacion automatica de texto ruso: numeros, fechas, unidades, abreviaturas, palabras en latin, acentuacion, homografos y pausas.
- Control de prosodia mediante opciones de peticion: `voice_id`, `speed`, `gain_db`, `noise_scale`, `noise_scale_w`, `seed` y `sentence_pause_ms`.
- Acento forzado en texto mediante el prefijo `+` delante de la vocal correspondiente.
- Salida de audio a 24 kHz mono en formato WAV.
- Modo solo texto (`gigaedge-text-ru-f32.gguf`) que prepara texto ruso (normalizacion y marcas de acento U+0301) para otros modelos como Qwen3-TTS o CosyVoice3, sin generar voz.
- Ejecucion en CPU sin GPU con `audiocpp_cli` (familia `gigaedge_tts`), con soporte de hilos configurable.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso, vision, audio de entrada ni modo thinking: es un modelo de sintesis de voz puro.

## Casos de uso

- Narracion de contenido en ruso para audiolibros y articulos: el modelo convierte texto normalizado (incluyendo fechas y numeros) a voz con dos timbres disponibles, ejecutandose en CPU a un factor de tiempo real de 0,03-0,08, lo que permite generar horas de audio en hardware sin GPU.
- Asistentes de voz locales en espanol-agnosticos, despliegues en entornos sin GPU como mini-PCs o servidores ARM: la dependencia es minima (audio.cpp), sin necesidad de Python ni de frameworks pesados.
- Generacion de avisos y notificaciones habladas en aplicaciones de produccion (alarmas, recordatorios, resumenes): el modelo normaliza fechas, horas y cantidades, y permite ajustar velocidad y pausas por frase.
- Prototipado de pipelines de TTS multilingue: el paquete `gigaedge-text-ru-f32.gguf` se puede configurar como normalizador de texto para CovyVoice3 o Qwen3-TTS (este ultimo requiere un adaptador entrenado en marcas de acento), reutilizando el trabajo de normalizacion rusa.
- Evaluacion de modelos TTS en investigacion: con precision F32 y validacion documentada contra el SDK de referencia (L2 <= 4e-5 por etapa, correlacion >= 0,999998), sirve como linea base reproducible para comparar otras aproximaciones.
- Despliegue de locutor virtual en aplicaciones de juego o simulacion: dos voces integradas y control de `noise_scale` y `seed` permiten generar variacion de entonacion y reproducir la misma locucion de forma determinista.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Igualdad de duraciones frente al SDK | 2228 / 2228 casos por voz |
| Error relativo L2 de audio por etapa | <= 4e-5 |
| Correlacion de extremo a extremo (12 frases x 2 voces) | >= 0,999998 |
| Eficiencia de F16 frente a F32 | Error relativo L2 2-3 %, mismas duraciones, correlacion >= 0,9994 |
| Velocidad de sintesis (1 hilo, Xeon Gold 5412U) | Factor de tiempo real 0,080 (SDK: 0,128) |
| Velocidad de sintesis (4 hilos, Xeon Gold 5412U) | Factor de tiempo real 0,031 (SDK: 0,090) |
| Velocidad de sintesis (1 hilo, Ryzen 9 5950X) | Factor de tiempo real 0,108 (SDK: 0,147) |
| Velocidad de sintesis (4 hilos, Ryzen 9 5950X) | Factor de tiempo real 0,039 (SDK: 0,097) |
| Memoria residua maxima (RSS) | 0,50 GB |

No se han publicado resultados de benchmarks estandar (como MOS, UTMOS, CER o WER) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no aplica en el caso previsto (inferencia en CPU). En GPU no se documentan requisitos; el modelo completo en F32 ocupa 306 MB en disco y en memoria el proceso completo ronda 0,50 GB de RSS.
- GPU recomendadas: no se especifican; la conversion esta orientada a CPU. Cualquier GPU con soporte de audio.cpp se podria usar, pero no hay datos publicados de rendimiento.
- Comportamiento en GPU de consumo: no disponible.
- Despliegue: `audiocpp_cli` (libreria audio.cpp, familia `gigaedge_tts`); tambien en la rama `amx` del fork amx-community/audio.cpp. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato VITS.
- Latencia y throughput: factor de tiempo real de 0,031 (4 hilos) y 0,080 (1 hilo) en Xeon Gold 5412U; 0,039 y 0,108 en Ryzen 9 5950X. El SDK de ONNX Runtime da 0,090/0,128 y 0,097/0,147 en las mismas configuraciones.
- Configuracion recomendada: precision F32, ya que F16 reduce el tamano (208 MB frente a 306 MB) pero no acelera la inferencia en CPU y degrada entre un 2 % y un 3 % la fidelidad del audio.
- Nota sobre los diccionarios CC BY-SA: los GGUF no incluyen `yo.dict` ni `morph.dict`; si se desea el modo estricto de normalizacion hay que descargar la revision `d73a095e` del repositorio original y apuntar `gigaedge_tts.text_data_path` al directorio correspondiente. Sin ellos, en 4 de 462 frases de texto ruso mixto el resultado difiere en la mascara de "ё" o en la concordancia de numerales.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GigaEdge-TTS-GGUF | VITS + prosodia BERT (TTS ruso) | 306 MB (F32) | No aplica | RMT 0,031-0,080 en CPU (datos del autor) | MIT (componentes Apache-2.0 y MIT) | Hugging Face, audio.cpp |
| GigaEdge-Models (original, ai-sage) | Mismo modelo en formato original (ONNX) | No disponible | No aplica | SDK: RMT 0,090-0,128 | MIT | Hugging Face |
| Silero Stress | Modelo de acentos/homografos (sin voz) | No disponible | No aplica | No disponible | MIT | Uso como componente |
| Qwen3-TTS-12Hz-1.7B (con adaptador de acento ruso) | TTS generativo ruso | 1.700 millones de parametros (adaptador LoRA mencionado) | No aplica | No disponible | No disponible | Hugging Face |

Los modelos comparables de la misma categoria no estan documentados en la informacion proporcionada; las filas de Silero Stress y Qwen3-TTS solo se mencionan como componentes o consumidores del normalizador de texto de este paquete.

## Limitaciones y advertencias

- Idioma: el modelo esta entrenado solo para ruso; no se documenta soporte para otros idiomas.
- Sin diccionarios CC BY-SA: los GGUF no incluyen `yo.dict` ni `morph.dict` porque su licencia CC BY-SA 4.0 obligaria a extenderla a la base de datos derivada. Sin ellos, la normalizacion funciona en modo suave con diferencias menores (4 de 462 frases).
- Requisito de revision fija: el comando de descarga del modelo base necesita `--revision d73a095e...` para obtener los datos de texto originales; otras revisiones podrian cambiar.
- Riesgo de alucinacion y errores de pronunciacion: al ser un sintetizador, no aplica la alucinacion de contenido, pero si puede producir lecturas incorrectas de homografos y abreviaturas cuando el texto no recibe las marcas de acento o se usa sin los diccionarios completos.
- Etiquetas de formato: los acentos forzados se indican con `+` delante de la vocal y las marcas de acento se codifican como U+0301; los modelos consumidores deben soportarlas o fallaran (Qwen3-TTS requiere un adaptador entrenado en ellas).
- Licencia: el paquete de pesos es MIT, pero las atribuciones de los componentes originales (BERT Apache-2.0, RUAccent MIT, Silero Stress MIT, diccionarios derivados de OpenCorpora/Wiktionary/Hunspell/FrequencyWords) deben conservarse segun el `NOTICE` embebido.
- No es un modelo de lenguaje: no permite generacion de texto, razonamiento, codigo ni tool calling; no debe evaluarse con benchmarks de LLM.
- Entorno de ejecucion: la variante solo de texto para Qwen3-TTS y Qwen-TTS funciona unicamente en el fork amx-community/audio.cpp (rama `amx`), no en audio.cpp upstream.
- Rendimiento de F16: reduce el tamano un 22 % pero no acelera en CPU y degrada el audio entre un 2 % y un 3 %; se recomienda quedarse con F32.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/amx-community/GigaEdge-TTS-GGUF
- Modelo base original: https://huggingface.co/ai-sage/GigaEdge-Models
- Repositorio audio.cpp upstream: https://github.com/0xShug0/audio.cpp
- Fork amx-community/audio.cpp (rama `amx`): https://github.com/amx-community/audio.cpp
- Pull request de integracion #1488: https://github.com/0xShug0/audio.cpp/pull/1488
- Pull request de caches y descarga #1514: https://github.com/0xShug0/audio.cpp/pull/1514
- SDK de referencia de Salute Developers: https://github.com/salute-developers/giga-edge-sdk
- Documentacion del modelo en audio.cpp: `docs/models/gigaedge_tts.md`
- Documentacion de normalizacion de texto del fork: `docs/framework/text_normalization.md`
- Adaptador de acento ruso para Qwen3-TTS: https://huggingface.co/siriusfreak/qwen3-tts-12hz-1.7b-ru-stress-cf
