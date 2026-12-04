# baker76/wordalign-models

## Resumen

wordalign-models es un repositorio de conversión a ONNX de dos checkpoints de Whisper de OpenAI (whisper-base y whisper-large-v3-turbo), publicados por el usuario baker76. No se trata de un modelo entrenado o afinado por el autor: los pesos son los originales de OpenAI reescritos como grafos ONNX (opset 17) mediante el script `tools/export_whisper.py` de la librería wordalign. Su propósito es servir de motor de inferencia para wordalign, una biblioteca en C++ que realiza alineamiento forzado (forced alignment) para determinar en qué instante se pronuncia cada palabra de un texto conocido, y para las aplicaciones del propio autor (videogen entre ellas).

La relevancia del repositorio es de infraestructura más que de modelado: permite ejecutar Whisper en ONNX Runtime sin dependencia de Python, con salidas de atención cruzada expuestas, que es lo que el alineamiento forzado necesita para calcular marcas temporales por palabra. Incluye whisper-base en fp32 (296 MB) y whisper-large-v3-turbo en fp32 y fp16 (4,9 GB en total), con batch size 1 y una interfaz compatible con los exports `_timestamped` de onnx-community.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, con fecha de creación y actualización en diciembre de 2026. La licencia declarada es MIT y Apache-2.0 combinadas, heredadas de los checkpoints originales de OpenAI y de Hugging Face respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper de OpenAI), exportado a grafos ONNX (opset 17) |
| Parametros totales | no disponible (el autor no publica el recuento; whisper-base y whisper-large-v3-turbo son los checkpoints de OpenAI) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (ventana de audio de Whisper; el autor no la explicita) |
| Tipos de cuantizacion | fp32 (whisper-base y whisper-large-v3-turbo) y fp16 (solo whisper-large-v3-turbo); no se mencionan GGUF, int8 ni otras |
| Idiomas soportados | no disponible (el autor no declara lista de idiomas; hereda los de Whisper) |
| Licencia | MIT y Apache-2.0 (MIT para los pesos de OpenAI, Apache-2.0 para el checkpoint de Hugging Face del que se convirtio whisper-base) |
| Formato de pesos | ONNX (`onnx/encoder_model.onnx` y `onnx/decoder_model_merged.onnx`); sin safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper: un transformer encoder-decoder con atención cruzada entre el encoder de audio y el decoder de texto. El autor no entrena ni afina nada; su trabajo consiste exclusivamente en reescribir los pesos publicados por OpenAI como grafos ONNX de opset 17, conservando el tokenizer y los ficheros de configuración originales. La interfaz replica la de los exports `_timestamped` de onnx-community: `onnx/encoder_model.onnx` y `onnx/decoder_model_merged.onnx`, con la rama `use_cache_branch` a false cuando las claves y valores del encoder se construyen desde `encoder_hidden_states` y a true cuando se toman del pasado, siempre con batch size 1. La innovación relevante es la exposición de las salidas de atención cruzada, necesarias para el alineamiento forzado por palabra.

Los checkpoints de origen son whisper-base (revisión `e37978b`) y whisper-large-v3-turbo (revisión `41f01f3`). No se documentan datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO, porque el autor no entrena el modelo. La fidelidad numérica frente a los checkpoints de PyTorch se reporta en la model card: para whisper-base fp32, diferencia máxima de 8e-4 en la salida del encoder, 1,1e-4 en logits y 5e-6 en atenciones cruzadas; para whisper-large-v3-turbo fp32, 6e-3, 4e-4 y 1,4e-4 respectivamente; para whisper-large-v3-turbo fp16, 0,64, 0,03 y 0,025. Las transcripciones y marcas temporales coinciden con los exports de onnx-community en 32 de 32 grabaciones (base), 10 de 10 (large fp32) y 4 de 4 (large fp16), todas en CPU.

## Capacidades

- Reconocimiento automático de voz (ASR) mediante Whisper, con transcripción de audio a texto.
- Alineamiento forzado de palabras: dado un texto conocido, calcula el instante en que se pronuncia cada palabra usando las salidas de atención cruzada.
- Marcas temporales por palabra (word timestamps), que es el caso de uso central de la librería wordalign.
- Inferencia en C++ puro sobre ONNX Runtime, sin Python en tiempo de ejecución.
- Ejecución en CPU verificada; el autor indica que fp16 en GPU no se ha probado todavía.
- Transcripción con videogen usando whisper-large-v3-turbo (el autor señala que las marcas temporales de wordalign no mejoran con el modelo grande).
- Soporte multilingüe: no disponible como lista explícita; hereda las capacidades de Whisper de OpenAI.
- Tool calling, function calling, agentes y razonamiento multi-paso: no aplica, es un modelo ASR.

## Casos de uso

- Subtitulado automático con sincronización por palabra: se transcribe el audio con Whisper y se alinean las palabras del guion o de la transcripción para generar subtítulos con marcas temporales precisas, aprovechando las salidas de atención cruzada expuestas en los grafos ONNX.
- Karaoke y resaltado de texto sincronizado: la alineación forzada permite iluminar cada palabra en el momento exacto en que se pronuncia, integrándose en reproductores o aplicaciones de escritorio.
- Edición de vídeo asistida por transcripción: herramientas como videogen pueden localizar y cortar fragmentos a partir de palabras o frases concretas, usando whisper-large-v3-turbo para la transcripción y wordalign para los tiempos.
- Búsqueda y recuperación en archivos de audio y vídeo: indexar palabras con sus marcas temporales permite búsquedas de texto que devuelven el instante exacto del medio.
- Aplicaciones de escritorio o embebidas sin Python: al ejecutarse sobre ONNX Runtime en C++, encaja en binarios nativos donde no se quiere desplegar un entorno Python.
- Verificación de pronunciación y análisis fonético aproximado: comparar el texto esperado con los tiempos alineados permite detectar pausas, omisiones o desviaciones en lectura de guiones.
- Generación de datasets de audio etiquetado a nivel de palabra para entrenamiento posterior de modelos ASR o TTS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de fidelidad numérica frente a los checkpoints de PyTorch y coincidencia de transcripciones y marcas temporales con los exports de onnx-community:

| Modelo | Salida encoder | Logits | Atenciones cruzadas | Coincidencia de transcripcion |
| --- | --- | --- | --- | --- |
| whisper-base fp32 | 8e-4 | 1,1e-4 | 5e-6 | 32 de 32 grabaciones |
| whisper-large-v3-turbo fp32 | 6e-3 | 4e-4 | 1,4e-4 | 10 de 10 grabaciones |
| whisper-large-v3-turbo fp16 | 0,64 | 0,03 | 0,025 | 4 de 4 grabaciones |

## Requisitos de hardware

- VRAM estimada: whisper-base fp32 ocupa 296 MB de pesos; whisper-large-v3-turbo fp32 y fp16 suman 4,9 GB en el repositorio (cada variante ocupa aproximadamente la mitad de esa cifra). No se publican cifras de memoria en inferencia.
- GPU recomendadas: no disponible; el autor solo confirma ejecución en CPU y no ha probado fp16 en GPU.
- Consumer GPU: whisper-base en fp32 cabe con holgura en cualquier GPU consumer; whisper-large-v3-turbo en fp16 es plausible en tarjetas con 8 GB o más, aunque no está verificado por el autor.
- Despliegue: ONNX Runtime (obligatorio, es el runtime previsto); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles. El autor solo indica que todas las pruebas de fidelidad se hicieron en CPU y que fp16 en GPU no se ha intentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| baker76/wordalign-models (whisper-base) | no disponible | no disponible | ONNX | MIT y Apache-2.0 | Hugging Face |
| baker76/wordalign-models (whisper-large-v3-turbo) | no disponible | no disponible | ONNX (fp32 y fp16) | MIT | Hugging Face |
| openai/whisper-base | no disponible | no disponible | PyTorch (safetensors/bin) | MIT y Apache-2.0 | Hugging Face |
| openai/whisper-large-v3-turbo | no disponible | no disponible | PyTorch | MIT | Hugging Face |
| onnx-community exports `_timestamped` | no disponible | no disponible | ONNX | según checkpoint de origen | Hugging Face |

La comparativa se limita a los checkpoints de origen y a los exports de onnx-community, que son la referencia directa del autor. No se dispone de datos de benchmarks para comparar rendimiento ASR frente a alternativas.

## Limitaciones y advertencias

- No es un modelo nuevo: son conversiones de pesos de OpenAI; cualquier limitación de Whisper (sesgos, alucinaciones en audio ruidoso o silencioso, errores en acentos y dominios específicos) se hereda íntegramente.
- Riesgo de alucinación: Whisper puede generar texto plausible en segmentos sin habla o con ruido; el alineamiento forzado depende de que la transcripción sea correcta.
- Batch size fijo de 1 en la interfaz ONNX, lo que limita el throughput en procesamiento por lotes.
- Solo se ha verificado ejecución en CPU; fp16 en GPU no se ha probado y la fidelidad numérica de fp16 es notablemente peor (0,64 en la salida del encoder frente a 6e-3 en fp32).
- El autor advierte que las marcas temporales de wordalign no mejoran al usar whisper-large-v3-turbo frente a whisper-base, pese al mayor coste computacional.
- Lista de idiomas no declarada en la información disponible; conviene consultar la model card de Whisper para conocer la cobertura real.
- Licencia combinada MIT y Apache-2.0: es necesario revisar los ficheros `LICENSE` y `LICENSE-APACHE-2.0` de cada carpeta antes de uso comercial, ya que la licencia se aplica por subcarpeta y no de forma uniforme.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni de mantenimiento continuado.
- El tamaño del repo (5,1 GB) obliga a descargar selectivamente con `--include` para no traer ambas variantes si solo se necesita una.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/baker76/wordalign-models
- Modelo base whisper-base: https://huggingface.co/openai/whisper-base
- Modelo base whisper-large-v3-turbo: https://huggingface.co/openai/whisper-large-v3-turbo
- Repositorio de OpenAI Whisper: https://github.com/openai/whisper
- Librería wordalign (C++, referencia del autor): no disponible como enlace en la informacion proporcionada
- Exports `_timestamped` de onnx-community (referencia de interfaz): no disponible como enlace en la informacion proporcionada
