# dcx514ai/piper-tr-turkish-tts-medium

## Resumen

Piper TTS Türkçe (tr_TR, piper-tr) es un modelo de síntesis de voz (text-to-speech) para turco basado en la arquitectura VITS y exportado en formato ONNX para su uso con la librería Piper. Lo publica el usuario dcx514ai en Hugging Face y está pensado para generar voz offline, sin dependencia de servicios en la nube, con fonemización mediante espeak-ng en idioma `tr`. El modelo es de clase "medium", con aproximadamente 19,0 M de parámetros y una frecuencia de muestreo de 22050 Hz.

El checkpoint publicado corresponde al epoch 218 de un entrenamiento que sigue en curso, con dos voces identificadas: Can (voz de tipo masculino, speaker 0) y Ezgi (voz de tipo femenino, speaker 1). Se distribuye en tres formatos ONNX (fp32 de 77 MB, fp16 de 39 MB e int8 de 22 MB), acompañados de su configuración `.onnx.json` de Piper. Su relevancia radica en que cubre un hueco poco poblado: TTS turco ligero, cuantizable y ejecutable en CPU o GPU de forma local, con métricas de WER/CER publicadas por el autor.

La licencia está marcada como `other` y el propio autor indica que aún no está determinada, manteniendo el repositorio en acceso restringido hasta aclarar los derechos de uso de los datos de entrenamiento. Es, por tanto, un modelo en estado experimental y no apto todavía para producción sin revisar antes los términos legales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (clase medium de Piper) |
| Parametros totales | ~19,0 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | fp32, fp16, int8 (quantización dinámica) |
| Idiomas soportados | turco (tr) |
| Licencia | other (pendiente de determinar según el autor) |
| Formato de pesos | ONNX (`.onnx` + `.onnx.json` de configuración Piper) |
| Frecuencia de muestreo | 22050 Hz |
| Voces | 2: Can (speaker 0, masculina) y Ezgi (speaker 1, femenina) |
| Fonemizacion | espeak-ng, idioma `tr` |
| Tamano del repo | 0,2 GB |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

El modelo emplea VITS, una arquitectura generativa de extremo a extremo para síntesis de voz que combina un codificador de texto, un prior variacional y un decodificador de audio, entrenada de forma adversarial con un discriminador. Piper envuelve esta arquitectura para inferencia rápida y offline, exportando el grafo a ONNX y usando espeak-ng para convertir el texto turco en fonemas antes de la síntesis.

Los datos de entrenamiento declarados son 8.099 clips con un total aproximado de 23,6 horas de audio, repartidos entre las dos voces. El checkpoint publicado es el epoch 218, con `val_mel` de 0,4139 y `val_mos` de 3,0963. El autor señala que el mejor `val_mel` se alcanzó en el epoch 180 (0,4065) y el mejor `val_mos` en el epoch 195 (3,1197), pero esos checkpoints no se publicaron. Entre los epochs 127 y 226 no se observa una mejora clara en las métricas de validación, lo que sugiere que el entrenamiento está en meseta. Existe un checkpoint anterior, el epoch 157, archivado en `archive/ep157/`.

## Capacidades

- Síntesis de voz a partir de texto en turco con dos voces seleccionables (`-s 0` para Can, `-s 1` para Ezgi).
- Funcionamiento completamente offline mediante Piper y ONNX Runtime, sin llamadas a red.
- Tres niveles de precisión (fp32, fp16, int8) con distintos compromisos de tamaño, velocidad y calidad.
- Fonemización en turco mediante espeak-ng (`tr`), lo que permite manejar texto arbitrario en ese idioma.
- Salida de audio a 22050 Hz.
- Soporte multi-speaker (dos hablantes en el mismo modelo).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales: es exclusivamente un modelo TTS.

## Casos de uso

- Audiolibros y lectura de artículos en turco: el modelo convierte texto plano en audio a 22050 Hz con dos voces, suficiente para narración de documentos largos ejecutada localmente sin coste por petición.
- Asistentes de voz embebidos en dispositivos sin conexión: al ser un modelo ONNX de 22-77 MB, cabe en dispositivos con recursos limitados y permite respuestas habladas en turco sin depender de la nube.
- Atención al cliente con respuestas pregrabadas dinámicas: se puede integrar en un backend que genere mensajes personalizados en turco con la voz Ezgi, usando el formato fp32 para máxima calidad.
- Accesibilidad para personas con discapacidad visual: lectura de interfaces, notificaciones y contenidos en turco mediante Piper en escritorio o móvil.
- Generación de contenido para vídeo y redes sociales: producción de locuciones en turco con dos voces para prototipado rápido de guiones.
- Sistemas de navegación o avisos por voz en vehículos y kioscos: el modelo int8 (22 MB) permite ejecución en CPU con latencia aceptable para avisos cortos.
- Pruebas de integración de pipelines TTS en turco: útil como referencia para evaluar alternativas antes de decidir un proveedor comercial.

## Benchmarks y rendimiento

El autor publica métricas de WER y CER medidas sobre 40 frases de prueba en turco, transcribiendo la salida con Whisper large-v3 (idioma `tr`) y normalizando el texto antes de calcular las métricas.

| Formato | Voz | WER | CER |
|---|---|---|---|
| fp32 | Can | 1,51 % | 0,29 % |
| fp32 | Ezgi | 1,81 % | 0,45 % |
| fp16 | Can | 4,23 % | 1,07 % |
| fp16 | Ezgi | 3,32 % | 0,70 % |
| int8 | Can | 5,74 % | 0,99 % |
| int8 | Ezgi | 3,02 % | 0,78 % |

Como referencia, el checkpoint anterior (epoch 157) obtenía en fp32: Can 5,74 % / 1,24 % y Ezgi 3,63 % / 0,66 %. El autor advierte de que 40 frases es un conjunto pequeño, que las diferencias de pocos puntos no son estadísticamente concluyentes, que el propio ASR introduce errores y que no se realizó una prueba de escucha formal. También señala una contradicción: la métrica ASR favorece a Can en fp32, mientras que en escucha subjetiva el autor percibe a Ezgi como más natural y a Can con un timbre robótico y cierta distorsión.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo completo en fp32 ocupa 77 MB, en fp16 39 MB y en int8 22 MB. Con el runtime de ONNX y buffers intermedios, el consumo de memoria es de unos pocos cientos de MB.
- GPU recomendadas: cualquier GPU con soporte CUDA, incluidas RTX 4090, A100 y H100; el modelo no aprovecha su capacidad, pero funciona. Según el autor, fp32 es la variante CUDA más rápida medida.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en iGPU con ONNX Runtime.
- Despliegue: Piper (CLI o librería Python), ONNX Runtime (CPU o CUDA); también es compatible con integraciones que usen Piper como motor, como Home Assistant. No está pensado para vLLM, TGI ni llama.cpp, que son para modelos de lenguaje.
- Latencia y throughput: no se han publicado mediciones numéricas de latencia o throughput. El autor indica que int8 es aproximadamente 5 veces más lento que fp32 tanto en CPU como en GPU, y que fp16 es más lento que fp32 en CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Voces | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Piper TTS Türkçe (este modelo) | ~19,0 M | tr | 2 | ONNX (fp32/fp16/int8) | other (pendiente) | Hugging Face, acceso restringido |
| Piper TTS voces oficiales (p. ej. es_ES, en_US) | ~20-60 M según voz | varios | 1 por modelo | ONNX | MIT / otras según voz | Hugging Face, público |
| Coqui TTS (XTTS v2) | ~470 M | multilingüe | clonación de voz | PyTorch | Coqui Public Model License | Público, uso no comercial restringido |
| Meta MMS-TTS (turco) | ~36 M | tr entre otros | 1 | PyTorch | CC-BY-NC 4.0 | Público, no comercial |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia sin determinar: el autor indica explícitamente que los derechos de uso de los datos de entrenamiento no están aclarados y que el repositorio se mantiene privado hasta entonces. No debe usarse en producción comercial sin confirmación legal.
- Modelo en entrenamiento: el checkpoint publicado (epoch 218) no es el mejor en `val_mel` ni en `val_mos`; las métricas llevan estancadas desde el epoch 127-180.
- Calidad subjetiva desigual: el autor describe la voz Can con timbre robótico y distorsión, en contradicción con las métricas ASR, que la favorecen. La causa no está identificada.
- Evaluación limitada: solo 40 frases de prueba, sin prueba de escucha formal, y con Whisper como evaluador, lo que introduce errores propios del ASR.
- Cuantización con pérdida: fp16 e int8 empeoran el WER respecto a fp32 (hasta 5,74 % en int8) y son más lentos en CUDA según el autor.
- Cobertura lingüística restringida a turco; no hay soporte multilingüe.
- Sin control de prosodia, emoción ni estilo más allá de la elección de voz.
- Riesgo de artefactos y alucinaciones de audio en entradas atípicas (números, siglas, texto no turco), no medido en la información disponible.
- El pipeline TTS no gestiona contexto conversacional ni razonamiento; cualquier requisito de ese tipo debe resolverse en capas superiores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dcx514ai/piper-tr-turkish-tts-medium
- Muestras de audio (epoch 218, fp32): https://huggingface.co/dcx514ai/piper-tr-turkish-tts-medium/tree/main/samples/ep218
- Checkpoint anterior (epoch 157): https://huggingface.co/dcx514ai/piper-tr-turkish-tts-medium/tree/main/archive/ep157
- Repositorio de Piper (motor de inferencia): https://github.com/rhasspy/piper
- espeak-ng (fonemizador): https://github.com/espeak-ng/espeak-ng
