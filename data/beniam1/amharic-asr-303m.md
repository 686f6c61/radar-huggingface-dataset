# beniam1/amharic-asr-303m

## Resumen

`beniam1/amharic-asr-303m` es un modelo de reconocimiento automatico del habla (ASR) especializado en amharico, desarrollado por el usuario beniam1 como ajuste fino (fine-tune) del modelo `badrex/Ethio-ASR-amharic`. Se basa en la arquitectura wav2vec2-BERT (w2v-BERT) con una cabeza de salida CTC y cuenta con aproximadamente 303 millones de parametros, segun se desprende del propio nombre del repositorio.

El modelo esta orientado a la inferencia en dispositivo (on-device) gracias a su formato MLX, la inclusion de tecnicas de poda estructurada (structured pruning) y cuantizacion. Esto lo hace relevante para desarrolladores que necesitan transcripcion de voz en amharico en entornos con recursos limitados, un idioma con relativamente pocos modelos ASR abiertos disponibles.

El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de poder descargarlo. El modelo se publico el 24 de diciembre de 2026 y se actualizo el 27 de diciembre de 2026; en el momento de redactar esta ficha registra 6 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2-BERT (w2v-BERT) con cabeza CTC |
| Parametros totales | ~303 M (segun el identificador del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR; la ventana de audio no se especifica en la informacion proporcionada) |
| Tipos de cuantizacion | Cuantizacion (no se detalla el esquema exacto); incluye poda estructurada |
| Idiomas soportados | Amharico (`am`) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | MLX (libreria `mlx`); tambien etiquetado como `pytorch` |

## Arquitectura y entrenamiento

El modelo emplea wav2vec2-BERT (w2v-BERT), una arquitectura de representacion auto-supervisada del habla que combina el preentrenamiento contrastivo de wav2vec 2.0 con el modelado de lenguaje enmascarado de BERT, y anade una cabeza de decodificacion CTC para la transcripcion. El modelo parte del ajuste fino de `badrex/Ethio-ASR-amharic`.

Segun las etiquetas del repositorio, el entrenamiento o ajuste utiliza el dataset `google/WaxalNLP` y aplica tecnicas de poda estructurada y cuantizacion para reducir el coste de inferencia y facilitar el despliegue en dispositivo. No se dispone de informacion detallada sobre el numero de tokens, la composicion exacta del dataset, el uso de RLHF/DPO (en general no aplicable a modelos ASR CTC) ni sobre innovaciones tecnicas adicionales especificas del autor.

## Capacidades

- Reconocimiento automatico del habla en amharico (`am`).
- Transcripcion de audio a texto mediante decodificacion CTC.
- Inferencia optimizada para dispositivo (formato MLX, poda estructurada y cuantizacion).
- Compatible con la libreria `mlx` y con el ecosistema PyTorch (tambien etiquetado como `pytorch`).
- No se documenta soporte de tool calling, agentes, vision, audio generativo, traduccion ni modo de razonamiento.

## Casos de uso

- Transcripcion de reuniones en amharico en el propio dispositivo: el modelo puede ejecutarse localmente con MLX y pesos podados/cuantizados, lo que permite transcribir audio sin enviar datos a la nube.
- Subtitulado de video en amharico: integrado en un pipeline de procesado de audio, el modelo convierte pistas de voz en texto que luego se sincroniza como subtitulos.
- Aplicaciones de accesibilidad para personas con discapacidad auditiva: transcripcion en tiempo real de conversaciones, con la ventaja de la inferencia on-device y el tamano reducido (~303 M) para ejecutarse en equipos consumer.
- Asistentes de voz y dictado para usuarios de amharico: el modelo actua como componente de ASR previo a un modulo de lenguaje o de comandos.
- Archivo y busqueda de contenido audiovisual: transcripcion masiva de grabaciones (radio, podcasts, television) para habilitar busqueda por texto.
- Investigacion en ASR de bajos recursos: punto de partida para experimentos de ajuste fino y evaluacion de tecnicas de poda y cuantizacion en lenguas etiopicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~303 M de parametros, la huella en precision completa es del orden de 1,2 GB en pesos; con cuantizacion y poda estructurada es notablemente menor. No se especifican cifras exactas en la informacion proporcionada.
- GPUs recomendadas: no disponible. Dado su tamano, cabe en GPUs consumer (por ejemplo, tarjetas Apple Silicon mediante MLX, o GPUs NVIDIA de gama media), aunque no se documentan modelos concretos.
- Cabe en GPU consumer: si, previsiblemente, por su tamano reducido y su orientacion on-device (formato MLX); no se detallan modelos exactos.
- Opciones de despliegue: libreria `mlx` (formato nativo del repositorio) y `pytorch` segun las etiquetas. No se especifican otras integraciones como vLLM, llama.cpp o Ollama, que en general no aplican a un modelo ASR w2v-BERT.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `beniam1/amharic-asr-303m` | ~303 M | No disponible | No disponible | CC-BY-SA-4.0 | Gated en Hugging Face |
| `badrex/Ethio-ASR-amharic` (modelo base) | No disponible | No disponible | No disponible | No disponible | No disponible (referenciado como base) |

No se dispone de informacion de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; un modelo ASR entrenado con datos de google/WaxalNLP puede reflejar los sesgos de dominio y dialecto del corpus utilizado.
- Riesgo de alucinacion: como todo modelo CTC, puede generar transcripciones plausibles pero incorrectas en audio ruidoso o fuera de dominio; no se documenta cuantificacion del error.
- Limitaciones de contexto o idioma: soporta unicamente amharico (`am`); no se especifica el dominio de audio (lectura, conversacional, ruido) ni la duracion maxima de audio procesable.
- Restricciones de licencia: CC-BY-SA-4.0 exige atribucion y compartir igual (ShareAlike) las obras derivadas; ademas el repositorio es de acceso restringido (gated), por lo que es obligatorio aceptar las condiciones en Hugging Face.
- Caveats para produccion: no se publican benchmarks ni metricas de error (WER); el modelo esta etiquetado principalmente como MLX, por lo que el soporte fuera de MLX/PyTorch puede requerir conversion adicional; la cuantizacion y la poda estructurada pueden introducir perdidas de precision no documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/beniam1/amharic-asr-303m
- Modelo base: `badrex/Ethio-ASR-amharic` (referenciado en las etiquetas, sin URL proporcionada)
- Dataset: `google/WaxalNLP` (referenciado en las etiquetas, sin URL proporcionada)
