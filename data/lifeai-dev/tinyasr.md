# LifeAi-dev/tinyasr

## Resumen

tinyasr es una coleccion de 38 modelos de reconocimiento automatico del habla (ASR) de tipo Zipformer2 / Zapformer transducer cuantizados a int4, publicados por LifeAi-dev bajo el identificador LifeAi-dev/tinyasr en Hugging Face. Cada archivo `.tzf` cubre un idioma o grupo de idiomas (por ejemplo, `en-es-it-pt.tzf` para ingles, espanol, italiano y portugues) y se usa de forma independiente, de modo que el usuario solo descarga el modelo correspondiente a su lengua. El repo completo ocupa 1,7 GB, con archivos individuales de entre 34 y 50 MB aproximadamente.

El modelo resuelve la transcripcion de audio a texto en entornos con recursos limitados: esta disenado para ejecutarse en CPU mediante la libreria tinyasr o la herramienta tinyasr-cli, sin necesidad de GPU. Incluye puntuacion, mayusculas y marcas de tiempo a nivel de palabra, caracteristicas poco habituales en modelos ASR tan pequenos. La entrada de audio es de 16 kHz mono.

La relevancia actual radica en su huella reducida (decenas de MB por idioma), su cobertura de mas de 60 idiomas y su licencia GPL-3.0, que permite uso y modificacion siempre que se respeten las condiciones de copyleft. El modelo se actualizo por ultima vez el 15 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 / Zapformer transducer (int4) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de 16 kHz mono; no se especifica ventana maxima) |
| Tipos de cuantizacion | int4 |
| Idiomas soportados | Mas de 60 idiomas repartidos en 38 archivos (ver model card) |
| Licencia | GPL-3.0 |
| Formato de pesos | `.tzf` (tinyasr 9, sin compresion) |

## Arquitectura y entrenamiento

La arquitectura es un transducer de reconocimiento automatico del habla basado en Zipformer2 / Zapformer, cuantizado a int4. Los modelos se distribuyen en archivos `.tzf` independientes por idioma o grupo de idiomas, con un formato propietario de la libreria tinyasr (version 9, sin compresion). Cada modelo incorpora puntuacion, capitalizacion y marcas de tiempo a nivel de palabra, y el sistema emplea decodificacion beam de tamano 4 para las metricas publicadas.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales mas alla de la cuantizacion int4 y el diseno compacto orientado a ejecucion en CPU. Existe un archivo adicional, `tinylid.bin` (4,4 MB), destinado a identificacion de idioma.

## Capacidades

- Reconocimiento automatico del habla (ASR) en mas de 60 idiomas, con un archivo por idioma o grupo de idiomas.
- Puntuacion automatica y capitalizacion en la salida.
- Marcas de tiempo a nivel de palabra.
- Identificacion de idioma mediante `tinylid.bin`.
- Ejecucion en CPU sin GPU, a traves de la libreria tinyasr o tinyasr-cli.
- Entrada de audio a 16 kHz mono.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de reuniones en tiempo real en portatiles sin GPU: el modelo cabe en decenas de MB y se ejecuta en CPU, por lo que puede integrarse en aplicaciones de escritorio para transcribir conversaciones con marcas de tiempo por palabra.
- Subtitulado automatico de videos: las marcas de tiempo a nivel de palabra facilitan la generacion de subtitulos sincronizados; el modelo de espanol (`en-es-it-pt.tzf`) cubre el caso de contenido en castellano.
- Atencion al cliente por voz en centros de llamadas: la transcripcion con puntuacion y mayusculas permite alimentar sistemas de analitica y busqueda sobre grabaciones sin depender de servicios en la nube.
- Asistentes de voz en dispositivos embebidos: el tamano reducido (34-50 MB) y la ejecucion en CPU lo hacen apto para Raspberry Pi u otros dispositivos con recursos limitados.
- Indexacion y busqueda de archivos de audio: la transcripcion con timestamps permite construir indices buscables sobre grandes volumenes de grabaciones en multiples idiomas.
- Accesibilidad para personas con discapacidad auditiva: generacion de transcripciones en directo de clases, conferencias o conversaciones en el idioma del usuario.
- Deteccion de idioma previa a la transcripcion: usando `tinylid.bin` para seleccionar automaticamente el archivo `.tzf` adecuado en aplicaciones multilingues.

## Benchmarks y rendimiento

La model card publica tasas de error (WER/CER en porcentaje, menor es mejor) sobre FLEURS y Common Voice 17, con beam 4 sobre grabaciones completas. Se muestran los idiomas mas relevantes para el publico hispanohablante y algunos de referencia:

| Archivo | Idioma | FLEURS (WER/CER) | Common Voice 17 (WER/CER) |
|---|---|---|---|
| `en-es-it-pt.tzf` | Espanol | 5,7 / 2,0 | 8,9 / 3,3 |
| `en-es-it-pt.tzf` | Portugues | 6,5 / 2,2 | 9,1 / 3,5 |
| `en-es-it-pt.tzf` | Italiano | 4,9 / 1,3 | 7,5 / 2,3 |
| `en-ru-uk.tzf` | Ingles | 7,8 / 3,4 | 13,5 / 6,6 |
| `fr-de.tzf` | Frances | 8,8 / 3,0 | 13,6 / 5,0 |
| `fr-de.tzf` | Aleman | 7,7 / 2,1 | 9,4 / 2,9 |
| `ar.tzf` | Arabe | 5,0 / 2,0 | 6,2 / 1,8 |
| `zh.tzf` | Chino | no disponible | no disponible |
| `ja.tzf` | Japones (CER) | 7,7 | 15,1 |

No se han publicado resultados de benchmarks comparativos frente a otros modelos en la informacion disponible; los datos anteriores son las metricas propias del autor sobre FLEURS y Common Voice 17.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en GPU; el modelo esta disenado para ejecutarse en CPU.
- GPU recomendadas: no aplica; no se requiere GPU.
- Cabe en cualquier equipo consumer: el archivo individual pesa entre 34 y 50 MB, por lo que es apto para portatiles, Raspberry Pi y dispositivos embebidos.
- Opciones de despliegue: libreria tinyasr (https://github.com/dkaraush/tinyasr) y tinyasr-cli (https://github.com/start-life/tinyasr-cli). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| tinyasr (este) | no disponible (int4, 34-50 MB por archivo) | no disponible | GPL-3.0 | Hugging Face, 38 archivos por idioma | Ejecucion en CPU, mas de 60 idiomas |
| Whisper (OpenAI) | 39M a 1,55B | 30 s de audio | MIT | Hugging Face | Modelo unico multilingue, requiere GPU para versiones grandes |
| wav2vec 2.0 (Meta) | 95M a 317M | no disponible | MIT / CC-BY-NC | Hugging Face | Enfocado en representaciones, requiere fine-tuning por idioma |
| Zipformer (k2-fsa / icefall) | variable | no disponible | Apache 2.0 | GitHub / Hugging Face | Base arquitectonica de tinyasr; entrenamiento y despliegue mas complejos |

No se dispone de comparativas de rendimiento directas entre tinyasr y estos modelos en la informacion proporcionada; la tabla recoge solo caracteristicas estructurales.

## Limitaciones y advertencias

- Licencia GPL-3.0: cualquier uso comercial o distribucion debe respetar las obligaciones de copyleft, lo que puede ser restrictivo para productos propietarios.
- No se han publicado datos sobre sesgos del modelo ni sobre su comportamiento en dominios especificos (medico, legal, ruido de fondo).
- Riesgo de alucinacion inherente a los modelos ASR: en audio con ruido o acentos no representados puede generar transcripciones incorrectas.
- La longitud maxima de audio no esta documentada; se desconoce si existe un limite de ventana.
- No se especifican los idiomas exactos cubiertos por cada archivo multilingue en todos los casos; la model card lista los grupos pero algunos idiomas aparecen sin metricas publicadas (por ejemplo, Sinhala).
- El formato `.tzf` es propietario de la libreria tinyasr; no es compatible con herramientas estandar como Whisper.cpp o transformers sin conversion.
- El modelo se ejecuta en CPU, por lo que el throughput puede ser limitado en hardware modesto; no se publican cifras de latencia.
- La fecha de creacion y actualizacion (diciembre de 2026) indica un proyecto muy reciente con pocas descargas y validacion externa limitada.

## Enlaces

- Hugging Face: https://huggingface.co/LifeAi-dev/tinyasr
- Libreria tinyasr: https://github.com/dkaraush/tinyasr
- tinyasr-cli: https://github.com/start-life/tinyasr-cli
