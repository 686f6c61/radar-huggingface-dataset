# HuggingFaceM4/reachy-gesture-student-minilm-e15-t4-full-q8b

## Resumen

Reachy gesture student MiniLM es un clasificador de texto multilingüe de tamano reducido desarrollado por HuggingFaceM4 para el robot social Reachy Mini. Su funcion es decidir, a partir de una frase, que gesto o emocion grabada debe reproducir el robot (o ninguno), tanto para lo que el robot dice como para lo que escucha. Se trata de un modelo derivado por destilacion de `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`, con dos cabezas lineales de salida anadidas sobre el encoder MiniLM-L12.

El modelo resuelve un problema de latencia en robotica conversacional: la seleccion del gesto debe ocurrir en menos de 100 ms sobre el hardware del robot (una Raspberry Pi CM4) para que el movimiento arranque junto con el audio de la frase, sin esperar al LLM. Con 117,6 millones de parametros y un fichero ONNX cuantizado en int8 de 118 MB, el modelo alcanza una mediana de 62 ms para turnos escuchados y 97 ms para frases dichas, ejecutandose en un solo hilo de CPU.

Es relevante ahora por su enfoque practico: demuestra como un encoder pequeno y destilado puede cubrir una tarea de clasificacion emocional multilingue en el borde (edge), sin GPU y sin anadir latencia perceptible a una conversacion hablada. La distincion entre cabecera `say` y `react` refleja una decision de diseno interesante: el gesto adecuado depende de quien habla, no solo del contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder MiniLM-L12 multilingue con dos capas lineales de salida (`say` y `react`) |
| Parametros totales | 117.653.760 (118M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens (se conservan los ultimos 64 de un turno largo) |
| Tipos de cuantizacion | int8 (fichero `model_qint8.onnx`, 118 MB); pesos originales en safetensors |
| Idiomas soportados | Entrenado en 15 idiomas (en, es, fr, de, it, pt, nl, pl, ru, tr, ar, hi, zh, ja, ko); probado en mas de 20 |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8) y safetensors |

## Arquitectura y entrenamiento

El modelo parte del encoder transformer `paraphrase-multilingual-MiniLM-L12-v2` (12 capas, 118M parametros) y anade dos cabeceras lineales independientes sobre el embedding de la frase: una para predecir el gesto de lo que el robot dice (`say`, 22 gestos posibles mas "none") y otra para lo que escucha (`react`, 15 gestos mas "none"). El pipeline es: tokenizacion con el tokenizer del modelo base, recorte a los ultimos 64 tokens (de modo que el robot reacciona a como termino la persona), mean-pooling de los embeddings de token, normalizacion L2 y proyeccion lineal con escala 10.0 sobre el embedding normalizado.

El entrenamiento se realizo por destilacion a partir del modelo base, segun indican los tags del repositorio y el dataset `HuggingFaceM4/reachy-gestures-data`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO (no procede en una tarea de clasificacion). La innovacion tecnica destacable es la separacion de cabeceras por rol conversacional y la optimizacion para inferencia en CPU de un solo hilo sobre Raspberry Pi CM4, con un umbral de probabilidad configurable que permite ajustar la expresividad del robot.

## Capacidades

- Clasificacion de frases en una de 22 categorias de gesto para el habla del robot (`say`) o una de 15 para lo escuchado (`react`), mas la opcion "none".
- Deteccion implicita de emocion y tono a partir del texto: exito, tristeza, gratitud, sorpresa, incertidumbre, miedo, irritacion, risa, bienvenida, entre otras.
- Multilingue: entrenado en 15 idiomas y evaluado en mas de 20, con ejemplos reales en espanol, aleman, chino, frances e ingles.
- Inferencia de baja latencia en CPU (62-97 ms de mediana en Raspberry Pi CM4, un hilo).
- Umbral de probabilidad configurable para modular la frecuencia con la que el robot gesticula.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio; es exclusivamente un clasificador de texto.
- No dispone de modo thinking ni de generacion de texto.

## Casos de uso

- Robot social conversacional: integrado en el bucle de dialogo de Reachy Mini, clasifica cada frase del robot y cada turno del usuario para disparar el gesto adecuado en sincronia con el audio, sin esperar al LLM.
- Atencion al cliente con avatares fisicos: en un robot de recepcion, el modelo selecciona gestos de bienvenida o empatia segun lo que dice el visitante, manteniendo la conversacion fluida gracias a su latencia inferior a 100 ms.
- Investigacion en interaccion humano-robot (HRI): permite estudiar como la expresividad no verbal afecta a la percepcion del usuario ajustando el umbral de gesto, sin reentrenar el modelo.
- Prototipado rapido en robotica de bajo coste: al ejecutarse en CPU de un solo hilo y ocupar 118 MB en int8, cabe en dispositivos embebidos como Raspberry Pi CM4 sin GPU.
- Sistemas multilingues de recepcion: un robot que atiende en varios idiomas puede reutilizar el mismo modelo para detectar gratitud, sorpresa o tristeza en frases en espanol, aleman, chino o frances.
- Moderacion de tono en asistentes embodied: el modelo puede filtrar o suavizar respuestas detectando turnos del usuario con carga emocional negativa (por ejemplo, "mi perro murio ayer") y activando un gesto compasivo.
- Educacion y terapia asistida: en sesiones guiadas por un robot, el modelo aporta retroalimentacion no verbal inmediata ante el exito o la frustracion del usuario.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.), ya que la tarea es de clasificacion de gestos y no de generacion. Los unicos datos de rendimiento disponibles son de latencia:

| Metrica | Valor |
|---|---|
| Latencia mediana, turnos escuchados (CM4, un hilo) | 62 ms |
| Latencia mediana, frases dichas (CM4, un hilo) | 97 ms |
| Parametros | 118M |
| Tamano del fichero ONNX int8 | 118 MB |
| Gestos de salida (`say`) | 22 + "none" |
| Gestos de salida (`react`) | 15 + "none" |

No se han publicado resultados de benchmarks de clasificacion (precision, F1 por clase o por idioma) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el fichero int8 de 118 MB se ejecuta en CPU.
- GPU recomendadas: no aplica; el modelo esta disenado para CPU. Cualquier GPU moderna (RTX 4090, A100, H100) lo ejecutaria con latencia despreciable, pero no es el objetivo.
- Cabe en GPU de consumo: si, y tambien en dispositivos embebidos sin GPU (Raspberry Pi CM4).
- Opciones de despliegue: ONNX Runtime con `CPUExecutionProvider` (documentado en la model card); compatible con text-embeddings-inference y endpoints compatibles segun los tags del repositorio.
- Latencia y throughput estimados: 62 ms (turnos escuchados) y 97 ms (frases dichas) de mediana en Raspberry Pi CM4 con un solo hilo; el throughput en hardware de servidor no se detalla en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Reachy gesture student MiniLM | 118M | 64 tokens | Clasificacion de gestos (say/react) | Apache 2.0 | Hugging Face, ONNX int8 |
| sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 | 118M | 128 tokens (tipico) | Embeddings de frase multilingues | Apache 2.0 | Hugging Face |
| Clasificadores de emocion basados en BERT multilingue | variable (110M-180M) | 128-512 tokens | Clasificacion de emocion | variable | Hugging Face |

La comparativa directa con alternativas especificas de seleccion de gestos para robotica no esta disponible en la informacion proporcionada. Frente a su modelo base, la diferencia clave es la adicion de cabeceras de clasificacion y la optimizacion para inferencia en el borde.

## Limitaciones y advertencias

- Es un clasificador cerrado de gestos, no un modelo generativo: no produce texto ni razonamiento, y su utilidad esta acotada al catalogo de gestos de Reachy Mini.
- Ventana de contexto muy corta (64 tokens); frases largas se recortan a los ultimos 64 tokens, lo que puede perder informacion relevante del inicio del turno.
- Riesgo de clasificacion erronea en frases ambiguas, ironicas o con carga emocional mixta; el umbral de probabilidad debe calibrarse por caso de uso.
- Los datos de evaluacion por idioma y por clase no se detallan; el rendimiento en los 15 idiomas de entrenamiento puede variar y no hay garantias para idiomas no vistos.
- Sesgos conocidos: no se documentan en la informacion disponible; al derivar de un encoder multilingue, puede heredar sesgos culturales en la interpretacion de emociones.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y del dataset de destilacion antes de un despliegue en produccion.
- Depende de la integracion con el runtime de gestos de Reachy Mini; fuera de ese ecosistema, las etiquetas de salida requieren un mapeo manual.
- No apto para diagnostico emocional ni para decisiones de alto riesgo basadas en el estado afectivo del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HuggingFaceM4/reachy-gesture-student-minilm-e15-t4-full-q8b
- Repositorio de gestos referenciado en la model card: https://huggingface.co/HuggingFaceM4/reachy-gestures
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceM4/reachy-gestures-data
