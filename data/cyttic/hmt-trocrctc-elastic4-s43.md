# cyttic/hmt-trocrctc-elastic4-s43

## Resumen

`cyttic/hmt-trocrctc-elastic4-s43` es un modelo de reconocimiento de texto manuscrito (HTR, del ingles *handwritten text recognition*) basado en una arquitectura TrOCR con cabeza CTC (decodeo voraz, sin modelo de lenguaje). Lo publica el usuario `cyttic` como parte de un estudio de aumento de datos denominado `htr-metrics-transfer`, en el que se combinan variantes `trocr` y `trocrctc` con distintos esquemas de *augmentation* (en este caso `elastic4`) y semillas (en este caso 43).

El modelo esta especializado exclusivamente en hebreo (`he`) y cuenta con 87.279.756 parametros, con un repositorio de 0,3 GB en formato safetensors. Resuelve la transcripcion automatica de lineas manuscritas en hebreo, un idioma con baja disponibilidad de modelos HTR abiertos, y su interes principal es experimental: sirve como punto de comparacion reproducible dentro del citado estudio, con metricas publicadas de CER 0,0946 y WER 0,3882 sobre el conjunto de test HHD Option-B.

Se distribuye bajo licencia CC BY-NC-SA 4.0, por lo que **no admite uso comercial** y obliga a compartir igualdad de condiciones las obras derivadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR con cabeza CTC (encoder-decoder transformer con clasificacion CTC) |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors, sin GGUF publicado) |
| Idiomas soportados | hebreo (he) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la familia TrOCR, un transformer vision-encoder / text-decoder disenado para reconocimiento de texto en imagen, modificado aqui para emplear una cabeza de clasificacion CTC en lugar de decodificacion autoregresiva; de ahi la etiqueta `ctc` en su nombre y la indicacion explicita de "greedy decoding, no LM" en la model card. Esa configuracion elimina la necesidad de un modelo de lenguaje externo en inferencia y permite una decodificacion independiente por fotograma, lo que reduce latencia a costa de renunciar al modelado contextual del texto.

El entrenamiento se realizo sobre la particion de entrenamiento del dataset `cyttic/hhd-optionb-split`, excluyendo los escritores presentes en el split de desarrollo. La variable experimental es el esquema de aumento `elastic4`, aplicado con semilla 43, dentro de un estudio mas amplio sobre transferencia de metricas HTR. No consta en la informacion disponible el numero de tokens, el tamano exacto del corpus, la resolucion de las imagenes de entrada ni si se aplico RLHF o DPO (no procede en una tarea de reconocimiento discriminativo como esta). Tampoco se documenta si el encoder parte de pesos preentrenados de TrOCR o de inicializacion aleatoria.

## Capacidades

- Reconocimiento de lineas de texto manuscrito en hebreo a partir de imagenes.
- Decodificacion CTC voraz (*greedy*) sin modelo de lenguaje auxiliar, lo que hace la inferencia determinista y sencilla de integrar.
- Salida a nivel de caracter, apta para calcular CER y WER de forma directa.
- No dispone de capacidades de generacion de texto libre, razonamiento, codigo, matematicas, vision general, audio ni dialogo.
- No consta soporte de *tool calling*, *function calling* ni uso como agente.
- No soporta otros idiomas distintos del hebreo.
- No dispone de modo de razonamiento ni de etiquetas `think`.

## Casos de uso

- Digitalizacion de archivos historicos en hebreo: el modelo transcribe lineas manuscritas de colecciones documentales con un CER de 0,0946 sobre el test de referencia; puede usarse como primera pasada automatica antes de la revision humana de los documentos.
- Investigacion en HTR comparada: al pertenecer a una serie experimental con variantes de augmentacion (`elastic4`) y semilla (`s43`), sirve como linea base reproducible para medir el efecto del aumento de datos frente a las variantes `trocr` y `trocrctc` del mismo estudio.
- Extraccion de texto en aplicaciones de archivo academico: transcripcion por lotes de paginas escaneadas para indexacion y busqueda, combinando la salida del modelo con un postprocesado de diccionario hebreo.
- Generacion de datos etiquetados: uso del modelo para preetiquetar lineas manuscritas en nuevas colecciones y acelerar la anotacion manual supervisada.
- Segmentacion asistida de corpus de escritura hebrea: la salida caracter a caracter permite localizar pasajes con baja confianza y priorizar las lineas a revisar.
- Prototipado de interfaces de lectura accesible: transcripcion en linea de escritura manual en hebreo en herramientas educativas o de investigacion, siempre sin uso comercial por la licencia.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,0946 | HHD Option-B test (greedy decoding, sin LM) |
| WER | 0,3882 | HHD Option-B test (greedy decoding, sin LM) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que la tarea no es de evaluacion general.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 350 MB en precisión FP16 (87,3 M de parámetros * 2 bytes), sin contar activaciones ni buffers de imagen; en FP32 ascendería a unos 700 MB. Es una estimación aproximada, no un dato de la model card.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM puede ejecutar el modelo; una RTX 4090, A100 o H100 resulta cómodamente sobrada y útil para procesar lotes grandes.
- Cabe en GPU de consumo: sí, incluso en tarjetas de gama baja y en CPU; el cuello de botella real es la carga de imágenes, no el modelo.
- Opciones de despliegue: al estar en formato safetensors y sin GGUF publicado, la via natural es PyTorch con la librería `transformers` y una cabeza CTC; vLLM, llama.cpp, Ollama y TGI no están soportados porque no es un modelo de lenguaje generativo.
- Latencia y throughput: no disponibles. La decodificación voraz sin modelo de lenguaje debería mantener la latencia por línea baja, pero no hay mediciones publicadas.
- Espacio en disco: 0,3 GB de repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER / WER publicados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrctc-elastic4-s43 | 87,3 M | no disponible | 0,0946 / 0,3882 (HHD Option-B test) | CC BY-NC-SA 4.0 | Hub (0 descargas) |
| Variantes `trocr` del estudio `htr-metrics-transfer` | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos HTR abiertos para hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información publicada sobre alternativas comparables en la documentación disponible; la comparación más directa son las demás variantes de augmentación y semilla del propio estudio `htr-metrics-transfer`, cuyos números deberían consultarse en su `results.json`.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: **prohíbe el uso comercial** y obliga a compartir con la misma licencia cualquier obra derivada.
- Especializado únicamente en hebreo; no funcionará en castellano ni en otros idiomas.
- El WER de 0,3882 es alto en términos absolutos, lo que indica una tasa de error apreciable a nivel de palabra: no es apto para transcripción automática sin revisión humana.
- Riesgo de alucinación textual: como todo modelo CTC entrenado con un diccionario cerrado, puede producir caracteres o secuencias inexistentes en textos degradados, borrosos o con caligrafías fuera de distribución.
- Entrenado excluyendo los escritores del split de desarrollo; su comportamiento con nuevos autores no está documentado en la información disponible.
- Modelo experimental de investigación con 0 descargas y 0 likes en el Hub; la madurez y el mantenimiento del repositorio no están garantizados.
- No publicado en formatos GGUF/ONNX ni en servidores de inferencia de producción; habría que exportarlo para despliegues fuera de PyTorch.
- La longitud de contexto, la resolución de imagen esperada y la composición del corpus de entrenamiento no están documentadas; conviene inspeccionar `results.json` en el repositorio antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/hmt-trocrctc-elastic4-s43
- Dataset de entrenamiento: https://huggingface.co/datasets/cyttic/hhd-optionb-split
- Fichero de resultados citado en la model card: `results.json` (en el repositorio del modelo)
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la informacion disponible.
