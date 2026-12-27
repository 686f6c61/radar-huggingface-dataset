# loudreader/loudr-1-turbo-iphone

## Resumen

loudr-1-turbo-iphone es la version cuantizada y empaquetada en Core ML del modelo de sintesis de voz loudreader/loudr-1-turbo, disenada para ejecutar generacion de habla directamente en el Apple Neural Engine de dispositivos iPhone y Mac. El repositorio contiene exclusivamente pesos: 64 voces en diez idiomas (ingles, espanol, aleman, portugues, frances, italiano, polaco, neerlandes, sueco y danes) distribuidas en paquetes Core ML comprimidos que ocupan 0,6 GB en total, frente a los aproximadamente 1,7 GB de los ficheros Core ML y generator a tamano completo.

El modelo resuelve el problema de la sintesis de voz en el dispositivo sin depender de la nube, con una velocidad medida de 3,87x tiempo real en un iPhone 14 Pro y sin codigo de runtime incluido: el integrador debe implementar el pipeline completo (tokenizacion, prefill, generacion por pares de tokens de habla, decodificacion de mel y vocoder) segun la especificacion detallada en la model card. Requiere iOS 18 o macOS 15 y esta pensado para la app LoudReader (desde la version 1.15), que usa exactamente estos mismos paquetes.

Su relevancia actual radica en que demuestra un pipeline TTS completo (backbone tipo T3 con attention, decoder de flujo de un paso y vocoder a 24 kHz) ejecutandose integramente en hardware Apple de consumo con pesos comprimidos, publicados bajo licencia Apache-2.0 y derivados de Chatterbox (MIT).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS en etapas: backbone T3 de 12 capas (t3_prefill, t3_head2, t3_pair_a con capas 0-5 y t3_pair_b con capas 6-11), encoder de flujo (flow_encoder), estimador de flujo de un paso (flow_estimator) y vocoder a 24 kHz |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens de texto por fila (maximo 219 tokens utiles; prefijo de hasta 256; estados de attention de 512 ranuras en generacion) |
| Tipos de cuantizacion | Pesos Core ML comprimidos (repo de 0,6 GB frente a ~1,7 GB sin comprimir); tablas en fp16 (tables.safetensors); vocoder en fp32 |
| Idiomas soportados | en, es, de, pt, fr, it, pl, nl, sv, da (10 idiomas, 64 voces) |
| Licencia | Apache-2.0 (derivado de Chatterbox, MIT; ver NOTICE) |
| Formato de pesos | Paquetes Core ML (.mlpackage/.mlmodelc) para t3_prefill, t3_head2, t3_pair_a, t3_pair_b, flow_encoder, flow_estimator y vocoder; tablas y voces en safetensors; tokenizer.json |

## Arquitectura y entrenamiento

El pipeline sigue un diseno en cascada. El backbone T3 procesa el texto (prefijo construido a partir de `t3_cond` de la voz, embeddings de texto con posicion y un token de habla inicial 6561) y genera tokens de habla en pares: `t3_head2` produce el segundo token de cada par a partir del hidden state y del embedding del primero, y las capas 0-11 se reparten entre `t3_pair_a` (capas 0-5) y `t3_pair_b` (capas 6-11), con estados KV de 512 ranuras gestionados manualmente por el integrador. Despues, `flow_encoder` convierte los tokens de habla en un mel grueso condicionado por el `prompt_token` de la voz, `flow_estimator` aplica un decodificador de mel de un solo paso (dos frames de habla por token, arrancando en el frame 476 tras el prompt de 476 frames) y el vocoder transforma el mel en audio a 24 kHz con 480 muestras por frame.

Los paquetes Core ML tienen formas fijas: el generador procesa cuatro filas (una frase por fila), las filas no usadas se rellenan con ceros y solo conviene agrupar textos con diferencias de hasta 16 tokens para evitar audio corrupto. El muestreo recomendado usa repetition penalty 1.2, temperatura 0.8 y min-p 0.05, bloqueando el token de parada 6562 durante los primeros `max(10, floor(1.2 x n))` tokens y protegiendo los tokens de silencio de min-p. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO; la model card solo indica que el modelo base deriva de Chatterbox de Resemble AI. Las voces estan construidas a partir de grabaciones donadas para tecnologia del habla y de corpus CC0 y CC-BY, con sus fuentes listadas en NOTICE y en el roster de voces.

## Capacidades

- Sintesis de voz (text-to-speech) on-device en el Apple Neural Engine, con 64 voces en 10 idiomas (en, es, de, pt, fr, it, pl, nl, sv, da).
- Generacion de audio a 24 kHz mediante pipeline T3 + flow decoder de un paso + vocoder.
- Ejecucion por lotes de hasta cuatro frases en paralelo dentro del generador, con restriccion de que los textos difieran en como maximo 16 tokens.
- Control de prosodia basico mediante tokens de silencio (pausas) y parametros de muestreo (temperatura, min-p, repetition penalty).
- Normalizacion de texto integrada en el flujo: minusculas, NFKD, etiqueta de idioma `[en]` al inicio, sustitucion de espacios por `[SPACE]`, expansion de numeros y abreviaturas a palabras antes de tokenizar.
- No incluye clonacion de voz ("Voice cloning is not included").
- No dispone de tool calling, capacidades de agente, vision ni audio de entrada: es exclusivamente TTS texto-a-voz.
- No incluye codigo de runtime: el integrador debe implementar el grafo de ejecucion (control de estados KV, mascaras, muestreo y fase del vocoder).

## Casos de uso

- Lectura por voz dentro de la app LoudReader: la app usa exactamente estos paquetes desde la version 1.15 para leer libros y articulos en pantalla con 64 voces y 10 idiomas, sin conexion y con 3,87x tiempo real en un iPhone 14 Pro.
- Accesibilidad en iOS: integracion en apps de lectura de pantalla o asistencia a personas con discapacidad visual, aprovechando que todo el calculo ocurre en el Neural Engine y no expone datos a la nube.
- Audiolibros y boletines generados en dispositivo: procesar por lotes de cuatro frases (agrupando por longitud dentro de 16 tokens) permite sintetizar parrafos completos en local, util para suscripciones de noticias o articulos sin coste de servidor.
- Aprendizaje de idiomas: practicar pronunciacion y escucha con las voces nativas de los 10 idiomas soportados, cambiando el token de idioma en el prefijo (`[en]`, `[es]`, etc.).
- Asistentes y notificaciones locales en apps de productividad: frases cortas (hasta 219 tokens) con baja latencia en dispositivos con modelo cargado, para confirmaciones, recordatorios y resumenes hablados.
- Prototipado academico de TTS en Apple Silicon: el repositorio documenta con detalle el pipeline completo (prefill, generacion por pares, decodificacion de mel, vocoder) y sirve de base para experimentar con Core ML en macOS 15 o superior.
- Evaluacion de cuantizacion de TTS para produccion movil: al comparar estos pesos comprimidos (0,6 GB) con los paquetes Core ML originales (~1,7 GB) se puede medir la perdida de calidad de audio en el propio dispositivo antes de decidir una integracion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Velocidad (iPhone 14 Pro) | 3,87x tiempo real |
| Medicion de referencia | 15 de diciembre de 2026 (iOS 27.2), motor de la app: 4 frases en ingles, 23,1 s de audio generados y guardados en 6,0 s con los modelos ya cargados |
| Tamano del repo | 0,6 GB con las 64 voces (frente a ~1,7 GB de Core ML + generator sin comprimir) |

No se han publicado resultados de benchmarks (WER, MOS, MMLU u otros) en la informacion disponible.

## Requisitos de hardware

- Dispositivo objetivo: iPhone con Apple Neural Engine; requiere iOS 18 o macOS 15 (las mediciones se hicieron con iOS 27.2).
- VRAM/almacenamiento estimado: 0,6 GB para los 64 paquetes y voces; el vocoder opera en fp32 y las tablas en fp16.
- GPU recomendadas: Apple Neural Engine de iPhone 14 Pro o posterior; en escritorio, Mac con Apple Silicon bajo macOS 15.
- Opciones de despliegue: Core ML nativo (los paquetes t3_prefill, t3_head2, t3_pair_a, t3_pair_b, flow_encoder, flow_estimator y vocoder); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el repo solo contiene pesos Core ML y un tokenizer.json.
- Latencia/throughput: 23,1 s de audio en 6,0 s con modelos precargados (3,87x tiempo real); los paquetes t3_prefill, flow_encoder y vocoder corren en CPU, mientras que t3_head2, t3_pair_a/b y flow_estimator usan CPU + Neural Engine.
- Carga util: maximo 4 filas simultaneas, 219 tokens de texto por fila y hasta 255 tokens de habla; el vocoder procesa 510 frames con 480 muestras por frame.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / max texto | Ejecucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loudr-1-turbo-iphone | no disponible | 256 tokens de prefijo (219 utiles) | Core ML en Apple Neural Engine | Apache-2.0 | Hugging Face, pesos Core ML |
| loudreader/loudr-1-turbo | no disponible | no disponible | Core ML y generator (1,7 GB) | Apache-2.0 | Hugging Face, modelo base |
| Chatterbox (Resemble AI) | no disponible | no disponible | Python / PyTorch | MIT | GitHub / Hugging Face |

No se dispone de datos de benchmarks ni de parametros de los modelos comparables en la informacion proporcionada; la comparacion se limita a licencia, formato y tamano del repositorio.

## Limitaciones y advertencias

- Los pesos estan comprimidos: el audio generado es cercano al de loudr-1-turbo pero no identico.
- No se incluye clonacion de voz.
- Las formas son fijas (4 filas, prefijo maximo de 256 ranuras, 219 tokens de texto, 255 tokens de habla): no admite entradas de longitud arbitraria sin reempaquetar.
- Agrupar textos con diferencias de mas de 16 tokens puede producir audio corrupto o entrecortado; los textos muy cortos rellenados a la longitud de uno largo suelen salir mal.
- El repo no contiene codigo de runtime: el integrador debe escribir la gestion de estados KV (copiar k_rows/v_rows a la posicion N + pair), mascaras y muestreo siguiendo la especificacion; los propios paquetes Core ML no escriben los estados por ti.
- Los tokens de parada y silencio requieren manejo manual; ignorar las filas acabadas o no usadas (que siguen emitiendo con el token 4254) para evitar artefactos.
- Alucinacion o degradacion con repeticiones y secuencias fuera de distribucion no se pueden cuantificar por falta de benchmarks publicados.
- Requiere iOS 18 o macOS 15; no es ejecutable en Android, Linux ni Windows.
- Aunque la licencia es Apache-2.0, el modelo deriva de Chatterbox (MIT) y las voces provienen de corpus CC0/CC-BY con atribuciones especificas en NOTICE y en el roster; es obligatorio respetar esas atribuciones y leer RESPONSIBLE_USE.md antes de distribuir.
- No hay informacion sobre sesgos por idioma o voz ni sobre cobertura de dominios concretos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loudreader/loudr-1-turbo-iphone
- Modelo base: https://huggingface.co/loudreader/loudr-1-turbo
- Repo de la app/kit: https://github.com/loudreader/loudkit
- Roster de voces: https://github.com/loudreader/loudkit/blob/main/VOICES.md
- Chatterbox (modelo origen): https://github.com/resemble-ai/chatterbox
- Licencia Apache-2.0: https://huggingface.co/loudreader/loudr-1-turbo-iphone/blob/main/LICENSE
- NOTICE: https://huggingface.co/loudreader/loudr-1-turbo-iphone/blob/main/NOTICE
- Responsible use: https://huggingface.co/loudreader/loudr-1-turbo-iphone/blob/main/RESPONSIBLE_USE.md
