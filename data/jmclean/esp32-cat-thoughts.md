# jmclean/esp32-cat-thoughts

## Resumen

ESP32 Cat Thoughts es un modelo de generacion de texto de 6,2 millones de parametros (2,5 millones en el nucleo) disenado para ejecutarse en un microcontrolador ESP32-S3, concretamente en una placa M5Stack CoreS3. Lo desarrolla jmclean y su proposito es generar ocurrencias breves de un gato a partir de una frase que describe una situacion domestica y una etiqueta con el tipo de gato (superior, kitten, anxious, drama u old). Es un ejemplo extremo de despliegue en el borde: inferencia generativa completa en un dispositivo con recursos muy limitados.

La relevancia del modelo es metodologica: demuestra que un transformer pequeno cuantizado a int4 puede correr en un microcontrolador a unas 14 tokens por segundo. La arquitectura emplea embeddings por capa para reducir el coste de memoria, con 6 capas, anchura 128 y una ventana de contexto de 256 tokens. Se entreno primero sobre TinyStories en ingles y despues se ajusto con unos 48.000 pares generados por Claude, y todo el ajuste fino se completo en unos 9 minutos en un MacBook con Apple M3.

El modelo se publica bajo licencia MIT, con pesos en formato binario propio de la libreria esp32-ai y un tokenizador BPE de nivel de bytes de 4.096 tokens. No incluye benchmarks publicados ni datos de rendimiento mas alla del throughput en placa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 6 capas con embeddings por capa, anchura 128 |
| Parametros totales | 6,2 millones (2,5 millones en el nucleo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | pesos a 4 bits (int4) para el dispositivo |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | binario propio de esp32-ai (`model.bin`), tokenizador en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es un transformer de 6 capas con anchura 128 y embeddings por capa, una tecnica que almacena representaciones a distintas profundidades para reducir el coste de memoria durante la inferencia en dispositivos limitados. El nucleo concentra 2,5 millones de los 6,2 millones de parametros totales. El contexto maximo es de 256 tokens y el tokenizador es un BPE de nivel de bytes con 4.096 tokens, entrenado sobre TinyStories.

El entrenamiento tuvo dos fases: primero preentrenamiento sobre TinyStories en ingles (el mismo origen usado para esp32-clippy) y despues ajuste fino sobre aproximadamente 48.000 pares (frase del dueno, pensamiento del gato, etiqueta de tipo de gato) generados con Claude. El ajuste fino se ejecuto durante 3.000 pasos, los ultimos 300 con cuantizacion consciente (quantisation-aware), en unos 9 minutos en un MacBook con Apple M3. La perdida en el conjunto de validacion fue de 2,14.

## Capacidades

- Generacion de texto corto en ingles, con una unica respuesta por prompt que termina en salto de linea.
- Condicionamiento por estilo de gato mediante la etiqueta: `superior`, `kitten`, `anxious`, `drama` y `old`.
- Formato de prompt especifico: linea descriptiva seguida de `Cat (<tipo>):`.
- Inferencia en microcontrolador ESP32-S3 con los pesos int4 de 3,2 MB.
- Muestreo configurado por el autor con temperatura 0,4, top-k de 40 y penalizaciones suaves por repeticion.
- No dispone de soporte de tool calling, agentes, vision, audio ni modo de razonamiento. Solo ingles.

## Casos de uso

- Juguete de escritorio con pantalla: el modelo responde en la placa M5Stack CoreS3 a frases sobre lo que esta haciendo el dueno, con un estilo de gato seleccionable; encaja porque el modelo cabe en 3,2 MB de pesos int4 y genera a 14 tokens por segundo.
- Demostracion educativa de inferencia generativa en microcontroladores: permite mostrar en clase o taller como se ejecuta un transformer cuantizado en un dispositivo sin GPU ni sistema operativo completo.
- Pruebas de concepto de cuantizacion int4 y embeddings por capa: util como banco de pruebas para validar tecnicas de compresion sobre modelos propios antes de escalar.
- Prueba en navegador mediante el Space de demostracion: permite evaluar la calidad de las respuestas antes de grabar la placa o sin disponer de hardware.
- Prototipado de interfaces conversacionales simples con vocabulario acotado: sirve para validar UX de un asistente breve con prompt de dos lineas y respuesta de una sola frase.
- Base para fine-tuning similar en otros dominios domesticos: la receta de ~48.000 pares etiquetados y 3.000 pasos en un portatil Apple M3 es replicable para generar respuestas de personaje en un contexto de casa.
- Generacion de contenido tematico para ficcion o redes sobre gatos, usando las cinco etiquetas de personalidad como control de tono.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la perdida de validacion (2,14) y el throughput en placa de aproximadamente 14 tokens por segundo.

## Requisitos de hardware

- ESP32-S3 (probado en M5Stack CoreS3) con pesos int4 de 3,2 MB; es el hardware objetivo del modelo.
- La inferencia se ejecuta con la libreria `esp32-ai`, no con runtimes habituales de servidor; no hay sufijos GGUF ni integracion conocida con vLLM, llama.cpp, Ollama o TGI.
- No requiere GPU; no se documenta despliegue en tarjetas graficas.
- Rendimiento en placa: unas 14 tokens por segundo, con muestreo a temperatura 0,4 y top-k 40.
- No hay datos de latencia por token ni de uso de memoria en tiempo de ejecucion mas alla del tamano de los pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jmclean/esp32-cat-thoughts | 6,2 M (2,5 M en el nucleo) | 256 tokens | ESP32-S3 | MIT | Hugging Face, demo en Space, codigo en GitHub |
| jmclean/esp32-clippy | no disponible | no disponible | ESP32-S3 | no disponible | Hugging Face |
| TinyStories (base de entrenamiento) | no disponible | no disponible | general | no disponible | no disponible en la informacion |

La comparativa se limita a la familia esp32-ai de jmclean; no hay datos suficientes sobre los modelos de referencia para completar la comparacion.

## Limitaciones y advertencias

- Solo responde en ingles y solo en el ambito de eventos domesticos; frases fuera de ese dominio producen respuestas mas raras, segun el propio autor.
- Las respuestas son de entretenimiento y en ocasiones no tienen sentido.
- Ventana de contexto muy corta (256 tokens) y salida de una sola frase por prompt.
- El formato de pesos es propio de esp32-ai, por lo que no es portable a runtimes estandar sin conversion.
- El ajuste fino se realizo con datos generados por Claude, con el sesgo estilistico que eso implica.
- No se han publicado evaluaciones de sesgo, seguridad ni alucinacion.
- Licencia MIT: permite uso comercial, pero no hay garantias de soporte ni de mantenimiento del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jmclean/esp32-cat-thoughts
- Demo en navegador (Space): https://huggingface.co/spaces/jmclean/esp32-cat-thoughts-demo
- Codigo para la placa: https://github.com/justinmclean/esp32-cat-thoughts
- Libreria esp32-ai: https://github.com/justinmclean/esp32-ai
- Modelo base esp32-clippy: https://huggingface.co/jmclean/esp32-clippy
