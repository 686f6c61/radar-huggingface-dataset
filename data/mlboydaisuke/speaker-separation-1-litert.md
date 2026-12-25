# mlboydaisuke/speaker-separation-1-LiteRT

## Resumen

speaker-separation-1-LiteRT es una conversión al formato LiteRT (TFLite) del modelo Trelis/speaker-separation-1, orientada a la separación de hablantes y la diarización en dispositivo. El repositorio, publicado por el usuario mlboydaisuke, empaqueta dos componentes que se ejecutan en CPU: un diarizador basado en NVIDIA Nemotron 3 Diarization, que detecta quién habla y cuándo, y un separador derivado de los pesos originales, que genera una pista de audio nueva por hablante a partir de esas marcas temporales. No requiere pistas ni referencias de voz del usuario.

La relevancia de esta ficha es acotada pero clara: demuestra que un pipeline de separación de fuentes de voz puede ejecutarse íntegramente en CPU, tanto en Linux x86-64 como en el SoC de un Pixel 11 Pro, sin delegado GPU. A cambio, la conversión impone límites estrictos: ventana fija de 12,4 segundos, exactamente dos hablantes con al menos 0,4 segundos de habla cada uno, y evaluación realizada únicamente sobre voz en inglés procedente de LibriSpeech.

El repositorio ocupa 1,4 GB, está etiquetado con la librería `litert` y el pipeline `audio-to-audio`, y su licencia es compuesta (Apache-2.0, MIT y OpenMDW 1.1), documentada en el fichero NOTICE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: diarizador (NVIDIA Nemotron 3 Diarization) + separador neuronal con encoder, cross-speaker attention y flow network; empaquetado como grafos LiteRT |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica; ventana de audio fija de 12,4 segundos |
| Tipos de cuantizacion | int8 dinamico en capas 8 a 23 del encoder, en el acondicionamiento de hablante, en la atencion entre hablantes y en la flow network; resto de pesos almacenados en 16 bits y computados en float |
| Idiomas soportados | Ingles (unico idioma evaluado; el modelo original declara nueve idiomas) |
| Licencia | other: apache-2.0-mit-openmdw-1.1 (detalle en NOTICE) |
| Formato de pesos | LiteRT / TFLite (`spksep_int8mix.tflite`, 957 MB) y tablas auxiliares NPZ/NPY |

## Arquitectura y entrenamiento

El sistema es un pipeline en cascada de dos modelos. Primero, un diarizador basado en NVIDIA Nemotron 3 Diarization produce decisiones de actividad de habla y segmentos de turno; después, el separador consume esas marcas temporales junto con la mezcla de audio para sintetizar una pista por hablante. El separador está condicionado únicamente por el esquema temporal (quién habla cuándo), sin referencia de voz; el modelo original describe una referencia de voz extraída del habla en solitario de cada hablante, pero ni el Space de demostración ni esta conversión la utilizan.

La variante cuantizada `spksep_int8mix.tflite` aplica cuantización int8 dinámica a las capas 8 a 23 del encoder, al acondicionamiento de hablante, a la atención entre hablantes y a la flow network; el resto se almacena en 16 bits y se computa en punto flotante. No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo original empleó RLHF o DPO. El modelo base declarado es Trelis/speaker-separation-1 con relación de finetune.

## Capacidades

- Separación de dos hablantes en una mezcla de audio, generando dos pistas mono de 32 bits a 48 kHz.
- Diarización de hablantes: detección de actividad de habla y segmentación por turnos mediante Nemotron 3 Diarization.
- Funcionamiento sin referencias de voz: solo necesita el esquema temporal de turnos o ejecutar el diarizador en primer lugar.
- Preprocesado integrado: promedio a mono, remuestreo a 16 kHz y normalización de nivel.
- Ejecución en CPU en Linux x86-64 y en el SoC de un Pixel 11 Pro (cada modelo por separado).
- Modo de separación con turnos externos: si los tiempos de habla son conocidos, el separador puede ejecutarse de forma aislada con `--model spksep_int8mix.tflite --wav ... --turns ...`.
- Informe de segundos de habla por hablante tras la ejecución.
- No dispone de visión, tool calling, generación de texto ni agentes; es un modelo estrictamente de audio a audio.

## Casos de uso

- **Transcripción de entrevistas y reuniones de dos participantes**: grabar una llamada de hasta 12,4 segundos, separar las voces en dos pistas y transcribirlas por separado con Whisper, como se ha validado con Whisper small.en sobre LibriSpeech.
- **Pipelines de terapia o consulta clínica de fragmentos cortos**: aislar la voz del terapeuta y del paciente en fragmentos breves para análisis acústico o de sentimiento, sin enviar audio a servidores externos.
- **Etiquetado de datasets de voz**: dado un conjunto de mezclas de dos hablantes, generar pistas separadas para entrenar modelos de reconocimiento de hablante o de diarización, siempre que las mezclas no superen el límite de 12,4 segundos.
- **Aplicaciones móviles de accesibilidad en Android**: integrar la separación en dispositivo (CPU) para usuarios con dificultad auditiva que necesiten atender selectivamente a una de las dos voces en grabaciones cortas.
- **Auditoría de calidad en call centers**: separar fragmentos concretos de una conversación para revisar el tono o la inteligibilidad de agente y cliente, con independencia de que los tiempos de turno se conozcan o se obtengan del diarizador.
- **Investigación en inteligencia conversacional**: usar el pipeline como línea base reproducible para experimentos de separación condicionada por turnos, comparando el error de palabra con y sin separación mediante una métrica automática.
- **Procesamiento offline en dispositivos sin GPU**: desplegar en portátiles o mini-PC con CPU x86-64 donde no hay acelerador dedicado, aceptando un coste de ~37 s por fragmento de 12,4 s.

## Benchmarks y rendimiento

La model card publica una evaluación sobre seis mezclas de dos hablantes de LibriSpeech clean validation, de 12,4 segundos cada una, transcritas con openai/whisper-small.en.

| Configuracion | Errores de palabra (210 palabras) | Hablantes emparejados con la pista esperada |
|---|---|---|
| Pesos originales con el codigo del demo (PyTorch, CPU Linux) | 21 (10,0 %) | 6 de 6 |
| Este repositorio, `separate.py`, AMD Ryzen 7 5800X | 15 (7,1 %) | 6 de 6 |
| Este repositorio, `separate.py`, Intel Xeon E5-2620 v2 | 16 (7,6 %) | 6 de 6 |

Metadatos adicionales de la evaluación: el diarizador y lo que recibió el separador difirieron del demo en un máximo de 0,000003 sobre siete grabaciones, con idénticas decisiones de habla y no habla. En el Pixel 11 Pro, el diarizador replicó los seis turnos de hablante de Linux en un clip de 0 a 19,0 segundos, y las pistas del separador mostraron similitudes coseno de 0,998 y 0,997 frente a la salida float32 de LiteRT en Linux. En un Xeon E5-2620 v2, un fragmento de 12,4 segundos tardó entre 37 y 38 segundos con carga de modelo incluida y un pico de 4,1 GB de memoria residente. No hay datos de throughput agregado ni de latencia en GPU.

## Requisitos de hardware

- VRAM: no aplica; el pipeline está diseñado para CPU y no ejecuta en GPU (el delegado GPU falló al prepararse en Pixel 11 Pro, y el diarizador en GPU divergió en 4 de 10 decisiones de habla en ventanas de 10 ms).
- Memoria en CPU: pico de aproximadamente 4,1 GB de RSS en un Intel Xeon E5-2620 v2 con un fragmento de 12,4 s.
- CPU recomendadas: AMD Ryzen 7 5800X (15 errores de palabra), Intel Xeon E5-2620 v2 (16 errores); el código se ha comprobado en Linux x86-64 con Python 3.11 a 3.14 (validado en 3.12).
- Dispositivos móviles: ejecutado en CPU de Pixel 11 Pro con un programa nativo externo al repositorio; no se han probado otros teléfonos, iPhone ni NPU.
- Encaje en GPU de consumo: no aplica, la conversión no funciona en GPU.
- Opciones de despliegue: `ai-edge-litert==2.5.0` con `numpy`, `scipy` y `huggingface_hub`; los scripts `separate.py` y `spksep_litert.py` gestionan la inferencia. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~37-38 s por fragmento de 12,4 s en Xeon E5-2620 v2 con carga incluida; no hay cifras de throughput para Ryzen ni para móvil.

## Comparativa con modelos similares

| Modelo | Parametros | Ventana de audio | Numero de hablantes | Idiomas | Licencia | Ejecucion |
|---|---|---|---|---|---|---|
| speaker-separation-1-LiteRT (este repo) | No disponible | Fija, 12,4 s | Exactamente 2 | Ingles (1 de los 9 del original) | Apache-2.0 + MIT + OpenMDW 1.1 | CPU via LiteRT |
| Trelis/speaker-separation-1 (original) | No disponible | No disponible | Variable | 9 declarados | No disponible en esta ficha | Pesos originales con codigo del demo |
| NVIDIA Nemotron 3 Diarization | No disponible | No disponible | No disponible | No disponible | No disponible | CPU y GPU; se usa como primera etapa en este repo |
| Demo Space hugging-apps/speaker-separation-1 | No disponible | Primeros 90 s | 1 a 8 | No disponible | No disponible | No disponible |

No se han publicado en la información disponible comparaciones cuantitativas con modelos externos de separación de fuentes, como puedan ser MossFormer o SepFormer; la única comparación numérica es la del propio original frente a la conversión LiteRT.

## Limitaciones y advertencias

- **Ventana fija de 12,4 segundos**: `separate.py` detiene la ejecución si la grabación excede ese tiempo; el original admite hasta 90 segundos y entre 1 y 8 hablantes.
- **Numero de hablantes fijo en 2**: el script aborta si no encuentra exactamente dos hablantes con al menos 0,4 segundos de habla cada uno.
- **Riesgo de alucinacion**: las pistas no son una filtracion del audio de entrada; el separador sintetiza audio nuevo, por lo que puede introducir contenido acústico plausible pero no presente en la mezcla, y genera pistas ligeramente distintas según la CPU.
- **Sesgo de idioma y datos**: las pruebas se limitaron a ingles de LibriSpeech, un corpus de lectura; el rendimiento en habla espontanea, acentos no ingleses o entornos ruidosos no está evaluado.
- **Sin referencia de voz**: se elimina el condicionamiento por voz del modelo original, lo que puede degradar casos con voces similares.
- **GPU no soportada**: en Pixel 11 Pro el delegado GPU falló al prepararse para el separador y provocó divergencias en el diarizador; no se recomienda su uso.
- **Plataformas no verificadas**: Mac, Windows, iPhone, NPU y otros Android no han sido probados.
- **Licencia compuesta**: la licencia no es una Licencia estándar única sino una combinación de Apache-2.0, MIT y OpenMDW 1.1; conviene revisar el NOTICE antes de uso comercial y de la redistribución de pesos.
- **Rendimiento en produccion**: ~37 s por fragmento de 12,4 s en un Xeon de gama baja implica una tasa inferior a 0,4 veces tiempo real; no es adecuado para streaming ni atención al cliente en vivo sin optimizaciones adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/speaker-separation-1-LiteRT
- Modelo base Trelis/speaker-separation-1: https://huggingface.co/Trelis/speaker-separation-1
- Demo Space hugging-apps/speaker-separation-1: https://huggingface.co/spaces/hugging-apps/speaker-separation-1
- NVIDIA Nemotron 3 Diarization: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Whisper small.en (versión usada en la evaluación): https://huggingface.co/openai/whisper-small.en/tree/e8727524f962ee844a7319d92be39ac1bd25655a
- Fichero de licencia NOTICE: https://huggingface.co/mlboydaisuke/speaker-separation-1-LiteRT/blob/main/NOTICE
