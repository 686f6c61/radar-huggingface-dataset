# laion/Humaneness-Singing-Voice-0.1-Alpha

## Resumen

Humaneness Singing Voice 0.1 Alpha es un modelo de pesos abiertos para la generacion de voz cantada solista sin acompanamiento, desarrollado por LAION. Su funcion principal es convertir letras y direcciones de interpretacion en audio cantado, con la posibilidad opcional de condicionar la melodia mediante una partitura MIDI aplanada y una referencia de voz corta. Esta orientado a la sintesis vocal cantada, no a la generacion de musica completa ni a la produccion de acompanamiento instrumental.

El modelo emplea la arquitectura MOSS Local Transformer con 4.129.990.144 parametros entrenables y el tokenizador de audio MOSS Audio Tokenizer v2, que utiliza doce codebooks por cada fotograma acustico. Es un ajuste fino completo sobre Humaneness Voice Large 1.7 Singing Experimental, tras tres epocas y 4.776 actualizaciones, y se distribuye como checkpoint estandar de Transformers en tres fragmentos BF16. Soporta canto con letra en ingles, aleman, neerlandes, frances y espanol, ademas de canto sin palabras sobre silabas.

La relevancia de esta version radica en que es el primer ajuste fino completo publicado de esta rama y en que documenta de forma transparente el estado experimental del condicionamiento MIDI: en una evaluacion pareada pequena, el checkpoint final obtuvo un 7,73 % de acuerdo estricto de tono y tiempo a nivel de fotograma con MIDI frente a un 6,72 % sin MIDI. Se trata, por tanto, de un modelo para experimentacion en generacion y condicionamiento de canto, no de una herramienta de renderizado fiel de partituras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MOSS Local Transformer (tokenizador de audio MOSS Audio Tokenizer v2, 12 codebooks por fotograma) |
| Parametros totales | 4.129.990.144 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | en, de, nl, fr, es, zxx (canto sin palabras) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (tres fragmentos BF16) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura MOSS Local Transformer, un transformer autorregresivo que opera sobre tokens de audio discretos producidos por el tokenizador MOSS Audio Tokenizer v2. Cada fotograma acustico se representa mediante doce codebooks, lo que permite modelar de forma jerarquica la informacion vocal. El checkpoint parte de Humaneness Voice Large 1.7 Singing Experimental, cuyo adaptador de canto de rango 128 ya estaba fusionado en el modelo completo, y este a su vez deriva de Humaneness Voice Large 1.7, que documenta su rama supervisada desde Large 1.3.

El ajuste fino se realizo directamente sobre los parametros del modelo, sin adaptadores separados, durante tres epocas y 4.776 actualizaciones, usando el dataset LAION Synthetic Singing Voice. El modelo resultante se carga de forma autonoma como un checkpoint convencional de Transformers. La innovacion tecnica destacable es el condicionamiento opcional por partitura: el prompt admite una puntuacion MIDI aplanada junto con las letras y las direcciones de interpretacion, lo que permite influir en la melodia aunque, segun el propio autor, el modelo a menudo canta una melodia distinta a la solicitada.

## Capacidades

- Generacion de voz cantada solista sin acompanamiento a partir de letras y direcciones de interpretacion.
- Canto con letra en ingles, aleman, neerlandes, frances y espanol.
- Canto sin palabras sobre silabas (codigo de idioma zxx).
- Condicionamiento opcional por melodia mediante una partitura MIDI aplanada incluida en el prompt.
- Condicionamiento por referencia de voz corta para aproximar el timbre.
- Control de la duracion solicitada de la interpretacion.
- Extraccion de caracteristicas (tag feature-extraction en Hugging Face).
- No dispone de tool calling, function calling ni capacidades de agente; no es un modelo de lenguaje conversacional.

## Casos de uso

- Prototipado de demos musicales: generar una linea vocal solista a partir de una letra y una direccion de interpretacion para validar una idea de cancion antes de contratar un cantante, aprovechando el control de duracion y la referencia de voz.
- Investigacion en sintesis vocal cantada: usar el checkpoint como linea base reproducible para experimentos de condicionamiento melodico, comparando salidas con y sin MIDI sobre el mismo texto y semilla.
- Generacion de maquetas multilingues: producir versiones cantadas de una misma letra en ingles, aleman, neerlandes, frances y espanol para estudiar adaptacion fonetica entre idiomas.
- Creacion de material vocal sin palabras: generar lineas de coro o texturas vocales sobre silabas para bibliotecas de samples y produccion electronica.
- Localizacion de contenido musical: adaptar una melodia existente a otro idioma generando la voz cantada en la lengua destino a partir de la letra traducida.
- Experimentacion con control melodico: alimentar el modelo con una partitura MIDI nueva y varias letras para analizar hasta que punto respeta el contorno melodico solicitado, dado el caracter experimental de esta funcion.
- Docencia y divulgacion: demostrar en talleres las capacidades y los limites actuales de los modelos generativos de voz cantada con pesos abiertos y licencia permisiva.

## Benchmarks y rendimiento

El unico dato de evaluacion publicado en la informacion disponible es la metrica de acuerdo estricto de tono y tiempo a nivel de fotograma en una evaluacion pareada pequena:

| Condicion | Acuerdo estricto de tono y tiempo (frame-level) |
|---|---|
| Con MIDI | 7,73 % |
| Sin MIDI | 6,72 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no son aplicables a un modelo de sintesis de audio.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,3 GB solo para los pesos, mas el espacio de activaciones y del tokenizador de audio; en la practica se recomienda disponer de 12-16 GB de VRAM.
- El repositorio ocupa 8,3 GB, repartidos en tres fragmentos safetensors en BF16.
- GPU recomendadas: A100 o H100 para lotes grandes y baja latencia; RTX 4090 (24 GB) para inferencia comoda en BF16.
- Cabe en GPU de consumo con 16 GB o mas en BF16; en tarjetas de 8-12 GB sera necesario recurrir a cuantizacion, aunque el autor no publica variantes cuantizadas ni documenta su compatibilidad.
- Opciones de despliegue: al ser un checkpoint estandar de Transformers con codigo personalizado (custom_code), la via documentada es la libreria transformers; no se confirma soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. A continuacion se comparan unicamente los datos objetivos conocidos de este modelo frente a sus predecesores de la misma familia:

| Modelo | Parametros | Contexto | Condicionamiento MIDI | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Humaneness Singing Voice 0.1 Alpha | 4,13 B | no disponible | Si (experimental) | cc-by-4.0 | Pesos abiertos en Hugging Face |
| Humaneness Voice Large 1.7 Singing Experimental | no disponible | no disponible | no disponible | no disponible | Pesos abiertos en Hugging Face |
| Humaneness Voice Large 1.7 | no disponible | no disponible | no disponible | no disponible | Pesos abiertos en Hugging Face |
| Humaneness Voice Large 1.6 Alpha | no disponible | no disponible | no disponible | no disponible | Pesos abiertos en Hugging Face |

## Limitaciones y advertencias

- El condicionamiento MIDI es experimental: el modelo a menudo canta una melodia distinta a la partitura proporcionada, con un acuerdo estricto de tono y tiempo de solo el 7,73 % con MIDI en la evaluacion pareada.
- No debe usarse como renderizador fiel de una partitura concreta; el autor recomienda escuchar cada salida antes de emplearla.
- Modelo en fase alpha (version 0.1), con solo 74 descargas y 0 likes en el momento de la consulta, lo que implica escasa validacion por parte de la comunidad.
- El entrenamiento se realizo sobre un dataset sintetico (LAION Synthetic Singing Voice), lo que puede introducir artefactos propios de la voz sintetica y sesgos de timbre o estilo.
- No se documentan sesgos conocidos especificos ni tasas de alucinacion; en audio generativo el riesgo equivalente es la produccion de voces o pronunciaciones no solicitadas.
- Limitado a canto solista sin acompanamiento; no genera instrumentacion ni mezcla.
- Cobertura linguistica limitada a cinco idiomas mas el canto sin palabras; no se garantiza calidad fuera de ellos.
- La licencia cc-by-4.0 permite uso comercial con atribucion, pero no se documentan restricciones adicionales sobre el dataset sintetico de entrenamiento ni sobre el uso de voces de referencia.
- No se publican requisitos de contexto, opciones de cuantizacion ni soporte en motores de inferencia de alto rendimiento, lo que complica el despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laion/Humaneness-Singing-Voice-0.1-Alpha
- Modelo base (Singing Experimental): https://huggingface.co/laion/Humaneness-Voice-Large-1.7-Singing-Experimental/tree/2f0f0f10c95467e0228ccae87f94b582d66c3ab3
- Modelo de voz subyacente (Voice Large 1.7): https://huggingface.co/laion/Humaneness-Voice-Large-1.7/tree/80973b899d203ecce852298e71ed7a3ecf11ac8d
- Version anterior de la familia (Voice Large 1.6 Alpha): https://huggingface.co/laion/Humaneness-Voice-Large-1.6-Alpha
- Dataset de entrenamiento: https://huggingface.co/datasets/laion/synthetic-singing-voice
- Documentacion de evaluacion MIDI: docs/MIDI_EVALUATION.md (dentro del repositorio del modelo)
- Archivo de audio de evaluacion: evaluation/validation-audio-and-notes.tar (dentro del repositorio del modelo)
