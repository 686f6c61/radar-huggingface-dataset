# MPGek/parakeet-tdt-0.6b-v2-int8-onnx

## Resumen

Parakeet TDT 0.6B v2 int8 ONNX es una copia fija de los ficheros cuantizados en int8 en formato ONNX del modelo de reconocimiento automatico del habla (ASR) Parakeet TDT 0.6B v2 de NVIDIA. La conversion a ONNX y la cuantizacion original las realizo istupakov, y MPGek publica esta instantanea sin modificar para congelar una version concreta (tag `onnx-asr-v0.13`, revision `adf8a747f5575a5305f17542fba5c695b2adea18`) que utiliza la aplicacion de escritorio PlainMinutes.

El modelo transcribe voz en ingles a texto. Con 0,6 mil millones de parametros y formato ONNX ejecutable en CPU o GPU mediante ONNX Runtime, resulta adecuado para aplicaciones locales y ligeras donde se prioriza el tamano reducido frente a modelos ASR mas grandes. El repositorio ocupa 0,7 GB y contiene solo el encoder, el decoder/joint y el extractor de caracteristicas NeMo en formato ONNX, junto con el vocabulario.

Su relevancia actual radica en que ofrece una version reproducible y con hashes verificados de un export ONNX ya retirado del repositorio fuente, lo que facilita la integracion en pipelines con dependencias fijadas sin depender del estado cambiante del repositorio original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (Token-and-Duration Transducer), exportada a ONNX |
| Parametros totales | aproximadamente 0,6 mil millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (ficheros `encoder-model.int8.onnx` y `decoder_joint-model.int8.onnx`), mas `nemo128.onnx` y `vocab.txt` |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Parakeet TDT 0.6B v2, un sistema de reconocimiento del habla de tipo Token-and-Duration Transducer (TDT), una variante de la familia RNN-T que predice conjuntamente tokens y sus duraciones, lo que acelera la decodificacion frente a transductores clasicos. El export ONNX separa el modelo en un encoder (`encoder-model.int8.onnx`, 652.184.014 bytes) y un decoder/joint (`decoder_joint-model.int8.onnx`, 8.998.286 bytes), ambos cuantizados a int8, mas un preprocesador `nemo128.onnx` y un `vocab.txt` de 9.384 bytes.

No se dispone en la informacion proporcionada de detalles sobre los datos de entrenamiento del modelo original, numero de tokens, composicion del dataset ni si se aplico RLHF o DPO. Esta ficha es una copia byte a byte de los ficheros de istupakov, sin modificaciones, por lo que las especificaciones de entrenamiento coinciden con las del modelo original de NVIDIA.

## Capacidades

- Transcripcion de voz a texto en ingles (automatic speech recognition).
- Ejecucion local mediante ONNX Runtime, con soporte de inferencia en CPU y GPU.
- Formato int8 que reduce el tamano de los pesos a aproximadamente 0,65 GB para el encoder.
- Integracion en aplicaciones de escritorio (caso de uso documentado: PlainMinutes).
- No se documentan capacidades de traduccion, dialogo multiturno, vision, tool calling ni agentes.

## Casos de uso

- Generacion de actas y minutas de reuniones: la aplicacion PlainMinutes usa esta version fija del modelo para transcribir audio en local en un escritorio, evitando enviar grabaciones a servicios en la nube.
- Transcripcion offline en entornos sin conexion: al ejecutarse con ONNX Runtime en CPU, es adecuado para portatiles o equipos con GPU integrada en contextos con conectividad limitada.
- Subtitulado de contenido en ingles: el modelo convierte pistas de audio en texto plano que puede postprocesarse para generar subtitulos.
- Pipelines de accesibilidad en tiempo cuasi real: transcripcion de voz en ingles para aplicaciones asistivas que requieren baja latencia y ejecucion local.
- Indexacion y busqueda de audio archivado: transcripcion por lotes de grabaciones historicas en ingles para hacerlas buscables en bases de texto.
- Prototipado de sistemas ASR con dependencias fijadas: al tratarse de una copia inmutable con hashes SHA-256 documentados, es apto para reproducibilidad en equipos de investigacion y pruebas de regresion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano del encoder int8 (aproximadamente 652 MB) mas el decoder/joint (aproximadamente 9 MB), la huella de memoria de los pesos ronda los 0,65 GB, a la que habria que sumar activaciones y buffers de audio.
- GPU recomendadas: no disponibles; el formato ONNX Runtime permite ejecucion en CPU y en GPU compatibles con las ejecuciones de ONNX Runtime.
- Ejecucion en GPU de consumo: previsiblemente viable por el tamano del modelo, pero no se confirma en la documentacion.
- Opciones de despliegue: ONNX Runtime (Python, C++, aplicaciones de escritorio); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|---|
| MPGek/parakeet-tdt-0.6b-v2-int8-onnx | ~0,6 mil millones | no disponible | ONNX int8 | CC BY 4.0 | en | Copia fija del export de istupakov |
| istupakov/parakeet-tdt-0.6b-v2-onnx | ~0,6 mil millones | no disponible | ONNX (int8 y otras variantes) | CC BY 4.0 | en | Repositorio fuente, con exports mas recientes |
| nvidia/parakeet-tdt-0.6b-v2 | ~0,6 mil millones | no disponible | pesos PyTorch originales | CC BY 4.0 | en | Modelo original de NVIDIA |

## Limitaciones y advertencias

- Solo transcribe en ingles; no hay soporte documentado de otros idiomas.
- Es una copia sin modificar del export de istupakov y no esta respaldada por NVIDIA ni por istupakov; las incidencias deben canalizarse contra el repositorio original.
- La cuantizacion int8 puede introducir perdida de precision frente a los pesos originales en dominios acusticos dificiles o audio con ruido.
- El modelo es de reconocimiento del habla; la calidad de la transcripcion dependera del audio de entrada y no se documentan tasas de error en esta ficha.
- El repositorio no incluye requisitos de inferencia ni scripts de ejemplo, por lo que la integracion debe construirse sobre ONNX Runtime.
- La licencia CC BY 4.0 exige atribucion a NVIDIA (modelo), istupakov (conversion y cuantizacion) y, en su caso, al autor de la copia.
- No se dispone de informacion sobre sesgos conocidos del modelo original en la documentacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MPGek/parakeet-tdt-0.6b-v2-int8-onnx
- Repositorio fuente del export ONNX: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v2-onnx
- Modelo original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- Aplicacion PlainMinutes: https://github.com/MPGek/plainminutes
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
