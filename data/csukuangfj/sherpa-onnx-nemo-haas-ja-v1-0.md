# csukuangfj/sherpa-onnx-nemo-haas-ja-v1.0

## Resumen

sherpa-onnx-nemo-haas-ja-v1.0 es un paquete de reconocimiento automatico del habla (ASR) en japones distribuido en formato ONNX para su uso con la libreria sherpa-onnx. No se trata de un modelo entrenado por el autor del repositorio (csukuangfj), sino de una exportacion del checkpoint original Haas-ja-v1.0 desarrollado por Third Intelligence. El paquete contiene un transductor offline completo (encoder, decoder y joiner) para audio mono de 16 kHz.

La relevancia de esta publicacion radica en que traslada un modelo de ASR basado en NeMo a un formato ONNX portable, lo que permite ejecutarlo sin depender del framework NeMo ni de GPU, integrandolo en aplicaciones locales y en produccion con sherpa-onnx. Se ofrece en dos variantes: fp32 (referencia) e int8 (cuantizada, mas pequena y rapida).

Arquitectonicamente es un modelo Parakeet-TDT en el que la red de prediccion sustituye la LSTM habitual por Kimi Delta Attention, una innovacion que se refleja en el estado del decoder exportado, con dimension `(2, N, 20480)` en lugar de `(2, N, 640)`. El repositorio ocupa 2,5 GB y esta bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet-TDT (transductor) con Kimi Delta Attention en la red de prediccion |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | offline, contexto completo; se recomienda dividir audio en fragmentos de maximo 30 s |
| Tipos de cuantizacion | fp32 (referencia) e int8 |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (encoder.onnx + encoder.weights, decoder.onnx, joiner.onnx; variantes .int8.onnx) |

## Arquitectura y entrenamiento

El modelo es un transductor TDT (Token-and-Duration Transducer) de la familia Parakeet. Consta de tres componentes: un encoder, una red de prediccion (decoder) y un joiner. La particularidad tecnica es que la red de prediccion utiliza Kimi Delta Attention en lugar de una LSTM, lo que se traduce en un estado del decoder de dimension `(2, N, 20480)` frente al `(2, N, 640)` tipico. El decoder exportado procesa la red de prediccion etiqueta a etiqueta.

Los pesos fueron entrenados por Third Intelligence y exportados desde el checkpoint original `.nemo` por el proyecto sherpa-onnx. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o ajuste fino. La exportacion preserva el comportamiento del decoder y joiner: con la misma salida del encoder, el paquete produce los mismos tokens que NeMo en las 650 utterances de evaluacion. La unica diferencia de resultados proviene de las caracteristicas acusticas, que sherpa-onnx calcula con kaldi-native-fbank.

## Capacidades

- Reconocimiento automatico del habla en japones sobre audio mono de 16 kHz.
- Transcripcion offline con contexto completo (no streaming).
- Dos variantes de precision: fp32 de referencia e int8 cuantizada.
- Soporte de hotwords mediante `bpe.vocab` y busqueda por haces modificada (beam search modificado).
- Uso de vocabulario BPE (`tokens.txt` y `bpe.vocab`).
- Integracion con la API `OfflineRecognizer.from_transducer` de sherpa-onnx.
- No soporta vision, audio multimodal, tool calling ni razonamiento multi-paso: es exclusivamente un modelo ASR.

## Casos de uso

- Transcripcion de reuniones y entrevistas en japones: al ser offline y de contexto completo, procesa grabaciones completas dividiendolas en fragmentos de hasta 30 s en los puntos de silencio, lo que encaja con el flujo `transcribe_longform` descrito por los autores.
- Subtitulado de contenido audiovisual japones: la variante int8 reduce el coste computacional y permite generar subtitulos en lote sobre CPU sin GPU dedicada.
- Asistentes de voz locales en dispositivos: el formato ONNX y la ausencia de dependencia de NeMo facilitan el despliegue en entornos embebidos o de escritorio con sherpa-onnx.
- Indexacion y busqueda de archivos de audio: transcripcion masiva de un corpus de audio japones para construir indices de texto buscables.
- Analisis de llamadas de atencion al cliente: transcripcion de conversaciones grabadas para su posterior analisis de calidad o mineria de texto.
- Accesibilidad: generacion de transcripciones para personas con discapacidad auditiva en contenido hablado en japones.
- Investigacion en ASR: base para experimentos de comparacion entre NeMo y sherpa-onnx, o para estudiar el impacto de Kimi Delta Attention frente a LSTM en transductores.

## Benchmarks y rendimiento

Evaluacion sobre el split de test japones de FLEURS (650 utterances), con CER en %, tras normalizacion NFKC y eliminacion de puntuacion, simbolos y espacios, con busqueda voraz (greedy). Son cifras del propio proyecto de exportacion, no del autor del modelo.

| Modelo | CER |
|---|---|
| Modelo original en NeMo, bfloat16 en GPU | 4,59 |
| Modelo original en NeMo, float32 en GPU | 4,57 |
| Este paquete, fp32, `sherpa-onnx-offline` | 4,67 |
| Este paquete, int8, `sherpa-onnx-offline` | 4,78 |

La degradacion respecto al original es minima (0,10 puntos de CER en fp32 y 0,21 en int8). El decoder y joiner exportados producen los mismos tokens que NeMo para las 650 utterances; la diferencia restante se atribuye al calculo de caracteristicas con kaldi-native-fbank.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el paquete completo ocupa 2,5 GB, por lo que la variante fp32 requiere espacio en memoria del orden de ese tamano y la int8 aproximadamente la mitad.
- GPU recomendadas: no especificadas en la informacion; al ser ONNX, puede ejecutarse en CPU o en GPU compatibles con los proveedores de ejecucion de ONNX Runtime.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del paquete, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: sherpa-onnx (API `OfflineRecognizer.from_transducer`), herramienta de linea de comandos `sherpa-onnx-offline`; el modelo se distribuye como ONNX, por lo que tambien puede ejecutarse con ONNX Runtime.
- Latencia y throughput: no disponible; solo se indica cualitativamente que la variante int8 es mas pequena y rapida que la fp32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (FLEURS ja) | Licencia | Formato |
|---|---|---|---|---|---|
| sherpa-onnx-nemo-haas-ja-v1.0 (este) | no disponible | offline, fragmentos <= 30 s | 4,67 (fp32) / 4,78 (int8) | Apache-2.0 | ONNX |
| Haas-ja-v1.0 original (Third Intelligence) | no disponible | offline | 4,59 (bf16) / 4,57 (fp32) en NeMo | Apache-2.0 | .nemo |
| Otros modelos ASR japoneses | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa disponible en la informacion es frente al modelo original Haas-ja-v1.0 en NeMo, que obtiene un CER ligeramente inferior a costa de requerir el framework NeMo y, en la evaluacion publicada, GPU. No se dispone de datos de otros modelos ASR japoneses comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente offline: no soporta streaming; para audio largo debe dividirse en silencios (fragmentos de maximo 30 s recomendados).
- Solo japones: no cubre otros idiomas.
- El vocabulario personalizado (phrase boosting) del modelo original no forma parte de esta exportacion; los hotwords de sherpa-onnx funcionan con `bpe.vocab` y busqueda por haces modificada.
- La variante int8 puede diferir ligeramente en la salida respecto a la fp32, que es la referencia.
- Requiere versiones de sherpa-onnx que lean las claves `decoder_state_dim` e `is_tdt` de los metadatos del encoder; versiones anteriores no pueden cargar el modelo.
- Riesgo de sesgos y alucinaciones: no documentado en la informacion proporcionada; como todo modelo ASR, puede producir errores en audio ruidoso o con acentos no representados en el entrenamiento.
- Third Intelligence no respalda este paquete; la exportacion la realiza el proyecto sherpa-onnx.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-nemo-haas-ja-v1.0
- Modelo base original: https://huggingface.co/third-intelligence/Haas-ja-v1.0
- Script de exportacion: https://github.com/k2-fsa/sherpa-onnx/tree/master/scripts/nemo/haas-ja-v1.0
- Workflow de publicacion: https://github.com/k2-fsa/sherpa-onnx/blob/master/.github/workflows/export-nemo-haas-ja-v1.0.yaml
- Licencia de sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx/blob/master/LICENSE
