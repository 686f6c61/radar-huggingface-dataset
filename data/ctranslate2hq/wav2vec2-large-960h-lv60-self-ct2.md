# CTranslate2HQ/wav2vec2-large-960h-lv60-self-ct2

## Resumen

`CTranslate2HQ/wav2vec2-large-960h-lv60-self-ct2` es la conversion a CTranslate2 del modelo de reconocimiento automatico del habla (ASR) `facebook/wav2vec2-large-960h-lv60-self` de Meta AI, cuantizado en `float16`. No es un modelo nuevo: es un artefacto de despliegue optimizado que mantiene los pesos del original pero los empaqueta en el formato y el runtime de CTranslate2, una libreria de inferencia en C++ orientada a CPU con soporte opcional de GPU.

El modelo resuelve transcripcion de voz a texto en ingles mediante un cabezal CTC sobre representaciones auto-supervisadas de wav2vec2. Su relevancia practica es de infraestructura: permite ejecutar un ASR de calidad cercana al estado del arte en servidores sin GPU, con un repositorio de solo 0,6 GB y una API de inferencia muy ligera comparada con el stack completo de PyTorch y Transformers.

La evaluacion publicada por el conversor reporta un WER del 1,61 % en las primeras 200 locuciones de LibriSpeech test-clean con decodificacion CTC voraz sobre CPU, lo que sitúa la conversion al mismo nivel que el modelo original en ese subconjunto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer encoder con cabezal CTC) |
| Parametros totales | no disponible en la informacion proporcionada (el modelo base se denomina "large") |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; procesa una locucion por inferencia) |
| Tipos de cuantizacion | float16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (repositorio de 0,6 GB); incluye `preprocessor_config.json`, `special_tokens_map.json`, `tokenizer_config.json` y `vocab.json` |

## Arquitectura y entrenamiento

El modelo subyacente, `facebook/wav2vec2-large-960h-lv60-self`, es un encoder transformer de wav2vec2 entrenado en dos fases: preentrenamiento auto-supervisado sobre audio sin etiquetar (el sufijo "lv60" indica LibriVox de 60.000 horas) y ajuste fino supervisado sobre 960 horas de LibriSpeech con transcripciones, de ahi "960h". La salida se decodifica con un cabezal CTC y decodificacion voraz o con modelo de lenguaje externo.

Esta version concreta no introduce cambios de arquitectura ni de entrenamiento: es una conversion con `ct2-transformers-converter` usando `--quantization float16`, generada con CTranslate2 4.9.4 y transformers 5.10.0. La innovacion es de despliegue: CTranslate2 reescribe el grafo en operaciones optimizadas para CPU (y GPU opcional) y reduce el peso en memoria respecto a los pesos en punto flotante de 32 bits. La model card advierte que la inferencia debe hacerse locucion por locucion, ya que el padding por lotes altera la salida.

## Capacidades

- Transcripcion de voz a texto en ingles a partir de audio mono a 16 kHz.
- Decodificacion CTC voraz integrada en el ejemplo de uso; el tokenizador `Wav2Vec2CTCTokenizer` convierte los logits en texto.
- Inferencia en CPU con seleccion automatica de dispositivo y tipo de computo (`device="auto"`, `compute_type="auto"`).
- Ejecucion en GPU opcional mediante el backend de CTranslate2.
- Extraccion de caracteristicas de audio con `Wav2Vec2FeatureExtractor`.
- No soporta tool calling, agentes, razonamiento multi-paso ni multimodalidad: es un modelo exclusivamente de ASR.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripcion de reuniones y llamadas en ingles: el modelo procesa locuciones individuales a 16 kHz y devuelve texto con un WER bajo en audio limpio; al ejecutarse en CPU con CTranslate2, puede desplegarse en el mismo servidor que aloja la aplicacion sin reservar GPU.
- Subtitulado de contenido audiovisual en ingles: se segmenta el audio en locuciones, se transcribe cada una con el modelo y se alinean las marcas de tiempo; el formato CTranslate2 reduce el coste por hora de audio frente a un despliegue PyTorch completo.
- Servicio de dictado o notas de voz en aplicaciones web: la API de CTranslate2 (con `StorageView` y numpy) permite integrar la inferencia en un microservicio C++ o Python con poca sobrecarga y latencia estable en CPU.
- Pipelines de analitica de contact center: transcripcion por lotes de grabaciones en ingles para alimentar busqueda, clasificacion o resumen posterior; el modelo actua como primera etapa del pipeline y su licencia Apache 2.0 permite uso comercial.
- Transcripcion en entornos con recursos limitados: el repositorio de 0,6 GB y la cuantizacion float16 permiten ejecutar el modelo en maquinas sin GPU dedicada, por ejemplo en un contenedor con CPU compartida.
- Prototipado y evaluacion de sistemas ASR: sirve como linea base reproducible en LibriSpeech test-clean (WER 1,61 % en las primeras 200 locuciones) para comparar decodificadores, segmentadores o modelos de lenguaje de rescoring.
- Generacion de conjuntos de datos etiquetados: transcripcion masiva de audio en ingles para construir corpus de texto o pares audio-transcripcion en proyectos de investigacion.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| LibriSpeech test-clean | WER 1,61 % | Primeras 200 locuciones, decodificacion CTC voraz, CPU (auto), cuantizacion float16 |

No se han publicado en la informacion disponible resultados adicionales (por ejemplo, test-other, Common Voice u otros dominios) ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con cuantizacion float16 y un repositorio de 0,6 GB, el peso en memoria es del orden de cientos de MB, aunque el consumo real depende de la longitud de la locucion y del backend.
- GPU recomendadas: no se especifican en la informacion proporcionada; CTranslate2 permite ejecucion en CPU y en GPU, pero no se listan modelos concretos.
- Cabe en GPU de consumo: si, previsiblemente, dado el tamano del repositorio (0,6 GB) y la cuantizacion float16, aunque no hay datos oficiales de VRAM por modelo de GPU.
- Opciones de despliegue: CTranslate2 (`ctranslate2.models.Wav2Vec2`) con `device="auto"` y `compute_type="auto"`; el ejemplo oficial usa `huggingface_hub.snapshot_download`, `transformers` para tokenizador y extractor, `soundfile` para lectura de audio y `numpy` para los tensores.
- Latencia y throughput: no disponibles; la evaluacion publicada se hizo en CPU pero no reporta tiempos.
- Restriccion operativa: procesar una locucion cada vez; el padding por lotes cambia la salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CTranslate2HQ/wav2vec2-large-960h-lv60-self-ct2 | no disponible (base "large") | audio mono 16 kHz, una locucion | WER 1,61 % en LibriSpeech test-clean (200 locuciones) | Apache 2.0 | Hugging Face, formato CTranslate2, 0,6 GB |
| facebook/wav2vec2-large-960h-lv60-self | no disponible (base "large") | audio mono 16 kHz | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, pesos Transformers |
| Otros modelos ASR en CTranslate2 | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa disponible es con el modelo original de Meta, del que esta conversion deriva; no se han encontrado en la busqueda web alternativas concretas con datos verificables.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues.
- Entrenado y ajustado sobre LibriSpeech (lectura de audiolibros), por lo que el rendimiento en audio con ruido, acentos marcados, habla espontanea o dominio telefonico puede degradarse respecto al 1,61 % reportado en test-clean.
- La decodificacion CTC voraz no usa modelo de lenguaje; un rescoring con LM puede mejorar el WER, pero no se aportan datos.
- El padding por lotes altera la salida: no se debe hacer batching ingenuo de locuciones de distinta duracion.
- Riesgo de alucinacion propio de ASR: el modelo puede producir transcripciones plausibles pero incorrectas en segmentos con silencio, ruido o audio fuera de dominio.
- La cuantizacion float16 puede introducir pequenas diferencias numericas frente a los pesos originales; no se documenta el impacto exacto en WER.
- La licencia Apache 2.0 permite uso comercial, pero la model card remite a los terminos del modelo original, que tambien es Apache 2.0.
- El modelo no genera texto libre ni sigue instrucciones: cualquier uso conversacional o de agentes requiere un LLM adicional.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/CTranslate2HQ/wav2vec2-large-960h-lv60-self-ct2
- Modelo base: https://huggingface.co/facebook/wav2vec2-large-960h-lv60-self
- CTranslate2 (repositorio): https://github.com/OpenNMT/CTranslate2
- Resultado de busqueda web sin relacion con el modelo (plataforma de chat): https://github.com/LibreChat-AI/LibreChat
