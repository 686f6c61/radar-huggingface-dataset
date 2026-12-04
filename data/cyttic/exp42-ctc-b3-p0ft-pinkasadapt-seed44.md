# cyttic/exp42-ctc-b3-p0ft-pinkasadapt-seed44

## Resumen

El modelo `cyttic/exp42-ctc-b3-p0ft-pinkasadapt-seed44` es un lector CTC basado en Vision Transformer (ViT) publicado por el autor `cyttic` en Hugging Face. Se trata de un ajuste fino (fine-tuning) derivado de `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k`, entrenado sobre 564 lineas reales del corpus Pinkas, distribuidas en 18 paginas adaptadas. El identificador de la ejecucion (`b3_k18_s44`) sugiere la configuracion del experimento: variante `b3`, 18 paginas y semilla 44.

El modelo resuelve una tarea de reconocimiento optico de escritura manuscrita (HTR, Handwritten Text Recognition) sobre documentos historicos del corpus Pinkas, un conjunto de registros manuscritos judios historicos publicado en Zenodo (2019) por Rabaev, Kurar Barakat y El-Sana bajo licencia CC-BY-4.0. Con 87.279.756 parametros (datos reales de safetensors) y un tamano de repositorio de 0,3 GB, es un modelo de escala moderada orientado a la transcripcion linea a linea de manuscritos.

La relevancia de esta ficha es acotada: se trata de un experimento de investigacion con 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado y con una model card muy escueta. Su interes radica en documentar el estado de un ajuste fino concreto sobre datos historicos y sus metricas de error en el conjunto de desarrollo (CER 0,3206 y WER 0,8122), que reflejan un rendimiento todavia limitado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con decodificacion CTC |
| Parametros totales | 87.279.756 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un lector CTC basado en Vision Transformer: la imagen de la linea de texto se procesa mediante un ViT y la salida se decodifica con Connectionist Temporal Classification, lo que permite alinear secuencias de caracteres sin segmentacion explicita. El modelo parte de un checkpoint previo (`cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k`) y se ajusta finamente sobre 564 lineas reales del corpus Pinkas extraidas de 18 paginas adaptadas, con semilla 44.

No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset mas alla del corpus Pinkas, ni sobre el uso de RLHF o DPO (no aplicable en un modelo de reconocimiento de texto). El repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, que documentan la ejecucion pero no se detallan en la informacion disponible. La evaluacion se realizo sobre 3 paginas de desarrollo (108 lineas) con contraste estirado y decodificacion voraz (greedy).

## Capacidades

- Reconocimiento optico de escritura manuscrita (HTR) linea a linea sobre imagenes de documentos historicos.
- Transcripcion de texto manuscrito del corpus Pinkas (registros historicos judios).
- Decodificacion CTC con estrategia voraz (greedy), segun la evaluacion reportada.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el corpus Pinkas es de caracter historico y la model card no declara idiomas.
- No se documentan capacidades de vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Digitalizacion de archivos historicos: el modelo puede transcribir lineas manuscritas de registros historicos similares al corpus Pinkas, facilitando la conversion de documentos fisicos a texto editable en proyectos de humanidades digitales.
- Investigacion en HTR: sirve como punto de partida o linea base para experimentos de reconocimiento de escritura manuscrita sobre dominios historicos, dado que su checkpoint previo y su ajuste fino estan documentados.
- Anotacion asistida de corpus: las predicciones del modelo (disponibles en `dev_predictions.tsv`) pueden usarse como preanotaciones que un revisor humano corrige, reduciendo el esfuerzo de transcripcion manual.
- Reproducibilidad de experimentos: al incluir log de entrenamiento y resultados, permite replicar la ejecucion `b3_k18_s44` y comparar variantes de ajuste fino.
- Analisis de calidad de OCR historico: con CER 0,3206 y WER 0,8122 en desarrollo, es adecuado para estudiar el impacto de la adaptacion de dominio y del preprocesamiento (contraste estirado) en el error de transcripcion.
- Filtrado y busqueda en colecciones manuscritas: las transcripciones generadas, aun con error elevado, pueden alimentar indices de busqueda aproximada sobre documentos historicos para localizacion de terminos.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas del conjunto de desarrollo (3 paginas, 108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,3206 |
| WER (Word Error Rate) | 0,8122 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, y no procede compararlos por tratarse de una tarea de HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 87,3 M de parametros, los pesos en precision completa ocupan aproximadamente 0,35 GB, por lo que la inferencia cabria en GPU de consumo con holgura.
- GPU recomendadas: no disponibles en la informacion; por tamano, una GPU de consumo moderna (por ejemplo, RTX 3060 o superior) seria suficiente en terminos de memoria.
- Cabe en GPU de consumo: si, segun el recuento de parametros, aunque no se documentan requisitos oficiales.
- Opciones de despliegue: no disponibles; el formato safetensors permite cargarlo con librerias de PyTorch/Hugging Face Transformers, pero no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Se trata de un ajuste fino especifico sobre un checkpoint previo del mismo autor (`cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k`), por lo que la comparacion natural seria con dicho checkpoint base, del que no se detallan parametros ni metricas en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| exp42-ctc-b3-p0ft-pinkasadapt-seed44 | 87.279.756 | no disponible | MIT | Hugging Face |
| exp39-ctc-human10bi-hhdgeom-llmgen-50k (base) | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de HTR | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento limitado: CER de 0,3206 y WER de 0,8122 en el conjunto de desarrollo indican una tasa de error alta, no apta para transcripcion automatica sin revision humana.
- Evaluacion reducida: solo 3 paginas y 108 lineas de desarrollo, lo que limita la fiabilidad estadistica de las metricas.
- Dominio estrecho: entrenado sobre 564 lineas de un corpus historico concreto (Pinkas); la generalizacion a otros manuscritos o tipografias no esta documentada.
- Idiomas no declarados: la model card no especifica idiomas soportados, lo que impide garantizar cobertura linguistica.
- Sin pipeline declarado: la ausencia de pipeline en Hugging Face dificulta el uso directo con las utilidades estandar.
- Riesgo de alucinacion: en decodificacion CTC sobre imagenes degradadas pueden generarse caracteres o palabras incorrectas; no se documentan mecanismos de calibracion de confianza.
- Sesgos: no documentados; al entrenar sobre un corpus historico concreto, puede reflejar las caracteristicas de ese material.
- Licencia MIT: permite uso comercial, pero el corpus Pinkas subyacente se distribuye bajo CC-BY-4.0, por lo que conviene verificar las obligaciones de atribucion de los datos de entrenamiento.
- Proyecto experimental: 0 descargas y 0 likes en el momento de la consulta; sin garantias de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b3-p0ft-pinkasadapt-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): no se proporciona URL directa en la informacion disponible.
