# Bayernator/horst-stage2

## Resumen

HORST Stage 2 es un modelo seq2seq de tipo transformer encoder-decoder entrenado desde cero por el usuario Bayernator para la correccion de errores gramaticales y ortograficos en aleman. Se trata de un checkpoint intermedio (Stufe 2, Schritt 17.478) de un entrenamiento realizado en Kaggle, con la misma arquitectura que el modelo base HORST: 6 capas de encoder y 6 de decoder, dimensiones 1024/4096/16 y un vocabulario de 32.000 tokens gestionado mediante un tokenizer SentencePiece propio. El modelo tiene pesos en fp16 y un tamano de repositorio de aproximadamente 0,4 GB.

El modelo resuelve la tarea de spelling y grammatical error correction (GEC) en aleman, un caso de uso relevante para pipelines de procesamiento de texto, correccion automatica de redacciones y preprocesado de corpus. Su relevancia actual es limitada: se trata de una vista previa interna sin descargas ni likes, con metricas autoinformadas en el log de entrenamiento (Edit-F0,5 de 0,587 en Falko-MERLIN dev y 0,859 en bench-dev sobre 300 ejemplos en modo greedy), que el propio autor califica como valores intermedios y no como un benchmark independiente.

La licencia Apache 2.0 permite uso comercial, aunque el estado experimental del checkpoint y la ausencia de evaluacion externa recomiendan cautela antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq), 6 capas de encoder y 6 de decoder |
| Parametros totales | No disponible (dimensiones 1024/4096/16, vocabulario 32.000) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (`max_len` 1024) |
| Tipos de cuantizacion | No disponible (pesos publicados en fp16) |
| Idiomas soportados | Aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`horst-stage2.pt`) y tokenizer SentencePiece (`spm.model`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder-decoder clasico de 6+6 capas con dimensiones internas 1024/4096/16, vocabulario de 32.000 tokens y longitud maxima de secuencia de 1024. El modelo se entrena desde cero (`from-scratch`), sin partir de un modelo preentrenado, y los pesos se almacenan en fp16. El checkpoint corresponde al paso 17.478 de una ejecucion de entrenamiento en Kaggle (Stufe 2), por lo que el autor lo describe como una vista previa.

Un punto critico es el tokenizer: el modelo emplea un `spm.model` propio que no es compatible con el tokenizer de `horst-ai` (solo 320 de 32.000 IDs de token coinciden). Usar el tokenizer equivocado produce salidas sin sentido. El repositorio incluye codigo (`model.py`, `evaluate.py`, `prepare.py`) heredado de `horst-2-preview`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Correccion de errores ortograficos en aleman (spelling correction).
- Correccion de errores gramaticales en aleman (grammatical error correction).
- Transformacion seq2seq de texto: entrada con errores, salida corregida.
- Entrenado desde cero con tokenizer SentencePiece propio de 32.000 tokens.
- No se documenta soporte de tool calling, function calling ni modo agente.
- No se documenta soporte multilingue: el modelo esta especializado exclusivamente en aleman.
- No se documenta vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Correccion automatica de redacciones en aleman: el modelo recibe una frase con errores ortograficos o gramaticales y devuelve la version corregida, aprovechando su ventana de 1024 tokens para parrafos completos.
- Preprocesado de corpus para entrenamiento de modelos: normalizar texto aleman ruidoso (foros, comentarios, OCR) antes de alimentar otros modelos o indices de busqueda.
- Revision de textos en entornos educativos: asistencia a estudiantes de aleman como segundo idioma para detectar errores gramaticales frecuentes, con la cautela de que las metricas son internas.
- Integracion en pipelines de edicion: el modelo puede invocarse por API a traves del Space de Gradio (`Bayernator/HORST`, opcion "HORST Stage 2") para corregir lotes de frases en modo batch.
- Limpieza de datos en proyectos de NLP aleman: corregir anotaciones o transcripciones antes de tareas de clasificacion o analisis.
- Prototipado de sistemas de correccion en investigacion: al estar entrenado desde cero y con licencia Apache 2.0, sirve como linea base reproducible para experimentos de GEC en aleman.

## Benchmarks y rendimiento

Los unicos datos disponibles son metricas internas del log de entrenamiento, calculadas sobre 300 ejemplos en modo greedy con Edit-F0,5. El autor indica explicitamente que son valores intermedios y no un benchmark independiente.

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| Edit-F0,5 | 0,587 | Falko-MERLIN dev | 300 ejemplos, greedy, interno |
| Edit-F0,5 | 0,859 | bench-dev | 300 ejemplos, greedy, interno |

No se han publicado resultados de benchmarks independientes en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; con un repositorio de 0,4 GB en fp16, la huella en memoria es inferior a 1 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) es suficiente; tambien puede ejecutarse en CPU, como muestra el ejemplo del model card (`load_model(..., "cpu")`).
- Cabe en GPU consumer: si, sin restricciones practicas por tamano.
- Opciones de despliegue: carga directa con PyTorch (`horst-stage2.pt`), API via Gradio Client contra el Space `Bayernator/HORST`, y el codigo de inferencia incluido en el repositorio (`model.py`, `evaluate.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa con modelos de GEC en aleman (como los basados en mT5 o modelos especializados de correccion). La informacion proporcionada no incluye resultados comparativos frente a alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HORST Stage 2 | No disponible (repo 0,4 GB) | 1024 tokens | Edit-F0,5 interno 0,587 / 0,859 | Apache 2.0 | Hugging Face y Space de Gradio |
| Alternativas GEC en aleman | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Checkpoint experimental: el autor lo describe como vista previa de un entrenamiento en curso (Stufe 2, paso 17.478), no como version final.
- Metricas no verificadas: los valores de Edit-F0,5 provienen del log de entrenamiento sobre 300 ejemplos, sin evaluacion independiente.
- Dependencia estricta del tokenizer: usar un tokenizer distinto al `spm.model` del repositorio (incluido el de `horst-ai`) produce salidas incoherentes.
- Cobertura linguistica limitada: solo aleman; no se documenta soporte para otros idiomas.
- Ventana de contexto corta: 1024 tokens, adecuada para frases y parrafos, pero no para documentos largos sin segmentacion previa.
- Riesgo de alucinacion en correccion: como todo modelo seq2seq, puede introducir cambios no solicitados en el texto; se recomienda validacion en produccion.
- Sesgos conocidos: no disponibles; no se documenta analisis de sesgos.
- Uso comercial: la licencia Apache 2.0 lo permite, pero el estado experimental y la falta de evaluacion externa desaconsejan su uso en produccion sin validacion propia.
- Sin descargas ni likes: el modelo no cuenta con adopcion ni validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bayernator/horst-stage2
- Modelo base HORST: https://huggingface.co/Bayernator/horst-ai
- Demo y API (Space): https://huggingface.co/spaces/Bayernator/HORST
