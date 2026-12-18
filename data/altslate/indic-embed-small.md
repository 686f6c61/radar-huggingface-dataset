# altslate/indic-embed-small

## Resumen

`altslate/indic-embed-small` es un modelo de embeddings de frases (sentence embeddings) de 140 millones de parametros, desarrollado por el usuario altslate y publicado bajo licencia Apache 2.0. Su proposito es representar texto de idiomas indicos tal y como la gente los escribe realmente: en escritura nativa, romanizados (por ejemplo, "kal meeting cancel ho gayi") y con mezcla de codigos (hinglish), ademas de ingles.

El modelo es una destilacion de BAAI/bge-m3 (568M) sobre el backbone jhu-clsp/mmBERT-small, y se entrena para que un mensaje romanizado, su original en escritura nativa y su traduccion al ingles queden proximos en el espacio de embeddings. Esto permite buscar documentos en escritura nativa con consultas romanizadas (o al reves) sin transliterar previamente.

Es relevante ahora porque cubre un hueco practico en recuperacion de informacion multilingue para el subcontinente indio, donde la entrada de texto real rara vez respeta la escritura canonica. Genera vectores de 1024 dimensiones normalizados L2, con una longitud maxima de entrada de 128 tokens, y ofrece pesos en safetensors, ONNX y GGUF para despliegue en servidor, navegador o CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base jhu-clsp/mmBERT-small) con pooling y cabeza de proyeccion |
| Parametros totales | 140.493.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (maximo usado en entrenamiento) |
| Tipos de cuantizacion | FP32, FP16, ONNX fp32/fp16, GGUF Q8_0 y F16; no hay int8 (perdida excesiva: coseno medio 0,94 frente a fp32) |
| Idiomas soportados | en, hi, bn, ta, te, mr, gu, kn, ml, pa, ur |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (`onnx/model.onnx`, `onnx/model_fp16.onnx`), GGUF (repo separado) |
| Dimension del embedding | 1024, normalizado L2 (coseno = producto escalar) |
| Libreria | sentence-transformers (probado con 5.1.2 y 6.3.0) |
| Tamano del repo | 4,3 GB |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small, un encoder tipo ModernBERT de 140M de parametros, y se entrena mediante destilacion de BAAI/bge-m3 (568M). El objetivo de destilacion alinea las representaciones de forma que las entradas romanizadas y nativas se mapean al embedding del profesor para la frase nativa, y las entradas indicas se mapean al embedding del profesor para su traduccion al ingles. Sobre el encoder se aplica pooling y una cabeza de proyeccion que produce el vector final de 1024 dimensiones.

El entrenamiento se ha revisado en dos ocasiones documentadas. La version v2 (26 de noviembre de 2026) anadio frases cotidianas de ingles (SNLI), lo que elevo el STS en ingles de 80,0 a 83,9 en test. La revision "commercial-clean" del 5 de diciembre de 2026 reentreno desde cero tras retirar un dataset cuya licencia no se pudo confirmar para uso comercial (findnitai/english-to-hinglish); los pares Hinglish→ingles se sustituyeron por chat Hinglish generado con Ornith-1.5-35B-A3B (MIT), el split de entrenamiento de COMI-LINGUA MT y el split de entrenamiento de PHINC (ambos CC BY 4.0). Los resultados de test son iguales o ligeramente mejores (STS en ingles 83,9 → 84,1). Los pesos anteriores estan en la revision `f8207bb` y la primera version en la etiqueta `v1`.

No se requiere prefijo ni instruccion en la entrada. El modelo no debe usarse con el pipeline `feature-extraction`, ya que aplicaria mean-pooling sobre los estados de 384 dimensiones del token y omitiria la cabeza de proyeccion.

## Capacidades

- Generacion de embeddings de frases de 1024 dimensiones, normalizados L2, para similitud coseno y recuperacion semantica.
- Manejo de texto en escritura nativa de 10 idiomas indicos mas ingles: hindi, bengali, tamil, telugu, marathi, gujarati, kannada, malayalam, punjabi y urdu.
- Comprension de texto romanizado (transliteracion informal) y de mezcla de codigos tipo hinglish.
- Alineacion cross-lingual: una consulta romanizada queda cerca de su original en escritura nativa y de su traduccion al ingles.
- Busqueda sin transliteracion previa en ambos sentidos (consulta romanizada sobre corpus nativo y viceversa).
- Ejecucion en navegador o Node mediante transformers.js con ONNX fp32 o fp16.
- Ejecucion en CPU mediante GGUF (Q8_0 de 164 MB y F16) en llama.cpp.
- No dispone de tool calling, modo de razonamiento ni capacidades de generacion: es exclusivamente un modelo de representacion.

## Casos de uso

- Busqueda en corpus en escritura nativa con consultas romanizadas: un usuario escribe "kal meeting cancel ho gayi" y el sistema recupera documentos en devanagari, tamil o bengali relevantes gracias a la alineacion romanizado-nativo (Recall@1 de 0,993 en Dakshina).
- Atencion al cliente en chat para usuarios indios: indexar el historial y la base de conocimiento en escritura nativa y permitir consultas en hinglish sin normalizar el texto de entrada.
- Deduplicacion y agrupacion de tickets o resenas: detectar que dos mensajes escritos en scripts distintos (uno romanizado, otro nativo) describen el mismo problema, usando similitud coseno sobre los vectores normalizados.
- Recuperacion aumentada (RAG) multilingue: usar el modelo como retriever en pipelines donde las preguntas llegan en ingles o romanizado y los documentos estan en idiomas indicos, con el beneficio de no necesitar traduccion intermedia.
- Moderacion de contenido y clasificacion semantica: agrupar mensajes de usuarios en varios idiomas y variantes de escritura en clusters tematicos para priorizar revisiones.
- Busqueda en aplicaciones web sin backend GPU: desplegar el ONNX fp16 (282 MB) con transformers.js en el navegador para busqueda local sobre un indice de embeddings pequeno.
- Servicio de embeddings en CPU a bajo coste: usar el GGUF Q8_0 (164 MB) con llama.cpp para entornos con recursos limitados y latencia moderada.
- Evaluacion de similitud entre pares de frases en ingles y en idiomas indicos: calcular puntuaciones de similitud graduada (STS en ingles de 84,1 en test) para tareas de filtrado o ranking.

## Benchmarks y rendimiento

Los conjuntos de test estan reservados: ninguna frase de ellos ni de sus splits de desarrollo se uso en entrenamiento. Recall@1 se promedia en ambas direcciones y sobre los 10 idiomas; STS es Spearman x 100.

| Modelo | Parametros | Romanizado ↔ nativo (Dakshina) | Ingles ↔ indico (FLORES) | Ingles ↔ indico romanizado (FLORES) | Ingles ↔ indico STS | Ingles STS |
|---|---|---|---|---|---|---|
| altslate/indic-embed-small (esta revision) | 140M | 0,993 | 0,999 | 0,996 | 53,0 | 84,1 |
| revision anterior (v2, `f8207bb`) | 140M | 0,992 | 0,999 | 0,996 | 53,0 | 83,9 |
| primera version (v1) | 140M | 0,993 | 0,999 | 0,996 | 53,0 | 80,0 |
| Horizon-Labs/multilingual-embedding-base | 307M | 0,610 | no disponible en la informacion | no disponible | no disponible | no disponible |

La model card indica que las filas de Horizon-Labs se anadieron el 11 de diciembre de 2026 con los mismos conjuntos de test y el mismo script (transformers 5.23), y que el modelo propio re-ejecutado en ese mismo trabajo dio los numeros anteriores sin cambios. No se proporcionan mas filas comparativas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,56 GB en FP32 y 0,28 GB en FP16 para los pesos (ONNX fp32 de 564 MB, fp16 de 282 MB); el uso real depende del tamano de lote y de la longitud de secuencia (maximo 128 tokens).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; el modelo cabe sobradamente en RTX 4090, A100, H100 y en GPUs de consumo como RTX 3060 o superiores.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna; tambien funciona en CPU con GGUF Q8_0 (164 MB) o F16.
- Opciones de despliegue: sentence-transformers, transformers.js (navegador o Node 22, probado con `@huggingface/transformers` 4.3.2), llama.cpp con el repo GGUF, text-embeddings-inference (etiqueta `text-embeddings-inference` y `endpoints_compatible` en el Hub).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Nota de precision: fp32 en transformers.js coincide con PyTorch (coseno 1,0000 en todas las frases de prueba) y fp16 tiene un coseno minimo de 0,9997; no existe archivo int8 porque la cuantizacion dinamica pierde demasiado (coseno medio 0,94 frente a fp32).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| altslate/indic-embed-small | 140M | 128 tokens | Dakshina 0,993; FLORES EN↔indic 0,999; STS EN 84,1 | Apache 2.0 | Hugging Face, GGUF, ONNX |
| Horizon-Labs/multilingual-embedding-base | 307M | no disponible | Dakshina 0,610 | no disponible en la informacion | Hugging Face |
| BAAI/bge-m3 (profesor de la destilacion) | 568M | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Hugging Face |
| jhu-clsp/mmBERT-small (backbone) | 140M | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Hugging Face |

La unica comparativa con datos numericos publicada en la model card es frente a Horizon-Labs/multilingual-embedding-base en la metrica romanizado ↔ nativo (Dakshina), donde el modelo de altslate obtiene 0,993 frente a 0,610 pese a tener menos de la mitad de parametros. Para el resto de alternativas no hay cifras en la informacion disponible.

## Limitaciones y advertencias

- Longitud de contexto limitada a 128 tokens: textos mas largos se truncan y pueden perder informacion relevante; no es adecuado para documentos largos sin troceado previo.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- El uso del pipeline `feature-extraction` de transformers produce embeddings incorrectos porque omite la cabeza de proyeccion; hay que usar sentence-transformers, ONNX con la salida `sentence_embedding` o el flujo GGUF documentado.
- La cuantizacion int8 dinamica degrada la calidad (coseno medio 0,94 frente a fp32); no se distribuye archivo int8.
- El rendimiento en STS ingles-indico es moderado (53,0), muy por debajo de las metricas de recuperacion; no es la mejor opcion para tareas de similitud graduada entre ingles e indico.
- No hay datos publicados sobre sesgos, tasas de alucinacion (no aplica al no generar texto) ni cobertura de idiomas fuera de la lista declarada.
- La revision "commercial-clean" retiro un dataset por licencia no confirmada; si se usan pesos anteriores a esa revision (`f8207bb` o `v1`), conviene revisar la procedencia de los datos para uso comercial.
- Licencia Apache 2.0: permite uso comercial, pero no se documentan garantias ni condiciones adicionales en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/indic-embed-small
- Demo de busqueda romanizada: https://huggingface.co/spaces/altslate/indic-romanized-search
- GGUF para llama.cpp: https://huggingface.co/altslate/indic-embed-small-GGUF
- Modelo profesor (BAAI/bge-m3): https://huggingface.co/BAAI/bge-m3
- Backbone (jhu-clsp/mmBERT-small): https://huggingface.co/jhu-clsp/mmBERT-small
- Comparativa citada (Horizon-Labs/multilingual-embedding-base): https://huggingface.co/Horizon-Labs/multilingual-embedding-base
