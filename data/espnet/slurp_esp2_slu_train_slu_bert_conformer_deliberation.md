# espnet/slurp_esp2_slu_train_slu_bert_conformer_deliberation

## Resumen

El modelo `espnet/slurp_esp2_slu_train_slu_bert_conformer_deliberation` es un sistema de comprension del habla (SLU, Spoken Language Understanding) construido sobre ESPnet3 dentro de la receta `egs3/slurp/esp2_slu`. Resuelve la tarea conjunta de reconocimiento automatico del habla (ASR) y clasificacion de intencion sobre el corpus SLURP, de modo que una sola hipotesis de decodificacion contiene tanto la etiqueta de intencion (como primer token) como la transcripcion completa del enunciado.

Tecnicamente combina un encoder Conformer de 12 bloques (512 dimensiones, 8 cabezas de atencion) con un decoder Transformer de 6 bloques y un postdecoder basado en `bert-base-cased` que implementa un esquema de deliberacion en dos pasadas. El bundle empaquetado contiene 294.584.528 parametros (todos entrenables, 1,18 GB en float32) y un tokenizador BPE de 1000 unidades que incorpora las etiquetas de intencion como simbolos definidos por el usuario.

Es relevante para quien necesite un pipeline de SLU de referencia en ESPnet3 sobre SLURP, con soporte de decodificacion en dos pasadas (audio y transcripcion), aunque el propio autor advierte de que las metricas no se incluyeron en el bundle y de que debe usarse la configuracion de inferencia de la receta original para obtener resultados validos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Conformer (12 bloques) + decoder Transformer (6 bloques) + postdecoder BERT (`bert-base-cased`) con deliberacion en dos pasadas |
| Parametros totales | 294.584.528 (100 % entrenables) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende de la longitud de utterance del corpus SLURP; ventana de atencion relativa) |
| Tipos de cuantizacion | no disponible (pesos en `torch.float32` al 100 %) |
| Idiomas soportados | no disponible en la model card; el corpus SLURP es de ingles hablado |
| Licencia | no disponible |
| Formato de pesos | checkpoint ESPnet (`.pth`/bundle de receta); no se distribuye en safetensors ni GGUF |
| Entrada de audio | 16 kHz, frontend `n_fft=512`, `win_length=400`, `hop_length=160` |
| Tokenizador | BPE con `vocab_size=1000` + lista de tokens de transcripcion |
| Tamano del repo | 1,2 GB |
| Clase del modelo | `ESPnetSLUModel` |
| Buffers / modulos | 46.184 buffers (188,93 KB); 1.120 modulos (880 hojas) |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema `esp2_slu` de ESPnet3: un encoder Conformer (`output_size=512`, `attention_heads=8`, `linear_units=2048`, `num_blocks=12`, `cnn_module_kernel=31`, atencion relativa `rel_selfattn` con `pos_enc_layer_type=rel_pos`, activacion Swish y estilo Macaron) procesa features tipo filterbank normalizadas con `utterance_mvn`. Sobre el encoder se aplica SpecAugment (time warp, 2 mascaras de frecuencia de hasta 30 bins y 2 mascaras de tiempo de hasta 40 frames). Un decoder Transformer de 6 bloques genera la secuencia objetivo, que comienza por la etiqueta de intencion seguida de la transcripcion. El modelo usa perdida hibrida con `ctc_weight=0.3`, `lsm_weight=0.1` y `length_normalized_loss=false`.

La innovacion principal es el postdecoder de deliberacion: un modelo `bert-base-cased` con `output_size=512` que reencoda la salida del decoder y la refina en una segunda pasada. Esta configuracion tambien admite una entrada `transcript` adicional (decodificacion en dos pasadas), pensada para re-puntuar hipotesis de primera pasada. Durante el entrenamiento se congelan (`freeze_param: encoder`, `postdecoder.model`) el encoder y el backbone BERT del postdecoder, por lo que solo se optimizan el decoder, las proyecciones del postdecoder y el resto de la cabeza. El optimizador es Adam con `lr=2e-4`, `weight_decay=1e-6` y un `WarmupLR` de 25.000 pasos; el criterio de mejor modelo es `valid/acc` sobre las 10 mejores epocas. Los datos de entrenamiento combinan los splits `train` y `train_synthetic` del corpus SLURP con transcripciones (`with_transcript: true`), validacion sobre `devel`. No se documenta el numero exacto de horas ni de tokens de entrenamiento.

## Capacidades

- Reconocimiento automatico del habla (ASR) sobre utterances de dominio SLURP (comandos y consultas de asistente virtual) en ingles.
- Clasificacion de intencion (intent classification) integrada en la misma secuencia de salida: el primer token decodificado es la etiqueta de intencion.
- Generacion conjunta de intencion y transcripcion en una sola hipotesis (`hyp_intent` y `hyp_transcript` via `SLUInferenceRunner`).
- Deliberacion en dos pasadas: el postdecoder BERT refina la salida del decoder; opcionalmente acepta una transcripcion externa como segunda entrada.
- Decodificacion hibrida CTC + atencion (`ctc_weight=0.3`).
- No dispone de tool calling, function calling, capacidades de agente, vision, audio generativo ni modo de razonamiento explicito.
- Capacidad multilingue: no disponible (el corpus SLURP es en ingles; la model card no declara otros idiomas).

## Casos de uso

- Prototipado de asistentes de voz de dominio cerrado: el modelo devuelve en una sola pasada la intencion y la transcripcion, lo que simplifica el enrutado a skills en un asistente tipo SLURP (musica, alarmas, clima, calendario).
- Benchmark de referencia en ESPnet3: sirve como baseline reproducible para comparar variantes de encoder, postdecoder o esquemas de deliberacion en la receta `egs3/slurp/esp2_slu`.
- Investigacion en SLU conjunto ASR+intent: permite estudiar el efecto de congelar el encoder y el backbone BERT, y del peso CTC, sobre la exactitud de intencion y la tasa de error de palabra.
- Re-puntuacion de transcripciones externas: la configuracion de dos pasadas con entrada `transcript` permite medir como mejora la intencion cuando se dispone de una transcripcion de un ASR de primera pasada.
- Evaluacion de robustez acustica: al incluir SpecAugment y normalizacion `utterance_mvn`, es util para analizar degradacion en condiciones de ruido controladas sobre SLURP.
- Extraccion de etiquetas de intencion para analitica: procesar lotes de audio de un asistente para poblar un dataset etiquetado de intenciones y transcripciones, siempre que se valide la calidad de las hipotesis.
- Docencia y formacion: ejemplo completo de pipeline ESPnet3 con encoder Conformer, decoder Transformer y postdecoder BERT, con configuracion de entrenamiento expuesta en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las metricas no se incluyeron en el bundle ("Metrics were not bundled") y que debe ejecutarse la etapa `measure` antes de `pack_model` para incorporar resultados de evaluacion. No se deben asumir cifras de exactitud de intencion ni de WER.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: el checkpoint ocupa 1,18 GB en pesos; con activaciones y buffers, cabe holgadamente en GPUs con 8 GB o mas.
- GPU recomendadas: cualquier GPU con al menos 8 GB (RTX 3060/4060, RTX 4070, RTX 4090, A100, H100). Al ser un modelo de ~295 M parametros, no requiere aceleradores de gama alta.
- Cabe en GPU de consumo: si, en todas las RTX modernas con 8 GB o mas; tambien podria ejecutarse en CPU para inferencia por lotes pequenos, con latencia mayor.
- Opciones de despliegue: el modelo esta empaquetado como bundle de ESPnet3 y debe cargarse con la configuracion de inferencia de la receta original (`SLUInferenceRunner`). No hay pesos GGUF ni safetensors, por lo que no es directamente compatible con llama.cpp, Ollama ni vLLM. El despliegue pasa por ESPnet3 o por exportacion manual.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye resultados de benchmarks ni referencias a modelos comparables de la misma categoria (SLU conjunto ASR+intent sobre SLURP). Como referencia estructural, la propia receta `egs3/slurp/esp2_slu` permite entrenar variantes (por ejemplo, sin postdecoder de deliberacion o con otros encoders), pero no se dispone de cifras para comparar.

## Limitaciones y advertencias

- Las metricas de evaluacion no estan incluidas en el bundle; cualquier cifra de rendimiento debe obtenerse ejecutando la etapa `measure` de la receta.
- El modelo predice la intencion como primer token de la secuencia: puntuar la hipotesis cruda (`hyp`) contra una transcripcion de referencia contabiliza la etiqueta de intencion como error de palabra. Es obligatorio usar `SLUInferenceRunner` para separar `hyp_intent` y `hyp_transcript`.
- En la configuracion de dos pasadas, el modelo debe decodificarse con la configuracion de inferencia con la que fue entrenado; un modelo entrenado con hipotesis de primera pasada evaluado contra transcripciones de referencia se mide en una condicion que nunca vio.
- Dominio restringido: SLURP es un corpus de comandos de asistente en ingles; el rendimiento fuera de ese dominio o en otros idiomas no esta documentado y probablemente sea pobre.
- Licencia no declarada: no se puede confirmar el uso comercial sin consultar al autor o al repositorio de origen.
- El encoder y el backbone BERT del postdecoder estan congelados durante el entrenamiento, lo que limita la adaptacion a dominios distintos del corpus original.
- El repositorio se genero a partir de un arbol git "dirty" (`d5355a222fc`), lo que puede implicar diferencias no versionadas respecto al codigo publicado.
- Riesgo de alucinacion en la transcripcion: como todo modelo generativo de ASR, puede producir palabras plausibles no presentes en el audio, especialmente en utterances ruidosos o fuera de distribucion.
- No hay informacion sobre sesgos demograficos o acusticos del corpus SLURP en la model card.
- Formato de pesos no estandar (bundle ESPnet): requiere el stack ESPnet3 y la receta original para la construccion del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/espnet/slurp_esp2_slu_train_slu_bert_conformer_deliberation
- Repositorio de origen del autor: https://github.com/KimHaeri/espnet (rama `egs3-slurp-slu`)
- ESPnet (organizacion en Hugging Face): https://huggingface.co/espnet
- Repositorio oficial de ESPnet: https://github.com/espnet/espnet
- Corpus SLURP: https://github.com/pswietojanski/slurp
- Paper de SLURP (Bastianelli et al., 2020): https://arxiv.org/abs/2005.11362
- Paper de Conformer (Gulati et al., 2020): https://arxiv.org/abs/2005.08100
- BERT (`bert-base-cased`): https://huggingface.co/bert-base-cased
