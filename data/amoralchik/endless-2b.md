# Amoralchik/endless-2b

## Resumen

Endless 2B es un modelo de generacion de texto de 1.881.825.088 parametros (aproximadamente 1,88 mil millones) afinado mediante LoRA sobre Qwen/Qwen3.5-2B y publicado por el autor Amoralchik. Su proposito concreto es la correccion de erratas y errores gramaticales y la reescritura de mensajes en un estilo determinado, en ingles, ucraniano y ruso. El modelo esta pensado para la aplicacion Endless Write, que lo ejecuta localmente con llama.cpp de modo que el texto del usuario no sale de su ordenador.

La relevancia del modelo es acotada pero clara: es un afinado especializado, no un modelo generalista, que compite en tareas de edicion de texto con modelos mas grandes como Qwen3.5 4B segun las propias mediciones del autor. Se distribuye en formato GGUF cuantizado (Q4_K_M de 1,3 GB y Q8_0 de 2,0 GB), lo que permite ejecutarlo en equipos de consumo sin GPU dedicada de gran tamano.

La longitud de contexto no se indica en la informacion disponible. La licencia es Apache 2.0 y el modelo base declara soporte de conversacion y compatibilidad con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen/Qwen3.5-2B, afinada con LoRA y fusionada (merged) |
| Parametros totales | 1.881.825.088 (aproximadamente 1,88 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (formato GGUF) |
| Idiomas soportados | en, uk, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de aproximadamente 2 mil millones de parametros, y se obtiene mediante un ajuste LoRA que posteriormente se fusiona con los pesos base y se convierte a GGUF. No se documentan innovaciones arquitectonicas propias: el trabajo se concentra en el proceso de fine-tuning y en el formato de instrucciones de la tarea.

El conjunto de entrenamiento combina datos reales y sinteticos. Los datos reales proceden de Tatoeba (licencia CC BY 2.0 FR), UA-GEC de Grammarly (CC BY 4.0, textos ucranianos corregidos por personas) y CoEdIT de Grammarly (Apache 2.0). La parte sintetica la componen 11.632 ejemplos de errores gramaticales y 8.350 reescrituras generadas por Mistral 5 Flash (mistralai/mistral-5-flash) a traves de OpenRouter; el autor advierte explicitamente de que esta fraccion no esta escrita por personas. No se empleo ningun texto introducido por usuarios de Endless Write. Los scripts de entrenamiento estan publicados en el repositorio endless-write/training.

Para la tarea de correccion, el modelo se entreno con un mensaje de sistema especifico (instrucciones detalladas de correccion minima) y el texto del usuario delimitado entre etiquetas `text`. El autor recomienda desactivar el modo de razonamiento (con `--reasoning-budget 0` o `"chat_template_kwargs": {"enable_thinking": false}`) y usar temperatura 0. La tarea de reescritura se guia con las instrucciones de estilo del archivo ai.blood del repositorio.

## Capacidades

- Correccion de erratas, formas verbales, tiempos verbales, articulos, preposiciones, concordancia, palabras ausentes, ortografia y mayusculas en ingles, ucraniano y ruso.
- Consigna de modificacion minima: conserva estilo informal, jerga, nombres, enlaces, emojis y saltos de linea, y repite el texto sin cambios cuando no hay errores.
- Reescritura de mensajes segun estilos predefinidos en ai.blood o instrucciones propias del usuario.
- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Soporte de plantilla de chat con opcion de activar o desactivar el modo de pensamiento (etiquetas think).
- No se documenta tool calling, function calling ni razonamiento multi-paso como capacidades verificadas.
- No se documenta vision ni audio.

## Casos de uso

- Extension o aplicacion de escritorio con asistente de escritura local: el modelo se ejecuta con llama.cpp en el ordenador del usuario, por lo que el texto no se envia a servicios externos; es adecuado porque el tamano Q4_K_M (1,3 GB) cabe en portatiles sin GPU dedicada.
- Correccion de mensajes de chat en tiempo real: con temperatura 0 y modo de pensamiento desactivado, el modelo aplica cambios minimos en mensajes escritos rapidamente en ingles, ucraniano o ruso, manteniendo el tono informal del autor.
- Normalizacion de textos ucranianos y rusos con errores reales: el entrenamiento incluye textos corregidos por personas de UA-GEC, lo que lo hace util para corregir materiales de usuarios en esas lenguas sin alterar el contenido.
- Reescritura de comunicaciones con tono controlado: permite transformar un borrador en un estilo formal, informal o propio mediante instrucciones de estilo, util en correos, mensajes de soporte o publicaciones.
- Preprocesado de textos de entrada en pipelines de procesamiento linguistico: puede situarse antes de un corrector ortografico, un clasificador o un traductor para reducir errores de entrada, siempre con revision humana.
- Prototipado de correctores en aplicaciones de terceros: al ser Apache 2.0 y estar en GGUF, cualquier desarrollador puede integrarlo con la libreria llama.cpp o wrappers compatibles sin coste de licencia.
- Verificacion de calidad de textos generados o transcritos: como segunda pasada sobre salidas de voz a texto o de OCR para corregir concordancias y mayusculas antes de publicar el resultado.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre mensajes de prueba no vistos durante el entrenamiento, con llama.cpp b10964. La comparacion se realiza con Qwen3.5 4B, no con el modelo base 2B.

| Metrica | Qwen3.5 4B | Endless 2B |
|---|---|---|
| Mensajes de chat escritos a mano corregidos completamente | 64 de 75 | 69 de 75 |
| Gramatica corregida completamente | 46 de 59 | 46 de 59 |
| Prueba mayor corregida completamente | 175 de 352 | 205 de 352 |
| Texto correcto dejado intacto (prueba mayor) | 76 de 100 | 96 de 100 |

El propio autor advierte de que los errores tipograficos de la prueba mayor se generaron del mismo modo que los del entrenamiento, lo que favorece a este modelo. En las pruebas de reescritura, evaluadas a ciegas sobre 35 mensajes, el rendimiento global es similar al de Qwen3.5 4B, mejor en los estilos habituales y peor con instrucciones propias poco usuales. No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM o memoria estimada para inferencia: aproximadamente 1,3 a 1,5 GB con Q4_K_M y unos 2,0 a 2,2 GB con Q8_0, incluida una reserva minima para el contexto.
- GPU recomendadas: el modelo cabe holgadamente en cualquier GPU con al menos 2 a 4 GB de VRAM (RTX 3060 6 GB, RTX 4060, GTX 1660, entre otras); en GPUs menores tambien es viable en modo CPU. No requiere A100 ni H100.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna; tambien funciona en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp es la opcion documentada y la que respalda la aplicacion Endless Write; otros runners compatibles con GGUF (Ollama, LM Studio) son tecnicamente viables aunque no se mencionan de forma expresa en la informacion disponible.
- Latencia y throughput: no disponibles. El autor solo indica que Q8_0 es "un poco mas lento" que Q4_K_M por acercarse mas al modelo original.

## Comparativa con modelos similares

| Criterio | Endless 2B | Qwen3.5 4B | Qwen/Qwen3.5-2B (base) |
|---|---|---|---|
| Parametros | 1,88 mil millones | Aproximadamente 4 mil millones (segun el nombre) | No disponible en la informacion |
| Longitud de contexto | No disponible | No disponible | No disponible |
| Correccion completa (chat, 75 casos) | 69 de 75 | 64 de 75 | No evaluado en la ficha |
| Texto correcto intacto (100 casos) | 96 de 100 | 76 de 100 | No evaluado en la ficha |
| Licencia | Apache 2.0 | No disponible | No disponible |
| Disponibilidad | 0 descargas y 0 likes en el Hub en el momento de la consulta | Disponible en el Hub | Disponible en el Hub |
| Formato | GGUF (Q4_K_M y Q8_0) | No disponible | No disponible |

No se han localizado otros modelos comparables de correccion gramatical multilingue del mismo tamano en la informacion proporcionada. Los resultados de la tabla proceden exclusivamente de la model card del autor y, por tanto, deben interpretarse como mediciones de parte interesada.

## Limitaciones y advertencias

- El modelo aun misses errores gramaticales: el autor reporta 13 fallos de 59 en la prueba de gramatica.
- Puede alterar el significado del texto en casos extremos; el ejemplo citado es la transformacion de "she can to help you" en "she can't help you". Conviene revisar la salida antes de enviarla.
- La prueba mayor de correccion se genero con el mismo procedimiento que los datos de entrenamiento, lo que infla la ventaja frente a Qwen3.5 4B.
- Una parte relevante de los datos de entrenamiento es sintetica (generada por Mistral 5 Flash a traves de OpenRouter), lo que puede introducir sesgos y artefactos propios de ese modelo.
- Solo se soportan tres idiomas (ingles, ucraniano y ruso); no hay garantia de funcionamiento con otros.
- La longitud de contexto no esta documentada, por lo que no se puede recomendar para textos de gran extension.
- La reescritura con instrucciones propias poco habituales es peor que la de Qwen3.5 4B.
- No se ha documentado soporte de tool calling, agentes ni multimodalidad.
- El modelo se recomienda solo con temperatura 0 y con el modo de pensamiento desactivado; otros ajustes no han sido validados por el autor.
- Aunque la licencia es Apache 2.0 y el modelo base es abierto, el modelo tiene 0 descargas y 0 likes en el Hub, por lo que no existe evidencia de uso en produccion por terceros.
- Los datasets de entrenamiento de Tatoeba y UA-GEC imponen atribucion (CC BY 2.0 FR y CC BY 4.0); revisar las obligaciones de atribucion si se redistribuye el modelo o la aplicacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Amoralchik/endless-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio Endless Write: https://github.com/Amoralchik/endless-write
- Scripts de entrenamiento: https://github.com/Amoralchik/endless-write/tree/main/training
- Estilos de reescritura (ai.blood): https://github.com/Amoralchik/endless-write/blob/main/blood/app/ai.blood
- Tatoeba: https://tatoeba.org
- UA-GEC: https://github.com/grammarly/ua-gec
- CoEdIT (dataset): https://huggingface.co/datasets/grammarly/coedit
