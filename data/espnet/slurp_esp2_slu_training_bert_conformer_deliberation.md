# espnet/slurp_esp2_slu_training_bert_conformer_deliberation

## Resumen

El modelo `espnet/slurp_esp2_slu_training_bert_conformer_deliberation` es un sistema de comprension del habla (spoken language understanding, SLU) desarrollado dentro del ecosistema ESPnet3 a partir de la receta `egs3/slurp/esp2_slu`. Su funcion es tomar una senal de audio y producir conjuntamente la intencion del hablante y la transcripcion de la locucion, de modo que una sola hipotesis de decodificacion contiene ambos elementos. El autor del repositorio es la organizacion espnet, mientras que la receta y el bundle fueron generados por el usuario `KimHaeri` sobre una rama de desarrollo (`egs3-slurp-slu`) de un fork del repositorio oficial.

Se trata de un modelo compacto de aproximadamente 294,6 millones de parametros (1,18 GB en float32) que combina un encoder Conformer con un segundo encoder de deliberacion tambien Conformer, un decoder Transformer autorregresivo y un postdecoder basado en BERT (`bert-base-cased`). El entrenamiento se realiza sobre el corpus SLURP, un conjunto de referencia para SLU en dominio abierto, e incluye datos sinteticos (`train_synthetic`) ademas del split de entrenamiento estandar.

Su relevancia practica radica en que integra reconocimiento automatico del habla y clasificacion de intenciones en un unico modelo acoplado, evitando la propagacion de errores de un pipeline en cascada y reduciendo la latencia total. La licencia no esta declarada en la model card, lo que condiciona su uso en produccion hasta que se aclare.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Conformer + encoder de deliberacion Conformer + decoder Transformer + postdecoder BERT (`bert-base-cased`) |
| Parametros totales | 294.584.528 (100 % entrenables) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto; ventana acustica dependiente de la configuracion de inferencia) |
| Tipos de cuantizacion | no disponible (pesos empaquetados en float32; no se documentan variantes GGUF, int8 ni int4) |
| Idiomas soportados | no disponible (el corpus SLURP es predominantemente ingles, pero la model card no lo declara) |
| Licencia | no disponible |
| Formato de pesos | bundle ESPnet (`InferenceModel.from_pretrained`); dtype float32 al 100 % |

## Arquitectura y entrenamiento

El sistema sigue el esquema `esp2_slu` de ESPnet3. La entrada de audio se procesa con un frontend de tipo `default` con `n_fft=512`, `win_length=400` y `hop_length=160` (ventana de 25 ms y salto de 10 ms a 16 kHz), normalizada por utterance MVN. El encoder principal es un Conformer de 12 bloques con `output_size=512`, 8 cabezas de atencion, `linear_units=2048`, convolucion de profundidad con kernel 31, estilo macaron, atencion relativa (`rel_selfattn`) y activacion swish. Sobre el se situa un segundo encoder de deliberacion, tambien Conformer de 12 bloques y 512 dimensiones, pero con capa de entrada lineal, que refina las representaciones antes de la decodificacion. El decoder es un Transformer de 6 bloques y 8 cabezas con atencion cruzada sobre la salida del deliberador, y existe un postdecoder que envuelve `bert-base-cased` con salida proyectada a 512 dimensiones.

El entrenamiento usa una funcion de perdida combinada con `ctc_weight=0.3`, `lsm_weight=0.1` y sin normalizacion por longitud, optimizador Adam con `lr=2e-4`, `weight_decay=1e-6` y scheduler WarmupLR con 25.000 pasos de calentamiento. Se aplica SpecAugment con time warping, dos mascaras de frecuencia de hasta 30 bins y dos mascaras de tiempo de hasta 40 frames. El tokenizador es BPE con vocabulario de 1.000 unidades, y los simbolos definidos por el usuario corresponden a las etiquetas de intencion, de forma que la intencion se emite como primer token de la secuencia decodificada. Los parametros del encoder y de `postdecoder.model` estan congelados (`freeze_param`), lo que sugiere un entrenamiento en dos fases: primero el encoder acustico y despues el modulo de deliberacion con BERT congelado. El dataset combina los splits `train` y `train_synthetic` con transcripcion, y valida sobre `devel`.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) y clasificacion de intencion en una sola pasada de decodificacion.
- Modo de deliberacion de dos pasadas: acepta una transcripcion de entrada (por ejemplo, la hipotesis de un primer paso) que el postdecoder BERT codifica para refinar la prediccion.
- Salida estructurada con `hyp_intent` y `hyp_transcript` separados mediante `SLUInferenceRunner`.
- Entrenamiento con datos sinteticos adicionales, lo que puede mejorar la robustez ante variaciones de locucion.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multimodales mas alla del audio de entrada ni modo de razonamiento explicito.
- Capacidades multilingues: no declaradas.

## Casos de uso

- Asistentes de voz para dominio abierto: el modelo clasifica la intencion y transcribe la frase en una sola inferencia, lo que simplifica el enrutado a skills o acciones concretas en asistentes tipo Alexa o Google Assistant.
- Automatizacion de centros de contacto: permite etiquetar llamadas por intencion (consultar saldo, cancelar pedido, reclamacion) y obtener la transcripcion en el mismo paso, reduciendo coste frente a pipelines ASR + NLU separados.
- Enrutado inteligente de llamadas: la intencion predicha como primer token puede usarse directamente como clave de encaminamiento hacia el departamento o agente adecuado.
- Analitica de conversaciones: procesamiento por lotes de grabaciones para extraer intenciones y transcripciones que alimenten dashboards de motivos de contacto.
- Sistemas de dictado con comandos: la transcripcion combinada con la intencion permite distinguir entre texto dictado y comandos de control en aplicaciones de voz.
- Investigacion en SLU end-to-end: el modelo sirve como baseline reproducible sobre SLURP para comparar arquitecturas Conformer con deliberacion y postdecoder BERT.
- Prototipado de interfaces de voz en ingles: al estar entrenado sobre SLURP, es adecuado para demos y pruebas de concepto en ese dominio antes de escalar a otros idiomas o dominios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las metricas no se incluyeron en el bundle y que debe ejecutarse la etapa `measure` antes de `pack_model` para incorporar los resultados de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 1,2-1,5 GB solo para pesos, mas activaciones y buffers; en la practica cabe en GPUs consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; una RTX 3060, RTX 4060, RTX 4090 o una T4 son suficientes. Para lotes grandes, A100 o H100 aportan margen pero no son necesarias.
- Cabe en GPU consumer: si, practicamente en cualquier tarjeta moderna con 4 GB o mas.
- Despliegue: el modelo esta empaquetado para ESPnet3 (`InferenceModel.from_pretrained`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje y no a este tipo de sistema acustico.
- Latencia y throughput: no disponibles; dependeran del hardware, del tamano del lote y de si se usa el modo de una o dos pasadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| espnet/slurp_esp2_slu_training_bert_conformer_deliberation | 294,6 M | no disponible | no disponible | no disponible | Hugging Face (ESPnet) |
| Otros modelos SLU de ESPnet sobre SLURP | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Modelos ASR + NLU en cascada (p. ej. Whisper + clasificador) | variable | variable | no disponible | variable | amplia |

No se dispone de datos de benchmarks ni de comparativas cuantitativas con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta declarada, lo que impide confirmar si el uso comercial esta permitido; es imprescindible aclararlo antes de desplegarlo en produccion.
- El corpus SLURP es predominantemente en ingles; no se declaran capacidades multilingues y el rendimiento en otros idiomas es desconocido.
- Al ser un modelo de reconocimiento del habla, puede alucinar transcripciones en audio ruidoso, con acentos no representados o con solapamiento de hablantes.
- La intencion se emite como primer token de la secuencia; puntuar la hipotesis cruda contra una transcripcion de referencia contabiliza la etiqueta como error de palabra, por lo que debe usarse `SLUInferenceRunner` para separar `hyp_intent` y `hyp_transcript`.
- El modo de dos pasadas debe evaluarse con la misma configuracion de inferencia con la que se entreno (hipotesis de primer paso frente a transcripciones de referencia); medir en una condicion no vista invalida los resultados.
- El bundle no incluye metricas de evaluacion; cualquier cifra de rendimiento debe obtenerse ejecutando la etapa `measure`.
- El modelo fue generado desde una rama de desarrollo (`egs3-slurp-slu`) con estado git sucio (`dirty`), lo que reduce la reproducibilidad exacta del entrenamiento.
- El encoder y `postdecoder.model` estan congelados, lo que limita la adaptacion a nuevos dominios sin reentrenamiento especifico.
- No se documentan sesgos demograficos ni de acento; conviene auditar el comportamiento antes de usarlo en aplicaciones sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/espnet/slurp_esp2_slu_training_bert_conformer_deliberation
- Repositorio de origen del creador: https://github.com/KimHaeri/espnet
- ESPnet (organizacion en Hugging Face): https://huggingface.co/espnet
- Corpus SLURP (referencia del dataset): no disponible en la informacion proporcionada.
