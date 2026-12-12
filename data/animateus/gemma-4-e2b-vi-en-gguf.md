# Animateus/gemma-4-E2B-vi-en-GGUF

## Resumen

`Animateus/gemma-4-E2B-vi-en-GGUF` es una conversion a GGUF del checkpoint base `google/gemma-4-E2B`, publicada por el usuario Animateus y pensada para ejecucion local con llama.cpp. No es una release oficial de Google: se trata de una redistribucion comunitaria con licencia Apache 2.0 que hereda las restricciones de uso de la familia Gemma. El modelo es un checkpoint base, sin ajuste por instrucciones, por lo que su uso natural es la continuacion de texto y no el dialogo conversacional.

La modificacion principal respecto al original es un recorte del vocabulario: de los 262.144 tokens del tokenizer de Gemma 4 E2B se conservan 79.640, seleccionados por frecuencia en vietnamita e ingles americano. Esto reduce el tamano del fichero de 3,85 GB a 2,26 GB, ya que aproximadamente la mitad de los parametros del modelo son tablas de embeddings con una fila por token. El recorte se ha realizado con los scripts propios de TypeSeer y esta orientado a las sugerencias de texto en dispositivo de esa plataforma.

El modelo declara 2.731.888.163 parametros totales y se distribuye unicamente en cuantizacion Q6_K con matriz de importancia (imatrix). El contexto, los idiomas oficialmente soportados y los datos de entrenamiento no estan documentados en la informacion disponible; lo unico verificable es el comportamiento medido por el autor en tareas de continuacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 E2B; no se detalla en la model card) |
| Parametros totales | 2.731.888.163 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K con matriz de importancia (unico fichero publicado) |
| Idiomas soportados | vietnamita e ingles americano (vocabulario recortado); otros idiomas funcionan con peor prediccion |
| Licencia | Apache 2.0, con Terminos de uso, Politica de uso prohibido y Declaracion de uso previsto de Gemma aplicables |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del fichero | 2,26 GB (Q6_K); SHA-256 `f0251cfe795369d8cdb9d5f9672e66927c32a8f0b9d003b5aa4dfb6957173b07` |
| Vocabulario | 79.640 tokens (frente a 262.144 del original) |
| Modelo base | google/gemma-4-E2B |
| Encoders de audio y vision | no incluidos |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del checkpoint base mas alla de su nombre (Gemma 4 E2B) y del hecho de que aproximadamente la mitad de sus parametros son tablas de embeddings indexadas por token (`token_embd` y `per_layer_token_embd`). No se especifica si se trata de un transformer denso, de una mezcla de expertos o de una arquitectura hibrida, ni se detallan capas, dimensiones ocultas o mecanismo de atencion. Tampoco hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; al ser un checkpoint base, se asume que no ha pasado por ajuste por instrucciones, pero esto no se confirma explicitamente.

La innovacion tecnica de esta publicacion es el recorte del vocabulario. Se conservaron todos los tokens que aparecen al menos tres veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los tokens necesarios para que las merges del tokenizer construyan esos tokens, y todos los tokens de control, de byte y ASCII imprimible. Se eliminaron el resto de filas de las tablas de embeddings y las entradas y merges correspondientes del tokenizer, con renumeracion de ids y remapeo de los ids de tokens especiales. El resto de pesos queda intacto: el checkpoint se convirtio a bf16 con `convert_hf_to_gguf.py` (build b11115 de llama.cpp), se recorto y se cuantizo a Q6_K con la misma imatrix que `Animateus/gemma-4-E2B-GGUF`.

## Capacidades

- Generacion y continuacion de texto en vietnamita e ingles americano, con calidad practicamente identica al modelo completo en esos idiomas segun las mediciones del autor.
- Sugerencia de texto en dispositivo (autocompletado): el caso de uso declarado, orientado a TypeSeer.
- Prediccion de texto en otros idiomas (p. ej. polaco) con degradacion severa: el vocabulario recortado obliga a deletrear las palabras con tokens mas cortos o bytes.
- No es un modelo ajustado por instrucciones: no se debe usar con formato de chat ni esperar obediencia a instrucciones; hay que alimentarlo con texto crudo a continuar.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible (no documentado y poco probable en un checkpoint base de este tamano).
- Capacidades multimodales: no disponibles; los encoders de audio y vision no se incluyen en este fichero.
- Etiquetas think: no documentadas en la informacion disponible.

## Casos de uso

- Autocompletado en aplicaciones de escritura: el escenario disenado por el autor; el modelo genera continuaciones de texto cortas con un coste de CPU y memoria reducido (0,5 s de CPU y 250 MB de pico en la prueba de 120 pulsaciones), adecuado para integrarse en un editor o teclado en dispositivo.
- Prediccion de siguiente palabra en teclados moviles para vietnamita e ingles: el recorte de vocabulario mantiene el 100,0% y el 97,6% de segmentacion identica al modelo completo respectivamente, y el 59,0% y 55,8% de acierto en la primera palabra.
- Generacion de texto asistida en vietnamita: redaccion de borradores y frases a partir de un prefijo, con calidad de continuacion equivalente al modelo completo (1,78 caracteres ahorrados por posicion en vietnamita, identico al original).
- Prototipado de pipelines de generacion de texto con llama.cpp: el fichero GGUF se carga directamente con `llama-cli` o `llama-server`, lo que permite validar integraciones sin depender de infraestructura de GPU.
- Experimentos de investigacion sobre recorte de vocabulario: el repositorio documenta el metodo y las metricas de degradacion por idioma, lo que lo convierte en una referencia util para estudiar el equilibrio entre tamano de vocabulario y calidad multilingue.
- Despliegue en entornos con memoria limitada: con 2,26 GB de fichero y 250 MB de pico en la prueba citada, encaja en dispositivos de borde o en maquinas sin GPU dedicada donde no cabria el checkpoint completo de 3,85 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica mediciones propias de continuacion de texto comparando el modelo recortado con el completo:

| Idioma | Recortado para ese idioma | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| vi | si | 100,0% | 91,6% | 1,78 → 1,78 | 59,3% → 59,0% |
| en | si | 97,6% | 71,8% | 2,36 → 2,38 | 56,0% → 55,8% |
| pl | no | 0,0% | 11,8% | 1,75 → 0,30 | 40,4% → 11,9% |

Mediciones de rendimiento en la prueba de 120 pulsaciones: modelo completo 2,2 s (0,9 s de CPU, 373 MB de pico); modelo recortado 2,0 s (0,5 s de CPU, 250 MB de pico).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero Q6_K ocupa 2,26 GB, por lo que en GPU se necesita al menos esa cantidad mas el espacio de contexto y buffers de llama.cpp.
- GPU recomendadas: no documentadas. Por tamano, cualquier GPU consumer con 4 GB o mas de VRAM deberia poder cargar el modelo en Q6_K; no hay datos de rendimiento en GPU publicados.
- CPU: el autor reporta ejecucion en CPU con un pico de 250 MB de memoria en la prueba de 120 pulsaciones, lo que indica que el modelo es viable sin GPU.
- Cabe en GPU consumer: si, por el tamano del fichero, aunque no hay confirmacion oficial ni pruebas publicadas.
- Opciones de despliegue: llama.cpp (unico soportado oficialmente por el autor; ejemplo con `llama-cli -hf Animateus/gemma-4-E2B-vi-en-GGUF:Q6_K`). Otros runners compatibles con GGUF no estan documentados para este fichero.
- Latencia y throughput: solo la medicion de la prueba de continuacion de texto (2,0 s totales, 0,5 s de CPU para 120 pulsaciones); no hay datos de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Idiomas | Licencia | Tamano del fichero |
|---|---|---|---|---|---|---|
| Animateus/gemma-4-E2B-vi-en-GGUF | 2,73 mil millones | no disponible | Q6_K | vi, en (vocabulario recortado) | Apache 2.0 + restricciones Gemma | 2,26 GB |
| Animateus/gemma-4-E2B-GGUF | 2,73 mil millones | no disponible | no disponible | no disponible (vocabulario completo) | Apache 2.0 + restricciones Gemma | 3,85 GB |
| google/gemma-4-E2B | 2,73 mil millones | no disponible | pesos originales (safetensors) | no disponible | Apache 2.0 + restricciones Gemma | no disponible |

La comparativa se limita al propio modelo base y a su version sin recortar, porque la informacion disponible no incluye datos de rendimiento ni especificaciones de otros modelos de la misma categoria que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El recorte de vocabulario degrada gravemente el rendimiento en idiomas distintos del vietnamita y el ingles: en polaco, los caracteres ahorrados caen de 1,75 a 0,30 y el acierto de primera palabra del 40,4% al 11,9%.
- Es un checkpoint base sin ajuste por instrucciones: no debe usarse con formato de chat; las respuestas a instrucciones no estan garantizadas.
- Riesgo de alucinacion y de continuaciones incoherentes inherente a un modelo base de 2,73 mil millones de parametros; no hay evaluaciones de fidelidad publicadas.
- Sesgos conocidos: no documentados; el modelo base se entreno presumiblemente con datos web (FineWeb y FineWeb-2 se citan solo para el recorte de vocabulario), con los sesgos asociados.
- Restricciones de licencia: aunque la licencia declarada es Apache 2.0, Google mantiene los Terminos de uso de Gemma, la Politica de uso prohibido y la Declaracion de uso previsto, que siguen aplicandose a estos pesos. El uso comercial esta sujeto a esas condiciones.
- No es una release oficial de Google; "Gemma" es una marca de Google LLC y el repositorio no esta afiliado ni respaldado por la compania.
- Los encoders de audio y vision no estan incluidos, por lo que el modelo es exclusivamente de texto.
- No se documentan la longitud de contexto, los idiomas oficiales ni los datos de entrenamiento del checkpoint base.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de las metricas del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E2B-vi-en-GGUF
- Version sin recortar: https://huggingface.co/Animateus/gemma-4-E2B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Declaracion de uso previsto de Gemma: https://ai.google.dev/gemma/intended_use_statement
