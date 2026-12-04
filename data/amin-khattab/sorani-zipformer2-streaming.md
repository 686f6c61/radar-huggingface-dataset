# Amin-khattab/sorani-zipformer2-streaming

## Resumen

Sorani Zipformer2 · Streaming es un modelo de reconocimiento automatico del habla (ASR) en streaming para kurdo central (sorani, codigo ISO `ckb`), desarrollado por Amin Khattab. Se trata de un Zipformer2 causal entrenado desde cero con icefall sobre 188,70 horas de audio que combinan habla humana, pseudo-etiquetada y sintetica. El modelo resuelve el problema de transcribir sorani en tiempo real con baja latencia y en local, sin depender de servicios en la nube, algo especialmente relevante para una lengua con pocos recursos y escasa cobertura en sistemas ASR comerciales.

Con 66,14 millones de parametros, tokenizador BPE de 512 piezas y un decodificador RNNT (transducer), el modelo procesa fragmentos de 320 ms con 2,56 s de contexto izquierdo. Esta pensado para ejecutarse en CPU, y el autor verifica su funcionamiento en CPU de Mac, lo que lo hace accesible sin GPU dedicada.

La relevancia actual del modelo radica en su enfoque de datos: el salto de 41,24 % a 23,69 % de WER en test se logra incorporando habla pseudo-etiquetada y sintetica, una estrategia habitual para lenguas de bajos recursos. El checkpoint publicado es la media de modelos en ejecucion de las epocas 17 a 24, seleccionada con datos de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 causal (transducer RNNT) con encoder/decoder con estado |
| Parametros totales | 66,14 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2,56 s de contexto izquierdo; fragmentos de 320 ms |
| Tipos de cuantizacion | no disponible (pesos TorchScript en FP16 durante entrenamiento) |
| Idiomas soportados | kurdo central (sorani, `ckb`) |
| Licencia | no especificada; el autor indica que no se ha definido una licencia de reutilizacion para los pesos |
| Formato de pesos | TorchScript (`torch.jit.load`), no compatible con `transformers.pipeline()` |
| Tokenizador | BPE de 512 piezas, entrenado solo con transcripciones de entrenamiento de Common Voice |
| Tamano del repositorio | 0,3 GB |
| Entrada de audio | PCM mono float32 a 16 kHz (admite WAV y FLAC en el script) |
| Decodificacion | greedy (el script incluido); en desarrollo se uso beam search modificado de cuatro vias |

## Arquitectura y entrenamiento

El modelo es un Zipformer2 causal, la variante de streaming de la familia Zipformer implementada en icefall (k2-fsa). El encoder procesa el audio por fragmentos de 320 ms manteniendo estado entre paquetes, y el decodificador RNNT genera texto de forma incremental. Cada stream conserva su propio estado de encoder y decoder, lo que permite gestionar varias locuciones de forma independiente; `final=True` vacia los ultimos tokens con 500 ms de silencio. El checkpoint publicado es la media de los modelos en ejecucion de las epocas 17 a 24, elegida por rendimiento en desarrollo.

El entrenamiento se realizo durante 30 epocas (20.938 actualizaciones) en una RTX 3060 de 12 GB en FP16, con el optimizador ScaledAdam y el scheduler Eden. Se activo SpecAugment, pero se desactivaron la mezcla de ruido MUSAN y la perturbacion de velocidad. Los datos suman 188,70 horas de habla humana, pseudo-etiquetada y sintetica. El tokenizador BPE se entreno exclusivamente con transcripciones de entrenamiento de Common Voice. No se menciona RLHF ni DPO, algo esperable en un modelo ASR.

## Capacidades

- Transcripcion de voz a texto en kurdo central (sorani) en modo streaming, con salida incremental por fragmentos.
- Decodificacion causal con 2,56 s de contexto izquierdo y paquetes de 320 ms.
- Ejecucion en CPU sin GPU, verificada en CPU de Mac.
- Gestion de multiples streams concurrentes con estado independiente por locucion.
- Soporte de audio WAV y FLAC mediante el script incluido, con conversion a mono y remuestreo a 16 kHz.
- Modo `--partials` para mostrar texto parcial mientras se procesan los fragmentos.
- No incluye restauracion de puntuacion, diarizacion, marcas de tiempo ni endpointing automatico.
- No se ha establecido su comportamiento en otros idiomas, con ruido, con code-switching ni con nombres poco comunes.

## Casos de uso

- Subtitulado en directo de contenido audiovisual en sorani: el modelo procesa paquetes de 320 ms y emite texto parcial, lo que permite generar subtitulos con latencia de fragmento en retransmisiones o reuniones, siempre que se acepte la ausencia de puntuacion.
- Transcripcion de reuniones y entrevistas en local: al ejecutarse en CPU y no requerir servicios externos, es adecuado para entornos con requisitos de privacidad donde el audio no puede salir del dispositivo.
- Digitalizacion de archivos de audio en sorani: con 2,56 s de contexto izquierdo y decodificacion greedy, puede procesar grabaciones WAV o FLAC por lotes para generar transcripciones que luego se revisen manualmente.
- Asistentes de voz para hablantes de kurdo central: la API de streams permite integrar el reconocimiento en aplicaciones de escritorio o moviles que necesiten dictado o comandos de voz en sorani.
- Investigacion en ASR de bajos recursos: el modelo y el articulo asociado documentan la estrategia de pseudo-etiquetado y habla sintetica, y sirven como punto de partida para experimentos con otras lenguas de bajos recursos.
- Prototipado de pipelines de accesibilidad: al funcionar en CPU, puede desplegarse en equipos modestos para generar transcripciones de apoyo en aulas o servicios publicos, con verificacion humana de las transcripciones importantes.

## Benchmarks y rendimiento

Resultados en test: 2.014 locuciones retenidas, 3,014328 horas, decodificacion greedy en streaming con cache.

| Modelo | WER | CER |
|---|---:|---:|
| Run A · solo Common Voice | 41,24 % | 12,14 % |
| Run B · esta release | 23,69 % | 4,54 % |

El modelo publicado reduce el WER un 42,55 % en terminos relativos respecto a Run A, con el mismo conjunto de test y decodificador. El WER se calcula sobre palabras separadas por espacios y el CER sobre puntos de codigo Unicode sin espacios, sin normalizacion de texto. En desarrollo se obtuvo 21,40 % WER y 4,13 % CER con beam search modificado de cuatro vias; son puntuaciones de desarrollo distintas de las de test. La seleccion del checkpoint uso solo datos de desarrollo. No se han publicado medidas formales de RTF ni de latencia del primer parcial o de finalizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso verificado; el modelo esta pensado para CPU y el autor lo ejecuto en CPU de Mac.
- GPU recomendadas: no disponibles; el entrenamiento se realizo en una RTX 3060 de 12 GB, pero no se documenta inferencia en GPU.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 66,14 M de parametros y el repositorio de 0,3 GB, aunque no hay pruebas publicadas.
- Opciones de despliegue: TorchScript (`torch.jit.load`) mediante el script `transcribe.py` incluido en el repositorio; no es compatible con `transformers.pipeline()`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no medidos formalmente; el autor advierte que el tamano de fragmento no equivale a latencia medida y que el RTF queda sin evaluar.
- Entorno verificado: Python 3.12, entorno limpio, con `requirements.txt` del repositorio; otras plataformas no han sido probadas.

## Comparativa con modelos similares

No se dispone de datos publicados de otros modelos ASR en sorani en la informacion proporcionada, por lo que la comparativa con alternativas externas no esta disponible. La unica comparacion documentada es interna, entre las dos ejecuciones del propio autor:

| Modelo | Parametros | Contexto | WER (test) | Licencia |
|---|---|---|---|---|
| Run A · solo Common Voice | no disponible | no disponible | 41,24 % | no disponible |
| Run B · esta release | 66,14 M | 2,56 s izq. / 320 ms | 23,69 % | no especificada |

## Limitaciones y advertencias

- Licencia sin definir: el autor indica explicitamente que no se ha especificado una licencia de reutilizacion para los pesos y que el acceso publico no concede reutilizacion sin restricciones; es necesario contactar con el autor para uso comercial.
- Precision no establecida en otros idiomas, con ruido, con code-switching ni con nombres poco comunes.
- No incluye diarizacion, marcas de tiempo ni endpointing automatico.
- No hay restauracion de puntuacion en la salida.
- El WER en test es del 23,69 %, por lo que las transcripciones importantes deben verificarse manualmente.
- No se ha establecido la disjuncion de hablantes entre entrenamiento y test porque no habia metadatos de hablante; solo se comprobo el solapamiento de hashes de audio e identificadores de locucion.
- El tamano de fragmento no equivale a latencia medida: el RTF y las latencias de primer parcial y de finalizacion no estan evaluados.
- Solo se ha verificado el entorno de ejecucion en CPU de Mac; otras plataformas no han sido probadas.
- El modelo no es compatible con la API `pipeline()` de Transformers y requiere el script propio del repositorio.
- El tokenizador se entreno solo con transcripciones de Common Voice, lo que puede limitar la cobertura de vocabulario fuera de ese dominio.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Amin-khattab/sorani-zipformer2-streaming
- Articulo: Khattab, A. (2026). Improving Streaming Central Kurdish ASR with Pseudo-Labeled and Synthetic Speech. https://doi.org/10.5281/zenodo.24829905
- icefall / Zipformer2 (codigo upstream, Apache-2.0): https://github.com/k2-fsa/icefall
- Perfil del autor: https://huggingface.co/Amin-khattab
