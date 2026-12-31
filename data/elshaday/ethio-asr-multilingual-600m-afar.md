# Elshaday/Ethio-ASR-multilingual-600M-afar

## Resumen

Ethio-ASR-multilingual-600M-afar es un modelo de reconocimiento automatico del habla (ASR) especializado en afar, una lengua cusita de Etiopia con escasisimos recursos digitales. Lo desarrolla el usuario Elshaday mediante ajuste fino del modelo base Ethio-ASR-multilingual-600M de badrex, que emplea la arquitectura Wav2Vec2-BERT (w2v-BERT 2.0). El modelo resuelve la transcripcion de audio en afar a nivel de caracteres mediante CTC, un caso de uso habitualmente desatendido por los sistemas ASR comerciales.

Con 605.709.151 parametros (unos 600 millones), el modelo conserva el encoder de voz preentrenado y reinicializa la capa de salida CTC para adaptarla a un vocabulario propio construido a partir de las transcripciones de entrenamiento. Se entrena sobre la porcion en afar del dataset LacunaSpeech y admite decodificacion greedy CTC o beam search con fusion superficial de un modelo de lenguaje KenLM de trigramas.

Su relevancia reside en que demuestra la viabilidad de aplicar ajuste fino de un encoder multilingue ya entrenado a lenguas de bajos recursos sin partir de cero, lo que reduce drasticamente el coste computacional y los datos necesarios. El modelo se publica en formato Transformers con pesos safetensors y se distribuye bajo licencia "other", con uso comercial sujeto a las condiciones que el autor no detalla en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2-BERT / w2v-BERT 2.0 (encoder de voz con CTC) |
| Parametros totales | 605.709.151 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (ventana de audio dependiente de la duracion del fichero de entrada; el modelo card no especifica un limite) |
| Tipos de cuantizacion | no disponible (solo se documentan pesos safetensors en precision nativa) |
| Idiomas soportados | Afar (`aa`) |
| Licencia | other |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Ethio-ASR-multilingual-600M, construido sobre la arquitectura Wav2Vec2-BERT (w2v-BERT 2.0), un encoder de voz preentrenado que combina capas convolucionales de extraccion de caracteristicas con un transformer de codificacion de secuencias de audio. El ajuste fino se realiza para tarea CTC (Connectionist Temporal Classification): se mantiene el encoder preentrenado y se reinicializa la cabecera de salida para un vocabulario nuevo a nivel de caracter, generado a partir de las transcripciones de entrenamiento en afar.

El entrenamiento utiliza la porcion en afar del dataset LacunaSpeech. El modelo card no documenta el numero de horas de audio, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (en un modelo CTC estas ultimas no son aplicables de forma estandar). Tampoco se reportan hiperparametros de entrenamiento, epocas ni regimen de aprendizaje. Como innovacion practica, el modelo incorpora la posibilidad de decodificacion con un modelo de lenguaje KenLM de trigramas mediante fusion superficial (shallow fusion) en beam search, tecnica habitual para mejorar la calidad de transcripcion en lenguas de bajos recursos. La entrada de audio se fija a 16.000 Hz, en mono.

## Capacidades

- Reconocimiento automatico del habla en afar (`aa`) a partir de audio mono a 16 kHz.
- Salida a nivel de caracter mediante decodificacion CTC greedy o beam search con KenLM.
- Mejora de la calidad de transcripcion con fusion superficial de un modelo de lenguaje de trigramas.
- Compatibilidad con la libreria Hugging Face Transformers (`Wav2Vec2BertProcessor` y `AutoModelForCTC`).
- Compatibilidad con endpoints de inferencia del Hub (`endpoints_compatible`).
- Capacidades de vision, tool calling, agentes, razonamiento o generacion de codigo: no disponibles; el modelo es exclusivamente de transcripcion de voz.

## Casos de uso

- Transcripcion de entrevistas y grabaciones de campo en afar: el modelo permite convertir audio mono a 16 kHz en texto a nivel de caracter, util para documentacion linguistica y encuestas en comunidades afar donde los servicios estandar no cubren la lengua.
- Subtitulado y archivo de contenido audiovisual en afar: emitir video o audio de radio en afar y obtener transcripciones con decodificacion CTC + KenLM para alimentar archivos digitales o subtitulos.
- Atencion ciudadana y servicios publicos en Etiopia: transcripcion de llamadas o mensajes de voz en afar para su posterior clasificacion o derivacion a operadores humanos.
- Documentacion de lenguas de bajos recursos: generacion de corpus escritos en afar a partir de grabaciones existentes para entrenar modelos posteriores de NLP o TTS.
- Sistemas de alto: dado que el ASR en afar puede volcarse a texto con beam search y un modelo de lenguaje de trigramas, es posible integrarlo en pipelines de gestion documental o registros administrativos.
- Investigacion academica en ASR de bajos recursos: como punto de partida para comparar tecnicas de ajuste fino, fusion con modelos de lenguaje o adaptacion a otras lenguas etiopicas sobre el mismo backbone.
- Integracion en aplicaciones de movil o edge: al tener unos 600 millones de parametros, es viable ejecutarlo en GPU de consumo con cuantizacion o en modo batch para transcripciones diferidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo card no incluye metricas como WER (Word Error Rate) o CER (Character Error Rate) en ningun conjunto de evaluacion, ni comparaciones con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia en precision nativa (fp32, 4 bytes por parametro): aproximadamente 2,4 GB para los pesos, mas el espacio de activaciones y decodificacion, que depende de la duracion del audio; circo 4-6 GB en total es un margen realista.
- En fp16/bf16: aproximadamente 1,2 GB de pesos; en int8: alrededor de 0,6 GB. Cabe en GPU de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090, y en GPUs de datacenter como A100, H100 o L4 con holgura.
- Tambien es ejecutable en CPU para transcripciones por lotes de audio corto, aunque con mayor latencia.
- Opciones de despliegue: Hugging Face Transformers con `AutoModelForCTC` y `Wav2Vec2BertProcessor`, servidores de inferencia compatibles con Transformers y endpoints del Hub (`endpoints_compatible`). El modelo card no documenta exportacion a GGUF, ONNX, ni compatibilidad con llama.cpp, vLLM u Ollama.
- Latencia y throughput estimados: no disponibles; no se publican mediciones de tiempo de inferencia ni de audio procesado por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Ethio-ASR-multilingual-600M-afar (este modelo) | 605.709.151 | no disponible | afar (`aa`) | other | Ajuste fino CTC de w2v-BERT 2.0 sobre LacunaSpeech |
| Ethio-ASR-multilingual-600M (modelo base) | no disponible | no disponible | multilingue (Etiopia) | no disponible | Modelo base antes del ajuste fino |
| Modelos ASR de otros backbones para bajos recursos | no disponible | no disponible | no disponible | no disponible | No se han identificado alternativas concretas en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo; la unica relacion documentada es la de este modelo con su base `badrex/Ethio-ASR-multilingual-600M`.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan, pero un modelo entrenado exclusivamente con la porcion en afar de LacunaSpeech puede reflejar la distribucion demografica, dialectal y de dominio de ese dataset.
- Riesgo de alucinacion: presente en cualquier ASR; las transcripciones pueden contener errores de caracter en audio con ruido, acentos no representados o dominios fuera del dataset de entrenamiento. La fusion con KenLM reduce pero no elimina este riesgo.
- Limitaciones de idioma y contexto: el modelo solo soporta afar (`aa`) en su vocabulario actual; no debe usarse con otras lenguas. La longitud maxima de audio procesable en una pasada no esta documentada, por lo que audios largos requeriran segmentacion.
- Restricciones de licencia: la licencia se indica como "other"; las condiciones concretas de uso comercial no se detallan en la informacion proporcionada, por lo que es imprescindible consultar el texto completo de la licencia antes de desplegarlo en produccion.
- Advertencias para produccion: el modelo no incluye metricas de calidad publicadas (WER/CER), por lo que conviene realizar una evaluacion propia antes de adoptarlo. Los ejemplos de codigo del model card usan un identificador de modelo placeholder (`YOUR_HUGGINGFACE_USERNAME/YOUR_MODEL_REPO`), que debe sustituirse por el identificador real del repo. La cuantizacion y el despliegue en servidores de alto rendimiento no estan documentados.
- El numero de descargas y likes en el Hub es cero en el momento de la consulta, lo que indica que el modelo es reciente y carece de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Elshaday/Ethio-ASR-multilingual-600M-afar
- Modelo base: https://huggingface.co/badrex/Ethio-ASR-multilingual-600M
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion proporcionada.
