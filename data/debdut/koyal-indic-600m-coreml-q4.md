# debdut/koyal-indic-600m-coreml-q4

## Resumen

`koyal-indic-600m-coreml-q4` es una conversion al formato CoreML, cuantizada a 4 bits, del modelo de reconocimiento automatico del habla (ASR) `adalat-ai/koyal-indic-600m-1.0`. Lo publica el usuario `debdut` en Hugging Face y su objetivo es ejecutar transcripcion de voz en dispositivos Apple mediante CoreML, incluyendo aceleracion en la Neural Engine. El modelo original esta especializado en cuatro idiomas indios: hindi (devanagari), kannada, malayo y telugu.

Tecnicamente es un modelo FastConformer con decodificador RNNT, de 24 capas y dimension de modelo 1024, que procesa espectrogramas de 128 bandas mel y soporta tanto inferencia offline como streaming con cache. La version cuantizada ocupa 379,5 MB en disco, carga en unos 2,50 s y alcanza un RTFx de 58,9x, con un WER global del 30,27 % y un CER del 13,78 %. Su relevancia radica en que permite ASR multilingue indio completamente local en macOS/iOS sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer RNNT (24 capas, d_model=1024, 128 mels, causal dw_striding x8, prompt_kernel) |
| Parametros totales | 600M (segun el nombre del modelo; no se detalla el desglose) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio no especificada) |
| Tipos de cuantizacion | Q4 (CoreML, 4 bits) |
| Idiomas soportados | Hindi (devanagari), kannada, malayo, telugu |
| Licencia | no disponible |
| Formato de pesos | CoreML (`.mlmodelc`) + `rnnt_decoder.safetensors` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura FastConformer, una variante de Conformer optimizada para ASR con downsampling causal (`dw_striding` x8) que reduce la secuencia temporal antes del encoder. El encoder tiene 24 capas con `d_model=1024` y consume 128 bandas mel. El decodificador es de tipo RNNT (Recurrent Neural Network Transducer), lo que permite decodificacion streaming sin necesidad de alineamientos externos.

Incluye un `prompt_kernel` que actua como condicionamiento por idioma: se le pasa `--lang hi|kn|ml|te` para sesgar la decodificacion hacia el idioma y alfabeto deseados. Soporta modo offline y streaming con cache. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens de audio, ni si se aplicaron tecnicas de ajuste fino o regularizacion especificas. La version publicada es una conversion a CoreML con cuantizacion a 4 bits del modelo original `adalat-ai/koyal-indic-600m-1.0`; no se detalla el proceso de calibracion de la cuantizacion.

## Capacidades

- Reconocimiento automatico del habla (ASR) en hindi, kannada, malayo y telugu, cada uno con su alfabeto nativo.
- Transcripcion offline de audio completo.
- Streaming con cache, apto para transcripcion en tiempo real con latencia baja.
- Condicionamiento por idioma mediante prompt (`--lang`), util para desambiguar entre idiomas indios.
- Preservacion de ortografia rica: puntuacion y numerales nativos.
- Ejecucion local en dispositivos Apple via CoreML (`MLComputeUnits.all`, incluyendo Neural Engine).
- No soporta tool calling, agentes, vision ni generacion de texto libre; es un modelo puramente ASR.

## Casos de uso

- Transcripcion de reuniones y notas de voz en hindi, kannada, malayo o telugu directamente en un Mac o iPhone, sin enviar audio a servidores externos, gracias a la ejecucion local en CoreML con 379,5 MB de huella.
- Subtitulado en directo de contenido audiovisual en idiomas indios: el modo streaming con cache y un RTFx de 58,9x permiten procesar audio mas rapido que el tiempo real en hardware Apple.
- Asistentes de voz offline para aplicaciones de accesibilidad dirigidas a hablantes de idiomas indios, usando el condicionamiento por idioma para fijar el alfabeto de salida.
- Dictado en aplicaciones de productividad en macOS/iOS: el modelo cabe en 379,5 MB y carga en 2,50 s, lo que facilita integrarlo como componente embebido en una app nativa.
- Indexacion y busqueda de archivos de audio en archivos historicos o corpora de investigacion en hindi, kannada, malayo y telugu, con transcripcion por lotes.
- Pipelines de atencion al cliente para mercados indios: transcripcion local de llamadas para analitica posterior, evitando problemas de soberania de datos al no salir el audio del dispositivo.
- Prototipado de investigacion en ASR multilingue indio sobre hardware consumer Apple, usando el modelo como baseline cuantizado de 600M.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano en disco | 379,5 MB |
| Tiempo de carga | 2,50 s |
| Memoria pico | 379,5 MB |
| RTFx | 58,9x |
| WER global | 30,27 % |
| CER global | 13,78 % |
| WER / CER hindi | 23,1 % / 11,7 % |
| WER / CER kannada | 29,5 % / 12,1 % |
| WER / CER malayo | 34,2 % / 7,4 % |
| WER / CER telugu | 40,0 % / 26,7 % |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- Huella de memoria pico reportada: 379,5 MB, por lo que cabe holgadamente en cualquier Mac o dispositivo Apple moderno.
- Ejecucion via CoreML con `MLComputeUnits.all`, lo que permite usar CPU, GPU y Neural Engine de forma automatica.
- No requiere GPU dedicada de NVIDIA; esta pensado para el ecosistema Apple (Apple Silicon y, presumiblemente, dispositivos iOS compatibles con CoreML).
- Tiempo de carga medido: 2,50 s.
- Throughput medido: RTFx de 58,9x sobre el hardware de referencia del autor (no se especifica cual).
- Opciones de despliegue: CoreML (cargando `pre_encode.mlmodelc`, `encoder_ane_*.mlmodelc` y `rnnt_decoder.safetensors`). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje generativo.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| koyal-indic-600m-coreml-q4 | 600M | Hindi, kannada, malayo, telugu | CoreML Q4 | no disponible | Hugging Face |
| adalat-ai/koyal-indic-600m-1.0 | 600M | Hindi, kannada, malayo, telugu | no disponible (modelo original) | no disponible | Hugging Face |
| Whisper large-v3 | 1550M | Multilingue (incluye hindi, kannada, malayo, telugu) | safetensors / GGUF / CoreML | MIT (en versiones abiertas) | Hugging Face / OpenAI |

No se dispone de datos de rendimiento de los modelos comparados en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa de WER/CER.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo original `adalat-ai/koyal-indic-600m-1.0` antes de usarlo en produccion.
- El WER en telugu (40,0 %) y malayo (34,2 %) es notablemente alto, lo que limita su uso en aplicaciones sensibles a la precision en esos idiomas.
- La cuantizacion a 4 bits puede degradar la precision respecto al modelo original; no se publica una comparacion directa entre la version Q4 y la version sin cuantizar.
- Es un modelo exclusivamente ASR: no genera texto libre, no soporta tool calling ni razonamiento, y no debe usarse para tareas fuera de la transcripcion de voz.
- La ejecucion esta restringida a CoreML; no hay pesos en safetensors completos ni GGUF para usar en otros runtimes.
- No se especifica el hardware de referencia para las metricas de RTFx y tiempo de carga, por lo que los numeros pueden variar en otros dispositivos.
- No hay informacion sobre sesgos, datos de entrenamiento ni cobertura de acentos o dialectos dentro de cada idioma.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que la version cuantizada no ha sido validada por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/debdut/koyal-indic-600m-coreml-q4
- Modelo original: https://huggingface.co/adalat-ai/koyal-indic-600m-1.0
