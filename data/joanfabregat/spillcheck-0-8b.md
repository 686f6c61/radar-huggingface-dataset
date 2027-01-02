# joanfabregat/spillcheck-0.8b

## Resumen
SpillCheck 0.8B es un ajuste fino de Qwen/Qwen3.5-0.8B desarrollado por joanfabregat para una tarea muy acotada: limpiar texto dictado en ingles y frances cambiando lo minimo posible. Forma parte de SpillQuill, una aplicacion de dictado cuyo codigo esta en GitHub, y se publica bajo licencia Apache 2.0 con pesos en safetensors, GGUF y un formato Core AI para macOS.

El modelo resuelve tres operaciones concretas: conservar la ultima version cuando el hablante se autocorrige, corregir errores gramaticales y convertir en emoji los nombres de emojis mencionados. Por diseno no es un modelo conversacional: el autor advierte explicitamente que no debe usarse para otra cosa que no sea corregir dictado.

Su relevancia practica esta en el despliegue: con 752 millones de parametros, una version cuantizada a 4 bits de 0,53 GB y tiempos de 0,07 s por frase tipica, puede ejecutarse integramente en local, incluido en Apple Silicon, lo que lo hace adecuado para aplicaciones de dictado en escritorio sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer text-generation heredada de Qwen3.5 (tag `qwen3_5_text`) |
| Parametros totales | 752.393.024 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (Q4_K_M en GGUF y version Core AI de 4 bits); pesos completos en bfloat16 |
| Idiomas soportados | Ingles y frances |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1,5 GB), GGUF (0,53 GB), Core AI (0,50 GB) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-0.8B y se entrena como ajuste fino supervisado sobre 28.718 ejemplos en ingles y frances. Segun la model card, se entrenaron todas las capas excepto los embeddings de palabras, con tres pasadas sobre los ejemplos. La mayor parte de los datos fue generada por Gemma 4 12B y Gemma 4 26B: solo se conservaron los errores y las frases correctas cuando Gemma producia la misma correccion al preguntarle de nuevo, lo que actua como filtro de consistencia. Aproximadamente 3.900 textos provienen de transcripciones de habla real del dataset espnet/yodas-granary.

El modelo utiliza las etiquetas think del modelo base y debe ejecutarse con el modo de razonamiento desactivado (`enable_thinking=false`), con un bloque think vacio en el prompt. El system prompt esta fijado a "Correct the dictated text. Change as little as possible." y el autor indica que no debe modificarse. No se menciona RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades
- Correccion de texto dictado: conserva la version final cuando el hablante se autocorrige (por ejemplo, "Call me at two, no, at three." pasa a "Call me at three.").
- Correccion gramatical y ortografica en ingles y frances (por ejemplo, "I am living in Paris since three years" pasa a "I have been living in Paris for three years").
- Conversion de nombres de emojis en emojis reales ("thumbs up emoji" pasa al emoji correspondiente).
- Preservacion de frases ya correctas: el objetivo es cambiar el minimo posible el texto.
- Generacion de texto autoregresiva con decodificacion determinista recomendada (temperature 0).
- No dispone de soporte documentado de tool calling, function calling, agentes, vision, audio ni modo de razonamiento activo.
- El autor advierte de que ya no es un modelo de chat y no debe emplearse fuera de la tarea de correccion de dictado.

## Casos de uso
- Aplicaciones de dictado en escritorio: SpillQuill lo emplea directamente mediante la version Core AI en macOS, con un modelo de 0,50 GB y latencia de 0,07 s por frase tipica, adecuado para corregir texto dictado en tiempo real antes de insertarlo en la aplicacion activa.
- Dictado local sin conexion en Apple Silicon: con llama.cpp y el GGUF Q4_K_M de 0,53 GB, el modelo consume unos 0,75 GB de memoria y evita enviar transcripciones a servicios externos.
- Limpieza de notas de voz transcritas en ingles o frances: se puede encadenar un ASR (el autor probo con Parakeet Ultra) y este modelo para eliminar muletillas, autocorrecciones y errores gramaticales antes de almacenar las notas.
- Normalizacion de transcripciones en pipelines de subtitulado o actas: el modelo aplica solo las tres operaciones admitidas y deja intacto el resto, lo que reduce el riesgo de reescritura no deseada si se valida la salida frente al original.
- Edicion asistida de correos y mensajes dictados: el texto dictado se pasa por el modelo y se comprueba que la salida no este vacia ni difiera demasiado de la entrada, tal como recomienda el autor, para evitar cambios en frases correctas.
- Generacion de mensajes con emojis a partir de dictado: la capacidad de nombrar emojis permite convertir "thumbs up emoji" en el emoji en mensajes de chat, manteniendose en ingles o frances.
- Procesamiento por lotes de documentos dictados con un solo error o autocorreccion: en la evaluacion del autor, 35 de 43 textos largos de ese tipo quedaron correctos con la version 0.8B, lo que resulta adecuado para tareas por lotes donde se puede revisar la salida.

## Benchmarks y rendimiento
Los datos publicados corresponden a una evaluacion propia del autor con la version cuantizada a 4 bits y llama.cpp b13368 en un Mac con M6. Una respuesta se considera correcta solo si coincide exactamente con una respuesta esperada, salvo el punto final.

| Conjunto de prueba | SpillCheck 0.8B | SpillCheck 2B |
|---|---:|---:|
| 89 frases de prueba del autor | 73 | 78 |
| Autocorrecciones | 18 de 18 | 18 de 18 |
| Emojis | 14 de 14 | 14 de 14 |
| Errores de lengua | 19 de 25 | 24 de 25 |
| Frases correctas sin tocar | 21 de 22 | 21 de 22 |
| Palabras tecnicas mal oidas | 1 de 10 | 1 de 10 |
| 663 frases apartadas del entrenamiento | 576 | 581 |
| Autocorrecciones (663 frases) | 222 de 236 | 220 de 236 |
| Emojis (663 frases) | 29 de 32 | 31 de 32 |
| Errores de lengua (663 frases) | 66 de 75 | 71 de 75 |
| Frases correctas sin tocar (663) | 107 de 109 | 109 de 109 |
| Textos de habla real | 152 de 211 | 150 de 211 |
| 85 correcciones habladas, segun Parakeet Ultra | 65 | 67 |
| 43 textos largos con un error o correccion | 35 | 39 |
| Frase tipica | 0,07 s | 0,13 s |
| 70 palabras | 0,5 s | 1,0 s |
| Memoria, incluido el fichero del modelo | ~0,75 GB | ~1,5 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Como referencia, el autor indica que los modelos Qwen3.5 sin entrenar, con una instruccion mas larga y ejemplos, obtuvieron 41 de 89 (0,8B) y 50 de 89 (2B). Asimismo, la version Core AI dio las mismas 89 respuestas que llama.cpp en un Mac con M6 y macOS 27.3.

## Requisitos de hardware
- VRAM o memoria estimada: alrededor de 0,75 GB con el GGUF Q4_K_M y el modelo cargado; unos 0,75 GB en memoria unificada para el formato Core AI.
- Pesos completos: `model.safetensors` ocupa 1,5 GB en bfloat16, por lo que el requisito de memoria es notablemente mayor.
- GPU recomendadas: no requerido; el autor lo ejecuto en un Mac con M6, indicando que tambien son validas GPUs de consumo como las RTX de gama media si se usa llama.cpp con el GGUF de 4 bits.
- Cabe en GPU de consumo: si, con la cuantizacion de 4 bits cabe en tarjetas con 2 GB o mas de memoria.
- Opciones de despliegue: Transformers (probado con la version 5.27.1), llama.cpp mediante `llama-server`, Apple Core AI en macOS 27.2 o superior, y cualquier entorno compatible con GGUF.
- Latencia y throughput: 0,07 s por frase tipica y 0,5 s para 70 palabras con la version 0.8B de 4 bits; la version 2B tarda 0,13 s y 1,0 s respectivamente, con el doble de memoria.
- Ajustes de despliegue recomendados: temperature 0, `enable_thinking=false` (en llama.cpp, `--chat-template-kwargs '{"enable_thinking":false}'`), `--cache-ram 0` y `--ctx-checkpoints 0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en 89 frases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpillCheck 0.8B | 752 M | no disponible | 73 de 89 | Apache 2.0 | Hugging Face (safetensors, GGUF, Core AI) |
| SpillCheck 2B | no disponible en la informacion | no disponible | 78 de 89 | no disponible en la informacion | Hugging Face: joanfabregat/spillcheck-2b |
| Qwen3.5-0.8B sin ajustar | no disponible | no disponible | 41 de 89 | no disponible en la informacion | Hugging Face: Qwen/Qwen3.5-0.8B |
| Qwen3.5-2B sin ajustar | no disponible | no disponible | 50 de 89 | no disponible en la informacion | no disponible |

El modelo comparable mas directo es SpillCheck 2B, de la misma familia y autor, con un acierto algo superior (78 frente a 73 en el conjunto de 89 frases) a cambio del doble de memoria y de latencia. Frente a los modelos base de Qwen sin ajustar, el ajuste fino aporta una mejora de 32 respuestas correctas (41 a 73) en el conjunto de 89 frases, segun los datos del autor.

## Limitaciones y advertencias
- Solo debe usarse en ingles y frances. En otros idiomas degrada texto correcto: en una prueba con seis idiomas, la version 0.8B cambio 5 de 10 frases correctas. En longitudes mayores, 4 de 10 errores en frances no se corrigieron como se esperaba.
- No repara palabras tecnicas ni nombres mal oidos por el reconocedor de voz: solo 1 de 10 en la prueba del autor.
- Puede modificar frases correctas ("you want one?" pasa a "do you want one?"), por lo que conviene conservar el texto original y comprobar que la salida no este vacia ni muy distinta.
- No detecta algunas frases que el hablante empieza y abandona.
- Sesgos: no se documentan sesgos especificos, aunque la mayor parte de los datos de entrenamiento provienen de generacion sintetica de Gemma 4 12B y 4 26B, lo que puede introducir sesgos del modelo generador.
- Riesgo de alucinacion: las respuestas esperadas del conjunto de 663 frases fueron escritas o revisadas por otro modelo de lenguaje y no por personas, y las correcciones habladas las leen voces sinteticas; los resultados en dictado real a gran escala aun no se han medido.
- Licencia Apache 2.0: permite uso comercial, pero no se ofrecen garantias; el autor recomienda no usar el modelo como chatbot ni fuera de la tarea de correccion de dictado.
- Evaluacion potencialmente optimista: el autor indica que los conjuntos de prueba se usaron para elegir entre versiones, por lo que cabe esperar resultados algo peores fuera de ellos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/joanfabregat/spillcheck-0.8b
- Modelo SpillCheck 2B: https://huggingface.co/joanfabregat/spillcheck-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Aplicacion SpillQuill: https://spillquill.joanfabregat.com/
- Codigo de SpillQuill en GitHub: https://github.com/joanfabregat/spillquill
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset espnet/yodas-granary: https://huggingface.co/datasets/espnet/yodas-granary
- Modelo generador Gemma 4 12B: https://huggingface.co/google/gemma-4-12B-it
