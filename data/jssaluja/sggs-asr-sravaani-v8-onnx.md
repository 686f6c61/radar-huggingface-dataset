# jssaluja/sggs-asr-sravaani-v8-onnx

## Resumen

sggs-asr-sravaani-v8-onnx es la exportacion a ONNX con cuantizacion dinamica int8 del checkpoint final promediado de jssaluja/sravaani-sggs-v7-augv7-avg-a90, un ajuste fino en modo CTC-only de ARTPARK-IISc/SraVaani-1.0. El modelo realiza reconocimiento automatico del habla (ASR) en punyabi escrito en alfabeto gurmuji y esta pensado para ejecutarse en CPU, con un grafo ONNX que integra el frontend de audio, el encoder y la cabeza CTC.

El paquete se compone de los pesos ONNX int8 (641.423.010 bytes), un modelo SentencePiece BPE de 512 piezas orientado a vocabulario de Gurbani y un config.json con la procedencia del entrenamiento y los digests SHA-256. La salida son puntuaciones CTC por trama (513 clases, con blank ID 512) a 12,5 tramas por segundo, ademas de dos salidas opcionales de cabezas auxiliares (letras base y primera letra de cada palabra, 46 simbolos mas blank).

Su relevancia es practica: ofrece inferencia de ASR en CPU sin dependencias de GPU, con una huella de 0,6 GB en el repositorio, orientada a transcripcion de recitacion de Gurbani (Sri Guru Granth Sahib) y con vocabulario especifico para ese dominio. No incorpora modelo de lenguaje ni alineamiento forzado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder SraVaani con cabeza CTC (modelo acustico CTC-only); exportado como grafo ONNX con frontend, encoder y cabeza integrados |
| Parametros totales | No disponible de forma explicita; el archivo int8 pesa 641.423.010 bytes |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio; trabaja por muestras de 1 s a 16 kHz, salida a 12,5 tramas/s) |
| Tipos de cuantizacion | Int8 dinamica sobre operadores MatMul (archivo `sggs-asr-sravaani-v8.int8.onnx`) |
| Idiomas soportados | Punyabi (codigos `pa`, `pan`), en alfabeto gurmuji |
| Licencia | No disponible |
| Formato de pesos | ONNX (int8) + SentencePiece BPE (`bpe.model`) + `config.json` |

Detalles adicionales del grafo:

| Elemento | Valor |
|---|---|
| Entrada de audio | `audio` float32 `[1, samples]`, PCM mono a 16000 Hz |
| Entrada de longitud | `audio_len` int64 `[1]` |
| Salida principal | `log_probs` (puntuaciones CTC por trama, 513 clases) y `out_len` |
| Blank ID | 512 (ultima clase) |
| Salidas opcionales | `base_log_probs` (46 simbolos + blank 46), `first_log_probs` (46 simbolos + blank 46) |
| Vocabulario | 512 piezas SentencePiece BPE orientadas a Gurbani |
| Tasa de tramas | 12,5 tramas/s |
| SHA-256 ONNX | `c6cd5270c7a81aecdb7bae06891501cd1eb4b627c92dfe7244980a609b7df2d8` |
| SHA-256 tokenizer | `7098749e036bc1952b51965099c45e5ac88aefd9df013c3aad3a0f26aa76d296` |

## Arquitectura y entrenamiento

El modelo deriva de ARTPARK-IISc/SraVaani-1.0, sobre cuyo encoder se realizo un ajuste fino en modo CTC-only con una cabeza CTC y un vocabulario SentencePiece BPE de 512 piezas especifico de Gurbani. El checkpoint origen, jssaluja/sravaani-sggs-v7-augv7-avg-a90, corresponde a una version promediada (avg a90) de un entrenamiento con aumento de datos (augv7). La exportacion ONNX envuelve el frontend de extraccion de caracteristicas, el encoder y la cabeza CTC en un unico grafo, de modo que la entrada es directamente audio PCM float32 a 16 kHz.

La cuantizacion int8 es dinamica y se aplica sobre los operadores MatMul, lo que reduce el peso del artefacto a unos 641 MB para ejecucion en CPU. El entrenamiento incluye dos cabezas auxiliares cuyas salidas se exponen en el grafo: una de letras base (letras sin signos de vocal, palabras separadas por espacios) y otra de primera letra de cada palabra, ambas con 46 simbolos (letras y espacio) mas blank ID 46. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, ni sobre uso de RLHF o DPO. Tampoco se documenta decodificacion especulativa ni mecanismos de atencion lineal.

## Capacidades

- Reconocimiento automatico del habla en punyabi (gurmuji) mediante CTC, con decodificacion greedy por colapso de repeticiones y eliminacion de blancos.
- Inferencia en CPU mediante onnxruntime, con el pipeline completo (frontend, encoder y cabeza) dentro del grafo ONNX.
- Soporte de audio PCM mono float32 a 16000 Hz, con longitud variable mediante `audio_len`.
- Salidas auxiliares opcionales `base_log_probs` y `first_log_probs` para las cabezas de letras base y primera letra.
- Integracion con SentencePiece (`bpe.model`) para convertir identificadores de token a texto.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de codigo.
- No dispone de modo de pensamiento ni de capacidades de vision o audio generativo.
- Sin modelo de lenguaje externo y sin alineamiento forzado ni marcas de tiempo por palabra.

## Casos de uso

- Transcripcion de recitacion de Gurbani en entornos sin GPU: el grafo ONNX int8 se ejecuta con `CPUExecutionProvider` y procesa audio a 16 kHz en un servidor modesto, lo que permite desplegar transcripcion en infraestructura solo CPU.
- Revisión asistida de transcripciones de Sri Guru Granth Sahib: como el modelo emite texto acustico crudo sin LM, la salida puede compararse con el texto canonico de Gurbani antes de mostrarse al usuario, tal como advierte la model card.
- Herramientas de estudio y busqueda en corpus: transcribiendo grabaciones de recitacion se pueden indexar pasajes y enlazarlos con el texto de referencia mediante coincidencia posterior contra el corpus.
- Aplicaciones de lectura guiada: transcripcion en tiempo casi real de clips cortos (la salida es a 12,5 tramas/s) para comprobar si el usuario sigue el texto o para generar subtitulos de videos de kirtan.
- Preprocesado de datos de audio en investigacion: generar transcripciones iniciales de un corpus de punyabi para entrenamiento o evaluacion de otros modelos ASR, dado el vocabulario BPE adaptado a Gurbani.
- Pipelines de verificacion de calidad de grabaciones: deteccion de silencios, segmentos no inteligibles o desviaciones respecto al texto esperado, combinando las puntuaciones CTC con el texto de referencia.
- Extraccion de caracteristicas de nivel de letra: las salidas opcionales `base_log_probs` y `first_log_probs` permiten obtener predicciones de letras base y de iniciales de palabra sin cargar cabezas adicionales.
- Despliegue embebido o edge: el artefacto de 0,6 GB y la ejecucion en CPU lo hacen viable en dispositivos con memoria limitada donde no se puede servir un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica procedencia del entrenamiento (promediado a90 de un ajuste fino con aumento de datos sobre SraVaani-1.0) y datos del artefacto (tamano, digests SHA-256), sin metricas WER, CER ni comparativas numericas.

## Requisitos de hardware

- VRAM: no aplica en el modo previsto; el modelo esta pensado para ejecucion en CPU con onnxruntime y pesos int8.
- Memoria: el archivo ONNX ocupa 641.423.010 bytes (unos 612 MiB); hay que sumar la memoria de trabajo del grafo y el decodificador SentencePiece (246.602 bytes).
- GPUs recomendadas: no disponibles en la documentacion; el unico proveedor de ejecucion mostrado en la model card es `CPUExecutionProvider`.
- GPU de consumo: no se documenta soporte; al ser un grafo ONNX podria ejecutarse con `CUDAExecutionProvider` si onnxruntime-gpu esta instalado, pero no hay datos de rendimiento publicados.
- Opciones de despliegue: onnxruntime (Python) con `huggingface_hub` para descargar los archivos; no se mencionan vLLM, llama.cpp, Ollama ni TGI (son herramientas para LLM y no aplican a este modelo acustico).
- Latencia y throughput: no disponibles; la salida del encoder es de 12,5 tramas por segundo, dato que caracteriza la tasa de emision de la cabeza CTC, no la velocidad de inferencia.
- Dependencias de inferencia segun la model card: `huggingface_hub`, `onnxruntime`, `sentencepiece`, `soundfile` y `numpy`.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Contexto / audio | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| jssaluja/sggs-asr-sravaani-v8-onnx | Encoder SraVaani + CTC textual (ONNX) | ASR punyabi (gurmuji) | Audio 16 kHz; 513 clases CTC; 12,5 tramas/s | Int8 dinamica sobre MatMul | No disponible | Hugging Face (0 descargas, 0 likes) |
| jssaluja/sravaani-sggs-v7-augv7-avg-a90 | Modelo base de este export | ASR punyabi (gurmuji) | No disponible | No disponible | No disponible | Hugging Face |
| ARTPARK-IISc/SraVaani-1.0 | Modelo base del que deriva | ASR multilingue indio | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos numericos de rendimiento para ninguno de los tres modelos en la informacion proporcionada, por lo que la comparativa se limita a tipo, tarea, formato y disponibilidad.

## Limitaciones y advertencias

- Licencia no disponible: no puede confirmarse si se permite uso comercial, modificacion o redistribucion.
- La model card advierte de que la salida es texto acustico crudo y debe contrastarse con el texto real de Gurbani antes de mostrarse a usuarios; el riesgo de transcripciones erroneas presentadas como validas es relevante.
- El modelo no usa modelo de lenguaje, por lo que la correccion por contexto es nula y las combinaciones de palabras pueden ser incoherentes.
- No calcula marcas de tiempo ni alineamiento forzado, ni a nivel de palabra ni de caracter; la salida es por tramas a 12,5 tramas/s y requiere decodificacion greedy manual.
- Uso restringido a punyabi en gurmuji; no hay evidencia de rendimiento en otros idiomas ni en otros alfabetos (shahmukhi, latin).
- El vocabulario BPE de 512 piezas esta orientado a Gurbani, por lo que la cobertura de lexico conversacional o de dominio tecnico puede ser limitada.
- La cuantizacion int8 dinamica puede degradar la precision respecto a los pesos originales en float; no se publican comparativas de calidad int8 frente a fp32.
- Bluques auxiliares: `base_log_probs` y `first_log_probs` usan blank ID 46, distinto del blank principal 512; confundirlos produce decodificaciones incorrectas.
- Riesgo de sesgo no caracterizado por el autor: no se documentan datos de entrenamiento, composicion del dataset ni evaluaciones demograficas.
- Reputacion y soporte: el repositorio presenta 0 descargas y 0 likes, por lo que no hay validacion de la comunidad ni mantenedor con historial publico de incidencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jssaluja/sggs-asr-sravaani-v8-onnx
- Checkpoint base: https://huggingface.co/jssaluja/sravaani-sggs-v7-augv7-avg-a90/tree/2fabccaf2f6bbe3cb9b77eecf5f5ea962fc4fe0c
- Modelo original: https://huggingface.co/ARTPARK-IISc/SraVaani-1.0
- Archivos del repositorio: `sggs-asr-sravaani-v8.int8.onnx`, `bpe.model`, `config.json`
- Paper, blog, demo o repositorio adicionales: no disponibles en la informacion proporcionada
