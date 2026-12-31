# ASPal8/ajoy-150m-bn-punct

## Resumen

ajoy-150m-bn-punct es un modelo de lenguaje de 149 millones de parametros especializado en restaurar puntuacion y formato en transcripciones de reconocimiento automatico del habla (ASR) en bengali. Lo desarrolla ASPal8 como un ajuste fino de ASPal8/ajoy-150m-base, un modelo Qwen3 entrenado desde cero para bengali dentro de la serie Nadi. Su funcion concreta es insertar marcas como `।`, `,`, `?`, `!`, `:`, `;`, `-`, `—` y comillas en texto ASR que carece de ellas, algo que las salidas de Whisper, IndicConformer o Google STT suelen omitir.

El modelo resuelve un problema practico de los pipelines de transcripcion en bengali: el texto crudo es legible pero carece de estructura, lo que dificulta su uso en subtitulado, actas, indexacion o lectura. Con 149,06 millones de parametros y un diseno compacto, puede ejecutarse en CPU o en navegador mediante una exportacion ONNX cuantizada a QUInt8, lo que lo hace adecuado para despliegues ligeros y de borde.

Es relevante ahora porque combina un modelo base propio en bengali con un ajuste fino muy especifico (unos 90.000 pares autosupervisados de texto ASR crudo y texto puntuado) y porque publica metricas detalladas por signo de puntuacion, algo poco habitual en modelos de esta escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, familia Qwen3 (modelo base ajoy-150m-base entrenado desde cero para bengali) |
| Parametros totales | 149.059.584 (aprox. 149,06 M; metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Exportacion ONNX con cuantizacion dinamica QUInt8; pesos PyTorch en bfloat16 |
| Idiomas soportados | Bengali (bn) |
| Licencia | Apache-2.0 (sujeta a los terminos de los corpus upstream: Wikimedia Wikipedia CC BY-SA 4.0, Wikimedia Wikisource CC BY-SA 4.0, HuggingFaceFW FineWeb-2 ODC-By 1.0) |
| Formato de pesos | safetensors, ONNX (onnx/model_quantized.onnx), tokenizer.json, spm.model |

## Arquitectura y entrenamiento

El modelo parte de ASPal8/ajoy-150m-base, un Qwen3 de 149,06 M de parametros entrenado desde cero para bengali dentro de la denominada serie Nadi. Sobre esa base se realizo un ajuste fino supervisado con aproximadamente 90.000 pares (raw_asr, punctuated) generados de forma autosupervisada a partir de corpus limpios en bengali. El entrenamiento emplea enmascaramiento de perdida tipo answer-only con `-100`, de modo que la funcion de perdida solo se calcula sobre la respuesta puntuada y no sobre el prompt.

La inferencia usa un prompt con formato ChatML explicito (etiquetas de chat del tipo im_start e im_end) y decodificacion codiciosa (`do_sample=False`). El tokenizer es una SentencePiece Unigram nativa (`spm.model`) acompanada de un `tokenizer.json` con `byte_fallback=True` compatible con `AutoTokenizer.from_pretrained` y con Transformers.js. No se documenta en la informacion disponible el numero exacto de tokens de entrenamiento del modelo base ni si hubo fases de RLHF o DPO.

## Capacidades

- Restauracion de puntuacion en bengali: inserta `।`, `,`, `?`, `!`, `:`, `;`, `-`, `—` y comillas en texto ASR sin puntuar.
- Especializacion en post-procesado de ASR: disenado para salidas de Whisper, IndicConformer y Google STT.
- Preservacion de palabras mediante la estrategia Word-Preserving Guard incluida en el script de inferencia, que garantiza una tasa de preservacion de palabras del 99,99 %.
- Generacion de texto autoregresiva estandar con la libreria transformers.
- Compatibilidad con text-generation-inference y con endpoints compatibles segun las etiquetas del Hub.
- Ejecucion en CPU y en navegador mediante la exportacion ONNX cuantizada QUInt8 y Transformers.js.
- No se documentan capacidades de codigo, razonamiento matematico, vision, audio, tool calling ni agentes.

## Casos de uso

- Subtitulado y transcripcion de audio en bengali: se toma la salida cruda de Whisper o IndicConformer y se introduce la puntuacion necesaria para dividir frases y anadir signos finales; es adecuado por su bajo coste y su tasa de coincidencia exacta del 99,5 % con la proteccion de palabras.
- Generacion de actas y notas de reuniones: el modelo reconstruye comas, dos puntos y puntos de cierre en transcripciones largas, mejorando la legibilidad de documentos internos; para textos de mas de 120 palabras conviene usar el fragmentador de ventana deslizante incluido en el script del repositorio.
- Indexacion y busqueda de contenido hablado: al anadir puntuacion y formato, los sistemas de segmentacion de frases y de recuperacion documental obtienen unidades lingueisticas mas limpias.
- Edicion de contenido periodistico y educativo: se aplica como paso previo a la revision humana en piezas transcritas de entrevistas o clases, reduciendo el trabajo manual de puntuacion.
- Despliegue en navegador o en dispositivos de borde: gracias a la exportacion ONNX QUInt8 y a Transformers.js, la limpieza de transcripciones puede ejecutarse en cliente sin enviar audio ni texto a un servidor.
- Normalizacion de corpus para entrenamiento de modelos de bengali: el modelo puede puntuar grandes volumenes de texto ASR para construir datasets limpios antes de un entrenamiento posterior.
- Accesibilidad: mejora la lectura por sintetizadores de voz y lectores de pantalla de transcripciones sin puntuacion en bengali.

## Benchmarks y rendimiento

| Modo | Core-4 Macro-F1 (`। , ? !`) | Full-9 Macro-F1 | WPR (%) | Coincidencia exacta de palabras (%) | Velocidad |
|---|---|---|---|---|---|
| Generacion cruda | 0,5917 | 0,4420 | 99,20 % | 90,0 % | 27,9 palabras/s |
| Con Word-Preserving Guard | 0,5932 | 0,4417 | 99,99 % | 99,5 % | 27,9 palabras/s |

F1 por signo en modo con guardia:

| Signo | Nivel | Precision | Recall | F1 |
|---|---|---|---|---|
| `।` | Core-4 | 0,8144 | 0,8776 | 0,8448 |
| `,` | Core-4 | 0,7179 | 0,5826 | 0,6432 |
| `?` | Core-4 | 0,6818 | 0,6977 | 0,6897 |
| `!` | Core-4 | 0,5000 | 0,1212 | 0,1951 |
| `:` | Rich-5 | 0,7222 | 0,7647 | 0,7429 |
| `;` | Rich-5 | 0,0000 | 0,0000 | 0,0000 |
| `-` | Rich-5 | 0,7071 | 0,5691 | 0,6306 |
| `—` | Rich-5 | 0,1429 | 0,0909 | 0,1111 |
| `"` | Rich-5 | 0,3333 | 0,0714 | 0,1176 |

No se han publicado comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- Inferencia en bfloat16: los 149 M de parametros ocupan aproximadamente 0,3 GB de pesos, de modo que el pico de memoria puede mantenerse por debajo de 1 GB con el contexto incluido.
- Ejecucion en CPU: viable con la exportacion ONNX QUInt8 del repositorio; en la informacion disponible se reporta una velocidad de 27,9 palabras por segundo, aunque no se especifica el hardware de la medicion.
- GPU: cabe con holgura en cualquier GPU de consumo reciente (RTX 3060, RTX 4090, RTX 4070) e incluso en tarjetas con menos de 4 GB. No se publican pruebas en A100 o H100, aunque su tamano reducido las hace compatibles.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, Transformers.js, text-generation-inference y endpoints compatibles. No se confirma soporte explicito de GGUF, llama.cpp ni Ollama en la informacion proporcionada.
- La velocidad indicada (27,9 palabras/s) y el bajo coste de memoria hacen que el modelo pueda ejecutarse en entornos de servidor modestos o en el navegador del cliente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia |
|---|---|---|---|---|
| ajoy-150m-bn-punct | 149,06 M | No disponible | Restauracion de puntuacion en ASR bengali | Apache-2.0 |
| ajoy-150m-base | 149,06 M | No disponible | Modelo base generativo en bengali | Apache-2.0 |
| Alternativas de puntuacion multilingue | No disponible | No disponible | No disponible | No disponible |

En la informacion proporcionada no se identifican modelos comparables de la misma categoria y escala; se indica "no disponible".

## Limitaciones y advertencias

- Entrenado sobre corpus limpios de bengali (Wikipedia, Wikisource, FineWeb-2); las transcripciones con disfluencias marcadas (interjecciones del tipo um o ah) o codigo mezclado banglish pueden requerir limpieza previa.
- Las metricas por signo muestran un rendimiento bajo en `!` (F1 0,1951), `—` (0,1111), comillas (0,1176) y nulo en `;` (0,0000): estos signos no deben asumirse correctamente restaurados en produccion.
- Para transcripciones de mas de 120 palabras el autor recomienda usar el fragmentador de ventana deslizante y la salvaguarda de preservacion de palabras del script `infer_punct.py`, no una generacion en una sola pasada.
- La ventana de contexto no esta documentada oficialmente, lo que limita el diseno de despliegues con textos largos sin el fragmentador mencionado.
- El uso comercial exige respetar la licencia Apache-2.0 y las condiciones de los corpus upstream (CC BY-SA 4.0 y ODC-By 1.0), que incluyen atribucion y, en el caso de los contenidos de Wikimedia, obligaciones de comparticion bajo la misma licencia.
- El modelo esta especializado en una unica tarea y un unico idioma; no debe utilizarse para generacion general ni para otros idiomas.
- Riesgo de alucinacion/alteracion de texto: la salvaguarda de preservacion de palabras reduce pero no elimina el riesgo en flujos sin dicha salvaguarda (99,20 % de WPR en generacion cruda).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ASPal8/ajoy-150m-bn-punct
- Modelo base: https://huggingface.co/ASPal8/ajoy-150m-base
- Script de inferencia con fragmentador y Word-Preserving Guard: https://github.com/AnandaSP/bn-asr-punctuation/blob/main/scripts/infer_punct.py
- Corpus Wikimedia Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Corpus Wikimedia Wikisource: https://huggingface.co/datasets/wikimedia/wikisource
- Corpus FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
