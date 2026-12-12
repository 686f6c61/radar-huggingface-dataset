# espnet/owsm_v4_clean_esp2_s2t_owsm_v4_base_102M

## Resumen

OWSM v4 base (102M) empaquetado con ESPnet3 es un modelo de reconocimiento y traduccion de voz (speech-to-text) desarrollado por el equipo de ESPnet. El checkpoint subyacente es el OWSM v4 base publicado originalmente por el proyecto OWSM (Open Whisper-style Speech Model), un modelo entrenado con datos de multiples idiomas y tareas que combina reconocimiento automatico del habla (ASR) y traduccion de voz (ST) en un unico sistema. Este repositorio concreto no contiene pesos propios: es un paquete de configuracion que descarga los pesos, la configuracion y el modelo SentencePiece desde `espnet/owsm_v4_base_102M` en tiempo de carga.

El modelo emplea una arquitectura encoder-decoder de tipo Branchformer (E-Branchformer) con 6 bloques en el encoder y 6 en el decoder, atencion con 6 cabezas y un tamano oculto de 384, lo que da lugar a unos 102 millones de parametros. Esta disenado para procesar audio de 16 kHz mono de duracion superior a 30 segundos, y acepta indicaciones de idioma (`language`) y tarea (`asr` o `st_<lang>`) junto con la entrada de audio para fijar el comportamiento del prompt.

La relevancia de este paquete es fundamentalmente de integracion: demuestra el nuevo sistema `esp2_s2t` de ESPnet3 (introducido en el PR #6846 de ESPnet) y sirve como referencia para recetas de entrenamiento y evaluacion sobre el corpus `owsm_v4_clean`. Conviene senalar que el autor advierte explicitamente de que se trata del checkpoint publicado de OWSM v4, no de un modelo entrenado con la receta `owsm_v4_clean`, y que sera reemplazado cuando exista un modelo entrenado con dicha receta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder E-Branchformer (encoder) + Transformer (decoder) |
| Parametros totales | 102M (aproximado, segun nombre del checkpoint) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | audio de mas de 30 segundos soportado; ventana de entrenamiento de 30 s |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | multilingue (seleccionable mediante el parametro `language`, p. ej. `eng`); lista completa no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (los pesos se descargan desde `espnet/owsm_v4_base_102M` al cargar) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma OWSM: un encoder E-Branchformer que combina atencion self-attention con capas CGMLP y convoluciones de fusion (merge_conv_kernel de 31), alimentado por un frontend convolucional `conv2d8` sobre caracteristicas mel de 128 bandas (n_fft 512, win_length 400, hop_length 160, ventana de 16 kHz). El encoder tiene 6 bloques con 384 dimensiones ocultas, 6 cabezas de atencion y FFN de 1536 unidades, con normalizacion global mean-variance y SpecAugment (mascara de frecuencia y de tiempo). El decoder es un Transformer de 6 bloques con las mismas dimensiones, y el entrenamiento combina perdida CTC (peso 0,3) con perdida de entropia cruzada etiquetada suavizada (lsm_weight 0,1).

Segun la model card, el checkpoint fue entrenado con `egs2/owsm_v4` sobre el conjunto completo de datos de OWSM v4, no con la receta `owsm_v4_clean` que aparece en la configuracion. La configuracion de entrenamiento mostrada (optimizador AdamW con lr 1e-3, scheduler piecewise linear warmup, batch de 20, 2 dispositivos) corresponde a la receta y no se uso para entrenar este checkpoint. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla (ASR) multilingue, con seleccion de idioma mediante el parametro `language`.
- Traduccion de voz (speech translation) a otros idiomas mediante tareas `st_<lang>`.
- Procesamiento de audio de 16 kHz mono de duracion superior a 30 segundos.
- Generacion de transcripciones con marcas de tiempo opcionales (simbolos de tiempo en la configuracion del preprocesador).
- Manejo de texto previo (`text_prev`) como contexto para decodificacion condicionada.
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento extendido.
- No se documenta soporte de vision ni audio mas alla de la entrada de voz.

## Casos de uso

- Transcripcion de reuniones y actas: el modelo acepta audio de mas de 30 segundos y puede transcribir conversaciones multilingues seleccionando el idioma con el parametro `language`, lo que lo hace util para generar actas automaticas en entornos corporativos.
- Subtitulado automatico de video: gracias a la generacion de marcas de tiempo configurable en el preprocesador, puede producir transcripciones alineadas temporalmente para plataformas de video.
- Traduccion de voz para contenido audiovisual: la tarea `st_<lang>` permite traducir directamente el habla de un idioma a texto en otro, util para doblaje y localizacion de contenido.
- Atencion al cliente por voz: integrado en un pipeline de telefonia, puede transcribir llamadas en tiempo real o por lotes para su analisis y enrutamiento.
- Investigacion en ASR multilingue: al ser un checkpoint de referencia del proyecto OWSM con arquitectura E-Branchformer, sirve como linea base para experimentos academicos y comparativas de sistemas.
- Prototipado con ESPnet3: el paquete demuestra el sistema `esp2_s2t` y sirve para validar flujos de inferencia y publicacion de modelos dentro del ecosistema ESPnet3.
- Generacion de datos etiquetados: transcripcion masiva de corpus de audio para construir datasets de texto alineado con voz.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el corpus de evaluacion (probablemente LibriSpeech, dado el dataset de entrenamiento):

| Dataset | CER | TER | WER |
|---|---|---|---|
| test_clean | 1,45 | 4,75 | 3,80 |
| test_other | 3,96 | 11,03 | 8,96 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) al tratarse de un modelo de voz.

## Requisitos de hardware

- VRAM estimada para inferencia: con 102M de parametros, el modelo en precision completa ocupa aproximadamente 0,4 GB; en fp16 en torno a 0,2 GB, mas el overhead de activaciones y del frontend.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; se puede ejecutar en GPUs de consumo como RTX 3060, RTX 4060 o superiores, e incluso en CPU para audio corto.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna e incluso en placas integradas para inferencia por lotes pequenos.
- Opciones de despliegue: el paquete esta disenado para el sistema `esp2_s2t` de ESPnet3 (PR #6846), con carga mediante `espnet3.publication.InferenceModel`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OWSM v4 base 102M (este paquete) | 102M | mas de 30 s | ASR y ST multilingue | no disponible | Hugging Face (espnet) |
| Whisper base | 74M | 30 s | ASR y traduccion | MIT | OpenAI / Hugging Face |
| Whisper small | 244M | 30 s | ASR y traduccion | MIT | OpenAI / Hugging Face |
| OWSM v4 base (checkpoint original) | 102M | mas de 30 s | ASR y ST multilingue | no disponible | Hugging Face (espnet/owsm_v4_base_102M) |

La comparativa con Whisper es la mas natural por tamano y tarea, pero no se dispone de resultados de benchmarks comparativos directos en la informacion proporcionada para establecer diferencias cuantitativas de rendimiento.

## Limitaciones y advertencias

- El repositorio no contiene pesos propios: depende de la descarga de `espnet/owsm_v4_base_102M`, por lo que su disponibilidad y comportamiento estan ligados a ese checkpoint externo.
- Segun el autor, no es un modelo entrenado con la receta `owsm_v4_clean`; la configuracion mostrada no corresponde al entrenamiento real del checkpoint y sera reemplazado en el futuro.
- Requiere el sistema `esp2_s2t` de ESPnet3 (PR #6846), lo que limita su uso a esa version del framework y anade dependencia de codigo en desarrollo.
- La licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar el uso comercial sin consultar el repositorio original.
- No se documentan sesgos conocidos ni tasas de alucinacion; como todo sistema ASR, puede producir transcripciones erroneas en audio con ruido, acentos no vistos o idiomas poco representados.
- El audio debe ser 16 kHz mono; otras frecuencias o canales requieren preprocesado previo.
- No es un modelo de lenguaje general: no soporta generacion de texto libre, codigo, matematicas ni tool calling.
- Los resultados de benchmarks se limitan a dos conjuntos de evaluacion (test_clean y test_other); no hay datos de robustez en dominios acusticos diversos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/espnet/owsm_v4_clean_esp2_s2t_owsm_v4_base_102M
- Checkpoint original de pesos: https://huggingface.co/espnet/owsm_v4_base_102M
- PR de ESPnet3 con el sistema esp2_s2t: https://github.com/espnet/espnet/pull/6846
- Repositorio ESPnet: https://github.com/espnet/espnet
- Proyecto OWSM (referencia del modelo base): no disponible en la informacion proporcionada.
