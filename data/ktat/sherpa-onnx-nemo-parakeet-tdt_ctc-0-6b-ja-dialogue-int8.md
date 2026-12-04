# ktat/sherpa-onnx-nemo-parakeet-tdt_ctc-0.6b-ja-dialogue-int8

## Resumen

Este repositorio contiene una conversión no oficial del modelo de reconocimiento automático del habla (ASR) `dena-ai/parakeet-tdt_ctc-0.6b-ja-dialogue`, entrenado por DeNA y derivado a su vez de `nvidia/parakeet-tdt-0.6b-ja`. La conversión, realizada por el usuario ktat, exporta los pesos originales en formato `.nemo` a ONNX y los cuantiza dinámicamente a int8 con onnxruntime, con el objetivo de que el modelo se ejecute en CPU a través de la librería sherpa-onnx. No se modifica el entrenamiento ni los pesos más allá del cambio de formato y precisión.

El modelo es un transducer TDT (Token-and-Duration Transducer) de aproximadamente 0,6 mil millones de parámetros, especializado en japonés y orientado a diálogo. La rama TDT se exporta en tres componentes separados —encoder, decoder y joiner— que sherpa-onnx orquesta para realizar decodificación offline (contexto completo). El paquete incluye además el vocabulario de tokens y un vocabulario BPE para soportar hotwords con búsqueda por haz modificada.

Su relevancia práctica reside en que permite desplegar un ASR japonés de calidad en hardware sin GPU, con un factor de tiempo real inferior a 0,05 (es decir, procesa audio más de veinte veces más rápido que tiempo real con 4 hilos de CPU). La model card reporta una tasa de error de caracteres del 1,0 % en audio limpio y del 2,7 % a 0 dB de SNR en una prueba de sanidad de 50 enunciados, además de no producir salidas en 21 clips que solo contienen ruido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transducer TDT (Token-and-Duration Transducer) NeMo, exportado a ONNX en tres componentes (encoder, decoder, joiner) |
| Parametros totales | 0,6 B (aproximadamente, segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; modelo offline de contexto completo, requiere segmentar audio largo en silencios |
| Tipos de cuantizacion | int8 (cuantizacion dinamica con onnxruntime) |
| Idiomas soportados | japones (ja) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`encoder.int8.onnx`, `decoder.int8.onnx`, `joiner.int8.onnx`), mas `tokens.txt` y `bpe.vocab` |

## Arquitectura y entrenamiento

El modelo subyacente es un transducer TDT de NeMo, una variante de los transducers RNN-T en la que el predictor emite conjuntamente tokens y duraciones, lo que reduce el numero de pasos de decodificacion. La exportacion separa la red en encoder, decoder (predictor) y joiner, que sherpa-onnx ejecuta de forma secuencial. La entrada es audio mono a 16 kHz y el modelo funciona en modo offline, procesando el contexto completo de cada segmento que se le entrega.

Los pesos originales fueron entrenados por DeNA mediante fine-tuning de `nvidia/parakeet-tdt-0.6b-ja`, y la model card remite a la ficha del modelo base para consultar los datos de entrenamiento y sus licencias. Esta conversión concreta no aporta informacion sobre el corpus, el numero de tokens ni el proceso de alineacion o ajuste fino; solo documenta el procedimiento de exportacion: restauracion del archivo `.nemo` en CPU, conversion del checkpoint de bfloat16 a float32 antes de exportar y escritura de los metadatos `is_tdt: 1` y `feat_dim: 80` en el encoder. La exportacion se realizo con NeMo 2.7.3 y torch 2.14.0, partiendo del script de sherpa-onnx para `nvidia/parakeet-tdt-0.6b-v2` (Apache-2.0).

## Capacidades

- Reconocimiento automatico del habla en japones sobre audio mono a 16 kHz, en modo offline.
- Transcripcion con puntuacion y lecturas en katakana, segun el esquema de evaluacion descrito.
- Soporte de hotwords mediante `bpe.vocab` y busqueda por haz modificada en sherpa-onnx.
- Robustez frente a ruido: en la prueba de sanidad mantiene un CER bajo con ruido rosa a 10 dB y 0 dB de SNR, y no genera texto en clips que solo contienen ruido.
- Ejecucion en CPU sin GPU, con un factor de tiempo real de 0,045 con 4 hilos.
- No soporta tool calling, agentes, vision, audio de entrada mas alla del propio ASR ni modo de razonamiento; es un modelo puramente acustico.

## Casos de uso

- Subtitulado y transcripcion de reuniones en japones: al ser offline y aceptar segmentos completos, se puede dividir el audio en silencios y transcribir cada intervencion con buena precision, ejecutandolo en servidores sin GPU.
- Asistentes de voz embebidos: el paquete ONNX int8 corre en CPU con un RTF de 0,045, lo que permite integrarlo en dispositivos de borde o contenedores ligeros para dictado y comandos de voz en japones.
- Analisis de llamadas de atencion al cliente: la orientacion a dialogo del modelo base y su tolerancia al ruido (CER del 2,7 % a 0 dB de SNR) lo hacen adecuado para transcribir grabaciones telefonicas con calidad variable.
- Indexacion y busqueda de archivos de audio: transcribir lotes de grabaciones en japonés para alimentar motores de busqueda o sistemas de gestion documental, aprovechando el bajo coste de inferencia en CPU.
- Generacion de actas y resumenes a partir de audio: la transcripcion sirve como etapa previa a un modelo de lenguaje que estructure el contenido; la puntuacion y las lecturas en katakana facilitan el posprocesado.
- Filtrado de ruido y deteccion de silencio en pipelines de voz: la prueba de sanidad muestra que el modelo no emite texto en clips que solo contienen ruido, lo que ayuda a descartar segmentos no hablados antes de etapas posteriores.
- Prototipado e investigacion en ASR japones: al estar en ONNX y ser facil de cargar con sherpa-onnx, sirve como linea base reproducible en CPU para comparar variantes de cuantizacion o decodificacion.

## Benchmarks y rendimiento

La model card incluye una prueba de sanidad, no un benchmark formal: 50 enunciados cortos en japones leidos por un unico hablante, las mismas locuciones con ruido rosa a 10 dB y 0 dB de SNR, y 21 clips que solo contienen ruido (blanco, rosa, marron, zumbido de red, clics, ventilador y respiracion, en tres niveles). Se mide la tasa de error de caracteres sobre lecturas en katakana, sin puntuacion, con busqueda voraz, int8 y 4 hilos de CPU.

| Modelo | Limpio | SNR 10 dB | SNR 0 dB | Clips solo ruido con salida | Factor de tiempo real |
|---|---|---|---|---|---|
| nvidia/parakeet-tdt_ctc-0.6b-ja (CTC, sherpa-onnx int8) | 3,0 % | 5,0 % | 7,5 % | 18/21 | 0,036 |
| este paquete | 1,0 % | 1,1 % | 2,7 % | 0/21 | 0,045 |

No se han publicado resultados de benchmarks estandar (por ejemplo, sobre corpus publicos de ASR japones) en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo esta disenado para ejecutarse sin GPU; el repo ocupa 0,7 GB y los tres archivos ONNX int8 son los que se cargan en memoria.
- Memoria: no se especifica un requisito de RAM; por el tamano del modelo (0,6 B en int8) el consumo es del orden de cientos de megabytes, aunque la cifra exacta no esta disponible.
- GPU: no es necesaria; no se documenta soporte ni rendimiento en A100, H100 o RTX 4090 para esta exportacion.
- Despliegue: sherpa-onnx (probado con la version 2.0.3) mediante `OfflineRecognizer.from_transducer` con `model_type="nemo_transducer"`; el paquete no esta pensado para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: factor de tiempo real de 0,045 con 4 hilos de CPU en la prueba de sanidad; el modelo comparable CTC reporta 0,036. La latencia por segmento depende de la duracion del audio de entrada, ya que el modo es offline.
- Entrada: audio mono a 16 kHz; es necesario segmentar el audio largo en silencios antes de pasarlo al reconocedor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / modo | Rendimiento (prueba de sanidad) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| este paquete (TDT, int8 ONNX) | 0,6 B | offline, contexto completo | CER 1,0 % limpio; 2,7 % a 0 dB SNR; 0/21 salidas en ruido | CC BY 4.0 | Hugging Face, sherpa-onnx |
| nvidia/parakeet-tdt_ctc-0.6b-ja (rama CTC, int8 sherpa-onnx) | 0,6 B | offline, contexto completo | CER 3,0 % limpio; 7,5 % a 0 dB SNR; 18/21 salidas en ruido | CC BY 4.0 | Hugging Face, sherpa-onnx |
| dena-ai/parakeet-tdt_ctc-0.6b-ja-dialogue (original `.nemo`) | 0,6 B | offline, contexto completo | no disponible en esta informacion | CC BY 4.0 | Hugging Face, NeMo |

La comparacion se limita a variantes del mismo modelo base; no se dispone de datos de otros ASR japoneses comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion no oficial: DeNA no respalda este paquete; los pesos son suyos y este repositorio solo cambia el formato y la precision.
- La evaluacion es una prueba de sanidad con 50 enunciados de un unico hablante y 21 clips de ruido; no sustituye a una evaluacion sobre corpus diversos y no permite extrapolar el rendimiento a otras condiciones.
- Modelo exclusivamente en japones; no se documenta soporte multilingue.
- Modo offline: requiere segmentar el audio largo en silencios; no esta pensado para streaming en tiempo real.
- Riesgo de alucinacion: aunque en la prueba de sanidad no genero salida en clips de ruido, no hay garantia de que no produzca texto espurio en otras condiciones acusticas.
- La cuantizacion int8 puede degradar ligeramente la precision respecto a los pesos originales en float32 o bfloat16; no se aportan datos de esa comparacion.
- Licencia CC BY 4.0: permite uso comercial con atribucion a DeNA y a NVIDIA como autores originales; es necesario conservar la atribucion y consultar las condiciones de los datos de entrenamiento en la ficha del modelo base.
- No se documentan sesgos especificos; al ser un modelo acustico, puede tener peor rendimiento con acentos, dialectos o hablantes no representados en el entrenamiento original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ktat/sherpa-onnx-nemo-parakeet-tdt_ctc-0.6b-ja-dialogue-int8
- Modelo base (DeNA): https://huggingface.co/dena-ai/parakeet-tdt_ctc-0.6b-ja-dialogue
- Modelo del que deriva el base (NVIDIA): https://huggingface.co/nvidia/parakeet-tdt_ctc-0.6b-ja
- sherpa-onnx (repositorio): https://github.com/k2-fsa/sherpa-onnx
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
