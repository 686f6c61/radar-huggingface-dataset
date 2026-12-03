# KhanUmirzakoff/zehnova-uzbek-stt-gguf

## Resumen

zehnova-uzbek-stt-gguf es una conversión a formato GGUF del modelo de reconocimiento automático de voz Jonibek21/Zehnova-Uzbek-STT, un fine-tune de Whisper medium especializado en uzbeko. Lo publica el usuario KhanUmirzakoff y su propósito es hacer el modelo desplegable en transcribe.cpp, el motor de inferencia ligado a la aplicación de dictado Shivir. La conversión y la cuantización a Q8_0 las ha realizado el propio publicador; los pesos, el entrenamiento y el crédito pertenecen a los autores originales.

El modelo resuelve un nicho concreto: transcripción de audio en uzbeko con un Whisper medium afinado, empaquetado para ejecución local eficiente. Con 763.874.400 parámetros y un único fichero GGUF de unos 831 MB, está pensado para integrarse en aplicaciones de dictado y transcripción sin depender de infraestructura de servidor.

Es relevante ahora porque el uzbeko es un idioma con poca cobertura en los modelos ASR generalistas, y esta conversión ofrece una vía práctica de despliegue local en un runtime específico (transcribe.cpp). No obstante, la información publicada es escasa: la model card se limita a describir la conversión y las instrucciones de decodificación, sin detallar el dataset de entrenamiento ni resultados de benchmarks del fine-tune.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo Whisper (base: openai/whisper-medium) |
| Parametros totales | 763.874.400 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper medium: 30 s por segmento, no confirmado en la model card) |
| Tipos de cuantizacion | Q8_0 (unico fichero publicado) |
| Idiomas soportados | uzbeko (uz) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (zehnova-uzbek-stt-Q8_0.gguf, 831.537.856 bytes) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper medium de OpenAI, un transformer encoder-decoder para reconocimiento automático de voz, sobre el que Jonibek21 realizó un fine-tune para uzbeko. El publicador de esta versión GGUF no aporta detalles sobre el dataset de entrenamiento, el número de horas de audio, la composición de los datos ni si hubo etapas de ajuste adicionales; esa información correspondería a la model card del modelo base, que no se ha proporcionado.

La innovación de esta publicación es puramente de empaquetado: conversión de safetensors a GGUF mediante `convert-whisper.py` de transcribe.cpp y cuantización a Q8_0 con `transcribe-quantize`. Los ficheros auxiliares que el fine-tune no incluye (`tokenizer.json`, `preprocessor_config.json`, `generation_config.json`) se tomaron de openai/whisper-medium. La model card indica además que la decodificación debe forzar el idioma a uzbeko (`uz`) porque la autodetección no es fiable, y que conviene desactivar los tokens de timestamp: en FLEURS uz dev, la decodificación con timestamps costó hasta 16 puntos de WER a algunos de estos fine-tunes.

## Capacidades

- Transcripción de voz a texto en uzbeko (pipeline automatic-speech-recognition).
- Procesamiento de audio en segmentos conforme a la ventana nativa de Whisper medium.
- Ejecución local mediante transcribe.cpp, sin dependencia de servicios en la nube.
- Decodificación con idioma forzado a `uz` y sin tokens de timestamp (recomendación explícita del autor).
- No se documentan capacidades de traducción, diarización, tool calling ni razonamiento multi-paso.
- No se documentan capacidades multimodales más allá del audio de entrada.

## Casos de uso

- Dictado por voz en uzbeko: integrado en la aplicación Shivir mediante transcribe.cpp, el modelo convierte voz a texto en local, lo que encaja con su propósito original de publicación.
- Transcripción de reuniones y notas de voz: al ejecutarse en local con un fichero de 831 MB, permite transcribir grabaciones en uzbeko sin enviar audio a terceros.
- Subtitulado de contenido audiovisual en uzbeko: el modelo puede generar texto a partir de pistas de audio para vídeos, con la salvedad de que la decodificación sin timestamps exige segmentar el audio externamente.
- Archivado y búsqueda de material oral: transcripción por lotes de entrevistas o archivos sonoros en uzbeko para indexarlos y hacerlos consultables.
- Aplicaciones de accesibilidad: entrada por voz para usuarios uzbekoparlantes en herramientas de escritura, aprovechando el despliegue ligero en CPU o GPU modesta.
- Prototipado de ASR en uzbekos: base para evaluar la calidad del fine-tune antes de invertir en infraestructura, dado su tamaño reducido y su licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona de forma cualitativa que la decodificación con tokens de timestamp puede costar hasta 16 puntos de WER en FLEURS uz dev, sin aportar cifras absolutas.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q8_0 ocupa unos 831 MB; con overhead de runtime, cabría en torno a 1-2 GB de memoria, aunque no se publican cifras oficiales.
- GPU recomendadas: no disponibles. Por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) debería albergarlo con holgura; también es viable en CPU.
- Cabe en GPU consumer: sí, por el tamaño del fichero, aunque no se confirma oficialmente.
- Opciones de despliegue: transcribe.cpp (runtime objetivo declarado). Otros runtimes GGUF no se mencionan en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| zehnova-uzbek-stt-gguf | 763.874.400 | no disponible | uz | Apache-2.0 | GGUF (Q8_0) |
| openai/whisper-medium | 769 M (aprox.) | ventana de audio de 30 s | multilingue | Apache-2.0 | safetensors |
| Jonibek21/Zehnova-Uzbek-STT | no disponible | no disponible | uz | Apache-2.0 | safetensors |

La comparación se limita a los datos disponibles: whisper-medium es el modelo base multilingüe del que deriva el fine-tune, y Jonibek21/Zehnova-Uzbek-STT es el modelo original en safetensors. No hay datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- Solo soporta uzbeko; la autodetección de idioma es poco fiable según el autor y debe forzarse a `uz`.
- La decodificación con tokens de timestamp degrada el WER (hasta 16 puntos en FLEURS uz dev según la model card); conviene desactivarlos.
- No se documentan sesgos, tasas de alucinación ni evaluación de robustez del fine-tune.
- La calidad depende enteramente del fine-tune original de Jonibek21, cuyos detalles de entrenamiento no se han proporcionado.
- Licencia Apache-2.0: permite uso comercial, pero exige mantener los avisos de atribución correspondientes a los autores originales.
- Es una conversión de terceros: el publicador no es el autor del modelo base y no ofrece garantías sobre la fidelidad de la cuantización.
- Runtime objetivo específico (transcribe.cpp); la compatibilidad con otras herramientas GGUF no está confirmada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KhanUmirzakoff/zehnova-uzbek-stt-gguf
- Modelo base: https://huggingface.co/Jonibek21/Zehnova-Uzbek-STT
- Whisper medium (origen de ficheros auxiliares): https://huggingface.co/openai/whisper-medium
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
