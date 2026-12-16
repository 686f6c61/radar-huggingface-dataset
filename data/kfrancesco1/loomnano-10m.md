# kfrancesco1/LoomNano-10M

## Resumen

LoomNano-10M es un modelo de lenguaje a nivel de caracter entrenado desde cero por kfrancesco1, con 10.034.304 parametros, arquitectura Llama (6 capas, anchura 384, 6 cabezas) y pesos en FP32. Su tarea es predecir el siguiente caracter dado un prefijo de texto, usando un tokenizador donde cada caracter imprimible ASCII y cada salto de linea ocupan un unico token.

El modelo se entrena sobre un corpus de nueve obras de Arthur Conan Doyle obtenidas de Project Gutenberg, con un total de 3.429.203 caracteres tras normalizacion. La ventana de contexto esta limitada a 128 caracteres, lo que lo convierte en una pieza experimental de laboratorio mas que en un modelo de produccion: sirve para estudiar el comportamiento de transformers pequenos a nivel de caracter y para tareas de continuacion de texto muy acotadas.

Su relevancia actual es limitada pero clara para investigacion educativa y prototipado: se carga con la libreria Transformers sin codigo personalizado, se ejecuta en CPU y publica una metrica reproducible (bits por caracter) sobre un conjunto de test reservado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (6 capas, anchura 384, 6 cabezas de atencion) |
| Parametros totales | 10.034.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 caracteres |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama, con 6 capas, dimension de modelo 384 y 6 cabezas de atencion. Los pesos se almacenan en FP32 y el paquete se carga en Transformers mediante `AutoModelForCausalLM` y `AutoTokenizer` sin `trust_remote_code`. El tokenizador es a nivel de caracter: cada caracter ASCII imprimible y cada salto de linea corresponden a un token, y el prompt junto con la continuacion debe mantenerse dentro de 128 caracteres.

El entrenamiento se realizo desde cero sobre textos de Arthur Conan Doyle. El conjunto de entrenamiento combino los diez primeros relatos de *The Adventures of Sherlock Holmes* (457.397 caracteres tras normalizacion) con ocho obras adicionales (2.971.806 caracteres), para un total de 3.429.203 caracteres. El relato XI de *The Adventures* se uso para validacion y el relato XII, *The Copper Beeches*, se reservo para test. El checkpoint seleccionado fue el del paso 4.300, elegido por perdida de validacion. No se documenta uso de RLHF, DPO ni tecnicas de alineacion.

## Capacidades

- Generacion de texto a nivel de caracter: completa prefijos de texto caracter a caracter, eligiendo en cada paso el siguiente caracter mas probable (decodificacion greedy en el ejemplo de la model card).
- Continuacion de prosa en ingles: reproduce el estilo de la ficcion de Conan Doyle presente en el corpus de entrenamiento.
- Ejecucion en CPU: el modelo se carga y ejecuta sin GPU, lo que facilita su uso en entornos educativos.
- Integracion con Transformers y con text-generation-inference (segun las etiquetas del Hub).
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue: limitada al ingles, unico idioma declarado.

## Casos de uso

- Docencia sobre transformers: permite mostrar de forma reproducible como un transformer pequeno aprende una distribucion de caracteres, con un codigo de carga de tres lineas y ejecucion en CPU.
- Estudio de metricas a nivel de caracter: la publicacion de bits por caracter sobre un relato reservado permite comparar variantes de tamano (por ejemplo, frente a LoomNano-1M) con una metrica objetiva.
- Generacion de continuaciones literarias de estilo victoriano: util para experimentos de escritura asistida muy acotados, siempre que la salida se revise porque el modelo puede repetir pasajes o perder el hilo de la frase.
- Prototipado de pipelines de inferencia: sirve como modelo de juguete para validar integraciones con Transformers, text-generation-inference o endpoints compatibles antes de migrar a modelos mayores.
- Analisis de sesgos en corpus historicos: al entrenarse sobre literatura de finales del siglo XIX y principios del XX, permite estudiar como un modelo pequeno reproduce estereotipos presentes en el material fuente.
- Demostraciones de tokenizacion a nivel de caracter: el tokenizador de un token por caracter facilita explicar diferencias frente a tokenizadores BPE o SentencePiece en charlas y talleres.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| Bits por caracter | 1,6283 | The Copper Beeches (relato XII de *The Adventures of Sherlock Holmes*) | 53.030 predicciones, contexto reiniciado cada 128 predicciones |
| Aciertos del primer candidato | 34.871 | The Copper Beeches | Coincidencias del caracter mas probable con el caracter real |

La model card indica que la diferencia frente a LoomNano-1M no permite aislar el efecto del tamano del modelo, porque LoomNano-10M entreno durante mas tiempo y con mas libros.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en FP32 (10,03 M de parametros a 4 bytes por parametro, unos 40 MB de pesos mas overhead de activaciones y tokenizador).
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) lo ejecuta con holgura.
- Cabe en GPU consumer y en CPU: si, la model card indica explicitamente que se puede ejecutar offline en CPU tras la instalacion.
- Opciones de despliegue: Transformers (probado por el autor), text-generation-inference y endpoints compatibles segun las etiquetas del Hub; no se documentan recetas para llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoomNano-10M | 10.034.304 | 128 caracteres | Caracter, ingles, corpus Conan Doyle | Apache 2.0 | Hugging Face (kfrancesco1/LoomNano-10M) |
| LoomNano-1M | no disponible en la informacion proporcionada | no disponible | Caracter, mismo autor y familia | no disponible | Referenciado en la model card de LoomNano-10M |
| Modelos de lenguaje de ~10M parametros tipo GPT-2 pequeno | no disponible en la informacion proporcionada | no disponible | Subword, proposito general | no disponible | no disponible |

La unica comparacion documentada por el autor es con LoomNano-1M, del que se indica que entreno menos tiempo y con menos libros, sin que la diferencia de bits por caracter permita atribuir la mejora al tamano.

## Limitaciones y advertencias

- La evaluacion se basa en un unico relato de un unico autor, por lo que la metrica de 1,6283 bits por caracter no es representativa de otros dominios.
- El modelo puede repetir pasajes, perder el hilo de una frase y reproducir estereotipos presentes en la literatura victoriana del corpus.
- Esta entrenado para continuar texto, no para responder preguntas: las respuestas a preguntas directas son poco fiables.
- La ventana de contexto de 128 caracteres impide mantener coherencia mas alla de una o dos frases.
- Solo soporta ingles y caracteres ASCII imprimibles; no cubre otros alfabetos ni caracteres Unicode.
- No dispone de alineacion (RLHF/DPO) ni de filtros de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero las limitaciones tecnicas descritas hacen inviable su uso en produccion para tareas de generacion de texto general.
- El repositorio no incluye los libros fuente, solo el modelo y el tokenizador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kfrancesco1/LoomNano-10M
- The Adventures of Sherlock Holmes (Project Gutenberg): https://www.gutenberg.org/ebooks/1661
- A Study in Scarlet (Project Gutenberg): https://www.gutenberg.org/ebooks/244
- The Sign of the Four (Project Gutenberg): https://www.gutenberg.org/ebooks/2097
- The Hound of the Baskervilles (Project Gutenberg): https://www.gutenberg.org/ebooks/2852
- The Valley of Fear (Project Gutenberg): https://www.gutenberg.org/ebooks/3289
- The Memoirs of Sherlock Holmes (Project Gutenberg): https://www.gutenberg.org/ebooks/834
- The Return of Sherlock Holmes (Project Gutenberg): https://www.gutenberg.org/ebooks/108
- His Last Bow (Project Gutenberg): https://www.gutenberg.org/ebooks/2350
- The Lost World (Project Gutenberg): https://www.gutenberg.org/ebooks/139
