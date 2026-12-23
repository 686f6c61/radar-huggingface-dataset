# manrongjun/cohere-transcribe-2-nano-int8

## Resumen

`manrongjun/cohere-transcribe-2-nano-int8` es una exportacion comunitaria a ONNX Runtime en cuantizacion INT8 del modelo de reconocimiento automatico del habla `CohereLabs/cohere-transcribe-2.0-nano`. Lo publica el usuario `manrongjun` y anade al grafo de reconocimiento original una cabeza de alineamiento (Cohere V2) que expone logits CTC y de frontera junto a los tensores de cross-attention, lo que permite obtener marcas temporales a nivel de palabra cuando se empareja con un decodificador y un postprocesador compatibles.

El modelo resuelve la transcripcion de voz a texto multilingue en 14 idiomas (ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh) con entrada de audio mono a 16 kHz, y esta pensado para despliegue en entornos con `sherpa-onnx` y ONNX Runtime, donde el formato INT8 reduce el peso del repositorio a 1,0 GB. Su relevancia actual radica en que facilita la integracion de transcripcion con timestamps en aplicaciones locales o en el borde, sin depender de infraestructura de GPU ni de APIs externas, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de reconocimiento del habla de Cohere; el export incluye encoder con logits CTC y de frontera, y decoder con cross-attention) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafo INT8 para ONNX Runtime / sherpa-onnx) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base `CohereLabs/cohere-transcribe-2.0-nano` en la informacion proporcionada: no consta el tipo exacto de encoder/decoder, el numero de parametros ni los datos de entrenamiento. Lo que si documenta la model card es que el export comunitario conserva el grafo de reconocimiento INT8 del export de `sherpa-onnx` y modifica el encoder para anadir la cabeza de alineamiento Cohere V2, que expone logits CTC y de frontera ademas de los tensores de cross-attention. El decoder y el vocabulario (`tokens.txt`) mantienen los bytes del upstream.

El repositorio incluye `cohere-encoder.timed.int8.onnx` (encoder con salidas de alineamiento), `cohere-decoder.int8.onnx` y `tokens.txt`, ademas de `SOURCE.json` con revisiones de origen, ajustes de exportacion, tamanos y checksums SHA-256. No se documentan en la informacion disponible datos sobre tokens de entrenamiento, composicion del dataset ni tecnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla (ASR) sobre audio mono a 16 kHz.
- Transcripcion multilingue en 14 idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino.
- Generacion de marcas temporales a nivel de palabra mediante la cabeza de alineamiento Cohere V2, con decodificador y postprocesador compatibles.
- La integracion Moonix habilita timestamps por palabra para chino (`zh`) e ingles (`en`) seleccionados explicitamente; otros idiomas y la seleccion automatica de idioma pueden devolver solo texto sin tiempos.
- No consta soporte de tool calling, agentes, vision ni audio generativo: el pipeline es exclusivamente `automatic-speech-recognition`.

## Casos de uso

- Transcripcion de reuniones y llamadas: el modelo convierte audio mono a 16 kHz en texto en 14 idiomas y, con la cabeza de alineamiento, permite indexar fragmentos por marca temporal para busquedas y resumenes posteriores.
- Subtitulado y sincronizacion de video: los timestamps por palabra en chino e ingles permiten generar subtitulos alineados con la locucion; conviene validar los intervalos devueltos antes de usarlos en reproduccion.
- Atencion al cliente con analitica de voz: transcripcion local de grabaciones para clasificacion de incidencias y extraccion de palabras clave, sin enviar audio a servicios externos.
- Despliegue en el borde con `sherpa-onnx`: al ser un export ONNX INT8 de 1,0 GB, puede ejecutarse en dispositivos con recursos limitados para dictado o asistentes de voz offline.
- Generacion de actas y notas en entornos multilingues: el soporte de 14 idiomas cubre equipos con mezcla de espanol, ingles, frances, aleman, portugues, chino o japones en una misma organizacion.
- Investigacion en ASR: el encoder expone logits CTC, de frontera y tensores de cross-attention, lo que facilita experimentos de alineamiento forzado y evaluacion de marcas temporales.
- Pipelines de accesibilidad: transcripcion en tiempo casi real de contenido audiovisual para personas con discapacidad auditiva, usando el formato INT8 para reducir requisitos de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el repositorio ocupa 1,0 GB en INT8, por lo que la inferencia en CPU es viable y en GPU el consumo de memoria sera del orden de 1-2 GB, aunque no se documenta una cifra oficial.
- GPU recomendadas: no disponible; al ser un export ONNX Runtime, puede ejecutarse en CPU y en GPU compatibles con ONNX Runtime, pero no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- GPU de consumo: no se documenta compatibilidad ni rendimiento en tarjetas consumer; el formato INT8 sugiere que cabe en GPUs de gama media, pero es una inferencia no confirmada.
- Opciones de despliegue: `sherpa-onnx` y ONNX Runtime (libreria declarada en el repositorio); no consta soporte de vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `manrongjun/cohere-transcribe-2-nano-int8` | no disponible | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face (export comunitario, 0 descargas) |
| `CohereLabs/cohere-transcribe-2.0-nano` | no disponible | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (modelo base oficial) |
| `csukuangfj/sherpa-onnx-cohere-transcribe-2.0-nano-int8` | no disponible | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (export sherpa-onnx INT8) |

La comparativa se limita a las variantes del mismo modelo base citadas en la model card; no se dispone de datos de rendimiento ni de especificaciones de parametros para comparar con alternativas de otros autores.

## Limitaciones y advertencias

- Los timestamps por palabra solo estan habilitados en la integracion Moonix para chino (`zh`) e ingles (`en`) seleccionados explicitamente; otros idiomas y la seleccion automatica de idioma pueden devolver texto sin tiempos.
- Es necesario un decodificador y un postprocesador de alineamiento compatibles para obtener marcas temporales; el export por si solo no las genera.
- Conviene revisar los intervalos devueltos antes de usarlos para reproduccion o atribucion de hablante, segun advierte la propia model card.
- Requiere audio mono a 16 kHz; otras frecuencias o canales pueden degradar la transcripcion si no se remuestrean.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion proporcionada.
- Es un export comunitario con 0 descargas y 0 likes en el momento de la consulta; no consta validacion oficial de CohereLabs sobre esta variante.
- La licencia Apache 2.0 permite uso comercial, pero deben conservarse los ficheros de atribucion (`ATTRIBUTION.md`, `LICENSE`) y la informacion de origen (`SOURCE.json`).
- No hay datos de benchmarks ni de latencia que permitan garantizar un rendimiento concreto en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/manrongjun/cohere-transcribe-2-nano-int8
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Export sherpa-onnx INT8: https://huggingface.co/csukuangfj/sherpa-onnx-cohere-transcribe-2.0-nano-int8
- Commit del exportador de alineamiento Cohere V2: https://github.com/becristia/sherpa-onnx/commit/9afac5ce3fcfc471bd2574fa22385e177c95dce5
