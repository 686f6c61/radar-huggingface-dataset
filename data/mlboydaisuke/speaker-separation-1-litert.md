# mlboydaisuke/speaker-separation-1-LiteRT

## Resumen

speaker-separation-1-LiteRT es una conversión a LiteRT (TFLite) del modelo Trelis/speaker-separation-1, un sistema de separación de fuentes de voz (speaker separation) que, dada una grabación de dos personas hablando, genera una pista de audio independiente para cada hablante sin necesidad de indicar quién habla en cada momento. Lo desarrolla el usuario mlboydaisuke y se publica bajo una licencia compuesta apache-2.0-mit-openmdw-1.1.

El pipeline combina dos modelos: un diarizador (NVIDIA Nemotron 3 Diarization) que detecta quién habla y cuándo, y el separador propiamente dicho, que utiliza esas marcas temporales para dividir las voces. Ambos se ejecutan en CPU, lo que permite despliegue en dispositivos sin GPU como teléfonos móviles. La conversión está pensada para inferencia on-device y se ha validado en un Pixel 11 Pro además de en Linux x86-64.

La relevancia actual radica en que demuestra que modelos de separación de hablantes de tamaño considerable (el fichero del separador ocupa 957 MB) pueden ejecutarse en CPU de móvil con LiteRT, aunque con restricciones severas: ventana fija de 12,4 segundos, exactamente dos hablantes y solo inglés verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de flujo/encoder-decoder con atención cruzada entre hablantes; detalles completos no publicados) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (ventana fija de audio de 12,4 segundos) |
| Tipos de cuantizacion | Int8 dinámico en capas del encoder 8 a 23, acondicionamiento de hablante, atención cruzada y red de flujo; resto en 16 bits con cómputo en float |
| Idiomas soportados | Inglés (verificado); el original lista nueve idiomas pero solo se probó inglés |
| Licencia | apache-2.0-mit-openmdw-1.1 (compuesta; ver NOTICE) |
| Formato de pesos | LiteRT / TFLite (spksep_int8mix.tflite, 957 MB) y ficheros auxiliares npz/npy |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo original Trelis/speaker-separation-1 en la documentación proporcionada. La model card menciona que el separador utiliza un encoder con capas (al menos 24, ya que se cuantizan las capas 8 a 23), acondicionamiento de hablante, atención cruzada entre hablantes y una red de flujo. El modelo genera audio nuevo para cada hablante en lugar de filtrar la señal de entrada, lo que implica un modelo generativo de audio.

El pipeline completo consta de dos etapas: primero un diarizador (NVIDIA Nemotron 3 Diarization) que produce las marcas de actividad de cada hablante, y después el separador, que se condiciona únicamente en esas marcas temporales (sin referencia de voz del hablante). No se proporcionan datos sobre el conjunto de entrenamiento, número de tokens o si hubo RLHF/DPO. La conversión a LiteRT aplica cuantización int8 dinámica selectiva en las capas indicadas para reducir el tamaño manteniendo precisión.

## Capacidades

- Separación de dos hablantes en grabaciones de audio de hasta 12,4 segundos.
- Diarización automática (detección de quién habla y cuándo) mediante el modelo Nemotron 3 Diarization integrado en el pipeline.
- Generación de pistas de audio independientes por hablante (audio-to-audio), en WAV mono 32-bit float a 48 kHz.
- Acepta entrada WAV PCM o float, con remuestreo automático a 16 kHz y normalización de nivel.
- Modo alternativo: si se conocen los turnos de habla (fichero turns.json), el separador puede ejecutarse solo sin el diarizador.
- Ejecución en CPU (Linux x86-64 y CPU de Pixel 11 Pro); no usa GPU.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo de audio, no de lenguaje).
- Capacidad multilingüe no verificada: solo se probó inglés.

## Casos de uso

- Transcripción de reuniones y entrevistas: el modelo separa las voces de dos participantes para que un ASR posterior (por ejemplo, Whisper) transcriba cada pista por separado y se obtenga una transcripción etiquetada por hablante sin solapamientos.
- Postproducción de podcasts y grabaciones de dos personas: permite obtener pistas limpias por hablante a partir de una mezcla, útil para edición, corrección de niveles o doblaje.
- Procesamiento on-device en móviles: al ejecutarse en CPU de un Pixel 11 Pro (23-25 segundos por clip de 12,4 s), es adecuado para aplicaciones de privacidad donde el audio no debe salir del dispositivo.
- Sistemas de accesibilidad y notas de voz: separación de conversaciones grabadas en entornos con dos interlocutores para generar resúmenes o actas por hablante.
- Evaluación de calidad de ASR: generar pistas separadas para medir la tasa de error de palabra por hablante en condiciones controladas, como se hizo en las comprobaciones con LibriSpeech.
- Investigación en separación de fuentes: punto de partida reproducible en LiteRT para comparar con implementaciones PyTorch y medir el impacto de la cuantización int8.
- Integración en pipelines de diarización existentes: si ya se dispone de marcas de turnos (turns.json), el separador puede usarse de forma aislada para dividir el audio sin volver a ejecutar el diarizador.

## Benchmarks y rendimiento

La model card proporciona resultados de una prueba propia con seis mezclas de dos hablantes de LibriSpeech clean validation (12,4 segundos cada una), transcritas con openai/whisper-small.en. Los errores de palabra se cuentan sobre las doce pistas (210 palabras en total):

| Implementación | Errores de palabra (210 palabras) | Hablante emparejado con la pista esperada |
|---|---|---|
| Pesos originales en el código de la demo (PyTorch, CPU Linux) | 21 (10,0 %) | 6 de 6 |
| Este repo, `separate.py`, AMD Ryzen 7 5800X | 15 (7,1 %) | 6 de 6 |
| Este repo, `separate.py`, Intel Xeon E5-2620 v2 | 16 (7,6 %) | 6 de 6 |

Otros datos de rendimiento:

- En un Intel Xeon E5-2620 v2, una grabación de 12,4 segundos tardó 37-38 segundos (incluida la carga del modelo) y el proceso alcanzó unos 4,1 GB de memoria residente.
- En el CPU del Pixel 11 Pro, cada una de seis ejecuciones del separador tardó 23-25 segundos.
- Las pistas generadas en el Pixel 11 Pro tuvieron similitud coseno de 0,998 y 0,997 con la salida float32 de LiteRT en Linux.
- El diarizador produjo los mismos seis turnos de hablante en el Pixel 11 Pro que en Linux (de 0 a 19,0 segundos de un clip de prueba).
- La actividad de hablante del diarizador difirió como máximo 0,000003 respecto a la demo en siete grabaciones.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU. Memoria residente pico de aproximadamente 4,1 GB en un Intel Xeon E5-2620 v2.
- GPU: no soportada. En el Pixel 11 Pro el delegado GPU del separador falló al prepararse; el diarizador sí funcionó en GPU pero 4 de sus 10 decisiones de habla/no habla difirieron de Linux, por lo que se descarta.
- Consumer GPU: no aplica (no hay ejecución en GPU).
- CPU recomendadas: x86-64 con Linux (probado en AMD Ryzen 7 5800X e Intel Xeon E5-2620 v2) y CPU de Pixel 11 Pro. No probado en Mac, Windows, iPhone, NPUs ni otros teléfonos.
- Despliegue: LiteRT (ai-edge-litert==2.5.0) con Python 3.11-3.14; el script separate.py orquesta diarizador y separador. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 37-38 s por clip de 12,4 s en Xeon E5-2620 v2 (incluida carga); 23-25 s por clip en Pixel 11 Pro.

## Comparativa con modelos similares

| Modelo | Tipo | Ventana / hablantes | Ejecución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| speaker-separation-1-LiteRT (este) | Separación + diarización en LiteRT | 12,4 s fijos, exactamente 2 hablantes | CPU (Linux, Pixel 11 Pro) | apache-2.0-mit-openmdw-1.1 | Hugging Face |
| Trelis/speaker-separation-1 (original) | Separación de hablantes (PyTorch) | Variable; la demo admite 1-8 hablantes y hasta 90 s | CPU/GPU según implementación | No disponible en la información | Hugging Face |
| NVIDIA Nemotron 3 Diarization | Diarización (quién habla y cuándo) | Usado como etapa previa | CPU y GPU (GPU con discrepancias en este pipeline) | No disponible en la información | Hugging Face |

El original es más flexible (número variable de hablantes, ventana de hasta 90 segundos en la demo), mientras que esta conversión sacrifica flexibilidad por despliegue on-device en CPU con LiteRT. En las pruebas de la model card, la versión LiteRT obtuvo menos errores de palabra (7,1-7,6 %) que los pesos originales en PyTorch (10,0 %) sobre el mismo conjunto de seis mezclas.

## Limitaciones y advertencias

- Ventana fija de 12,4 segundos: separate.py se detiene si la grabación es más larga. El original admite ventanas variables y la demo hasta 90 segundos.
- Exactamente dos hablantes: el script se detiene si no encuentra exactamente dos hablantes con al menos 0,4 segundos de habla cada uno. El original soporta número variable de hablantes.
- Audio generado, no filtrado: el separador escribe audio nuevo para cada hablante; la misma entrada produce pistas ligeramente distintas en CPUs diferentes.
- Sin GPU: el delegado GPU falló en el separador y produjo discrepancias en el diarizador, por lo que solo se usa CPU.
- Sin referencia de voz: el separador se condiciona únicamente en las marcas temporales de quién habla, no en una referencia de voz del hablante (la demo tampoco la usa).
- Solo inglés verificado: el original lista nueve idiomas, pero las comprobaciones se hicieron solo con habla en inglés.
- No probado en Mac, Windows, iPhone, NPUs ni teléfonos distintos del Pixel 11 Pro.
- Licencia compuesta (apache-2.0-mit-openmdw-1.1): es necesario revisar el fichero NOTICE para conocer las restricciones exactas de uso comercial.
- Riesgo de alucinación de audio: al ser un modelo generativo, puede introducir artefactos o contenido no presente en la mezcla original.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/speaker-separation-1-LiteRT
- Modelo base: https://huggingface.co/Trelis/speaker-separation-1
- Demo Space: https://huggingface.co/spaces/hugging-apps/speaker-separation-1
- Diarizador: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Whisper usado en las comprobaciones: https://huggingface.co/openai/whisper-small.en/tree/e8727524f962ee844a7319d92be39ac1bd25655a
- Fichero NOTICE de licencia: https://huggingface.co/mlboydaisuke/speaker-separation-1-LiteRT/blob/main/NOTICE
