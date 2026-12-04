# ceylonailabs/whisper-small-tamil-ggml

## Resumen

Whisper small · Tamil · whisper.cpp es una conversión al formato ggml del modelo de reconocimiento automático del habla (ASR) `vasista22/whisper-tamil-small`, desarrollado originalmente por Vasista Sai Lodagala en el Speech Lab del IIT Madras. Ceylon AI Labs publica esta copia cuantizada a 8 bits (`q8_0`) para su uso directo con whisper.cpp, sin reentrenamiento alguno: se trata del mismo modelo, con los pesos almacenados en 8 bits en lugar de 32.

El modelo resuelve la transcripción de audio en tamil (`ta`), un idioma con recursos limitados en comparación con el inglés, y lo hace en un tamaño compacto (unos 264 MB en el fichero ggml) que permite ejecución en CPU y en hardware modesto. La relevancia actual reside en que ofrece una vía práctica para desplegar ASR en tamil en entornos sin GPU y con requisitos de latencia ajustados, manteniendo la precisión del modelo original: la model card reporta un carácter error rate (CER) idéntico del 6,0 % en el split de test de FLEURS tamil tanto para el original de 16 bits como para esta copia de 8 bits.

La arquitectura subyacente es la de Whisper small de OpenAI (transformer encoder-decoder), afinada para tamil sobre el modelo base `openai/whisper-small`. El contexto de audio es el estándar de Whisper: ventanas de 30 segundos, aunque la model card advierte que el modelo rinde mejor con fragmentos cortos de unos 8 segundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small de OpenAI), afinado para tamil |
| Parametros totales | no disponible (Whisper small: aproximadamente 244 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de audio de 30 s (estandar de Whisper); rendimiento optimo con fragmentos de hasta ~8 s |
| Tipos de cuantizacion | q8_0 (8 bits); existe una copia q5_0 no publicada con CER del 6,8 % |
| Idiomas soportados | tamil (ta) |
| Licencia | Apache 2.0 |
| Formato de pesos | ggml (fichero `ggml-small-tamil-q8_0.bin`, 264.464.607 bytes) |

## Arquitectura y entrenamiento

El modelo es un Whisper small, es decir, un transformer encoder-decoder con atención completa, especializado en transcripción de audio a texto. El modelo original fue entrenado por Vasista Sai Lodagala (Speech Lab, IIT Madras) mediante fine-tuning de `openai/whisper-small` sobre datos de habla en tamil; su código de entrenamiento está disponible en el repositorio `whisper-finetune`. El cómputo fue financiado por la misión Bhashini del Ministerio de Electrónica y Tecnología de la Información (MeitY) del Gobierno de India.

Esta publicación concreta no reentrena nada: aplica el script `convert-h5-to-ggml.py` de whisper.cpp (versión b5907, commit `5eaee0cc9024eb9e9a99469199920c8b7f5cb9ec`) para generar un fichero ggml de 16 bits y después `whisper-quantize` para cuantizarlo a `q8_0`. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset; solo indica que el modelo se entrenó con los splits train y dev de FLEURS tamil y se evaluó en el split de test.

## Capacidades

- Transcripción de audio a texto en tamil (reconocimiento automático del habla).
- Funcionamiento en CPU mediante whisper.cpp, sin necesidad de GPU.
- Inferencia con pesos de 8 bits, con precisión equivalente al modelo original de 16 bits según la medición del autor.
- Soporte de la interfaz de línea de comandos `whisper-cli` de whisper.cpp.
- No se documentan capacidades de traducción, diarización, tool calling ni agentes en la información disponible.

## Casos de uso

- Transcripción de reuniones y entrevistas en tamil: el modelo convierte audio en texto con un CER del 6,0 % en FLEURS, adecuado para actas y subtítulos en entornos de habla tamil.
- Subtitulado de vídeo y audio: integrado en pipelines de whisper.cpp, permite generar subtítulos en tamil en servidores sin GPU, con un coste de infraestructura bajo.
- Procesamiento por lotes de archivos de audio largos: dividiendo el audio con Silero VAD en fragmentos de hasta 8 segundos, se puede transcribir horas de grabación en CPU de forma secuencial.
- Aplicaciones de accesibilidad: dictado y transcripción en tiempo real en dispositivos de gama baja, gracias al tamaño compacto del fichero ggml (264 MB).
- Investigación en ASR de bajos recursos: punto de partida reproducible para experimentos con tamil, con licencia Apache 2.0 y código de entrenamiento público.
- Despliegue en el borde (edge): al caber en memoria de dispositivos embebidos y ejecutarse en CPU, sirve para asistentes de voz locales en tamil sin conexión a la nube.

## Benchmarks y rendimiento

La model card reporta una única medición: CER sobre 50 grabaciones del split de test de Google FLEURS tamil, tras eliminar puntuación, una frase por grabación.

| Modelo | CER |
|---|---|
| Original (16 bits) | 6,0 % |
| Esta copia (q8_0, 8 bits) | 6,0 % |
| Copia q5_0 (no publicada) | 6,8 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el fichero de pesos ocupa 264 MB y la inferencia en CPU usa memoria RAM del orden de cientos de MB (estimación no confirmada en la información proporcionada).
- GPU recomendadas: no aplica; el formato ggml de whisper.cpp está pensado para CPU, aunque whisper.cpp puede usar aceleración GPU opcional.
- Cabe en cualquier equipo de consumo: portátiles, Raspberry Pi y dispositivos embebidos con suficiente RAM.
- Opciones de despliegue: whisper.cpp (herramienta `whisper-cli`), con el comando `whisper-cli -m ggml-small-tamil-q8_0.bin -l ta -nt -f speech.wav`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | CER (FLEURS tamil) | Licencia | Formato |
|---|---|---|---|---|---|
| ceylonailabs/whisper-small-tamil-ggml | no disponible (~244 M, sin confirmar) | 30 s (óptimo ~8 s) | 6,0 % (q8_0) | Apache 2.0 | ggml |
| vasista22/whisper-tamil-small (original) | no disponible (~244 M, sin confirmar) | 30 s | 6,0 % (16 bits) | Apache 2.0 | safetensors (Hugging Face) |
| openai/whisper-small | no disponible (~244 M, sin confirmar) | 30 s | no disponible para tamil | MIT | safetensors, ggml |

La comparación con otros modelos ASR específicos para tamil no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Con marcas de tiempo activadas, el modelo tiende a generar un token inicial espurio; la model card recomienda desactivarlas con `-nt`.
- Escribe aproximadamente una frase por ventana de 30 segundos, por lo que las grabaciones largas pierden la mayor parte del habla; es necesario trocear el audio en fragmentos de hasta ~8 segundos (por ejemplo, con Silero VAD).
- Solo soporta tamil; no se documenta multilingüismo.
- Riesgo de alucinación y errores en audio con ruido, acentos no representados en el entrenamiento o solapamiento de hablantes; no se detallan en la model card.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y la atribución a los autores originales.
- El modelo se entrenó con los splits train y dev de FLEURS tamil, por lo que la evaluación en el split de test es la única medición independiente reportada.
- No se han publicado datos sobre sesgos demográficos ni sobre el rendimiento en dominios distintos del corpus de evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ceylonailabs/whisper-small-tamil-ggml
- Modelo base: https://huggingface.co/vasista22/whisper-tamil-small
- Modelo Whisper small de OpenAI: https://huggingface.co/openai/whisper-small
- whisper.cpp: https://github.com/ggml-org/whisper.cpp
- Código de entrenamiento: https://github.com/vasistalodagala/whisper-finetune
- Speech Lab, IIT Madras: https://asr.iitm.ac.in/
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
