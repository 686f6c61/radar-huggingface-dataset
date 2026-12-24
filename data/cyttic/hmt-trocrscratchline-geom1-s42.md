# cyttic/hmt-trocrscratchline-geom1-s42

## Resumen

`cyttic/hmt-trocrscratchline-geom1-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) basado en una variante de TrOCR entrenada desde cero ("trocrscratchline") con decodificacion CTC. Lo publica el usuario `cyttic` dentro de un estudio de aumento de datos denominado `htr-metrics-transfer`, y corresponde a la configuracion de augmentacion `geom1` con semilla 42. Su idioma de destino es el hebreo (`he`).

El modelo resuelve la tarea de transcribir lineas de texto manuscrito en hebreo a texto digital, evaluada sobre el split de test de "HHD Option-B" con decodificacion greedy y sin modelo de lenguaje: obtiene CER 0,1703 y WER 0,6620. Cuenta con unos 22,42 millones de parametros y un repositorio de 0,1 GB en formato safetensors, lo que facilita una inferencia ligera en GPU de consumo.

Su relevancia radica en que la HTR en hebreo dispone de muy pocos artefactos publicos, y este modelo documenta de forma verificable el efecto de una estrategia concreta de augmentacion geometrica dentro de un estudio reproducible. La licencia es CC BY-NC-SA 4.0, por lo que su uso queda restringido a ambitos no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR (encoder-decoder estilo transformer) con decodificacion CTC; entrenado desde cero ("trocrscratchline") |
| Parametros totales | 22.421.004 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; pesos publicados en precisión completa en safetensors |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |
| Tarea | HTR / reconocimiento de texto manuscrito |
| Metrica de decodificacion | Greedy, sin modelo de lenguaje |

## Arquitectura y entrenamiento

El modelo sigue la familia TrOCR, es decir, una arquitectura transformer encoder-decoder orientada a reconocimiento de texto en imagen, adaptada aqui con decodificacion CTC (según las etiquetas `htr` y `ctc` del repositorio). La variante `scratchline` indica que el modelo se inizializa y entrena desde cero para la tarea de lineas manuscritas, en lugar de partir de un backbone preentrenado de texto impreso. Con 22,42 millones de parametros, el modelo puede almacenarse en un unico checkpoint safetensors de apenas 0,1 GB.

El entrenamiento se realizo sobre el split de entrenamiento del dataset `cyttic/hhd-optionb-split`, excluyendo los escritores del conjunto de development para evitar fuga de datos entre particiones ("train minus the dev writers"). La configuracion evaluada corresponde a la augmentacion "geom1" con semilla 42. La evaluacion se realizo sobre el conjunto HHD Option-B test con decodificacion greedy y sin modelo de lenguaje (sin rescoring externo). La model card indica que los detalles completos del estudio estan en un archivo `results.json` del repositorio, aunque no se incluyen en la informacion disponible el tamano exacto del dataset, la composicion de las transformaciones de augmentacion ni si se aplico alguna fase de fine-tuning adicional.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en lineas de imagen, con salida de transcripcion en hebreo.
- Decodificacion CTC con estrategia greedy, apta para transcripcion directa sin modelo de lenguaje.
- Entrenamiento desde cero orientado a la tarea, sin depender de un backbone de texto impreso.
- Procesamiento de imagenes de linea manuscrita como entrada (modelo conditional image-to-text).
- No dispone de capacidades documentadas de generacion de texto libre, codigo, matematicas, tool calling, agentes, vision general ni audio.
- No se documenta soporte multilingue fuera del hebreo.

## Casos de uso

- Digitalizacion de archivos manuscritos en hebreo: el modelo transcribe lineas de documentos historicos o manuscritos escaneados, siendo apropiado para proyectos de preservacion cultural con presupuesto computacional limitado (22,4 M de parametros).
- Extraccion de texto para busqueda en corpus digitales: al generar transcripciones de lineas, permite indexar colecciones manuscritas en hebreo para recuperacion de informacion.
- Investigacion en augmentacion de datos para HTR: el modelo forma parte de un estudio reproducible (`htr-metrics-transfer`) que compara configuraciones de augmentacion como `geom1`; sirve como linea base para experimentos comparativos.
- Evaluacion de metricas de transcripcion (CER/WER): su configuracion greedy sin lenguaje facilita la comparacion controlada de metricas entre variantes de entrenamiento y datasets.
- Procesamiento por lotes de lineas segmentadas: dado su tamano reducido, puede desplegarse en una unica GPU de consumo para transcribir conjuntos de lineas en flujos offline.
- Prototipado de pipelines de reconocimiento de escritura hebrea: su licencia cubre uso academico y de investigacion, lo que lo hace adecuado como componente en estudios de OCR/HTR sin necesidad de infraestructura de gran escala.
- Integracion como modulo de reconocimiento en sistemas de gestion documental orientados a investigacion (no comercial) sobre documentos hebreos.

## Benchmarks y rendimiento

El unico dato publicado en la informacion disponible es la metrica de evaluacion sobre HHD Option-B test con decodificacion greedy y sin modelo de lenguaje:

| Metrica | Valor |
|---|---|
| CER | 0,1703 |
| WER | 0,6620 |
| Conjunto de evaluacion | HHD Option-B test |
| Decodificacion | Greedy, sin LM |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros benchmark) en la informacion disponible. El WER de 0,6620 es notablemente alto en relacion con el CER de 0,1703, lo que es coherente con una tarea de lineas manuscritas donde una transcripcion casi correcta puede invalidar palabras completas.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 22,42 millones de parametros, el checkpoint en precision completa ocupa aproximadamente 0,09 GB (90 MB), por lo que la VRAM requerida con activaciones y procesado de imagen es del orden de 1-2 GB en GPU.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; es viable en RTX 3050/3060/4060/4090, A10, T4, L4, A100 y H100 sin necesidad de tensor parallelism.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna, incluida VRAM de 4 GB.
- Opciones de despliegue: PyTorch/Transformers para carga directa del checkpoint safetensors; exportacion a ONNX o conversion a formatos compatibles con llama.cpp/Ollama no esta documentada y requerira adaptaciones por la arquitectura encoder-decoder con CTC. No se documenta soporte directo de vLLM o TGI.
- Latencia y throughput estimados: no disponibles; no se publican mediciones de latencia ni de imagenes por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (CER/WER HHD Option-B) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrscratchline-geom1-s42 | 22,42 M | no disponible | CER 0,1703 / WER 0,6620 | cc-by-nc-sa-4.0 | Hugging Face (0 descargas, 0 likes) |
| TrOCR base (microsoft) | ~334 M (encoder+decoder) | no disponible | no disponible | MIT | Hugging Face |
| Otros modelos HTR en hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de alternativas directamente comparables en la informacion proporcionada; la comparativa se limita a la referencia conceptual con TrOCR de Microsoft, que emplea una arquitectura mayor y un preentrenamiento sobre texto impreso, mientras que este modelo se entrena desde cero y esta especializado en lineas manuscritas en hebreo.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial sin autorizacion; ademas, las obras derivadas deben compartirse bajo la misma licencia (ShareAlike).
- El WER de 0,6620 indica una tasa elevada de errores por palabra, lo que limita su uso en produccion sin postprocesado o correccion humana.
- El modelo se evalua con decodificacion greedy y sin modelo de lenguaje, por lo que no incorpora correccion contextual; integrar un LM podria mejorar el WER, pero ese escenario no esta documentado.
- Modelo entrenado y evaluado sobre un split especifico (`cyttic/hhd-optionb-split` excluyendo escritores de dev); su generalizacion a nuevos escritores o dominios no esta verificada.
- Riesgo de alucinacion en reconocimiento: como cualquier modelo HTR con CTC, puede emitir transcripciones plausibles pero incorrectas en lineas con mala calidad de imagen o escritura atipica.
- Unico idioma documentado: hebreo; no se garantiza soporte para otros alfabetos o idiomas.
- No se documentan sesgos especificos, pero el corpus de entrenamiento concreto no esta descrito en detalle en la informacion disponible.
- Repositorio con 0 descargas y 0 likes; se trata de un artefacto de investigacion con soporte limitado.
- El archivo `results.json` mencionado en la model card contiene detalles del estudio, pero no se proporciona su contenido en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchline-geom1-s42
- Dataset referenciado en la model card: https://huggingface.co/datasets/cyttic/hhd-optionb-split
- No se proporcionan enlaces adicionales a papers, blogs, repositorios o demos en la informacion disponible.
