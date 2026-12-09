# abnerh/phonoq-2.0-spanish

## Resumen

PhonoQ 2.0 Spanish es un modelo de reconocimiento de rasgos fonologicos a nivel de trama (framewise) para habla en castellano, desarrollado por el autor abnerh. No es un modelo de generacion de texto ni un ASR clasico: su salida es una representacion fonologica estructurada por fotograma, con probabilidades para modo de articulacion (manner), altura vocalica, posterioridad vocalica, punto de articulacion (place) y sonoridad (voicing), ademas de un vector duro condicional de 22 dimensiones.

El modelo se construye sobre el encoder de `facebook/wav2vec2-xlsr-53-espeak-cv-ft`, del que se congelaron las primeras 20 capas durante el ajuste fino, y anade una cabeza conformer (hidden size 512, 2 capas, 4 cabezas). El checkpoint publicado corresponde a la ejecucion en espanol `output_conf_a25`, epoca 16, con un macro-F1 de validacion de 0,8994. Cuenta con 328.098.198 parametros y un repositorio de 3,2 GB.

Es relevante para investigadores en fonetica computacional, analisis prosodico y pipelines de analisis del habla que necesiten rasgos articulatorios interpretables en lugar de transcripciones. Su licencia MIT y su integracion con Transformers (mediante codigo remoto) facilitan su adopcion, aunque el modelo es de nicho y no sustituye a un sistema ASR general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (encoder XLSR-53) + cabeza conformer |
| Parametros totales | 328.098.198 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio por tramas; ventana dependiente del feature extractor) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es (espanol) |
| Licencia | MIT |
| Formato de pesos | safetensors (+ `best.ckpt` para compatibilidad con la CLI) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/wav2vec2-xlsr-53-espeak-cv-ft` como extractor de caracteristicas acusticas. Durante el ajuste fino se congelaron las primeras 20 capas del encoder, y sobre las representaciones resultantes se entrena una cabeza conformer de 2 capas, hidden size 512 y 4 cabezas de atencion. La salida es multitarea: cinco cabezas de clasificacion (manner con 9 clases, vowel height con 3, vowel backness con 3, place con 5, voicing con 2) mas un vector duro condicional de 22 dimensiones que combina las etiquetas discretas.

El checkpoint liberado corresponde a la ejecucion `output_conf_a25`, epoca 16, con macro-F1 de validacion de 0,8994. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del corpus ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en un modelo discriminativo de este tipo). El modelo es sucesor del sistema PhonoQ original y se distribuye con codigo custom de Transformers, por lo que requiere `trust_remote_code=True` para su carga.

## Capacidades

- Reconocimiento de rasgos fonologicos por trama: modo de articulacion (silencio, oclusiva, nasal, rotica, fricativa, africada, aproximante, lateral, vocal).
- Clasificacion de altura vocalica (alta, media, baja) y posterioridad (anterior, central, posterior).
- Clasificacion de punto de articulacion (labial, alveolar, velar, palatal, postalveolar).
- Deteccion de sonoridad (sordo/sonoro).
- Salida de un vector duro condicional de 22 dimensiones por fotograma, con nombres de caracteristica expuestos en `feature_names`.
- Salida de probabilidades por cabeza, lo que permite umbrales y analisis de incertidumbre.
- Procesamiento de audio mono o multi-canal (se promedia a mono en el ejemplo de uso).
- No soporta tool calling, agentes, vision ni generacion de texto; es un modelo de extraccion/clasificacion de caracteristicas.

## Casos de uso

- Investigacion fonetica: extraer rasgos articulatorios por trama de corpus de habla espanola para estudiar variacion fonologica sin anotacion manual.
- Analisis de produccion vocalica: usar `vowel_height` y `vowel_backness` para cuantificar reduccion vocalica o armonia en habla continua.
- Deteccion de sonoridad y modo: alimentar estudios de coarticulacion o de procesos de debilitamiento consonántico con probabilidades por fotograma.
- Preprocesado para ASR o TTS: emplear el vector de 22 rasgos como caracteristica auxiliar en sistemas de sintesis o reconocimiento que se beneficien de informacion articulatoria.
- Analisis de corpus clinicos o de habla patologica: comparar patrones de rasgos entre hablantes para caracterizar alteraciones de produccion, con la cautela de validar el modelo en la poblacion objetivo.
- Segmentacion y etiquetado de silencios: la cabeza de manner incluye la clase silencio, util para detectar regiones no verbales en grabaciones.
- Herramientas de analisis linguistico: integrar la CLI `phonoq predict` en pipelines de procesamiento por lotes de ficheros WAV.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 de validacion (epoca 16) | 0,8994 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos alternativos. El unico dato de rendimiento es el macro-F1 de validacion indicado en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: con 328 M de parametros, en fp32 el modelo ocupa aproximadamente 1,3 GB de pesos; en fp16 alrededor de 0,7 GB. La VRAM total depende de la longitud del audio y del batch, pero es holgada en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM es suficiente (RTX 3060, RTX 4060, RTX 4090); en A100 o H100 el modelo es sobredimensionado para su tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU para audios cortos.
- Opciones de despliegue: Transformers con `trust_remote_code=True`; la CLI oficial `phonoq predict` (instalable desde el repositorio GitHub). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhonoQ 2.0 Spanish | 328 M | no disponible | Rasgos fonologicos por trama (es) | MIT | Hugging Face |
| facebook/wav2vec2-xlsr-53-espeak-cv-ft | no disponible | no disponible | Reconocimiento de fonemas (multilingue) | no disponible | Hugging Face |
| PhonoQ original (TAriasVergara) | no disponible | no disponible | Rasgos fonologicos | no disponible | GitHub |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especifico para espanol: no se garantiza su comportamiento en otras lenguas.
- Es un modelo discriminativo de rasgos fonologicos, no un ASR: no produce transcripciones ni texto.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene revisar el codigo antes de desplegarlo en produccion.
- El unico dato de calidad es el macro-F1 de validacion (0,8994); no hay evaluacion en test independiente publicada en la informacion disponible.
- Riesgo de errores en habla ruidosa, acentos no representados en el corpus de entrenamiento o solapamiento de hablantes; no se documentan sesgos especificos.
- El repositorio incluye `best.ckpt` ademas de los pesos safetensors; verificar la integridad y procedencia de ambos ficheros.
- Licencia MIT: permite uso comercial, pero sin garantias del autor; revisar los terminos del modelo base `facebook/wav2vec2-xlsr-53-espeak-cv-ft` por si imponen condiciones adicionales.
- No se documentan requisitos de preprocesado mas alla del sample rate esperado por el feature extractor; validar la frecuencia de muestreo de las grabaciones.

## Enlaces

- Hugging Face: https://huggingface.co/abnerh/phonoq-2.0-spanish
- Repositorio PhonoQ original: https://github.com/TAriasVergara/PhonoQ
- Repositorio PhonoQ 2.0 (CLI): https://github.com/abnerLing/PhonoQ-2.0
- Modelo base: https://huggingface.co/facebook/wav2vec2-xlsr-53-espeak-cv-ft
