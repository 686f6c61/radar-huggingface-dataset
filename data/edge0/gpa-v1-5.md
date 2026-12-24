# Edge0/GPA-v1.5

## Resumen

GPA v1.5 (General Purpose Audio) es un modelo unificado y autorregresivo de audio-lenguaje desarrollado por Edge0 y publicado en el Hub bajo el identificador de organizacion AutoArk-AI. A diferencia de las aproximaciones que encadenan un modelo de lenguaje con modulos de audio separados, GPA trata la comprension y la generacion de habla dentro de una misma arquitectura autorregresiva, cubriendo reconocimiento automatico del habla (ASR) y sintesis de voz (TTS) con condicionamiento de voz de referencia.

El punto de partida es el modelo de lenguaje Qwen/Qwen3-0.6B, sobre el que se ha realizado un ajuste fino para incorporar tokens y cabeceras de audio. Los pesos publicados suman aproximadamente 1.152 millones de parametros (el contador del Hub ronda los 1.150 millones, por encima de los 0.6B del backbone), con un tamano de repositorio de 4,2 GB en formato safetensors.

Su relevancia actual radica en que es un checkpoint abierto con licencia Apache 2.0 que ofrece un flujo nativo de entrenamiento con el `Trainer` de Hugging Face, algo poco frecuente en modelos de voz abiertos de este tamano. Ademas, el proyecto publica por separado un paquete optimizado para ONNX Runtime con CLI, servicio FastAPI e interfaz web, lo que reduce la friccion para llevarlo a produccion. La conversion de voz (voice conversion) aparece en las etiquetas del modelo y en la model card, pero el propio autor la sitúa en la hoja de ruta para la ruta nativa de v1.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo autorregresivo de audio-lenguaje unificado (backbone Qwen3-0.6B ajustado para audio); detalles de la cabecera de audio no disponibles |
| Parametros totales | 1.152.556.800 (contador de pesos completos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (existe variante optimizada en ONNX Runtime publicada aparte) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 4,2 GB); paquete ONNX en repositorio separado |

## Arquitectura y entrenamiento

GPA v1.5 se presenta como un unico modelo autorregresivo de audio-lenguaje que unifica la comprension de habla (ASR) y la generacion de habla (TTS) mediante condicionamiento con voz de referencia. El backbone es Qwen/Qwen3-0.6B, ajustado en modo finetune, y sobre el se incorporan los recursos de audio que permiten tanto transcribir como sintetizar. La model card no detalla el mecanismo exacto de tokenizacion de audio ni la estructura de las cabeceras; el proyecto menciona un tokenizador auxiliar (`spark_tokenizer_model`) necesario para la ruta nativa de TTS.

No hay datos publicados sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. El proyecto si documenta que el modelo soporta ajuste fino y entrenamiento continuado mediante el flujo nativo de `Trainer` de Hugging Face, lo que implica que las recetas de entrenamiento forman parte de la distribucion abierta en el repositorio de GitHub.

Un aspecto tecnico destacable es la separacion en dos rutas de despliegue: un checkpoint nativo de PyTorch para inferencia y ajuste fino, y un paquete de assets de ONNX Runtime con CLI, servicio FastAPI, interfaz web en navegador, registro de voces y validacion de runtime. La conversion de voz aparece como capacidad etiquetada, pero el autor la marca explicitamente como pendiente en la ruta nativa de v1.5.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles y chino, con evaluacion publicada sobre LibriSpeech, AISHELL-1 y conjuntos de reunion y red.
- Sintesis de voz (TTS) condicionada por una voz de referencia, con evaluacion sobre test-zh y test-en.
- Ajuste fino y entrenamiento continuado mediante el `Trainer` nativo de Hugging Face.
- Despliegue como servicio: CLI, FastAPI e interfaz web en navegador mediante los assets de ONNX Runtime, con registro de voces.
- Conversion de voz etiquetada en el modelo, aunque la ruta nativa de v1.5 la deja indicada como futura.
- Soporte multilingue limitado a ingles y chino segun los metadatos de idioma del Hub.
- No se mencionan capacidades de vision, audio-video, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de audio en produccion: el modelo puede ejecutar ASR en tiempo de inferencia nativo o a traves del servicio FastAPI de ONNX Runtime, lo que permite montar un endpoint de transcripcion para llamadas, reuniones o notas de voz sin salir del ecosistema del proyecto. El bloque de evaluacion ASR incluye ademas conjuntos de reunion y de red, relevantes para audio real y ruidoso.
- Sintetizacion de voz con clonacion ligera: el TTS con condicionamiento por voz de referencia permite registrar una voz concreta y generar locuciones nuevas con ella, util para audiolibros, avisos o contenido de podcast. El registro de voces aparece de forma explicita en la descripcion del runtime ONNX.
- Asistentes de voz para ingles y chino: al servir tanto ASR como TTS desde un unico modelo con backbone multilingue, se simplifica el pipeline de ida y vuelta (escuchar, entender, responder con voz) en aplicaciones bilingues en/de.
- Ajuste fino sobre dominios acotados: la disponibilidad del script de entrenamiento y el flujo `Trainer` permiten adaptar el modelo a un vocabulario tecnico o a un acento concreto usando corpus propios, sin reimplementar el pipeline de audio.
- Despliegue en navegador o en local: el paquete ONNX Runtime incluye una interfaz web y una CLI, lo que facilita prototipos de doblaje o de lectura de textos largos en estaciones de trabajo, sin GPU de datacenter.
- Doblaje y adaptacion de contenido de corta duracion: combinando ASR para transcribir el original y TTS con una voz de referencia registrada se puede generar una version en otro idioma entre los admitidos, manteniendo una voz consistente.
- Revision e indexado de llamadas o reuniones: el ASR se puede integrar en un proceso por lotes que transcriba grabaciones y alimente un indice de busqueda o un sistema de informes, aprovechando la evaluacion publicada en conjuntos de reunion.

## Benchmarks y rendimiento

Evaluacion de TTS (CER sobre test-zh, WER sobre test-en, similitud de hablante Sim). Valores tal como aparecen en la model card; la tabla original esta parcialmente truncada, pero los datos de GPA-v1.5 y los modelos comparados se conservan.

| Modelo | Open source | Tamano | test-zh CER (%) | test-zh Sim (%) | test-en WER (%) | test-en Sim (%) |
|---|---|---|---|---|---|---|
| Human | - | - | 1.26 | 75.5 | 2.14 | 73.4 |
| Seed-TTS | No | - | 1.12 | 79.6 | 2.25 | 76.2 |
| MiniMax-Speech | No | - | 0.83 | 78.3 | 1.65 | 69.2 |
| F5-TTS | Si | 0.3B | 1.52 | 74.1 | 2.00 | 64.7 |
| CosyVoice2 | Si | 0.5B | 1.45 | 75.7 | 2.57 | 65.9 |
| FireRedTTS2 | Si | 1.5B | 1.14 | 73.2 | 1.95 | 66.5 |
| Index-TTS2 | Si | 1.5B | 1.03 | 76.5 | 2.23 | 70.6 |
| VibeVoice-1.5B | Si | 1.5B | 1.16 | 74.4 | 3.04 | 68.9 |
| VoxCPM | Si | 0.5B | 0.93 | 77.2 | 1.85 | 72.9 |
| Fun-CosyVoice3-0.5B-2512_RL | Si | 0.5B | 0.81 | 77.4 | 1.68 | 69.5 |
| Spark TTS | Si | 0.5B | 1.20 | 66.0 | 1.98 | 57.3 |
| GPA-v1.5 | Si | 0.6B | 1.03 | 70.2 | 1.43 | 63.5 |

Evaluacion de ASR: la model card indica que el WER (%) se reporta sobre LibriSpeech y el CER (%) sobre AISHELL-1, con columnas adicionales para test_Meeting y test_Net. La tabla esta truncada en la informacion disponible, por lo que no se han podido recuperar los valore
numéricos por modelo en las columnas de ASR.

Notas de lectura de los datos disponibles: en TTS, GPA-v1.5 obtiene el mejor WER en ingles de la tabla abierta (1,43 %) y un CER en chino competitivo (1,03 %), mientras que en similitud de hablante se queda por detras de F5-TTS, CosyVoice2, VoxCPM e Index-TTS2 en ambos idiomas. No se han publicado resultados de MMLU, HumanEval ni GSM8K, logicos en un modelo orientado a audio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 1,15 mil millones de parametros, una inferencia en fp16 rondaria los 2,4 GB solo de pesos; en cuantizaciones de 8 o 4 bits se reducira aproximadamente a la mitad, pero no se publican cifras oficiales ni ficheros cuantizados.
- GPU recomendadas: no disponibles. El proyecto no publica una lista de GPUs soportadas ni pruebas de latencia por tarjeta.
- Encaje en GPU de consumo: por tamano, el checkpoint encaja en tarjetas de consumo modernas con al menos unos pocos GB de VRAM libre, pero el proyecto no lo confirma ni cuantifica el pico real, que dependera de las cabeceras de audio y de los recursos del tokenizador TTS.
- Opciones de despliegue: inferencia nativa en PyTorch/Transformers, CLI mediante el paquete ONNX Runtime, servicio FastAPI con el mismo paquete e interfaz web en navegador. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. No se publican mediciones de tiempo real (RTF) ni de conversaciones por segundo.

Requisitos de software: `transformers` con `custom_code` activado, y los dos repositorios descargados en paralelo (`GPA-v1.5` y `GPA-v1.5-onnx-runtime`) segun el layout recomendado en la model card.

## Comparativa con modelos similares

Comparativa en TTS abierto, con los datos de la propia evaluacion del autor.

| Modelo | Tamano | Contexto | Licencia | test-zh CER (%) | test-en WER (%) | Sim media |
|---|---|---|---|---|---|---|
| GPA-v1.5 | 0.6B | no disponible | Apache 2.0 | 1.03 | 1.43 | 70.2 / 63.5 |
| CosyVoice2 | 0.5B | no disponible | no disponible en la informacion | 1.45 | 2.57 | 75.7 / 65.9 |
| VoxCPM | 0.5B | no disponible | no disponible en la informacion | 0.93 | 1.85 | 77.2 / 72.9 |
| Index-TTS2 | 1.5B | no disponible | no disponible en la informacion | 1.03 | 2.23 | 76.5 / 70.6 |

Lectura de la comparativa: GPA-v1.5 destaca en exactitud de transcripcion del texto sintetizado en ingles y empata en CER con Index-TTS2 en chino, pero la similitud de hablante es su punto mas debil frente a VoxCPM o Index-TTS2. Frente a todos ellos, la ventaja diferencial de GPA v1.5 es la union de ASR y TTS en un unico modelo y la publicación de una ruta de entrenamiento nativa. No se dispone de comparativas de ASR en la informacion proporcionada, ni de datos de contexto y licencia de los modelos de la competencia.

## Limitaciones y advertencias

- Idiomas: solo ingles y chino segun los metadatos. No hay evidencia de soporte de castellano ni de otros idiomas, por lo que no es adecuado para castellano sin un ajuste fino adicional.
- Similitud de voz: en TTS, la similitud con la voz de referencia (70,2 % en chino y 63,5 % en ingles) es inferior a la de varios modelos abiertos comparados; en aplicaciones donde la fidelidad de la voz sea critica conviene verificarla antes de desplegar.
- Conversion de voz: aparece en las etiquetas del modelo, pero el autor indica que el soporte en la ruta nativa de v1.5 esta pendiente. No usarlo en produccion dando por hecho que funciona.
- Riesgo de alucinacion en ASR: como cualquier modelo de reconocimiento autorregresivo, puede generar transcripciones plausibles pero incorrectas en audio con ruido, acentos fuertes o vocabulario fuera de dominio. La model card no reporta tasas de alucinacion ni incluye mecanismos de mitigacion documentados.
- Licencia Apache 2.0: permite uso comercial y modificaciones, con las obligaciones habituales de atribucion y conservacion de avisos. Conviene revisar la licencia del modelo base Qwen/Qwen3-0.6B por si existen condiciones adicionales.
- Dependencia de codigo personalizado: el modelo usa `custom_code`, lo que implica ejecutar codigo remoto del repositorio y anade riesgo de seguridad y de compatibilidad con futuras versiones de Transformers.
- Recursos auxiliares: la ruta nativa de TTS requiere el tokenizador `spark_tokenizer_model`; sin el, la inferencia de sintesis no funciona.
- Metadatos incompletos: no se publican longitud de contexto, cuantizaciones soportadas, latencias ni requisitos de hardware, lo que complica estimar costes de despliegue sin medirlos en propio.
- Adopcion temprana: el repositorio cuenta con 73 descargas y 26 likes en el momento de la consulta, por lo que la base de usuarios y el soporte comunitario son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Edge0/GPA-v1.5
- Repositorio de codigo: https://github.com/AutoArk/GPA
- Demo del proyecto: https://autoark.github.io/GPA/
- Articulo arXiv: https://arxiv.org/abs/2601.10770
- Assets de ONNX Runtime: https://huggingface.co/AutoArk-AI/GPA-v1.5-onnx-runtime
- Web de Edge0: https://edge0.ai/
- Documentacion de inferencia nativa: https://github.com/AutoArk/GPA/blob/main/GPA_1.5/docs/infer.md
- Documentacion de entrenamiento: https://github.com/AutoArk/GPA/blob/main/GPA_1.5/docs/train.md
- Guia del runtime ONNX: https://github.com/AutoArk/GPA/blob/main/GPA_1.5/onnx_runtime/README.md
