# altslate/whisper-small-hinglish

## Resumen

Whisper small Hinglish es un ajuste fino del modelo openai/whisper-small (244M parametros) desarrollado por el usuario altslate. Su proposito es transcribir audio en hindi, ingles y, sobre todo, habla mezclada hindi-ingles (code-mixing) produciendo la salida en escritura romana, es decir, en el formato "Hinglish" que la gente usa al escribir en WhatsApp. Esta orientado a la transcripcion de grabaciones de llamadas telefonicas y reuniones.

El modelo parte de la arquitectura encoder-decoder transformer de Whisper, con 241.734.912 parametros reales segun los pesos safetensors, y se ha afinado sobre el split de entrenamiento del dataset ai4bharat/IndicVoices (escenario de conversacion en hindi) y sobre openslr/librispeech_asr. La innovacion principal no es arquitectonica sino de formato de salida: en lugar de Devanagari, genera texto en caracteres latinos, lo que simplifica su consumo en aplicaciones de mensajeria, subtitulado y busqueda.

Es relevante porque los modelos Whisper estandar no manejan bien el code-mixing hindi-ingles y, cuando lo hacen, devuelven Devanagari. Este ajuste ofrece un tamano reducido (175 MB en cuantizacion q5_0 para whisper.cpp), velocidad de aproximadamente 19 veces tiempo real en un Apple M1 Pro y un rendimiento competitivo frente a modelos mucho mayores en audio telefonico real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento (Whisper estandar) |
| Tipos de cuantizacion | q5_0 (GGML, 175 MB) y q8_0 (GGML, 264 MB); fp16 en Transformers |
| Idiomas soportados | hi, en (incluido code-mixing hindi-ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers), GGML/whisper.cpp (q5_0, q8_0), ONNX |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de openai/whisper-small, un transformer encoder-decoder con atencion estandar (no lineal, no SSM) disenado para speech-to-text. Se entreno sobre el split TRAIN de ai4bharat/IndicVoices, escenario de conversacion en hindi (grabaciones telefonicas reales), y sobre openslr/librispeech_asr para la parte en ingles. Los objetivos de entrenamiento se convirtieron a escritura romana mediante un modelo generativo con un prompt fijo que preserva las palabras inglesas en su ortografia original y translitera las hindi a una ortografia romana comun.

Una decision tecnica destacable es que el modelo se entrena y se infiere con el token de idioma `en` para forzar la salida en escritura romana; el autor recomienda mantener `-l en` en whisper.cpp. La salida es en minusculas, sin puntuacion, con marcas de tiempo de segmento (inicio y fin de cada tramo de habla) pero sin etiquetas de hablante. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. El autor indica que el archivo q5_0 obtuvo el mismo rendimiento que el modelo en precision completa en su conjunto de desarrollo (0,231 frente a 0,233 de WER normalizado).

## Capacidades

- Transcripcion de voz a texto en hindi, ingles y habla mezclada hindi-ingles.
- Salida en escritura romana (Hinglish), en minusculas y sin puntuacion, con ortografia inglesa preservada para palabras inglesas.
- Marcas de tiempo por segmento (inicio y fin de cada tramo de habla).
- Manejo de audio telefonico real y de reuniones, no solo habla leida.
- Ejecucion local eficiente en hardware de consumo (Apple M1 Pro y equivalentes) mediante whisper.cpp.
- Compatibilidad con Transformers, ONNX, transformers.js y whisper.cpp.
- No incluye etiquetas de hablante (diarizacion) ni salida con puntuacion.
- Capacidades multilingues limitadas a hi y en; no cubre otros idiomas de Whisper.

## Casos de uso

- Transcripcion de llamadas de atencion al cliente en India: el modelo convierte grabaciones telefonicas reales en hindi-ingles a texto romano, formato que los equipos de soporte ya usan en sus herramientas internas, con un WER normalizado de 0,253 en el conjunto de llamadas de prueba.
- Actas de reuniones en entornos indios: con marcas de tiempo por segmento y salida en Hinglish, se puede generar un borrador de acta o subtitulos SRT a partir de una grabacion de reunion de una hora en unos 3 minutos en un M1 Pro.
- Subtitulado de contenido audiovisual: la opcion `-ml 60 -sow` de whisper.cpp divide segmentos largos en lineas de tamano subtitulo, lo que permite generar archivos `.srt` directamente.
- Analisis de conversaciones para control de calidad: al devolver texto romano sin Devanagari, facilita busquedas por palabra clave y analisis de sentimiento sobre transcripciones sin necesidad de transliterar a posteriori.
- Procesamiento local y privado en el dispositivo: con 175 MB en q5_0 se puede desplegar en portatiles o estaciones de trabajo sin GPU, manteniendo el audio dentro de la organizacion.
- Integracion en aplicaciones web o Node.js: los formatos ONNX y transformers.js permiten ejecutar la transcripcion en el navegador o en el servidor sin infraestructura de GPU dedicada.
- Preprocesado para pipelines de datos: convertir audio de centros de llamadas a texto romano para alimentar modelos de resumen o clasificacion de intenciones en un pipeline posterior.

## Benchmarks y rendimiento

Los resultados se expresan como word error rate (WER, menor es mejor) tras aplicar un normalizador ortografico, ya que el hindi romanizado no tiene ortografia estandar. Todos los modelos se ejecutaron con Transformers, decodificacion greedy y fp16.

| Prueba | Este modelo (244M) | Oriserve Prime (1,55B) | Oriserve Swift (74M) | whisper-tiny-hinglish (39M) |
|---|---|---|---|---|
| Llamadas telefonicas reales (400 clips) | 0,253 | 0,267 | 0,385 | 0,546 |
| Hindi leido, FLEURS (418 clips) | 0,233 | 0,211 | 0,268 | 0,493 |
| Ingles leido, FLEURS (300 clips) | 0,125 | 0,103 | 0,203 | 0,327 |

| Prueba | Metrica | Este modelo | Prime | Swift | tiny-hinglish |
|---|---|---|---|---|---|
| Llamadas | WER bruto / WER norm. / CER norm. | 0,315 / 0,253 / 0,128 | 0,421 / 0,267 / 0,137 | 0,525 / 0,385 / 0,210 | 0,663 / 0,546 / 0,300 |
| FLEURS hi | WER bruto / WER norm. / CER norm. | 0,299 / 0,233 / 0,092 | 0,367 / 0,211 / 0,084 | 0,414 / 0,268 / 0,111 | 0,566 / 0,493 / 0,198 |
| FLEURS en | WER bruto / WER norm. / CER norm. | 0,128 / 0,125 / 0,062 | 0,107 / 0,103 / 0,057 | 0,208 / 0,203 / 0,093 | 0,329 / 0,327 / 0,169 |

Notas del autor: en ingles, el openai/whisper-small original obtiene mejor WER (0,071) en parte porque escribe numeros con digitos ("802.11") mientras este modelo los escribe como palabras ("eight zero two point one one"); en los 238 clips en ingles sin digitos, este modelo obtiene 0,092 frente a 0,062 del original y 0,068 de Prime. El modelo shunyalabs/zero-stt-hinglish obtuvo 0,985 en la prueba de llamadas por escribir en Devanagari y no se incluye en la tabla.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,5 GB de pesos mas memoria de activaciones; cabe holgadamente en cualquier GPU con 2 GB o mas.
- GPU recomendadas: no requiere GPU; funciona en CPU. En GPU, cualquier modelo consumer (RTX 3060, RTX 4090) es mas que suficiente, y tambien A100/H100 si se busca throughput masivo.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna, e incluso en CPU.
- Opciones de despliegue: Transformers (pipeline de automatic-speech-recognition), whisper.cpp (recomendado, con archivos GGML q5_0 y q8_0), ONNX y transformers.js.
- Latencia y throughput: en un Apple M1 Pro (11,1 minutos de audio, 8 hilos, con `-nf`) el archivo q5_0 tarda 35 segundos, aproximadamente 19 veces tiempo real. Una grabacion de una hora se transcribe en unos 3 minutos.
- En whisper.cpp se recomienda usar `-l en` y `-nf` (desactivar el fallback de temperatura), ya que las lineas largas en Hinglish disparan la comprobacion de ratio de compresion y sin `-nf` la grabacion tarda unas 5 veces mas con la misma precision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER llamadas (norm.) | WER FLEURS hi (norm.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| altslate/whisper-small-hinglish | 244M | 30 s por segmento | 0,253 | 0,233 | Apache 2.0 | Hugging Face, GGML, ONNX |
| Oriserve/Whisper-Hindi2Hinglish-Prime | 1,55B | 30 s por segmento | 0,267 | 0,211 | no disponible en la informacion | Hugging Face |
| Oriserve/Whisper-Hindi2Hinglish-Swift | 74M | 30 s por segmento | 0,385 | 0,268 | no disponible en la informacion | Hugging Face |
| abhishekgautamm/whisper-tiny-hinglish | 39M | 30 s por segmento | 0,546 | 0,493 | no disponible en la informacion | Hugging Face |

El modelo destaca en audio telefonico real, donde supera a Prime pese a ser seis veces menor, mientras que Prime es mejor en habla leida (FLEURS). La licencia Apache 2.0 de este modelo es una ventaja frente a alternativas cuya licencia no se detalla en la informacion disponible.

## Limitaciones y advertencias

- Salida sin puntuacion y en minusculas; no genera mayusculas ni signos de puntuacion.
- No incluye etiquetas de hablante (diarizacion), por lo que no separa voces en una reunion.
- Los numeros se escriben como palabras habladas, no como digitos, lo que penaliza el WER bruto en ingles frente a Whisper original.
- El modelo se entreno con el token de idioma `en` para producir escritura romana; usarlo con otro token o configuracion puede degradar la salida.
- En whisper.cpp es necesario desactivar el fallback de temperatura (`-nf`); de lo contrario, el tiempo de proceso se multiplica por cinco en audio con lineas largas.
- Sesgos conocidos: no se documentan en la informacion disponible; al entrenarse sobre IndicVoices y LibriSpeech, puede reflejar sesgos de esos corpus (acentos, registros y hablantes concretos).
- Riesgo de alucinacion: no se cuantifica en la informacion disponible; como todo modelo Whisper, puede inventar texto en segmentos con silencio o ruido.
- Limitaciones de contexto e idioma: ventana de 30 segundos por segmento y solo cubre hi y en; no soporta otros idiomas de Whisper.
- El conjunto de prueba de llamadas comparte hablantes con el de entrenamiento (33 de 37), aunque en los 43 clips de hablantes no vistos los resultados se mantienen (0,250), lo que sugiere que no depende de reconocer voces.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los datasets de origen (IndicVoices CC BY 4.0 y LibriSpeech) si se redistribuye el modelo o los datos.
- Solo 45 descargas y 0 likes en el momento de la consulta; es un modelo reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/whisper-small-hinglish
- Modelo base: https://huggingface.co/openai/whisper-small
- whisper.cpp: https://github.com/ggml-org/whisper.cpp
- Oriserve Prime: https://huggingface.co/Oriserve/Whisper-Hindi2Hinglish-Prime
- Oriserve Swift: https://huggingface.co/Oriserve/Whisper-Hindi2Hinglish-Swift
- whisper-tiny-hinglish: https://huggingface.co/abhishekgautamm/whisper-tiny-hinglish
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Dataset LibriSpeech ASR: https://huggingface.co/datasets/openslr/librispeech_asr
