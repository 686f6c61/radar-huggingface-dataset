# jiangzhuo9357/cohere-transcribe-2.0-tstt-q4

## Resumen

cohere-transcribe-2.0-tstt-q4 es una conversión cuantizada a 4 bits del modelo Cohere Transcribe 2.0 de CohereLabs, un sistema de reconocimiento automatico del habla (ASR) de 2.100 millones de parametros publicado bajo licencia Apache-2.0. La conversion la ha realizado el usuario jiangzhuo9357 y empaqueta el modelo en un unico fichero de 1,2 GB con el formato `.tstt`, propio de la herramienta tstt de spelabs.ai, pensado para inferencia en dispositivo (on-device).

El objetivo de esta variante es reducir el peso del modelo original para que pueda ejecutarse en entornos con recursos limitados, como navegadores o dispositivos de borde, manteniendo la cobertura de 14 idiomas del modelo base (entre ellos el castellano). El repositorio incluye unicamente los pesos cuantizados y un manifiesto con sumas de verificacion; no incluye tokenizador, codigo de inferencia ni los cabezales de marcas de tiempo y alineacion.

Se trata de un artefacto derivado no oficial, sin vinculo con Cohere, con cero descargas y cero valoraciones en el momento de redactar esta ficha, por lo que debe tratarse como material experimental y no como una distribucion respaldada por el autor original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de reconocimiento del habla; arquitectura no detallada en la informacion) |
| Parametros totales | 2.1B (modelo base) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits en grupos de 32 con escala float16; embeddings y proyeccion de salida en 8 bits con escala por fila; resto de tensores en float32 |
| Idiomas soportados | en, de, fr, it, es, pt, el, nl, pl, ar, vi, zh, ja, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | `.tstt` (49 partes de 24 MiB; 1.212.215.676 bytes concatenados) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Cohere Transcribe 2.0: no se especifica si es un transformer encoder-decoder, un modelo tipo CTC o una arquitectura hibrida, ni se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de ajuste con RLHF o DPO. Lo unico confirmado es que se trata de un modelo de 2.100 millones de parametros orientado a transcripcion de voz a texto y que cubre 14 idiomas.

La innovacion tecnica de esta variante concreta es el esquema de cuantizacion aplicado por el conversor `convert_cohere.py` de tstt con `--quant q4 --group 32`: las matrices grandes se almacenan en 4 bits con una escala float16 por cada grupo de 32 elementos, mientras que el embedding de tokens y la proyeccion de salida (tensores ligados) se mantienen en 8 bits con escala por fila y el resto de tensores en float32. Los cabezales de marcas de tiempo y alineacion se han eliminado, lo que limita el uso a transcripcion sin marcas temporales. El fichero se distribuye troceado en 49 partes con un manifiesto JSON que incluye tamano y SHA-256 de cada parte para permitir descargas verificables por fragmentos.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en 14 idiomas: ingles, aleman, frances, italiano, espanol, portugues, griego, neerlandes, polaco, arabe, vietnamita, chino, japones y coreano.
- Inferencia en dispositivo gracias al formato `.tstt` y a la cuantizacion a 4 bits, que reduce el peso a aproximadamente 1,2 GB.
- Descarga fragmentada y verificable: el manifiesto permite validar cada parte con SHA-256 antes de concatenar.
- No incluye cabezales de marcas de tiempo ni de alineacion, por lo que no genera timestamps por palabra o segmento.
- No se documentan en la informacion disponible capacidades de traduccion, diarizacion de hablantes, tool calling ni modos de razonamiento.

## Casos de uso

- Transcripcion de reuniones y notas de voz en local: el modelo puede convertir audio a texto en castellano y otros 13 idiomas sin enviar datos a un servidor, gracias al formato on-device de 1,2 GB.
- Subtitulado de contenido audiovisual sin marcas temporales: util para generar el texto de subtitulos cuando los tiempos se obtienen de otra herramienta, ya que esta variante prescinde de los cabezales de alineacion.
- Aplicaciones web de dictado en el navegador: el troceado en 49 partes con manifiesto SHA-256 permite descargar y cachear el modelo por fragmentos en el cliente.
- Asistentes de voz embebidos en dispositivos de borde con memoria limitada: la cuantizacion a 4 bits reduce el peso frente al modelo original de 2.1B en precision completa.
- Procesamiento por lotes de grabaciones multilingues en infraestructura propia: la cobertura de 14 idiomas permite un unico pipeline para audios en ingles, aleman, frances, espanol, arabe, chino, japones, etc.
- Prototipado e investigacion en ASR: sirve como punto de partida para comparar la precision de la cuantizacion q4 frente al modelo base Cohere Transcribe 2.0.
- Transcripcion de reuniones internacionales con participantes en varios idiomas: la ventana de idiomas cubre la mayoria de lenguas europeas y varias asiaticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la del modelo original para datos de precision e idiomas, pero no incluye metricas propias de la version cuantizada (por ejemplo, tasa de error de palabras por idioma).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB solo para los pesos en 4 bits; hay que anadir el coste de activaciones y buffers del runtime tstt, no cuantificado en la informacion disponible.
- GPU recomendadas: no disponible. Al ser un modelo de 2.1B en 4 bits, es plausible que quepa en GPUs de consumo con 4-8 GB de VRAM, pero no hay datos oficiales que lo confirmen.
- Cabe en GPU de consumo: probablemente si, dado el tamano del fichero, aunque no se documenta ningun requisito minimo verificado.
- Opciones de despliegue: el formato `.tstt` requiere la herramienta tstt de spelabs.ai; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-tstt-q4 | 2.1B (4 bits) | no disponible | 14 | Apache-2.0 | `.tstt` |
| CohereLabs/cohere-transcribe-2.0 | 2.1B | no disponible | 14 | Apache-2.0 | no disponible (pesos originales) |
| Whisper large-v3 (referencia de categoria) | 1.55B | 30 s de audio por ventana | ~99 | MIT | safetensors, GGUF, etc. |

La comparacion con Whisper large-v3 se ofrece solo como referencia de categoria; no se dispone de datos de rendimiento del modelo Cohere que permitan una comparacion cuantitativa. La principal diferencia frente al modelo base es el tamano (1,2 GB frente al peso en precision completa) y la perdida de los cabezales de marcas de tiempo.

## Limitaciones y advertencias

- Artefacto no oficial: no esta afiliado ni respaldado por Cohere; el autor de la conversion es un tercero.
- Sin validacion publica: cero descargas y cero valoraciones en el momento de la ficha; no hay evidencia de que la cuantizacion q4 preserve la precision del modelo original.
- Sin cabezales de marcas de tiempo ni alineacion: no sirve para tareas que requieran timestamps.
- Requiere el runtime tstt: el formato `.tstt` no es estandar y no se indica compatibilidad con herramientas habituales de inferencia.
- Riesgo de alucinacion y errores de transcripcion inherentes al modelo base, no documentados para esta variante.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible; al ser un modelo multilingue, es esperable un rendimiento desigual entre idiomas, pero no hay datos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el fichero NOTICE del repositorio lista los cambios aplicados y debe conservarse.
- Integridad del fichero: es imprescindible verificar el SHA-256 del manifiesto tras concatenar las 49 partes antes de usar el modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jiangzhuo9357/cohere-transcribe-2.0-tstt-q4
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Herramienta tstt: https://tstt.spelabs.ai
