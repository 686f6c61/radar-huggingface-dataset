# neidermnff/Qwen3.5-0.8B-Codigo-Python-GGUF

## Resumen

Qwen3.5-0.8B-Codigo-Python-GGUF es un modelo de generacion de texto de 752 millones de parametros, derivado de Qwen3.5-0.8B mediante un ajuste LoRA especifico para escribir funciones pequenas de Python a partir de instrucciones en espanol o ingles. Lo publica el usuario neidermnff en Hugging Face como un unico archivo GGUF de 639 MB, con el adaptador ya integrado en los pesos, pensado para ejecutarse en local con llama.cpp.

El modelo parte del checkpoint combinado de amkkk/Qwen3.5-0.8B-finetuned-lora-uncensored, al que se anadio un ajuste adicional entrenado sobre 371 ejemplos de MBPP y 20 ejercicios propios en espanol. La perdida por token de respuesta en validacion bajo de 0,6036 a 0,4977, y los aciertos completos en una muestra de 64 ejercicios de MBPP pasaron de 18/64 a 23/64. La mejora es modesta y parcial, segun reconoce el propio autor.

Su relevancia practica es acotada pero clara: es un modelo de menos de 1.000 millones de parametros, con licencia Apache 2.0, que cabe en cualquier equipo y sirve para generar fragmentos cortos de codigo Python en un contexto de desarrollo local, sin GPU dedicada ni conexion a servicios externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (familia Qwen3.5) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento descarto secuencias de mas de 320 tokens) |
| Tipos de cuantizacion | GGUF Q4_K_M con 75 matrices reclasificadas a Q8_0 (mezcla de precisiones) |
| Idiomas soportados | espanol, ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico de 639 MB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3.5 con 752 millones de parametros. Se ajusto con la implementacion nativa de Transformers, sin cargar los scripts personalizados del repositorio base. El entrenamiento se hizo en Google Colab sobre una Tesla T4 con LoRA de rango 16, alfa 32, dropout 0,05, 5.111.808 parametros entrenables aplicados en las ultimas 12 capas de texto, optimizador AdamW con tasa maxima de 0,00008 y tres epocas, de las cuales la segunda dio la mejor perdida de validacion.

Los datos de entrenamiento fueron 371 ejemplos de Mostly Basic Python Problems (MBPP, Austin et al., CC BY 4.0) y 20 ejercicios propios en espanol. El codigo se normalizo con el AST de Python, se anadieron firmas a las instrucciones y se descartaron duplicados y secuencias de mas de 320 tokens. La perdida se calculo unicamente sobre la respuesta. Para la version portatil se integraron los cambios LoRA en 75 matrices del GGUF Q4_K_M de amkkk: esas matrices se descomprimieron, se sumo la actualizacion en FP32 a partir del adaptador exportado en FP16 y se guardaron en Q8_0, mientras los otros 245 tensores conservan sus datos originales. La cabecera mantiene la categoria Q4_K_M de origen.

## Capacidades

- Generacion de funciones pequenas de Python a partir de instrucciones en espanol o ingles.
- Respeto del nombre de funcion solicitado, con mejora medida tras el ajuste (de 18/64 a 23/64 en MBPP con nombre correcto y 3 de 3 pruebas).
- Generacion de listas por comprension, sumas de positivos y transformaciones sencillas de listas.
- Conversacion de un solo turno orientada a codigo; la plantilla de chat incluida permite el formato conversacional.
- Soporte de las etiquetas think de la familia Qwen3.5, aunque el autor recomienda desactivar el razonamiento para reproducir el estilo de entrenamiento.
- Sin vision, sin audio, sin tool calling documentado, sin soporte de agentes multi-paso.

## Casos de uso

- Generacion de utilidades Python en local: el modelo produce funciones cortas como `cuadrados(xs)` o sumas de positivos con decodificacion voraz y temperatura 0, suficiente para tareas repetitivas de scripting en un portatil sin GPU.
- Autocompletado en editores y notebooks: al caber en 639 MB y ejecutarse en CPU con llama.cpp, puede integrarse como asistente offline en entornos sin conexion o con requisitos de privacidad.
- Material didactico de programacion en espanol: el ajuste incluye 20 ejercicios propios en castellano y responde a instrucciones en ese idioma, util para generar ejemplos de funciones basicas en cursos introductorios.
- Pruebas de pipelines de generacion de codigo: sirve como modelo de referencia de bajo coste para validar plantillas de chat, parametros de decodificacion y comprobadores automaticos antes de pasar a modelos mayores.
- Prototipado de evaluadores de codigo: el repositorio incluye `evaluacion.json` con resultados por ejercicio, lo que permite reproducir el comprobador y usarlo como banco de pruebas de metricas de ejecucion.
- Filtrado y generacion de datos sinteticos de funciones Python: con temperatura 0 y hasta 72-128 tokens por respuesta, puede producir pares instruccion-codigo de forma masiva en CPU para tareas de destilacion o aumento de datos.

## Benchmarks y rendimiento

Datos publicados por el autor, comparando el checkpoint en FP16 con y sin el adaptador de la epoca 2, antes de integrarlo en el GGUF. Generacion voraz, una respuesta y hasta 128 tokens por ejercicio, sin bloques Markdown.

| Medida | Sin el ajuste de Python | Con el ajuste |
|---|---:|---:|
| Perdida por token de respuesta en 88 ejemplos de validacion | 0,6036 | 0,4977 |
| MBPP, nombre correcto y 3 de 3 pruebas | 18/64 | 23/64 |
| MBPP, 3 de 3 sin exigir el nombre | 19/64 | 23/64 |
| MBPP, casos individuales sin exigir el nombre | 63/192 | 74/192 |
| Espanol, nombre correcto y 4 de 4 pruebas | 2/16 | 5/16 |
| Espanol, 4 de 4 sin exigir el nombre | 6/16 | 6/16 |
| Espanol, casos individuales sin exigir el nombre | 37/64 | 35/64 |

La muestra de MBPP procede de la particion de prueba: 64 ejercicios elegidos al azar con semilla 23 tras filtrar por una sola funcion, un argumento, ausencia de importaciones, solucion de hasta 110 tokens y tres comparaciones con valores literales compatibles con JSON. Es una muestra restringida y no equivale a la puntuacion oficial de MBPP. En la prueba en espanol (16 ejercicios propios) mejoro el cumplimiento del nombre pedido, pero los aciertos individuales bajaron de 37 a 35 sobre 64.

Prueba separada del GGUF final con llama.cpp b13646 en CPU, temperatura 0 y hasta 72 tokens: genero correctamente una lista de cuadrados y una suma de positivos; al quitar cadenas vacias ordeno la salida aunque se pidio mantener el orden. En una comparacion local con las mismas 16 instrucciones en espanol, el GGUF publicado paso los cuatro casos con el nombre solicitado en 4 ejercicios frente a 2 del GGUF original, pero los casos individuales sin exigir nombre bajaron de 31 a 25 sobre 64. No se ha evaluado el GGUF en la muestra de MBPP, en otros lenguajes, en proyectos grandes ni en vision.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,7-1 GB con el archivo Q4_K_M/Q8_0 de 639 MB; el modelo cabe en CPU con unos 1-2 GB de RAM.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas (GTX 1650, RTX 3060, RTX 4090); tambien funciona en Tesla T4, A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU consumer: si, en practicamente todas las GPU actuales y tambien en Raspberry Pi y equipos sin GPU.
- Opciones de despliegue: llama.cpp (probado con b13646), Ollama y cualquier runtime compatible con GGUF; el modelo esta marcado como endpoints_compatible en el Hub.
- Latencia y throughput estimados: no disponible como cifra publicada; el autor solo reporta ejecucion en CPU con llama.cpp b13646 y generacion voraz de hasta 72 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Codigo-Python-GGUF | 752 M | no disponible | Python, es/en | Apache 2.0 | GGUF en HF |
| Qwen3.5-0.8B (base) | ~0,8 B | no disponible | proposito general | Apache 2.0 | HF |
| amkkk/Qwen3.5-0.8B-finetuned-lora-uncensored | ~0,8 B | no disponible | ajuste sin censura | no disponible | HF |
| Qwen2.5-Coder-0.5B | 0,5 B | 32.768 tokens | codigo multilingue | Apache 2.0 | HF, GGUF |

Frente a Qwen2.5-Coder-0.5B, el modelo de neidermnff tiene mas parametros (752 M frente a 500 M) pero un contexto efectivo mucho menor y un entrenamiento limitado a 371+20 ejemplos, por lo que su cobertura de lenguajes y su robustez en proyectos reales son inferiores. Frente al Qwen3.5-0.8B base y al checkpoint de amkkk, la ventaja medida es la perdida de validacion (0,4977 frente a 0,6036) y el cumplimiento del nombre de funcion en MBPP (23/64 frente a 18/64).

## Limitaciones y advertencias

- El ajuste es parcial: en la prueba en espanol los aciertos individuales bajaron de 37 a 35 sobre 64, y se observaron errores en funciones que pasaron los cuatro casos (por ejemplo, para el segundo mayor distinto de [1, 2, 3, 4] devolvio 2 en vez de 3).
- El modelo procede de un checkpoint marcado como "uncensored" y puede conservar conductas inseguras del modelo de origen; el autor recomienda no ejecutar sus respuestas con permisos elevados ni acceso a secretos.
- Riesgo de alucinacion en APIs, librerias y firmas no vistas durante el entrenamiento: el dataset se filtro para excluir importaciones.
- Contexto efectivo corto: el entrenamiento descarto secuencias de mas de 320 tokens, por lo que no es adecuado para archivos largos ni conversaciones multi-turno extensas.
- La cuantizacion puede cambiar las respuestas; la cabecera del GGUF mantiene la categoria Q4_K_M aunque 75 matrices estan en Q8_0.
- No se ha evaluado en MBPP completo, en otros lenguajes distintos de Python, en proyectos grandes ni en vision.
- Uso comercial permitido por la licencia Apache 2.0, pero sin garantias de calidad para produccion; el propio autor pide revisar y probar el codigo generado.
- Cero descargas y cero likes en el momento de la consulta: no hay validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neidermnff/Qwen3.5-0.8B-Codigo-Python-GGUF
- Modelo base combinado: https://huggingface.co/amkkk/Qwen3.5-0.8B-finetuned-lora-uncensored
- GGUF Q4_K_M de origen: https://huggingface.co/amkkk/Qwen3.5-0.8B-quantized_uncensored_finetuned
- Modelo Qwen3.5-0.8B original: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
- Licencia CC BY 4.0 del dataset: https://creativecommons.org/licenses/by/4.0/
- Archivos de evaluacion del autor: `evaluacion.json`, `metricas.json`, `Comparacion-GGUF.md` y `LICENSE` en el repositorio del modelo
