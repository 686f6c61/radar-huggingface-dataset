# blackorbs/shenava-koochik-sherpa-onnx-int8

## Resumen

Shenava Koochik v1.0 en formato sherpa-onnx con pesos int8 es una version cuantizada del modelo de reconocimiento automatico del habla en persa de Reza2kn. Se trata de un modelo FastConformer con cabecera CTC (NeMo CTC) exportado a ONNX y reducido a enteros sin signo de 8 bits mediante cuantizacion dinamica de onnxruntime, sin reentrenamiento adicional. El paquete lo publica el usuario blackorbs para su uso en AI Subtitle Video Player, una aplicacion que genera subtitulos en persa.

El modelo resuelve la transcripcion de voz en persa en entornos con recursos limitados: el archivo `model.int8.onnx` ocupa 131.954.245 bytes (unos 126 MiB), frente a los 458.819.249 bytes del `model.onnx` original en fp32, y conserva practicamente la misma precision. Es relevante porque, segun los datos de la model card, supera a Whisper Large-v3 Turbo en grabaciones reales de habla coloquial persa (WER de 19,4 frente a 38,3) y lo hace en aproximadamente una septima parte del tiempo de Whisper Small en un Mac.

La ficha describe un modelo pequeno y especializado en un unico idioma, sin capacidades de generacion de texto, razonamiento ni vision: su unica tarea es la transcripcion de audio a texto en persa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con cabecera CTC (NeMo CTC), exportado a ONNX |
| Parametros totales | no disponible (el repo ocupa 0,1 GB; el archivo int8 pesa 131.954.245 bytes) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica; ventana de audio de hasta 10 segundos recomendada (hasta 30 segundos empeora el WER) |
| Tipos de cuantizacion | int8 (QUInt8, cuantizacion dinamica de onnxruntime 1.19.2); el original esta en fp32 |
| Idiomas soportados | persa (fa), unico idioma |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.int8.onnx`); incluye `tokens.txt` con el vocabulario |
| Vocabulario | 1025 tokens (`vocab_size` 1025) |
| Dimension de caracteristicas | 80 (`feat_dim` 80), muestreo a 16 kHz |
| Normalizacion de caracteristicas | desactivada (`normalize_type` vacio); dejar sin normalizar |
| Decodificacion | busqueda voraz (greedy search) |
| Libreria | sherpa-onnx |

## Arquitectura y entrenamiento

El modelo base es Shenava Koochik v1.0, un FastConformer con salida CTC para persa desarrollado por Reza2kn (Shenava). FastConformer es una variante de Conformer que reduce el coste computacional de la capa de atencion mediante subsampling, adecuada para transcripcion en streaming y en dispositivos modestos. La exportacion a ONNX mantiene los metadatos originales: `vocab_size` 1025, `feat_dim` 80 y `normalize_type` vacio, lo que implica que las caracteristicas acusticas deben entregarse sin normalizar.

Esta ficha concreta no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF, DPO u otra fase de ajuste: la model card solo indica que los pesos proceden de la exportacion sherpa-onnx del autor original en la revision `8ec923790853cc3e516cbca048dfb8a5b10592d5`. La unica transformacion realizada es la cuantizacion dinamica con `QuantType.QUInt8` sobre onnxruntime 1.19.2, sin entrenamiento posterior. El archivo `tokens.txt` se copia sin cambios del original. Los numeros se emiten escritos como palabras.

## Capacidades

- Transcripcion automatica de voz en persa a texto, con salida CTC y decodificacion voraz.
- Funcionamiento en sherpa-onnx con `model_type = nemo_ctc`, caracteristicas de 80 dimensiones a 16 kHz.
- Procesamiento por fragmentos: la model card recomienda trocear el audio en segmentos de hasta 10 segundos, cortados en las pausas detectadas por Silero VAD.
- Compatibilidad con el ecosistema sherpa-onnx, lo que permite desplegarlo en aplicaciones de escritorio y moviles, incluida la app AI Subtitle Video Player.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni modo de pensamiento.
- No es multilingue: solo persa.

## Casos de uso

- Subtitulado automatico de video en persa: es el proposito declarado del paquete. La aplicacion trocea la pista de audio con deteccion de voz (Silero), transcribe cada fragmento de hasta 10 segundos con sherpa-onnx y sincroniza el texto resultante con la linea de tiempo del video.
- Transcripcion de llamadas y grabaciones telefonicas coloquiales: en el conjunto Shenasa de 40 grabaciones telefonicas espontaneas (46 minutos) el modelo obtiene un WER de 19,4, la mitad del error de Whisper Large-v3 Turbo, lo que lo hace idoneo para audios de calidad telefónica sin guion.
- Entrevistas y notas de voz transcritas en dispositivos de gama media: el archivo int8 de 126 MiB cabe en memoria de moviles y ordenadores portatiles, y en un Mac transcribe en aproximadamente una septima parte del tiempo de Whisper Small.
- Generacion de subtitulos en tiempo casi real para retransmisiones en directo: la ventana corta de 10 segundos y la decodificacion voraz permiten emitir fragmentos conforme llegan las pausas del hablante.
- Indexacion y busqueda de archivos de audio en persa: transcripcion masiva de un archivo de podcasts o grabaciones para alimentar un indice de texto consultable, con coste computacional bajo por la cuantizacion int8.
- Integracion en pipelines de accesibilidad para television y plataformas de video: el formato ONNX y sherpa-onnx facilitan el despliegue en servidores sin GPU o en CPUs convencionales, con la misma precision que el modelo fp32 original.

## Benchmarks y rendimiento

Los datos provienen de la model card y comparan WER (CER entre parentesis) en dos conjuntos: habla real espontanea (Shenasa) y FLEURS test con 30 frases. Antes de evaluar se normalizan las letras arabes ي, ى y ك a ی y ک persas, se sustituye el zero-width non-joiner por un espacio y se eliminan los diacriticos.

| Modelo | Habla real (Shenasa) WER (CER) | FLEURS test WER (CER) |
|---|---|---|
| Whisper Base | 91,0 (60,3) | 91,0 |
| Whisper Small | 67,8 (27,7) | 56,8 (17,7) |
| Whisper Large-v3 Turbo | 38,3 (13,6) | 28,4 (7,1) |
| Dolphin Small (int8) | 59,4 (41,5) | 30,6 (7,6) |
| Koochik fp32 (original) | no disponible | 29,6 (5,9) |
| Koochik int8 (este modelo) | 19,4 (7,7) | 28,0 (6,0) |

Notas de la evaluacion: los fragmentos de Koochik se limitaron a 10 segundos, cortados en las pausas de Silero; Whisper (q8_0, via whisper.cpp) uso ventanas de 30 segundos y Dolphin Small, fragmentos de hasta 30 segundos. En fragmentos de hasta 30 segundos el error de Koochik int8 en habla real sube a 21,7 (8,7). La model card advierte que FLEURS pudo formar parte del entrenamiento de Koochik, por lo que su puntuacion en ese conjunto puede ser optimista y las grabaciones reales son la prueba mas justa. En un Mac, Koochik transcribio en aproximadamente una septima parte del tiempo de Whisper Small.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo int8 pesa unos 126 MiB, por lo que la memoria necesaria para los pesos ronda los 130 MB, mas el estado de decodificacion y las caracteristicas acusticas.
- Cabe en tarjetas de consumo: si, en practicamente cualquier GPU actual (RTX 3060, RTX 4090 y superiores) y tambien en CPU.
- GPU recomendadas: no hay requisitos especificos publicados; el modelo esta pensado para ejecutarse en CPUs y Macs (la model card cita una prueba en un Mac). Para despliegue en servidor con GPU basta una A100, L4 o T4, aunque probablemente no sea necesaria.
- Opciones de despliegue: sherpa-onnx como libreria principal (modelo NeMo CTC, `model_type = nemo_ctc`), con soporte de deteccion de actividad de voz Silero para el troceado. No se mencionan vLLM, llama.cpp, TGI ni Ollama, que no son aplicables a un modelo CTC de ASR ONNX.
- Latencia y throughput: la model card indica que en un Mac tarda aproximadamente una septima parte del tiempo de Whisper Small; no se publican cifras absolutas de latencia ni de factor de tiempo real.
- Hardware de usuario final: el paquete se distribuye para AI Subtitle Video Player, dirigido a ordenadores personales.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | WER habla real (Shenasa) | WER FLEURS | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Koochik int8 (este) | FastConformer CTC | Persa | 19,4 | 28,0 | Apache 2.0 | Hugging Face, ONNX int8 |
| Koochik fp32 (original) | FastConformer CTC | Persa | no disponible | 29,6 | Apache 2.0 | Hugging Face |
| Dolphin Small int8 (DataoceanAI) | no disponible | Persa y otros | 59,4 | 30,6 | no disponible | Hugging Face |
| Whisper Large-v3 Turbo | Transformer encoder-decoder | Multilingue | 38,3 | 28,4 | MIT | Hugging Face y whisper.cpp |
| Whisper Small | Transformer encoder-decoder | Multilingue | 67,8 | 56,8 | MIT | Hugging Face y whisper.cpp |

El modelo es mas preciso que Dolphin Small y que los modelos Whisper comparados en habla coloquial real, aunque en FLEURS la distancia con Whisper Large-v3 Turbo se reduce a menos de un punto de WER. La ventaja de Koochik es el menor coste computacional (arquitectura CTC y pesos int8 de 126 MiB) y la ausencia de ventana forzada de 30 segundos.

## Limitaciones y advertencias

- Solo reconoce persa; no admite otros idiomas ni traduccion.
- La precision cae cuando se amplia la ventana a 30 segundos: el WER en habla real pasa de 19,4 a 21,7 (CER de 7,7 a 8,7). Conviene trocear con VAD en fragmentos cortos.
- El resultado en FLEURS puede estar inflado porque ese conjunto pudo estar incluido en el entrenamiento del modelo original; la model card recomienda evaluar con habla espontanea real.
- El modelo es CTC puro sin modelo de lenguaje externo; no aplica puntuacion contextual ni correccion de errores semanticos, y los numeros salen escritos como palabras.
- Riesgo de alucinacion en el sentido de que un CTC puede emitir texto en silencio o ruido; no se reportan tasas especificas de inserciones, por lo que conviene filtrar con VAD.
- No se han publicado evaluaciones de sesgos demograficos ni de robustez a acentos o dialectos diferentes del persa estandar.
- La cuantizacion se hizo con onnxruntime 1.19.2; versiones distintas de onnxruntime o de sherpa-onnx pueden presentar pequenas diferencias numericas.
- La licensia Apache 2.0 permite uso comercial, pero todo el credito del modelo corresponde a Reza2kn; `tokens.txt` y los metadatos deben mantenerse.
- El modelo no sirve para tareas de lenguaje generativo: no es un LLM y no procesa prompts de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blackorbs/shenava-koochik-sherpa-onnx-int8
- Modelo base: https://huggingface.co/Reza2kn/Shenava-Koochik-v1.0-sherpa-onnx
- Revision del modelo base: `8ec923790853cc3e516cbca048dfb8a5b10592d5`
- Dataset de evaluacion (habla real): https://huggingface.co/datasets/shenasa/persian-colloquial-spontaneous-test
- Licencia apache-2.0 incluida en el repo (`LICENSE`)
