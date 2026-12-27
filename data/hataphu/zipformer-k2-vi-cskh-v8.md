# hataphu/zipformer-k2-vi-cskh-v8

## Resumen

zipformer-k2-vi-cskh-v8 es un modelo de reconocimiento automático del habla (ASR) en vietnamita desarrollado por el usuario hataphu, consistente en un transductor Zipformer2 de arquitectura "large" de icefall (aproximadamente 151 millones de parámetros) exportado a ONNX en precisión FP32 e INT8. Está afinado específicamente para audio de telefonía y centros de atención al cliente (8 kHz, conversaciones naturales, ruido de fondo) y se ejecuta con sherpa-onnx sobre CPU, sin necesidad de GPU.

El modelo parte de `zzasdf/icefall-asr-gigaspeech2-vi-zipformer` (checkpoint epoch-32-avg-10) y se ha entrenado en varias rondas con k2/icefall sobre unas 127,5 horas efectivas de audio telefónico aumentado, más una pequeña proporción de datos públicos de voz vietnamita. Es relevante porque ofrece una alternativa desplegable en local con licencia Apache 2.0 y cuantización INT8 (unos 160 MB) para un caso de uso muy concreto: transcripción de llamadas de atención al cliente en vietnamita con requisitos de baja latencia y sin dependencia de servicios comerciales.

No incluye modelo de lenguaje (RNNLM), ya que el autor indica que su incorporación empeora la precisión en datos de centralita. La salida es texto en mayúsculas, sin puntuación y con los números escritos con palabras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 Transducer (k2/icefall, configuracion "large"), no streaming |
| Parametros totales | ~151 millones (encoder ~148,6 M, decoder ~1,3 M, joiner ~1,0 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo no streaming; se recomienda segmentar por VAD en tramos de <= 15-20 s) |
| Tipos de cuantizacion | FP32 y INT8 (ONNX) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder, decoder, joiner; versiones FP32 e INT8) |
| Libreria / runtime | sherpa-onnx (OfflineRecognizer.from_transducer) |
| Vocabulario | BPE de 2000 tokens |
| Entrada | 16 kHz mono, fbank de 80 dimensiones (sherpa-onnx remuestrea automaticamente audio de 8 kHz) |
| Tamano del repo | 0,8 GB |

## Arquitectura y entrenamiento

El modelo es un transductor Zipformer2 de la configuracion "large" de icefall, con encoder de aproximadamente 148,6 millones de parametros, decoder de 1,3 millones y joiner de 1,0 millon. Funciona en modo no streaming: reconoce cada frase o segmento tras un corte previo por VAD. Se inicializa desde el checkpoint `epoch-32-avg-10` de `zzasdf/icefall-asr-gigaspeech2-vi-zipformer` y se afina en varias iteraciones con el framework icefall/k2.

Los datos de entrenamiento de esta version suman unas 127,5 horas tras aumento de velocidad (factores 0,9, 1,0 y 1,1), equivalentes a unas 42 horas de audio original. La mayor parte son grabaciones de llamadas de atencion al cliente cortadas en frases de 15 segundos o menos, mas una fraccion menor de voz vietnamita publica. Las etiquetas no son transcripciones humanas: parte proceden de un servicio STT comercial y unas 22 horas son etiquetas pseudo-etiquetadas que solo se conservaron cuando dos versiones anteriores del propio modelo coincidian en la salida. El conjunto de llamadas es interno y no se distribuye con el repositorio.

## Capacidades

- Transcripcion de voz a texto en vietnamita para audio telefonico de 8 kHz y 16 kHz mono.
- Reconocimiento de conversaciones naturales de centro de atencion al cliente con ruido de fondo.
- Decodificacion con busqueda greedy o modified beam search (beam 4, 8, 16), configurable por parametro.
- Ejecucion en CPU mediante sherpa-onnx con precision FP32 o INT8.
- Postprocesado opcional de abreviaturas mediante `expand_text()` de `postprocess_abbrev.py` para expandir `CTY`, `CSKH`, `KW`, `TNHH`, etc.
- Salida determinista en mayusculas, sin puntuacion, con los numeros escritos con palabras (por ejemplo, `MỘT TRĂM HAI MƯƠI`).
- No soporta tool calling, function calling, agentes ni vision. No es un modelo generativo de texto.

## Casos de uso

- Transcripcion de llamadas de atencion al cliente: el modelo esta afinado para audio de centralita a 8 kHz, por lo que es adecuado para volcar conversaciones grabadas a texto en mayusculas y sin puntuacion, segmentando previamente con VAD en tramos de 15-20 segundos.
- Analisis de calidad y cumplimiento (QA): al transcribir llamadas completas se pueden buscar palabras clave, abreviaturas de la empresa o frases de protocolo, aplicando `expand_text()` para normalizar siglas antes del analisis.
- Enrutamiento y clasificacion automatica de llamadas: la transcripcion sirve como entrada a un clasificador de intenciones en vietnamita; el modelo reduce CER un 8,79 % frente al 18,59 % del modelo base sobre el conjunto de test del autor.
- Transcripcion en tiempo casi real por segmentos: con decodificacion greedy o beam 8 y ejecucion en CPU via sherpa-onnx, se puede integrar en pipelines de streaming por chunk sin GPU.
- Despliegue en entorno de borde o sin GPU: la version INT8 ocupa unos 160 MB, lo que permite correr en servidores domésticos, miniPC o contenedores sin acelerador, con la licencia Apache 2.0.
- Investigacion sobre ASR especializado en dominio: como caso documentado de fine-tuning de Zipformer con etiquetas automaticas y pseudo-etiquetado, es util para reproducir metodologias de adaptacion a dominios telefonicos.
- Subtitulado de grabaciones de voz de soporte en vietnamita con volumen moderado, siempre segmentando antes por VAD y con dos canales separados si la grabacion los ofrece.

## Benchmarks y rendimiento

Metricas publicadas por el autor, CER calculado sobre cadenas sin espacios, agrupado, en conjuntos separados por llamada (ninguna llamada aparece a la vez en entrenamiento y test). Las etiquetas de Test y Dev son automaticas, no humanas.

| Conjunto | Modo de decodificacion | CER |
|---|---|---|
| Test - 1.711 frases, 64 llamadas | PyTorch, beam 4 | 8,79 % |
| Test - modelo base sin fine-tune | PyTorch, greedy | 18,59 % |
| Dev - 543 frases | PyTorch, greedy | 5,28 % |
| Test, muestra de 400 frases - ONNX INT8 | beam 4 / beam 8 / beam 16 | 9,34 % / 9,16 % / 9,13 % |
| Vi_Tele_test - 36 frases largas, etiqueta humana, otra fuente | PyTorch, beam 4 | 15,18 % (modelo base, greedy: 23,22 %) |

El autor advierte que los CER absolutos estan afectados por el ruido de las etiquetas automaticas y que solo son utiles como comparacion relativa (por ejemplo, frente al modelo base). El ajuste del beam 8 se presenta como equilibrio entre velocidad y precision.

## Requisitos de hardware

- Inferencia en CPU, sin necesidad de GPU; sherpa-onnx ejecuta directamente los ficheros ONNX.
- Memoria en disco: ~160 MB para la version INT8 y ~600 MB para FP32.
- VRAM: no aplica con sherpa-onnx en CPU. Para ejecucion con ONNX Runtime en GPU no hay datos publicados.
- Cabe en cualquier equipo de consumo: portatil, miniPC o contenedor; no se han publicado requisitos minimos de RAM.
- Opciones de despliegue documentadas: sherpa-onnx (`OfflineRecognizer.from_transducer`), con `num_threads` configurable (ejemplo con 2 hilos).
- Latencia y throughput: no disponibles; el autor indica unicamente que greedy es mas rapido y que beam 8 es el punto de equilibrio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zipformer-k2-vi-cskh-v8 (este modelo) | ~151 M | No streaming; VAD en segmentos de <=15-20 s | CER 8,79 % en test del autor (beam 4); 9,16 % en INT8 beam 8 | Apache 2.0 | Historial: 0 descargas, 0 likes |
| zzasdf/icefall-asr-gigaspeech2-vi-zipformer (modelo base) | no disponible | no disponible | CER 18,59 % en el test del autor (greedy); CER 23,22 % en Vi_Tele_test | no disponible | Referenciado como base_model |
| Otros modelos ASR vietnamita | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han encontrado otros modelos comparables en la informacion proporcionada. La unica comparacion solida es frente al modelo base, sobre el que este fine-tuning reduce el CER del 18,59 % al 8,79 % en el conjunto de test del autor.

## Limitaciones y advertencias

- Etiquetas de entrenamiento y evaluacion automaticas: el CER publicado puede estar sesgado; no es una garantia de precision en datos propios del usuario.
- Dominio estrecho: afinado para centralita telefonica a 8 kHz. Sobre voz limpia, locucion de noticias o dialectos poco presentes en los datos puede rendir peor que el modelo base.
- Ruido de etiquetas y solapamiento de voces: el audio contiene segmentos con dos hablantes superpuestos; mezclar los dos canales en uno agrava el error.
- Formato de salida fijo: mayusculas sin puntuacion y numeros escritos con palabras; no sirve como transcripcion publicable sin postprocesado.
- Abreviaturas: el modelo puede emitir siglas (`CTY`, `CSKH`, `TNHH`) por el vocabulario de entrenamiento; es necesario aplicar `expand_text()` si se requiere texto completo.
- Sin modelo de lenguaje: no incorpora RNNLM por decision del autor (empeora resultados en el dominio); la correccion contextual es limitada.
- No streaming: no es apto para reconocimiento incremental continuo sin segmentacion por VAD.
- Datos de entrenamiento internos y no publicados: la reproducibilidad completa del entrenamiento no es posible.
- Senales de sesgo no cuantificadas: no se han publicado estudios sobre sesgos por genero, region o dialecto.
- Licencia Apache 2.0: permite uso comercial, pero es responsabilidad del usuario verificar el cumplimiento de las restricciones sobre los datos internos de llamadas no liberados.
- Conjunto de validacion externo muy pequeno (36 frases) y con CER notablemente mayor (15,18 %), lo que sugiere que la precision fuera del dominio puede ser bastante inferior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hataphu/zipformer-k2-vi-cskh-v8
- Modelo base: https://huggingface.co/zzasdf/icefall-asr-gigaspeech2-vi-zipformer
- Dataset de evaluacion Vi_Tele_test: https://huggingface.co/datasets/Thienpkae/Vi_Tele_test
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- icefall: https://github.com/k2-fsa/icefall
