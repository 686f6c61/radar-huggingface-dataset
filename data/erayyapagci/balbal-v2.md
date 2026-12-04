# erayyapagci/balbal-v2

## Resumen

balbal-v2 es un modelo de reconocimiento automático del habla (ASR) especializado en turco, desarrollado por el usuario erayyapagci. Se trata de un modelo pequeno (45,4M de parametros, de los cuales solo 15M se activan fuera de la tabla de memoria) basado en una arquitectura Conformer-CTC de 16 capas con un refinador Transformer en bucle y una memoria acustica de product-key. Esta disenado para ejecutarse con rapidez en CPU, lo que lo hace adecuado para despliegues en entornos sin GPU.

El modelo resuelve el problema de la transcripcion de voz en turco, con especial enfasis en llamadas telefonicas, donde alcanza un WER del 9,46% en el benchmark Mu-Bench tr-TR. Tambien transcribe ingles con menor precision. Su relevancia actual radica en que ofrece un rendimiento competitivo en un paquete muy ligero (1,0 GB de repositorio) que puede ejecutarse en hardware modesto, con una velocidad declarada de 236 veces mas rapida que el tiempo real en 8 hilos de CPU.

La version v2 mejora a su predecesor balbal-v1 tanto en llamadas telefonicas (de 11,93% a 9,46% de WER) como en habla leida (de 6,54% a 5,22% en FLEURS turco). El modelo se distribuye en formato ONNX y utiliza un modelo de lenguaje KenLM de 6-gramas para la decodificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer-CTC con refinador Transformer en bucle y memoria acustica product-key |
| Parametros totales | 45,4M (30,0M corresponden a la tabla de memoria) |
| Parametros activos | 15M fuera de la tabla de memoria (no es MoE) |
| Longitud de contexto | Audio en fragmentos de 30 s (el audio mas largo se corta en trozos de 30 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Turco (principal), ingles (secundario, menor precision) |
| Licencia | balbal-community-license-1.1 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo combina un codificador Conformer-CTC de 16 capas con d_model 176, 80 filtros mel y un subsampling de factor 4 (frames de 40 ms). Sobre la salida del codificador se aplica un refinador Transformer de 2 capas (ancho 192) que realiza 3 pasadas, tomando en cada una la distribucion CTC anterior como entrada. Ademas, incorpora una memoria acustica de product-key con 500x500 subclaves, 4 cabezas, top-16, dimension de valor 120 y contexto de 3 frames. El vocabulario es SentencePiece de 1.024 piezas mas el token CTC blank, y la decodificacion utiliza un modelo de lenguaje KenLM de 6-gramas sobre las piezas de SentencePiece.

El entrenamiento se realizo sobre aproximadamente 5.000 horas de audio. No se especifican en la informacion disponible la composicion exacta del dataset, el numero de tokens ni si se emplearon tecnicas de RLHF o DPO (no aplicables directamente a un modelo ASR). La innovacion tecnica destacable es el refinador en bucle con memoria product-key, que permite mejorar la precision manteniendo un coste computacional bajo en CPU.

## Capacidades

- Transcripcion de voz a texto en turco con precision alta, incluyendo llamadas telefonicas y habla leida.
- Transcripcion de ingles con precision inferior (WER de 10,32% en LibriSpeech clean y 19,35% en other).
- Salida de texto con mayusculas, puntuacion y marcas de tiempo por palabra.
- Normalizacion de texto inversa (ITN) que convierte numeros hablados en digitos; se puede desactivar con `--no-itn`.
- Procesamiento de audio en fragmentos de 30 segundos.
- Ejecucion rapida en CPU: 236 veces mas rapida que el tiempo real en 8 hilos.
- No se menciona soporte de tool calling, agentes ni modos de razonamiento multi-paso (no aplicable a ASR).

## Casos de uso

- Transcripcion de llamadas telefonicas en centros de atencion al cliente: el modelo esta optimizado para Mu-Bench tr-TR (llamadas telefonicas) con un WER del 9,46%, lo que permite generar transcripciones automaticas de conversaciones para analisis de calidad o cumplimiento normativo.
- Subtitulado y transcripcion de reuniones en turco: con marcas de tiempo por palabra y puntuacion, es adecuado para generar subtitulos en tiempo casi real en entornos de CPU.
- Asistentes de voz en dispositivos sin GPU: su bajo consumo (15M parametros activos) y velocidad en CPU permiten integrarlo en aplicaciones de escritorio o moviles (existe una app Android mencionada en la model card).
- Analisis de encuestas o entrevistas grabadas: la transcripcion con marcas de tiempo facilita la indexacion y busqueda de contenido hablado en turco.
- Sistemas de dictado para profesionales: la salida con mayusculas y puntuacion y la ITN para numeros lo hacen util para documentacion clinica o legal en turco.
- Procesamiento por lotes de archivos de audio largos: el modelo trocea el audio en fragmentos de 30 s, lo que permite procesar grandes volumenes de grabaciones de forma eficiente en servidores sin GPU.
- Transcripcion secundaria de contenido en ingles: aunque con menor precision, puede usarse para tareas no criticas en ingles o como complemento en entornos multilingues.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Dataset | Idioma | Metrica | Valor |
|---|---|---|---|
| Mu-Bench (tr-TR phone calls) | Turco | WER | 9,46% |
| Mu-Bench (tr-TR phone calls) | Turco | sigWER | 18,44% |
| FLEURS (Turkish) | Turco | WER | 5,22% |
| FLEURS (Turkish) | Turco | CER | 1,52% |
| LibriSpeech (clean) | Ingles | WER | 10,32% |
| LibriSpeech (other) | Ingles | WER | 19,35% |
| AMI (Meetings test) | Ingles | WER | 31,52% |
| Earnings-22 | Ingles | WER | 30,86% |
| Vox Populi | Ingles | WER | 18,18% |
| GigaSpeech | Ingles | WER | 23,43% |
| SPGI Speech | Ingles | WER | 16,17% |
| TED-LIUM 3 | Ingles | WER | 14,96% |

La model card menciona una comparativa con otros modelos abiertos, pero los datos completos de esa tabla no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el modelo esta disenado para CPU y se distribuye en ONNX; no se especifican requisitos de GPU).
- GPU recomendadas: no disponible; el modelo no requiere GPU.
- Cabe en GPU consumer: no aplica, ya que su objetivo es ejecucion en CPU.
- Opciones de despliegue: ONNX Runtime (formato principal); el codigo de referencia esta en GitHub (Apache 2.0) e incluye decodificacion con KenLM. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 236 veces mas rapido que el tiempo real en 8 hilos de CPU (AMD Ryzen AI Max+ 395, batch 1, 100 clips).

## Comparativa con modelos similares

No se dispone de datos completos de la tabla comparativa de la model card. La informacion proporcionada menciona que balbal-v2-manas (313M parametros, turco e ingles) es un hermano mayor mas preciso, y que balbal-v1 es el modelo base. Los datos concretos de WER y velocidad de estos modelos en la tabla comparativa no estan disponibles en la informacion proporcionada.

| Modelo | Parametros | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| balbal-v2 | 45,4M | tr, en | balbal-community-license-1.1 | Hugging Face, ONNX |
| balbal-v2-manas | 313M | tr, en | no disponible | Hugging Face |
| balbal-v1 | no disponible | tr, en | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo esta especializado en turco; su rendimiento en ingles es notablemente inferior (WER de 10,32% en LibriSpeech clean frente a 5,22% en FLEURS turco).
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (verified: false en el model-index).
- El audio superior a 30 segundos se corta en fragmentos, lo que puede afectar a la coherencia en transcripciones largas.
- La licencia balbal-community-license-1.1 es una licencia personalizada; es necesario revisar sus terminos para uso comercial, ya que no es una licencia estandar de codigo abierto.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion o limitaciones especificas de contexto mas alla de las mencionadas.
- El modelo no incluye capacidades de razonamiento, tool calling ni agentes; es exclusivamente un sistema ASR.
- La tabla de memoria representa 30,0M de los 45,4M de parametros, pero solo se leen algunas filas por frame, lo que condiciona el rendimiento real en funcion del hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/erayyapagci/balbal-v2
- Modelo hermano balbal-v2-manas: https://huggingface.co/erayyapagci/balbal-v2-manas
- Codigo (Apache 2.0): https://github.com/erayyap/balbal
- Pagina del modelo, demo en navegador y app Android: https://erayy.com/balbal/
- Version en turco: https://erayy.com/tr/balbal/
- Modelo base balbal-v1: https://huggingface.co/erayyapagci/balbal-v1
