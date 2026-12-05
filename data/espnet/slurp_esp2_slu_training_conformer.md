# espnet/slurp_esp2_slu_training_conformer

## Resumen

El modelo `espnet/slurp_esp2_slu_training_conformer` es un sistema de comprensión del habla (spoken language understanding, SLU) empaquetado como bundle de ESPnet3, generado a partir de la receta `egs3/slurp/esp2_slu`. Lo desarrolla el equipo de ESPnet y está entrenado sobre el corpus SLUР (SLURP), un conjunto de datos de referencia para tareas de intención y transcripción a partir de audio. Resuelve, en una sola pasada, la transcripción del habla y la predicción de la intención del usuario, devolviendo ambas cosas en una única hipótesis de decodificación.

La arquitectura combina un encoder Conformer de 12 bloques con un decoder Transformer de 6 bloques, con un total de 109.994.960 parámetros (unos 110 M) en precisión float32 (439,98 MB). No es un modelo de lenguaje generativo: es un modelo acústico-seq2seq especializado en comandos de voz, con un vocabulario BPE de 1000 tokens y una ventana de contexto definida por la longitud de la utterance de audio, no por tokens de texto.

Su relevancia es práctica para quien necesite un componente SLU ligero y reproducible en pipelines de voz: el bundle incluye checkpoint y configuración, y la decodificación permite separar la etiqueta de intención del transcript mediante `SLUInferenceRunner`. No obstante, la model card advierte de que las métricas no se incluyeron en el paquete y que deben regenerarse ejecutando la etapa `measure` de la receta original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Conformer (12 bloques) + decoder Transformer (6 bloques), ESPnet3 `esp2_asr` |
| Parametros totales | 109.994.960 (100% entrenables) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (definida por la longitud de la utterance de audio; no hay ventana de tokens declarada) |
| Tipos de cuantizacion | no disponible (pesos en float32; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (el corpus SLURP es predominantemente en ingles, pero la model card no lo declara) |
| Licencia | no disponible |
| Formato de pesos | checkpoint de ESPnet (PyTorch, float32); tamano del repo 0,4 GB |
| Vocabulario | BPE de 1000 tokens (`bpe_1000`) |
| Frontend | n_fft 512, win_length 400, hop_length 160 (16 kHz) |
| Normalizacion | utterance_mvn |
| Perdida | CTC weight 0,3 + atencion (label smoothed, lsm_weight 0,1) |

## Arquitectura y entrenamiento

El encoder es un Conformer con `output_size` 512, 8 cabezas de atencion, 2048 unidades lineales, 12 bloques, estilo macaron, codificacion posicional relativa (`rel_pos`) y modulo CNN con kernel 31. El decoder es un Transformer de 6 bloques con 8 cabezas y 2048 unidades lineales. La entrada pasa por un frontend de espectrograma (n_fft 512, win 400, hop 160) y una capa `conv2d`, con normalizacion `utterance_mvn`. El entrenamiento usa una funcion de perdida hibrida con `ctc_weight` 0,3 y label smoothing de 0,1, optimizador Adam (lr 1e-3, weight decay 1e-6) y scheduler WarmupLR con 5000 pasos de calentamiento.

Los datos de entrenamiento provienen del corpus SLURP, con splits `train` y `train_synthetic` para entrenamiento y `devel` para validacion (el split de test no esta configurado en esta receta). El tokenizador se construye con SentencePiece BPE de 1000 tokens y `character_coverage` 1,0, incorporando las etiquetas de intencion como simbolos definidos por el usuario. Se aplica SpecAugment (time warp, 2 mascaras de frecuencia de hasta 30 bins y 2 mascaras de tiempo de hasta 40 frames). No se documenta en la informacion disponible el numero total de tokens/horas de audio, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables a este tipo de modelo).

La innovacion funcional es que el modelo empaqueta la intencion como primer token de la secuencia decodificada, seguida del transcript, de modo que una sola hipotesis contiene ambas salidas. `SLUInferenceRunner` las separa en `hyp_intent` y `hyp_transcript`. Existe ademas una configuracion de dos pasadas que lee un `transcript` de entrada y lo codifica en el post-decoder.

## Capacidades

- Reconocimiento automatico del habla (ASR) en formato seq2seq sobre audio de 16 kHz.
- Prediccion de intencion (intent classification) integrada en la misma secuencia que el transcript.
- Salida conjunta: la etiqueta de intencion se emite como primer token de la hipotesis decodificada.
- Modo de dos pasadas: acepta un transcript de entrada y lo procesa en el post-decoder.
- Decodificacion hibrida CTC/atencion con peso CTC de 0,3.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no declaradas; el corpus de origen es SLURP (ingles).
- Capacidades especiales (thinking mode, vision, audio generativo): no disponibles; el modelo es exclusivamente de audio a texto+intencion.

## Casos de uso

- **Asistentes de voz para comandos de dominio cerrado**: el modelo recibe el audio del usuario y devuelve simultaneamente la intencion (p. ej. "reproducir_musica") y el transcript, lo que permite enrutar la peticion a un handler concreto sin una etapa separada de clasificacion.
- **Sistemas de atencion al cliente telefónica**: con utterances cortas y un vocabulario BPE de 1000 tokens, puede clasificar la intencion de la llamada y transcribir el primer turno del usuario para enrutamiento y registro.
- **Pipelines de voz embebidos o de bajo coste**: con 110 M de parametros y 440 MB en float32, es viable en CPU o en GPUs de gama media para inferencia por lotes de comandos, sin necesidad de infraestructura de gran escala.
- **Prototipado e investigacion en SLU**: al ser un bundle reproducible de ESPnet3 derivado de la receta `egs3/slurp/esp2_slu`, sirve como linea base para comparar arquitecturas Conformer frente a otros sistemas SLU sobre SLURP.
- **Preprocesado de audio para analitica**: transcripcion masiva de grabaciones de comandos con etiquetado de intencion para construir datasets etiquetados o auditar la calidad de un pipeline existente.
- **Integracion en entornos de investigacion con ESPnet**: el checkpoint y la configuracion permiten reconstruir el backend y ejecutar la etapa `infer` de la receta original, facilitando la extension a nuevas tareas o idiomas.
- **Evaluacion controlada de dos pasadas**: la configuracion de dos pasadas permite medir el impacto de reinyectar el transcript en el post-decoder, util para estudiar correccion de errores ASR en SLU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las metricas no se incluyeron en el bundle y que deben regenerarse ejecutando la etapa `measure` antes de `pack_model`. No se dispone de cifras de WER, precision de intencion ni latencia/throughput.

## Requisitos de hardware

- **VRAM estimada**: con 109.994.960 parametros en float32, el checkpoint ocupa unos 440 MB; la inferencia requiere adicionalmente memoria para activaciones y buffers, por lo que un presupuesto de 1-2 GB de VRAM es suficiente en la mayoria de configuraciones.
- **GPU recomendadas**: cualquier GPU con al menos 2 GB de memoria (GTX 1650, RTX 3060, RTX 4090, A100, H100). El modelo no necesita GPU de datacenter.
- **Consumer GPU**: si, cabe holgadamente en cualquier GPU de consumo moderna e incluso en CPU para inferencia por lotes.
- **Opciones de despliegue**: ESPnet3 (etapa `infer` de la receta `egs3/slurp/esp2_slu`), con backend PyTorch. No se documentan exportaciones a vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo acustico de este tamano).
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este modelo ni de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa de la misma categoria (SLU sobre SLURP con arquitecturas seq2seq en ESPnet), existirian otros sistemas de la familia ESPnet/ESPnet3 y modelos Conformer SLU, pero sus parametros, contexto y licencia no estan disponibles en esta busqueda.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| espnet/slurp_esp2_slu_training_conformer | 110 M | no disponible | no disponible | Hugging Face (ESPnet) |
| Alternativas SLU comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Metricas no incluidas**: el bundle no contiene resultados de evaluacion; cualquier cifra de rendimiento debe regenerarse con la etapa `measure` de la receta original.
- **Riesgo de evaluacion incorrecta**: si se puntua la hipotesis cruda `hyp` contra un transcript de referencia, la etiqueta de intencion se contabiliza como error de palabra. Es obligatorio usar `SLUInferenceRunner` para separar `hyp_intent` y `hyp_transcript`.
- **Configuracion de dos pasadas**: un modelo entrenado con hipotesis de primera pasada no debe evaluarse contra transcripts de referencia; hay que decodificar con la configuracion de inferencia con la que fue entrenado.
- **Idioma**: la model card no declara idiomas soportados; el corpus SLURP es predominantemente en ingles, por lo que el uso en castellano no esta validado.
- **Dominio limitado**: entrenado sobre comandos SLURP; el rendimiento fuera de ese dominio (habla espontanea, ruido, acentos no representados) es incierto.
- **Licencia**: no disponible; no se puede confirmar el uso comercial sin consultar la receta o el repositorio de origen.
- **Sesgos**: no documentados en la informacion disponible; al derivar de un corpus acotado, es probable que herede los sesgos de cobertura de hablantes y acentos de SLURP.
- **Alucinacion**: como modelo seq2seq, puede generar transcripciones plausibles pero incorrectas en audio ruidoso o fuera de dominio; no hay mecanismo de abstenccion documentado.
- **Formato de pesos**: checkpoint PyTorch float32 de ESPnet; no hay versiones cuantizadas listas para usar.
- **Reproducibilidad**: el campo Git de la model card indica `71cff429a42 (dirty)`, lo que sugiere que el estado del repositorio de origen no era limpio en el momento del empaquetado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/espnet/slurp_esp2_slu_training_conformer
- Repositorio de origen citado en la model card: https://github.com/KimHaeri/espnet
- Organizacion ESPnet en Hugging Face: https://huggingface.co/espnet
- Repositorio oficial de ESPnet: https://github.com/espnet/espnet
- Corpus SLURP: no disponible en la informacion proporcionada
- Paper o blog del modelo: no disponible en la informacion proporcionada
