# jefersonlop3s/kentron-cohere-transcribe-2.0-nano-onnx

## Resumen

Kentron Cohere Transcribe 2.0 Nano ONNX int8 es un paquete no oficial de inferencia para el modelo de reconocimiento automatico del habla CohereLabs/cohere-transcribe-2.0-nano, publicado por el usuario jefersonlop3s. Reempaqueta los pesos oficiales de Cohere Labs en grafos ONNX Runtime cuantizados a int8, de modo que la inferencia se puede ejecutar sin Python ni PyTorch: los ficheros son grafos ONNX planos con ficheros externos de datos (.onnx_data).

El modelo base tiene 450 millones de parametros y arquitectura encoder-decoder: un encoder FastConformer de 24 capas y un decoder Transformer de 4 capas con atencion GQA. El paquete anade, ademas, una cabeza de alineamiento (53,8 MB, fp32) que produce marcas de tiempo de palabra (CTC a 80 ms) y de frontera de palabra (10 ms) a partir de los estados timestamp_hidden (capa 8) y boundary_hidden (capa 18) del encoder.

Es relevante porque reduce el consumo de memoria a unos 695 MB de pesos int8, con audio a 16 kHz mono troceado en ventanas de hasta 35 s en puntos silenciosos, y soporta 14 idiomas con seleccion explicita o automatica de idioma. El publicador no registra descargas ni likes en el momento de la consulta, y se trata de una conversion no respaldada por Cohere Labs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder: encoder FastConformer de 24 capas y decoder Transformer de 4 capas con GQA y KV cache creciente |
| Parametros totales | 450 millones (modelo base); ~695 MB de pesos int8 en el paquete ONNX |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en tokens; audio en ventanas de hasta 35 s a 16 kHz mono con solapamiento configurable (overlap_chunk_second) |
| Tipos de cuantizacion | int8 (encoder y decoder, per-channel en el decoder); fp32 en la cabeza de alineamiento |
| Idiomas soportados | 14: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (mas modo auto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX con datos externos (.onnx + .onnx_data); tokenizer.json y configuraciones del procesador oficiales |
| Libreria | onnxruntime |
| Entrada de audio | 16 kHz mono, ventanas de hasta 35 s |
| Marcas de tiempo | Palabra (CTC, 80 ms) y frontera de palabra (10 ms) mediante alignment_head.onnx |
| Tamano del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

El encoder es un FastConformer de 24 capas (498,2 MB en int8) con mascara de relleno input_lengths y dos salidas auxiliares, timestamp_hidden en la capa 8 y boundary_hidden en la capa 18, que alimentan la cabeza de alineamiento. El decoder es un Transformer de 4 capas con atencion GQA y KV cache creciente (143,2 MB en int8, cuantizacion per-channel), y la decodificacion es voraz (greedy) usando el prompt del procesador oficial, con seleccion de idioma entre los 14 soportados, modo auto, y modos verbatim o clean.

La cabeza de alineamiento (53,8 MB, fp32) es independiente de los dos grafos anteriores y calcula las marcas de tiempo de palabra y de frontera. El audio se procesa a 16 kHz mono y se divide en segmentos de hasta 35 s en puntos de silencio, siguiendo los parametros max_audio_clip_s y overlap_chunk_second del modelo oficial.

No se dispone de informacion sobre el corpus de entrenamiento del modelo base (numero de tokens, composicion) ni sobre procesos de ajuste como RLHF o DPO. El paquete ONNX es obra de jefersonlop3s sobre los pesos oficiales de Cohere Labs (revision d99838e261282b5198596c33d7a106ca66230ff0), con el decoder tomado de Masterx/cohere-transcribe-2.0-nano-ONNX (revision 631c0c4e359270fa367d66941638e028265efdc4). Se incluyen SHA256SUMS y provenance.json con los hashes y el detalle de exportacion.

## Capacidades

- Transcripcion automatica del habla a texto en 14 idiomas (ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh) con seleccion manual o deteccion automatica de idioma.
- Modos de salida verbatim y clean, segun la configuracion del procesador oficial.
- Marcas de tiempo a nivel de palabra (8 ms CTC de resolucion de 80 ms) y fronteras de palabra (10 ms) mediante la cabeza de alineamiento.
- Segmentacion en ventanas de hasta 35 s con solapamiento configurable para audios largos.
- Inferencia sin Python ni PyTorch, solo con ONNX Runtime y los ficheros .onnx + .onnx_data.
- No se mencionan tool calling, generacion de codigo, vision ni capacidades de agente, por lo que no se puede confirmar su soporte.
- No se indica capacidad multimodal ni de audio-video mas alla del reconocimiento del habla.

## Casos de uso

- Transcripcion masiva en servidores sin Python: al ser grafos ONNX con 695 MB de pesos int8, se puede desplegar en contenedores minimalistas con el runtime de ONNX, reduciendo dependencias y espacio de imagen.
- Subtitulado local: las dos cabezas de alineamiento producen tiempos de palabra y de frontera, adecuados para generar subtitulos sincronizados sin un modelo de alineamiento adicional.
- Actas de reunion multipartito: la segmentacion en ventanas de hasta 35 s en puntos silenciosos permite procesar grabaciones largas con memoria acotada.
- Filtrado de audio en streaming grabado: el decoder con KV cache creciente y decodificacion voraz facilita la transcripcion incremental por segmentos.
- Aplicaciones de escritorio o kioscos fuera de linea: sin dependencias de Python, el modelo encaja en flujos locales tipo Kentron Music Hub con audio a 16 kHz mono.
- Asistentes de voz multilingues: los 14 idiomas y el modo auto permiten cambiar de idioma sin reiniciar el modelo, util en entornos con usuarios de distintos idiomas.
- Investigacion reproducible en ONNX: los grafos exportados y los hashes SHA256SUMS facilitan comparar quantizaciones int8 frente a los pesos oficiales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia int8: aproximadamente 695 MB de pesos, mas el KV cache y los buffers del runtime; la huella real depende de la longitud de la ventana (hasta 35 s) y del lote.
- GPU recomendadas: no hay recomendacion oficial; por tamano, cualquier GPU con al menos 1-2 GB de memoria libre deberia poder ejecutar los grafos, incluidas RTX 3060, RTX 4090, A100 o H100.
- Consumer GPU: cabe en practicamente cualquier GPU moderna por su tamano int8; no se confirma en CPU porque no hay datos de latencia.
- Motores de despliegue: ONNX Runtime es el requisito del paquete (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponible.
- Audio de entrada: 16 kHz mono, ventanas de hasta 35 s con solapamiento configurable.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Formato y libreria | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jefersonlop3s/kentron-cohere-transcribe-2.0-nano-onnx | 450 M (base) | Audio 16 kHz mono, ventanas <= 35 s | ONNX con datos externos, onnxruntime | Apache-2.0 | Hub de Hugging Face, 0 descargas y 0 likes |
| CohereLabs/cohere-transcribe-2.0-nano | 450 M | Audio 16 kHz mono, ventanas <= 35 s | Pesos originales (formato no confirmado en esta ficha) | Apache-2.0 | Repositorio oficial de Cohere Labs |
| Masterx/cohere-transcribe-2.0-nano-ONNX | No disponible | No disponible | ONNX | Apache-2.0 | Fuente del decoder int8 incluido en este paquete |

No hay datos de benchmarks ni de comparativas directas con otros sistemas de transcripcion (gigantes, pequeños o de otro tipo) en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion no oficial: no esta respaldada por Cohere Labs. Para pleno soporte conviene usar CohereLabs/cohere-transcribe-2.0-nano.
- Licencia Apache-2.0 heredada; el NOTICE.md debe mantenerse para cumplir con la atribucion a Cohere Labs, Masterx y la implementacion de Transformers. Verificar que la copia de LICENSE y NOTICE.md cumple las obligaciones de redistribucion.
- Repositorio recien creado (26 de diciembre de 2026) con 0 descargas y 0 likes; no hay evidencia de uso en produccion ni de pruebas de precisión.
- No hay benchmarks publicados que validen el impacto de la cuantizacion int8 frente al modelo oficial.
- Las marcas de tiempo dependen de estados internos del encoder y del comportamiento de una cabeza CTC; en idiomas o acentos no representados en entrenamiento su precision puede degradarse.
- No se detalla el corpus de entrenamiento ni el trato de sesgos, ruido de fondo o hablantes superpuestos.
- El audio debe venir a 16 kHz mono; 8 kHz o menos puede limitar la deteccion CTC.
- El decoder procede de otro repositorio (Masterx), no del export directo del publicador; conviene revisar provenance.json y SHA256SUMS antes de congelar el despliegue.
- No se confirma soporte de streaming real ni tool calling; la decodificacion descrita es voraz por segmentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jefersonlop3s/kentron-cohere-transcribe-2.0-nano-onnx
- Modelo base oficial: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Fuente del decoder ONNX: https://huggingface.co/Masterx/cohere-transcribe-2.0-nano-ONNX
- Proyecto Kentron Music Hub: https://github.com/jefersonlop3s/kentron-music
