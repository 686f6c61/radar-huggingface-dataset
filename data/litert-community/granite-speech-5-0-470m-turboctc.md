# litert-community/granite-speech-5.0-470m-turboctc

## Resumen

`granite-speech-5.0-470m-turboctc` de `litert-community` es la conversion a LiteRT (`.tflite`) del modelo de reconocimiento automatico del habla `ibm-granite/granite-speech-5.0-470m-turboctc` de IBM. Se trata de un conformer CTC de 473 millones de parametros disenado para inferencia en dispositivo (movil y escritorio) sin bucle de decodificador ni cache KV: una unica pasada del encoder convierte caracteristicas de audio en identificadores de token.

La relevancia de esta version radica en su empaquetado para edge: dos ficheros TFLite (int8 dinamico de 518 MB y fp16 de 994 MB) con firmas fijas de 5, 10 y 30 segundos, verificados en un Galaxy S26 con paridad exacta frente al modelo PyTorch en fp32. El modelo solo soporta ingles y se distribuye bajo licencia Apache 2.0.

Al ser una conversion cuantizada del modelo base, su interes principal es el despliegue offline de ASR en CPU sin dependencias de servidor, con latencias de 238,8 ms para ventanas de 30 segundos en un Apple M4 Max (aproximadamente 126 veces tiempo real).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer CTC (encoder unico, sin decodificador autorregresivo) |
| Parametros totales | 473 millones (470M nominales) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas fijas de audio de 5 s (250 frames), 10 s (500 frames) y 30 s (1500 frames) |
| Tipos de cuantizacion | int8 dynamic-range (518 MB) y fp16 (994 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (`.tflite`), libreria `litert` / `ai-edge-litert` |

## Arquitectura y entrenamiento

El modelo es un conformer CTC: un encoder con atencion de bloque local (128 frames, aproximadamente 2,56 s) y convoluciones pointwise, seguido de una cabeza CTC que produce logits sobre un vocabulario de 16.384 tokens. No existe decodificador autoregresivo ni cache KV; la salida `ids` ya contiene el argmax sobre el vocabulario CTC calculado dentro del grafo, y el "decodificador" en el host se reduce al colapso CTC (eliminar repeticiones y tokens en blanco, id 0) y a la decodificacion con el `tokenizer.json` incluido.

La conversion a LiteRT preserva el comportamiento del modelo original de IBM mediante paridad verificada: en 20 clips de LibriSpeech dev-clean (2 a 30 s), las transcripciones int8 y fp16 coinciden exactamente con el modelo PyTorch fp32 (20/20 en ambos casos) y el WER de corpus es identico (4,24% con ventanas fijas; 3,79% sin relleno). No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento, numero de tokens, ni si se empleo RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla en ingles sobre audio de 16 kHz mono float32.
- Transcripcion de ventanas de hasta 5, 10 o 30 segundos mediante firmas fijas (`transcribe_5s`, `transcribe_10s`, `transcribe_30s`).
- Salida dual: `ids` int32 `[1, T]` (argmax CTC ya calculado) y `logits` float32 `[1, T, 16384]`.
- Inferencia determinista en int8 dinamico: los logits son identicos bit a bit entre Apple M4 Max y Galaxy S26 (diferencia absoluta maxima 0,0).
- Ejecucion en CPU con XNNPACK; no requiere GPU dedicada.
- No soporta tool calling, agentes, vision, audio bidireccional ni modo de razonamiento.
- Audio de mas de 30 segundos debe trocearse manualmente por pausas y concatenar las transcripciones.

## Casos de uso

- Transcripcion offline en moviles: integracion en aplicaciones Android o iOS mediante el interprete `ai-edge-litert`, usando la firma de 10 s o 30 s segun la duracion de la nota de voz, sin conexion a red.
- Dictado por voz en escritorio: el fichero int8 de 518 MB con 49,6 ms para 5 s en M4 Max permite dictado casi instantaneo en portatiles sin GPU.
- Notas de reunion y actas: troceado del audio en segmentos de hasta 30 s alineados con pausas, transcripcion en local y post-procesado con un LLM para resumir.
- Subtitulado de grabaciones en ingles: procesado por lotes en CPU con firmas de 30 s y latencia de 238,8 ms por ventana en M4 Max (aproximadamente 126 veces tiempo real).
- Transcripcion en dispositivos embebidos o sin GPU: la ruta CPU/XNNPACK evita el delegado GPU movil, que no compila el grafo (admite `GATHER_ND` de posicion relativa).
- Sistemas de accesibilidad: entrada de voz para personas con movilidad reducida en aplicaciones donde no se puede enviar audio a la nube.
- Verificacion de calidad en pipelines: uso de la salida `logits` para calcular confianza por frame y filtrar segmentos de baja certeza antes de mostrarlos al usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de evaluacion son de paridad de conversion: WER de 4,24% con ventanas fijas y 3,79% sin relleno en 20 clips de LibriSpeech dev-clean, con coincidencia exacta de transcripciones entre int8/fp16 y fp32 (20/20).

Latencia medida por ventana (mediana de 20 ejecuciones en caliente, Apple M4 Max, CPU/XNNPACK, 8 hilos):

| Variante | 5 s | 10 s | 30 s |
|---|---|---|---|
| int8 | 49,6 ms | 88,3 ms | 238,8 ms |
| fp16 | 128,1 ms | 230,9 ms | 605,8 ms |

## Requisitos de hardware

- VRAM/tamano en memoria: 518 MB para int8 dynamic-range, 994 MB para fp16; el repositorio completo ocupa 1,5 GB.
- Inferencia en CPU; el delegado GPU movil no compila el grafo (error `Failed to compile model` medido en Galaxy S26, por la reduccion del gather de posicion relativa a `GATHER_ND`).
- Cabe en cualquier movil moderno: verificado en Galaxy S26 (SM-S942Q) y Apple M4 Max.
- Despliegue mediante `ai-edge-litert` (interprete Python o runtime LiteRT); no se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Throughput aproximado: 126 veces tiempo real en M4 Max con int8 para ventanas de 30 s (238,8 ms por ventana). En dispositivo movil no se aporta cifra numerica, solo que la CPU es mas rapida que el tiempo real con amplio margen.
- Recomendacion del autor: usar int8 en dispositivo; fp16 es unas 3 veces mas lento en CPU porque XNNPACK reempaqueta los pesos fp16 a fp32.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de otros modelos ASR comparables.

## Limitaciones y advertencias

- Solo ingles; no se declara soporte multilingue.
- Ventanas fijas de 5, 10 o 30 segundos: audio mas largo debe trocearse manualmente y concatenarse.
- El relleno con ceros y el recorte a ventana fija alteran los limites de bloque de la atencion local (128 frames): en 20 clips de LibriSpeech, 19 transcribieron igual que el modelo sin relleno y uno cambio una palabra; el WER de corpus sube de 3,79% a 4,24%.
- La salida de `ids` puede tener hasta 16384 clases; el colapso CTC y el filtrado de blancos (id 0) deben implementarse correctamente en el host.
- No se debe usar el delegado GPU movil: el grafo no compila en esa ruta.
- La paridad verificada se basa en un conjunto pequeno (20 clips); no constituye una evaluacion ASR completa. Para calidad de tarea debe consultarse la model card del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de atribucion y aviso de licencia.
- Riesgo de alucinacion no documentado en la informacion disponible; no hay datos sobre sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/granite-speech-5.0-470m-turboctc
- Modelo base: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc
