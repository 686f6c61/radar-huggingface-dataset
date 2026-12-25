# ASPal8/torsa-54m-bn-punct

## Resumen

torsa-54m-bn-punct es un modelo de generacion de texto en bengali especializado en restaurar puntuacion y formato sobre transcripciones crudas de reconocimiento automatico del habla (ASR). Lo desarrolla ASPal8 como ajuste fino del modelo base ASPal8/torsa-54m-base, un Qwen3 entrenado desde cero con 54,54 millones de parametros dentro de la serie Nadi. Su tarea concreta es anadir los signos `।`, `,`, `?`, `!`, `:`, `;`, `-`, `—` y `"` a salidas sin puntuar procedentes de sistemas como Whisper, IndicConformer o Google STT.

El modelo resuelve un problema muy especifico de los pipelines de ASR en bengali: las transcripciones brutas carecen de delimitadores de frase y clausula, lo que degrada la legibilidad y complica tareas posteriores como la segmentacion, el subtitulado o el analisis sintactico. Al tratarse de un modelo de 54 millones de parametros, puede ejecutarse en CPU o incluso en navegador mediante su exportacion ONNX cuantizada en QUInt8, lo que lo hace adecuado para post-procesado de bajo coste y baja latencia en entornos de produccion.

Su relevancia actual radica en la combinacion de tamano reducido, licencia Apache 2.0 y un artefacto ONNX listo para Transformers.js. El modelo incorpora ademas una guarda de preservacion de palabras (Word-Preserving Guard) documentada por el autor que eleva la tasa de preservacion de palabras (WPR) hasta el 99,99 % y el exact word match hasta el 99,5 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (modelo base ASPal8/torsa-54m-base, serie Nadi) |
| Parametros totales | 54.540.288 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QUInt8 dinamica (exportacion ONNX); bfloat16 en PyTorch |
| Idiomas soportados | bengali (bn) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (model_quantized.onnx), tokenizador SentencePiece (spm.model) y tokenizer.json |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3 con 54,54 millones de parametros, derivado del modelo base ASPal8/torsa-54m-base entrenado desde cero para bengali. El ajuste fino se realizo sobre aproximadamente 90.000 pares autosupervisados de tipo (raw_asr, punctuated) en bengali, con mascara de perdida `-100` aplicada solo a la respuesta (answer-only loss masking), de modo que el modelo aprende a generar unicamente la version puntuada sin penalizar la reproduccion del texto de entrada. Los datos de preentrenamiento del modelo base proceden de corpus bengalies como Wikimedia Wikipedia, Wikimedia Wikisource y HuggingFaceFW/fineweb-2.

El modelo utiliza un formato de chat con etiquetas de tipo im_start e im_end y una instruccion en bengali ("বিরামচিহ্ন বসাও", es decir, colocar los signos de puntuacion). La generacion se realiza de forma determinista (do_sample=False) con un limite de tokens nuevos proporcional a la longitud de la entrada. El autor documenta ademas una guarda de preservacion de palabras y un fragmentador por ventanas deslizantes para transcripciones largas de mas de 120 palabras, orientados a garantizar la preservacion literal de las palabras del ASR original.

## Capacidades

- Restauracion de puntuacion en bengali: inserta los signos `।`, `,`, `?`, `!`, `:`, `;`, `-`, `—` y `"` sobre texto sin puntuar.
- Formateo de transcripciones ASR: convierte salidas brutas de Whisper, IndicConformer o Google STT en texto legible y estructurado.
- Generacion de texto autoregresiva con formato de chat (etiquetas im_start / im_end).
- Post-procesado de ASR en pipelines de voz a texto.
- Ejecucion en CPU y en navegador mediante la exportacion ONNX QUInt8 y Transformers.js.
- Capacidad de procesar transcripciones largas mediante fragmentacion por ventanas deslizantes (hasta mas de 120 palabras con la guarda de preservacion de palabras).

## Casos de uso

- Post-procesado de transcripciones de Whisper: tras obtener la salida cruda del ASR en bengali, se pasa por torsa-54m-bn-punct para anadir puntuacion y signos de interrogacion, mejorando la legibilidad sin alterar las palabras originales gracias a la guarda de preservacion.
- Subtitulado y transcripcion de video: la segmentacion en frases y clausulas que aporta la puntuacion restaurada permite dividir subtitulos en unidades coherentes para plataformas de video o television.
- Atencion al cliente en bengali: transcripciones de llamadas o chats de voz pueden procesarse para obtener texto puntuado que alimente sistemas de analisis de sentimiento o busqueda.
- Generacion de actas y notas de reunion: la puntuacion restaurada facilita la lectura y el resumen posterior de transcripciones largas mediante un fragmentador por ventanas.
- Procesado en el navegador o en el edge: la exportacion ONNX QUInt8 permite ejecutar la restauracion de puntuacion en clientes web con Transformers.js, sin servidor GPU.
- Limpieza de corpus para entrenamiento: transcripciones o textos ASR sin puntuar pueden normalizarse para construir datasets de calidad en bengali.
- Accesibilidad: mejora la salida de lectores de pantalla y sistemas de texto a voz a partir de transcripciones de audio en bengali.

## Benchmarks y rendimiento

El autor publica metricas de evaluacion del modelo en dos modos: generacion bruta y generacion con la guarda de preservacion de palabras (Word-Preserving Guard).

| Modo | Core-4 Macro-F1 (`।,? !`) | Full-9 Macro-F1 | WPR (%) | Exact Word Match (%) | Velocidad |
|---|---:|---:|---:|---:|---:|
| Raw Generation | 0.5292 | 0.4147 | 99,16 % | 90,0 % | 41,1 words/s |
| + Word-Preserving Guard | 0.5313 | 0.4156 | 99,99 % | 99,5 % | 41,1 words/s |

Desglose de F1 por signo en modo con guarda:

| Signo | Tier | Precision | Recall | F1 |
|---|---:|---:|---:|---:|
| `।` | Core-4 | 0.8011 | 0.8358 | 0.8181 |
| `,` | Core-4 | 0.6344 | 0.5130 | 0.5673 |
| `?` | Core-4 | 0.7500 | 0.5581 | 0.6400 |
| `!` | Core-4 | 0.2857 | 0.0606 | 0.1000 |
| `:` | Rich-5 | 0.8235 | 0.8235 | 0.8235 |
| `;` | Rich-5 | 0.0000 | 0.0000 | 0.0000 |
| `-` | Rich-5 | 0.7396 | 0.5772 | 0.6484 |
| `—` | Rich-5 | 0.3333 | 0.0909 | 0.1429 |
| `"` | Rich-5 | 0.0000 | 0.0000 | 0.0000 |

No se han publicado resultados de benchmarks comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 54,54 millones de parametros, la inferencia en bfloat16 ocupa del orden de 110 MB de pesos, mas el overhead de activaciones y contexto.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo no requiere GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer, e incluso en CPU. La exportacion ONNX QUInt8 reduce aun mas el consumo para despliegues en edge.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, Transformers.js en navegador, y text-generation-inference segun los tags del repositorio. vLLM, llama.cpp u Ollama no estan documentados para este modelo.
- Latencia y throughput: el autor reporta 41,1 words/s en la evaluacion publicada.

## Comparativa con modelos similares

No se han identificado en la informacion disponible modelos comparables de restauracion de puntuacion en bengali del mismo tamano o categoria.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| torsa-54m-bn-punct | 54,54 M | no disponible | Core-4 Macro-F1 0.5313; WPR 99,99 % | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta entrenado sobre corpus bengalies limpios y autosupervisados; las transcripciones con disfluencias marcadas (por ejemplo, muletillas) o con code-mixing banglish ruidoso pueden requerir una limpieza previa.
- El rendimiento en signos de puntuacion poco frecuentes es bajo o nulo: F1 de 0.0000 en `;` y `"`, 0.1000 en `!` y 0.1429 en `—`. La puntuacion de mayor calidad se concentra en `।`, `:`, `-`, `?` y `,`.
- Para transcripciones de mas de 120 palabras conviene usar el fragmentador por ventanas deslizantes junto con la guarda de preservacion de palabras incluida en scripts/infer_punct.py para garantizar el 100 % de preservacion literal de las palabras del ASR.
- El modelo solo soporta bengali (bn), por lo que no debe usarse con otros idiomas.
- Aunque la compuerta de preservacion de palabras reduce el riesgo de alterar el texto original, se recomienda verificar la salida en produccion para evitar alucinaciones o cambios de palabras en entradas fuera de dominio.
- La licencia Apache 2.0 permite uso comercial, pero se debe revisar tambien la licencia del modelo base (ASPal8/torsa-54m-base) y verificar su compatibilidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ASPal8/torsa-54m-bn-punct
- Modelo base: https://huggingface.co/ASPal8/torsa-54m-base
