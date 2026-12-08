# bbnb-news/native-voices

## Resumen

Native voices es un conjunto de modelos de síntesis de voz (text-to-speech) derivados de Indic Tiny TTS de Sulabh Katiyar, publicados por el usuario bbnb-news para dar soporte de lectura de noticias en tres idiomas del subcontinente indio: odia (or), assamés (as) y panyabí (pa). El paquete incluye una voz femenina y una masculina por idioma y se distribuye como pesos ONNX cuantizados en int8, pensados para ejecutarse en el navegador mediante onnxruntime-web. El modelo base se entrenó sobre el corpus AI4Bharat Rasa y conserva la licencia CC-BY-4.0.

La relevancia del proyecto es doble: por un lado, amplía la cobertura de TTS para lenguas de bajos recursos con pocos modelos abiertos disponibles; por otro, demuestra un flujo de despliegue en el cliente (web) sin dependencia de servidores de inferencia, algo útil para medios digitales que quieren ofrecer lectura por voz sin coste de GPU por petición. El repositorio no incluye pesos en formato safetensors ni GGUF, solo ONNX, y no publica métricas de calidad.

La información disponible es escasa: el repositorio ocupa 0,0 GB, no tiene descargas ni likes, y la model card se limita a describir la estructura de ficheros y el origen de los pesos. No se detallan parámetros, arquitectura interna ni datos de entrenamiento más allá de la referencia al corpus Rasa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TTS en dos etapas: codificador de texto + decodificador de flujo (flow decoder) + vocoder Vocos, según la model card |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 weight-only (DequantizeLinear + operaciones en float) |
| Idiomas soportados | odia (or), assamés (as), panyabí (pa) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (enc.onnx, dec.onnx, voc.onnx) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de TTS neuronal en dos fases: un codificador de texto que transforma la secuencia de tokens en representaciones latentes, un decodificador de flujo que genera el mel-espectrograma (o representación acústica equivalente) y un vocoder Vocos compartido por los tres idiomas que convierte esa representación en audio. Los pesos se han convertido a ONNX con cuantización int8 weight-only, de modo que las capas lineales almacenan pesos de 8 bits pero las operaciones se ejecutan en float tras una capa DequantizeLinear; esto permite que el grafo corra en onnxruntime-web sin kernels de cuantización específicos.

El entrenamiento original corresponde a Indic Tiny TTS de Sulabh Katiyar, entrenado sobre el corpus AI4Bharat Rasa. No se especifican en la información proporcionada el número de tokens, la composición exacta del dataset, ni si hubo ajuste por RLHF o DPO. La tokenización de texto se realiza con el frontend Python propio del modelo base, por lo que el pipeline de inferencia debe replicar ese preprocesado antes de alimentar el ONNX.

## Capacidades

- Síntesis de voz en odia, assamés y panyabí, con voces femenina y masculina por idioma.
- Generación de audio a partir de texto con un vocoder Vocos compartido.
- Inferencia en navegador mediante onnxruntime-web gracias a la cuantización int8 weight-only.
- Ejecución local sin servidor de inferencia, adecuada para aplicaciones web estáticas.
- No soporta tool calling ni function calling (es un modelo TTS).
- No soporta razonamiento multi-paso ni agentes.
- No incluye capacidades de visión, audio de entrada ni modo thinking.

## Casos de uso

- Lectura de noticias en medios digitales: el modelo convierte titulares y cuerpos de noticia en audio en el propio navegador del lector, sin enviar el texto a un servidor, lo que reduce latencia y coste por petición.
- Accesibilidad web: integrar el TTS en un lector de artículos para usuarios con discapacidad visual que hablen odia, assamés o panyabí, aprovechando que los pesos ONNX caben en un despliegue estático.
- Aplicaciones de aprendizaje de idiomas: generar pronunciaciones de ejemplo en las tres lenguas para ejercicios de vocabulario, con dos voces por idioma para practicar variación de género.
- Asistentes de voz offline: empaquetar el modelo en una PWA o extensión de navegador que funcione sin conexión una vez descargados los ficheros ONNX.
- Locución de contenidos breves: anuncios, avisos o resúmenes de menos de un minuto donde la latencia de arranque del modelo en el cliente es aceptable.
- Prototipado de interfaces de voz: usar el modelo como base para experimentar con TTS en lenguas indias sin depender de APIs comerciales, dado que la licencia CC-BY-4.0 permite uso comercial con atribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo "tiny" y estar cuantizado en int8, se espera que quepa en memoria de CPU y en GPUs de gama baja, pero no hay cifras publicadas.
- GPU recomendadas: no disponible; el destino principal es onnxruntime-web, es decir, CPU del navegador.
- Cabe en GPU de consumo: probablemente sí por el tamaño reducido y la cuantización int8, pero no se confirma en la información.
- Opciones de despliegue: onnxruntime-web (navegador), onnxruntime (Python/CPU/GPU), y cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idiomas | Formato | Licencia | Contexto | Rendimiento |
|---|---|---|---|---|---|
| bbnb-news/native-voices | or, as, pa | ONNX int8 | CC-BY-4.0 | no disponible | no disponible |
| sulabhkatiyar/indic-tiny-tts-odia | or | no disponible en la información | CC-BY-4.0 | no disponible | no disponible |
| sulabhkatiyar/indic-tiny-tts-assamese | as | no disponible en la información | CC-BY-4.0 | no disponible | no disponible |
| sulabhkatiyar/indic-tiny-tts-punjabi | pa | no disponible en la información | CC-BY-4.0 | no disponible | no disponible |

La comparativa se limita a los modelos de origen, ya que no se dispone de datos de otras alternativas TTS para estas lenguas en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado métricas de calidad (MOS, WER, similitud de hablante), por lo que la calidad perceptual es desconocida.
- El repositorio no contiene los ficheros de configuración ni el frontend Python; hay que obtenerlos de los repositorios de origen para replicar la tokenización.
- La cuantización int8 weight-only puede degradar la calidad del audio frente a los pesos originales en float.
- Solo cubre tres idiomas y dos voces por idioma; no hay variedad de acentos ni estilos.
- Riesgo de alucinación acústica: como todo TTS neuronal, puede producir artefactos o pronunciaciones incorrectas en palabras fuera de dominio.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero exige citar al autor original y mantener la licencia en obras derivadas.
- El modelo está pensado para ejecución en navegador; el rendimiento en servidor no está documentado.
- No hay garantías de soporte ni mantenimiento: el repositorio tiene cero descargas y cero likes en el momento de la consulta.

## Enlaces

- https://huggingface.co/bbnb-news/native-voices
- https://huggingface.co/sulabhkatiyar/indic-tiny-tts-odia
- https://huggingface.co/sulabhkatiyar/indic-tiny-tts-assamese
- https://huggingface.co/sulabhkatiyar/indic-tiny-tts-punjabi
- https://www.bbnb.news
