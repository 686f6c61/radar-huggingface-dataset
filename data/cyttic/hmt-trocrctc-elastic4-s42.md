# cyttic/hmt-trocrctc-elastic4-s42

## Resumen

`cyttic/hmt-trocrctc-elastic4-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *Handwritten Text Recognition*) para hebreo, publicado por el usuario `cyttic` como parte de un estudio de aumento de datos denominado *htr-metrics-transfer* (oleada 1). Se trata de una variante del modelo `trocrctc` entrenada con la estrategia de aumento `elastic4` y semilla 42, con arquitectura de tipo TrOCR combinada con una cabeza CTC para decodificacion sin modelo de lenguaje.

El modelo resuelve la transcripcion de lineas de texto manuscrito en hebreo a texto digital, un problema relevante para la digitalizacion de archivos historicos y colecciones documentales en escritura hebrea. Con 87,28 millones de parametros y un repositorio de solo 0,3 GB, es lo bastante ligero para ejecutarse en GPU de consumo.

Su interes actual radica en que documenta de forma reproducible el efecto de una tecnica concreta de aumento de datos sobre las metricas finales: sobre el conjunto de test HHD Option-B, con decodificacion voraz y sin LM, alcanza un CER de 0,0959 y un WER de 0,3949. La licencia CC BY-NC-SA 4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR con cabeza CTC (transformer encoder-decoder con salida CTC) |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (he) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la familia `trocrctc`, una adaptacion de TrOCR en la que la salida se gestiona mediante *Connectionist Temporal Classification* (CTC) en lugar de, o ademas de, la decodificacion autoregresiva clasica. La evaluacion publicada emplea decodificacion voraz (*greedy*) y ningun modelo de lenguaje externo, lo que aísla el rendimiento puro del modelo de la ayuda de un LM.

El entrenamiento se realizo sobre el split de entrenamiento de `cyttic/hhd-optionb-split`, excluyendo los escritores del conjunto de desarrollo. La configuracion concreta es el aumento `elastic4` con semilla 42. La model card no detalla el numero de tokens, la composicion del dataset, ni si se aplico RLHF o DPO; esos datos figuran, segun el autor, en un fichero `results.json` no incluido en la informacion disponible.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en hebreo a partir de imagenes de lineas de texto.
- Decodificacion CTC voraz, sin necesidad de modelo de lenguaje externo.
- Entrenado especificamente bajo aumento de datos elastico (`elastic4`), lo que aporta robustez frente a deformaciones geometricas de la escritura.
- No se documentan capacidades de generacion de texto general, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni modo de razonamiento extendido.
- Soporte multilingue: solo hebreo.

## Casos de uso

- Digitalizacion de archivos historicos en hebreo: el modelo transcribe lineas manuscritas escaneadas a texto, adecuado para proyectos de preservacion documental donde el volumen es alto y el presupuesto de computo limitado.
- Procesamiento por lotes de colecciones manuscritas: con 87 millones de parametros y 0,3 GB de pesos, se puede desplegar en una sola GPU de consumo para procesar miles de lineas sin infraestructura de gran escala.
- Investigacion en aumento de datos para HTR: el modelo sirve como punto de comparacion reproducible (misma arquitectura `trocrctc`, distinto aumento) para medir el impacto de `elastic4` frente a otras estrategias.
- Etiquetado asistido y revision humana: las transcripciones con CER cercano al 10 % pueden usarse como primera pasada que un revisor corrige, reduciendo el coste de transcripcion manual.
- Extraccion de texto para indexacion y busqueda: alimentar un indice de busqueda de documentos manuscritos hebreos a partir de las salidas del modelo, aceptando el ruido de caracteres como tolerable para recuperacion.
- Benchmark interno de pipelines HTR: usar el par CER/WER publicado (0,0959 / 0,3949) como linea base al evaluar decodificadores, modelos de lenguaje de rescoring o nuevas cuantizaciones.
- Prototipado academico: experimentos de investigacion no comerciales permitidos por la licencia CC BY-NC-SA 4.0, incluida la comparacion de semillas y configuraciones de aumento.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,0959 | Test HHD Option-B, decodificacion voraz, sin LM |
| WER | 0,3949 | Test HHD Option-B, decodificacion voraz, sin LM |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; se trata de un modelo especializado en HTR y no de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 87,28 millones de parametros, en precision completa (fp32) los pesos ocupan aproximadamente 0,35 GB y en fp16 aproximadamente 0,17 GB, por lo que el modelo cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia por lotes pequenos; no se requieren A100 ni H100.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con soporte adecuado.
- Opciones de despliegue: no se documentan en la informacion disponible; al estar en formato safetensors, es compatible con cargadores de la libreria `transformers`, aunque el pipeline exacto no esta especificado en el Hub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento HTR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrctc-elastic4-s42 | 87,28 M | no disponible | CER 0,0959 / WER 0,3949 (HHD Option-B) | CC BY-NC-SA 4.0 | Hugging Face |
| Otras variantes `trocrctc` de `cyttic` (otras olas/aumentos) | no disponible en esta ficha | no disponible | no disponible | no disponible | Hugging Face |
| TrOCR base (Microsoft) | ~334 M (base) | no disponible | no disponible para hebreo | MIT (segun publicacion original) | Hugging Face |

La comparativa se limita a lo verificable: el resto de variantes del estudio *htr-metrics-transfer* y los TrOCR genericos no tienen datos de rendimiento en hebreo en la informacion proporcionada. No disponible para una comparacion cuantitativa mas amplia.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial y obligatoria la atribucion y el compartir igual; cualquier derivado debe mantener la misma licencia.
- Modelo monoingue (hebreo): no debe esperarse rendimiento en otros idiomas ni en escritura latina.
- WER de 0,3949 es alto en terminos absolutos; el CER de 0,0959 indica errores de caracteres frecuentes que requieren revision humana en aplicaciones sensibles.
- Evaluado solo en el test HHD Option-B con decodificacion voraz y sin LM; el rendimiento en otros corpus o con otras condiciones de decodificacion no esta documentado.
- Riesgo de alucinacion no aplica como en modelos generativos, pero si existe riesgo de transcripciones erroneas sistematicas ante escrituras atipicas o dominios distintos al de entrenamiento.
- El modelo esta entrenado con escritores especificos del split `hhd-optionb-split`; la generalizacion a escritores no vistos en otros corpus no esta verificada.
- Se desconoce la longitud de contexto de la cabeza CTC y el tamano maximo de imagen de entrada; no disponible.
- Sin datos de cuantizacion ni de despliegue oficial; se recomienda validar el pipeline de carga antes de usar en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrctc-elastic4-s42
- Dataset de entrenamiento referenciado: https://huggingface.co/datasets/cyttic/hhd-optionb-split
- Paper de TrOCR (arquitectura base): no disponible en la informacion proporcionada
- Repositorio del estudio *htr-metrics-transfer*: no disponible en la informacion proporcionada
