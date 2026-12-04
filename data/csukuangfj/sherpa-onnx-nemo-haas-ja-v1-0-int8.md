# csukuangfj/sherpa-onnx-nemo-haas-ja-v1.0-int8

## Resumen

sherpa-onnx-nemo-haas-ja-v1.0-int8 es un paquete de reconocimiento automatico del habla (ASR) en japones, publicado por el proyecto sherpa-onnx (mantenido por csukuangfj) a partir de los pesos originales de Third Intelligence Haas-ja-v1.0. Se trata de un export ONNX cuantizado a int8 del checkpoint `.nemo` original, empaquetado con los tres grafos de un transductor (encoder, decoder y joiner), el vocabulario `tokens.txt` y el `bpe.vocab`, todo listo para su uso con la libreria sherpa-onnx.

El modelo base es un Parakeet-TDT (transductor con decodificacion *token-and-duration*) cuya red de prediccion sustituye la LSTM habitual por Kimi Delta Attention, una innovacion que cambia la forma de los estados del decoder a `(2, N, 20480)` en lugar de `(2, N, 640)`. El export esta pensado para audio mono a 16 kHz y funciona en modo *offline* (contexto completo), no en streaming.

Es relevante porque ofrece una via de despliegue ligera y sin dependencias de NeMo para un ASR japones de calidad competitiva: el paquete int8 ocupa 0,7 GB y mantiene un CER de 4,78 % en FLEURS japones frente al 4,57 % del modelo original en float32 sobre GPU. La licencia Apache-2.0 facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductor NeMo (Parakeet-TDT) con red de prediccion basada en Kimi Delta Attention en lugar de LSTM |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | offline, contexto completo; se recomienda trocear audio en segmentos de hasta 30 s |
| Tipos de cuantizacion | int8 (este paquete); existe tambien un paquete fp32 de referencia |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder.int8.onnx`, `decoder.int8.onnx`, `joiner.int8.onnx`) |

## Arquitectura y entrenamiento

El modelo es un transductor NeMo de tipo Parakeet-TDT compuesto por encoder, decoder (red de prediccion) y joiner. La particularidad tecnica es que la red de prediccion emplea Kimi Delta Attention en lugar de la LSTM clasica; el decoder exportado ejecuta esa red etiqueta a etiqueta y sus dos estados tienen forma `(2, N, 20480)`. El encoder publica metadatos (`decoder_state_dim` e `is_tdt`) que sherpa-onnx lee para cargar correctamente el grafo, de modo que versiones antiguas de la libreria que no reconozcan esas claves no podran cargar el modelo.

Los pesos fueron entrenados por Third Intelligence; el proyecto sherpa-onnx solo realizo la exportacion desde el checkpoint `.nemo` original mediante el script `scripts/nemo/haas-ja-v1.0/` y el workflow `export-nemo-haas-ja-v1.0.yaml`. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion a int8 se aplica sobre los grafos ONNX exportados.

## Capacidades

- Reconocimiento automatico del habla en japones sobre audio mono a 16 kHz.
- Decodificacion offline con contexto completo (no streaming).
- Salida de texto con tokenizacion BPE (`tokens.txt` y `bpe.vocab` incluidos).
- Soporte de hotwords mediante `bpe.vocab` y busqueda por haces modificada (sustituye a la funcionalidad de *phrase boosting* del modelo original).
- No incluye vision, audio generativo, tool calling ni razonamiento multi-paso: es exclusivamente un modelo ASR.
- No se documentan capacidades multilingues: solo japones.

## Casos de uso

- Subtitulado y transcripcion de contenido audiovisual en japones: el modelo procesa audio de 16 kHz y devuelve texto con BPE, adecuado para generar subtitulos en postproduccion; conviene trocear el audio en silencios para respetar el modo offline.
- Transcripcion de reuniones y notas de voz: al ser offline con contexto completo, cada segmento se transcribe con toda la informacion disponible, lo que mejora la coherencia frente a sistemas streaming en grabaciones ya cerradas.
- Indexacion y busqueda de archivos de audio japoneses: se puede transcribir un corpus de grabaciones y alimentar un indice de texto para busqueda semantica o por palabras clave.
- Asistentes de voz embebidos en dispositivos: el paquete int8 de 0,7 GB y la integracion con sherpa-onnx permiten desplegar ASR japones en hardware modesto sin depender de frameworks de deep learning pesados.
- Analisis de llamadas de atencion al cliente: transcripcion por lotes de grabaciones telefonicas japonesas para extraer metricas, palabras clave y cumplimiento, usando hotwords para terminos de dominio.
- Investigacion linguistica y creacion de corpus: generacion de transcripciones a escala sobre grabaciones japonesas con un CER de referencia del 4,78 % en FLEURS, util como linea base reproducible.
- Prototipado rapido de pipelines ASR: la API `OfflineRecognizer.from_transducer` de sherpa-onnx permite integrar el modelo en pocas lineas de Python para validar productos antes de invertir en infraestructura mayor.

## Benchmarks y rendimiento

Evaluacion propia del proyecto sherpa-onnx sobre el split de test japones de FLEURS (650 utterances), CER en % tras normalizacion NFKC y eliminacion de puntuacion, simbolos y espacios, con busqueda greedy. Segun el autor, no son directamente comparables con benchmarks publicados.

| Modelo / configuracion | CER (%) |
|---|---|
| Modelo original en NeMo, bfloat16 en GPU | 4,59 |
| Modelo original en NeMo, float32 en GPU | 4,57 |
| Este paquete, fp32, `sherpa-onnx-offline` | 4,67 |
| Este paquete, int8, `sherpa-onnx-offline` | 4,78 |

Con la misma salida del encoder, el decoder y el joiner exportados producen los mismos tokens que NeMo en las 650 utterances; la diferencia restante proviene de las features, que sherpa-onnx calcula con kaldi-native-fbank.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el paquete completo ocupa 0,7 GB en disco y el modelo es de tamano reducido, por lo que la inferencia cabe holgadamente en GPUs consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB libres; no se documentan requisitos minimos oficiales.
- Cabe en GPU consumer: si, previsiblemente en cualquier RTX o equivalente; tambien puede ejecutarse en CPU.
- Opciones de despliegue: sherpa-onnx (Python via `sherpa_onnx.OfflineRecognizer.from_transducer`, y la CLI `sherpa-onnx-offline`), con paquetes fp32 o int8.
- Latencia y throughput: no disponibles; el autor solo indica que el paquete int8 es mas pequeno y rapido que el fp32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER FLEURS ja | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sherpa-onnx-nemo-haas-ja-v1.0-int8 (este) | no disponible | offline, contexto completo | 4,78 (int8) / 4,67 (fp32) | Apache-2.0 | ONNX en Hugging Face |
| Haas-ja-v1.0 original (NeMo) | no disponible | offline, contexto completo | 4,57 (fp32 GPU) | Apache-2.0 | Checkpoint `.nemo` en Hugging Face |
| Otros ASR japoneses (Whisper, etc.) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros en la informacion proporcionada para establecer una comparacion cuantitativa con otros sistemas ASR japoneses.

## Limitaciones y advertencias

- Modelo exclusivamente offline: no soporta streaming; para audio largo hay que trocear en silencios (el autor original usa `transcribe_longform` con piezas de hasta 30 s).
- Solo japones: no se documenta soporte de otros idiomas.
- El paquete int8 puede producir salidas ligeramente distintas al fp32, que es la referencia.
- La funcionalidad de vocabulario personalizado (*phrase boosting*) del modelo original no forma parte de este export; en su lugar se usan hotwords con `bpe.vocab` y busqueda por haces modificada.
- Dependencia de version: sherpa-onnx debe leer `decoder_state_dim` e `is_tdt`; versiones que no conozcan estas claves no cargaran el modelo.
- Los numeros de CER son evaluacion propia del proyecto de exportacion, no del autor del modelo, y no son directamente comparables con benchmarks publicados.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible.
- Third Intelligence no respalda este paquete; la atribucion corresponde al proyecto sherpa-onnx.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del codigo de sherpa-onnx.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-nemo-haas-ja-v1.0-int8
- Modelo base: https://huggingface.co/third-intelligence/Haas-ja-v1.0
- Script de exportacion: https://github.com/k2-fsa/sherpa-onnx/tree/master/scripts/nemo/haas-ja-v1.0
- Workflow de publicacion: https://github.com/k2-fsa/sherpa-onnx/blob/master/.github/workflows/export-nemo-haas-ja-v1.0.yaml
- Licencia de sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx/blob/master/LICENSE
