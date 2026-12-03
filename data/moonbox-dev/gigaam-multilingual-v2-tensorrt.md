# moonbox-dev/GigaAM-Multilingual-v2-TensorRT

## Resumen

GigaAM Multilingual v2 TensorRT es una compilación en formato TensorRT del modelo de reconocimiento automático de voz GigaAM Multilingual v2, desarrollado originalmente por el laboratorio ai-sage (Sber) y empaquetado por moonbox-dev para GPUs NVIDIA RTX. Se trata de un sistema ASR de arquitectura Zapformer con decodificación RNN-T y 776 millones de parámetros, capaz de transcribir audio en 21 idiomas, entre ellos el ruso, el inglés, el español, el francés, el alemán y varias lenguas de Asia Central y el Cáucaso.

El modelo resuelve el problema de la transcripción multilingüe con un único modelo, ofreciendo dos cabezas de salida: una "e2e" que genera texto formateado con puntuación y mayúsculas, y otra "raw" que produce texto plano en minúsculas. La versión TensorRT sustituye los grafos ONNX por motores compilados, lo que reduce el tiempo real de inferencia (RTF) de 0,020 a 0,0081 según la model card, manteniendo idéntica precisión (WER del 1,91 % sobre 400 clips de LibriSpeech test-clean).

La relevancia de esta ficha radica en que ofrece un despliegue de ASR de alta eficiencia sin dependencia de PyTorch: los motores son compatibles a nivel de hardware (Ampere y posteriores, incluidas RTX 30, 40 y 50) y de versión (TensorRT 10.x desde 10.13), lo que simplifica la integración en producción. El repositorio ocupa 3,3 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer con decodificación RNN-T (dos cabezas de salida) |
| Parametros totales | 776 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | audio de 1 a 30 s por inferencia (T de 100 a 3000 frames, hop de 10 ms) |
| Tipos de cuantizacion | fp16 (con matemáticas en fp32); no hay int8 en esta build; el autor remite a la build ONNX int4 para ficheros más pequeños |
| Idiomas soportados | 21: ruso, inglés, kazajo, kirguís, uzbeko, bielorruso, francés, español, bashkir, georgiano, armenio, rumano, turcomano, azerí, tayiko, alemán, italiano, neerlandés, polaco, portugués y tártaro |
| Licencia | MIT |
| Formato de pesos | TensorRT engines (`.engine`) con ficheros auxiliares `config.json`, tokenizadores SentencePiece (`.model`) y `mel_filters.npy` |

## Arquitectura y entrenamiento

El modelo base es un reconocedor de voz Zapformer con decodificación RNN-T. La arquitectura se compone de un encoder que procesa características log-mel (64 bandas, hop de 10 ms) y un decodificador greedy RNN-T que genera hasta tres símbolos por frame. La entrada del encoder es `audio_signal` con forma [1, 64, T], junto con `length` y un vector de idioma one-hot de 32 dimensiones (`language_vector`), donde la posición 0 corresponde a "auto" y el resto sigue el orden definido en `config.json`. La salida del encoder son `encoded_len` y `head_outputs` con forma [2, 1, T/4, 320], una proyección por cabeza.

La versión TensorRT no reentrena el modelo: parte de la build ONNX fp16 del autor original, cuyos pesos del encoder se almacenan en fp16 pero se leen como fp32. Los casts se pliegan en pesos fp32, de modo que las matemáticas de los motores son fp32, también sin TF32, lo que explica que el motor del encoder ocupe 3,2 GB (el doble que el fichero ONNX). No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card no los detalla. La innovación técnica destacable es la compilación hardware-compatible y version-compatible, que evita recompilar por GPU o versión de TensorRT a costa de una ligera pérdida de velocidad frente a un motor optimizado para un único dispositivo.

## Capacidades

- Reconocimiento automático de voz (ASR) multilingüe en 21 idiomas con un único modelo.
- Dos cabezas de salida: "e2e" con puntuación, mayúsculas y formato, y "raw" con texto plano en minúsculas.
- Detección automática de idioma mediante el vector `language_vector` (slot 0 = "auto") o selección explícita por código.
- Procesamiento de audio mono a 16 kHz; el pipeline remuestrea otras frecuencias con soxr.
- Procesamiento de segmentos de 1 a 30 segundos por inferencia; grabaciones más largas deben dividirse previamente.
- Decodificación greedy RNN-T integrada en el grafo (`advance.engine`), con hasta tres símbolos por frame.
- Ejecución sin PyTorch: solo requiere TensorRT, Polygraphy, numpy, sentencepiece, soundfile y soxr.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y notas de voz: el modelo admite segmentos de hasta 30 segundos y 21 idiomas, por lo que puede transcribir conversaciones multilingües dividiendo el audio en bloques y seleccionando el idioma o dejando "auto".
- Subtitulado automático de vídeo: la cabeza "e2e" genera puntuación y mayúsculas, lo que reduce el postprocesado necesario para publicar subtítulos legibles.
- Atención al cliente con análisis de llamadas: el bajo RTF (0,0081 en RTX 3080 Laptop) permite transcribir llamadas en tiempo casi real para alimentar sistemas de análisis de sentimiento o control de calidad.
- Archivado y búsqueda de audio corporativo: al no depender de PyTorch y ser compatible con TensorRT 10.x, se puede desplegar en servidores con GPUs Ampere o superiores para indexar grandes volúmenes de grabaciones.
- Transcripción de contenido en lenguas de Asia Central y el Cáucaso (kazajo, kirguís, uzbeko, georgiano, armenio, etc.), un nicho poco cubierto por modelos ASR generalistas.
- Integración en pipelines de accesibilidad: generación de transcripciones en directo para personas con discapacidad auditiva en entornos con GPU RTX 30/40/50.
- Preprocesado para sistemas de análisis de voz: la salida "raw" en minúsculas sirve como entrada limpia para modelos de NLP posteriores (clasificación, extracción de entidades).

## Benchmarks y rendimiento

| Metrica | GigaAM Multilingual v2 TensorRT (fp16) | Build ONNX fp16 (referencia) |
|---|---|---|
| WER (LibriSpeech test-clean, 400 clips, inglés, cabeza e2e) | 1,91 % | 1,91 % |
| Transcripciones idénticas | 400 de 400 | 400 de 400 |
| RTF (RTX 3080 Laptop GPU) | 0,0081 | 0,020 |

Los datos proceden de la model card del autor. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que se trata de un modelo ASR y no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: el motor del encoder ocupa 3,2 GB en disco y el del decodificador 70,4 MB; se recomienda al menos 6-8 GB de VRAM para margen de activaciones y buffers de TensorRT.
- GPU recomendadas: cualquier GPU Ampere o posterior (RTX 30, 40 y 50 series, A100, H100); los motores están compilados como hardware-compatible para Ampere y más recientes.
- Cabe en GPUs de consumo: sí, en RTX 3060 y superiores; el benchmark se realizó en una RTX 3080 Laptop.
- Opciones de despliegue: TensorRT 10.13 o superior mediante `tensorrt-cu12` o `tensorrt-lean-cu12`, junto con Polygraphy, numpy, sentencepiece, soundfile y soxr. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: RTF de 0,0081 en RTX 3080 Laptop, es decir, aproximadamente 123 veces más rápido que el tiempo real en ese hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| GigaAM Multilingual v2 TensorRT (este) | 776 M | 1-30 s de audio | 21 | MIT | TensorRT engine |
| GigaAM Multilingual v2 (ONNX, ai-sage) | 776 M | 1-30 s de audio | 21 | MIT | ONNX |
| Whisper large-v3 (OpenAI) | 1,55 B | 30 s de audio | ~99 | MIT | safetensors, GGUF, etc. |
| Whisper large-v3-turbo (OpenAI) | 809 M | 30 s de audio | ~99 | MIT | safetensors, GGUF, etc. |

La comparativa con Whisper se basa en conocimiento general de esos modelos, no en datos proporcionados en la información de origen; los valores de parámetros y contexto de Whisper no proceden de la model card. No se dispone de benchmarks comparativos directos entre GigaAM y Whisper en la información disponible.

## Limitaciones y advertencias

- El modelo solo procesa segmentos de 1 a 30 segundos; las grabaciones más largas deben dividirse manualmente antes de la inferencia.
- La entrada debe ser audio mono a 16 kHz; otras frecuencias requieren remuestreo con soxr.
- No hay build int8 en este repositorio; para reducir tamaño se remite a la build ONNX int4 del autor original.
- Los motores están compilados para Ampere y posteriores; no funcionan en GPUs anteriores (Turing, Pascal, etc.).
- Requieren TensorRT 10.x desde 10.13; versiones anteriores no son compatibles.
- No se documentan sesgos conocidos ni tasas de alucinación específicas en la model card.
- El rendimiento en idiomas distintos del inglés no está cuantificado en la información disponible; el único benchmark publicado es sobre LibriSpeech test-clean en inglés.
- La licencia MIT permite uso comercial, pero se recomienda verificar las condiciones del modelo base ai-sage/GigaAM-Multilingual-v2 y de los datos de entrenamiento originales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moonbox-dev/GigaAM-Multilingual-v2-TensorRT
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Fichero de licencia: https://huggingface.co/moonbox-dev/GigaAM-Multilingual-v2-TensorRT/blob/main/fp16/LICENSE
- Motor del encoder: https://huggingface.co/moonbox-dev/GigaAM-Multilingual-v2-TensorRT/blob/main/fp16/encoder.engine
- Motor del decodificador: https://huggingface.co/moonbox-dev/GigaAM-Multilingual-v2-TensorRT/blob/main/fp16/advance.engine
- Pipeline TensorRT: https://huggingface.co/moonbox-dev/GigaAM-Multilingual-v2-TensorRT/blob/main/fp16/pipeline_trt.py
- Runner TensorRT: https://huggingface.co/moonbox-dev/GigaAM-Multilingual-v2-TensorRT/blob/main/fp16/trt_runner.py
