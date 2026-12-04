# moonbox-dev/GigaAM-Multilingual-v2-ONNX

## Resumen

GigaAM Multilingual v2 ONNX es una compilación en formato ONNX del modelo de reconocimiento automático del habla GigaAM Multilingual v2, desarrollado originalmente por Sber (ai-sage) y empaquetado por Moonbox para su ejecución en dispositivo con ONNX Runtime. El modelo base es un reconocedor de voz de arquitectura Zapformer con decodificación RNN-T y 776 millones de parámetros, entrenado para transcribir audio en 21 idiomas, entre ellos ruso, inglés, español, francés, alemán, kazajo, uzbeko y otras lenguas de Eurasia. Esta versión ONNX resuelve el problema de desplegar el modelo fuera de PyTorch, permitiendo inferencia en CPU, CUDA y DirectML con un runtime mínimo en Python y NumPy.

La compilación incluye dos precisiones: fp16 (con almacenamiento en fp16 y cálculo en fp32, 1,55 GB de pesos del encoder) e int4 (con MatMuls del encoder en 4 bits, 494,5 MB). El modelo acepta audio mono de 16 kHz y produce dos salidas independientes: una cabecera "e2e" que genera texto formateado con puntuación y mayúsculas, y una cabecera "raw" que produce texto plano en minúsculas. La selección de idioma se realiza mediante un vector one-hot de 32 dimensiones, con un modo automático en la posición 0.

La relevancia de esta ficha radica en que ofrece un reconocedor multilingüe de tamaño medio con licencia MIT, cuantizado para caber en hardware de consumo, y con una fidelidad verificada frente al modelo original: en la compilación fp16 el WER se mantiene idéntico (1,91 %) y las 400 transcripciones de prueba son idénticas al modelo PyTorch, mientras que la versión int4 degrada solo un 0,01 % de WER a cambio de reducir el tamaño de pesos en más de un 60 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer con decodificacion RNN-T (transducer) |
| Parametros totales | 776 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada con hop de 10 ms; contexto completo segun el exportador) |
| Tipos de cuantizacion | fp16 (almacenamiento fp16, calculo fp32) e int4 (MatMuls del encoder en 4 bits) |
| Idiomas soportados | 21: ruso, ingles, kazajo, kirguis, uzbeko, bielorruso, frances, espanol, bashkir, georgiano, armenio, rumano, turcomano, azeri, tayiko, aleman, italiano, neerlandes, polaco, portugues y tatar |
| Licencia | MIT |
| Formato de pesos | ONNX (encoder.onnx + encoder.onnx.data, advance.onnx) con tokenizadores SentencePiece y pipeline.py |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Zapformer, una variante de transformer optimizada para secuencias de audio, combinada con un decodificador RNN-T (transducer) que realiza decodificación greedy con un máximo de tres símbolos por fotograma. La compilación ONNX reproduce fielmente el exportador de contexto completo del modelo original (`to_onnx` en `modeling_gigaam.py`) y divide la inferencia en dos grafos: `encoder.onnx`, que recibe la señal log-mel de 64 canales con hop de 10 ms, la longitud y el vector de idioma, y devuelve las proyecciones de ambas cabeceras; y `advance.onnx`, que ejecuta el bucle de decodificación RNN-T greedy para las dos cabeceras simultáneamente.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card proporcionada se centra en la compilación ONNX y no en el entrenamiento del modelo base. La innovación técnica destacable de esta versión es la separación entre almacenamiento y cálculo en fp16 (pesos en fp16, operaciones en fp32), que preserva la precisión numérica del modelo original, y la cuantización int4 selectiva de las MatMuls del encoder, que reduce el tamaño sin afectar gravemente la calidad de transcripción. El pipeline en Python (`pipeline.py`, 4,8 kB) gestiona las características, el prompt y el bucle de decodificación en NumPy puro.

## Capacidades

- Reconocimiento automático del habla multilingüe en 21 idiomas, con detección automática de idioma mediante el slot 0 del vector de idioma.
- Dos cabeceras de salida: "e2e" con texto formateado (puntuación y mayúsculas) y "raw" con texto plano en minúsculas.
- Entrada de audio mono a 16 kHz con extracción de características log-mel de 64 canales y hop de 10 ms.
- Decodificación RNN-T greedy con hasta tres símbolos por fotograma, adecuada para transcripción en tiempo real.
- Ejecución en CPU, CUDA y DirectML mediante ONNX Runtime, sin dependencia de PyTorch en producción.
- Soporte de procesamiento por lotes (dimensión B en los tensores de entrada y salida).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y notas de voz en entornos de escritorio: la versión int4 (494,5 MB) cabe en memoria y se ejecuta en CPU con ONNX Runtime, permitiendo transcribir audio local sin enviar datos a la nube y con la cabecera "e2e" para obtener texto con puntuación listo para pegar en un documento.
- Subtitulado automático de vídeo en múltiples idiomas: el modelo cubre 21 lenguas y acepta audio de 16 kHz, por lo que puede integrarse en un pipeline que extraiga la pista de audio, la remuestree y genere subtítulos con la cabecera "raw" para formatos SRT o WebVTT.
- Atención al cliente por voz en ruso y lenguas de Eurasia: el soporte de kazajo, uzbeko, kirguís, tayiko y turcomano lo hace adecuado para centros de contacto en Asia Central, donde otros reconocedores comerciales tienen cobertura limitada.
- Transcripción en dispositivos empotrados o de borde: la compilación fp16 (1,55 GB) y la int4 (494,5 MB) permiten desplegar el modelo en equipos con GPU de consumo o incluso en CPU, con un RTF de 0,020-0,021 en CUDA según la benchmark del autor.
- Generación de actas y búsqueda de audio en archivos históricos: el modelo puede procesar grabaciones por lotes (dimensión B) y seleccionar el idioma manualmente mediante el vector one-hot cuando la detección automática no es fiable.
- Investigación en ASR multilingüe: al estar en ONNX con licencia MIT y con un pipeline en NumPy, sirve como base reproducible para experimentos de cuantización, comparación de precisiones o evaluación de WER en nuevos idiomas sin depender de PyTorch.

## Benchmarks y rendimiento

Los datos publicados por el autor en la model card corresponden a un conjunto propio de 400 enunciados de LibriSpeech test-clean (40 hablantes) y 200 enunciados de AISHELL-1 para modelos que hablan chino, medidos en CUDA:

| Precision | WER | Transcripciones identicas al original | RTF (CUDA) | Tamano de pesos del encoder |
|---|---|---|---|---|
| fp16 (fp16 storage / fp32 math) | 1,91 % | 400 de 400 | 0,020 | 1,55 GB |
| int4 (MatMuls 4 bits) | 1,92 % | 303 de 400 (0,75 % de palabras distintas) | 0,021 | 494,5 MB |

El modelo original en PyTorch obtiene un WER de 1,91 % en el mismo conjunto, por lo que la compilación fp16 no introduce degradación medible y la int4 añade solo 0,01 puntos porcentuales. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al tratarse de un modelo de ASR.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,6 GB para la versión fp16 y unos 0,5 GB para la int4, solo para los pesos del encoder; el consumo real depende del tamaño del lote y de la longitud del audio.
- GPU recomendadas: cualquier GPU con soporte CUDA o DirectML; el autor reporta RTF de 0,020-0,021 en CUDA, lo que indica que una GPU de gama media es suficiente para transcripción en tiempo real.
- Cabe en GPU de consumo: sí, tanto la fp16 como la int4 caben en tarjetas con 4 GB o más de VRAM (por ejemplo, RTX 3050, RTX 4060, GTX 1650) y la int4 puede ejecutarse incluso en CPU.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML) con el `pipeline.py` incluido; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: RTF de 0,020-0,021 en CUDA según el autor, es decir, unas 50 veces más rápido que tiempo real en esa configuración; no se publican cifras para CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Formato | WER (LibriSpeech test-clean) |
|---|---|---|---|---|---|---|
| GigaAM Multilingual v2 ONNX (este) | 776 M | 21 | no disponible | MIT | ONNX | 1,91 % (fp16 e int4) |
| Whisper large-v3 (OpenAI) | 1.550 M | ~99 | 30 s por ventana | MIT | PyTorch, ONNX, GGML | no disponible en la informacion |
| Whisper medium (OpenAI) | 769 M | ~99 | 30 s por ventana | MIT | PyTorch, ONNX, GGML | no disponible en la informacion |
| Vosk (modelos pequenos) | variable | variable | no disponible | Apache 2.0 | Kaldi/ONNX | no disponible en la informacion |

La comparación con Whisper es la más directa por tamaño (Whisper medium tiene 769 M de parámetros, prácticamente los mismos que GigaAM Multilingual v2), pero no se dispone de resultados de WER de Whisper en la información proporcionada, por lo que no se puede establecer una comparación numérica rigurosa. La ventaja diferencial de GigaAM es su cobertura de lenguas de Eurasia (kazajo, uzbeko, kirguís, tayiko, turcomano, bashkir, tatar) que Whisper cubre de forma desigual, y su empaquetado ONNX listo para ejecución en dispositivo con un pipeline mínimo.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; al ser un ASR entrenado presumiblemente con datos de múltiples regiones, puede presentar sesgos de acento, género o dialecto no cuantificados.
- Riesgo de alucinación en audio con ruido, silencios largos o habla solapada, habitual en modelos transducer; la decodificación greedy con hasta tres símbolos por fotograma puede generar repeticiones.
- La selección automática de idioma (slot 0) puede fallar en audios cortos o con cambio de idioma; se recomienda fijar el vector one-hot cuando el idioma es conocido.
- La versión int4 introduce un 0,75 % de palabras distintas respecto al original en la benchmark del autor; para aplicaciones con requisitos estrictos de fidelidad se recomienda la fp16.
- La licencia MIT del empaquetado permite uso comercial, pero conviene verificar la licencia del modelo base ai-sage/GigaAM-Multilingual-v2, ya que la model card del ONNX solo declara MIT para la compilación.
- No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las técnicas de alineación, lo que limita la evaluación de riesgos del modelo base.
- El modelo solo procesa audio mono a 16 kHz; no soporta vídeo, diarización de hablantes ni marcas de tiempo por palabra en la información disponible.

## Enlaces

- Modelo ONNX en Hugging Face: https://huggingface.co/moonbox-dev/GigaAM-Multilingual-v2-ONNX
- Modelo base en Hugging Face: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Repositorio del pipeline fp16: https://huggingface.co/moonbox-dev/GigaAM-Multilingual-v2-ONNX/blob/main/fp16/pipeline.py
- Repositorio del pipeline int4: https://huggingface.co/moonbox-dev/GigaAM-Multilingual-v2-ONNX/blob/main/int4/pipeline.py
- Configuracion del modelo: https://huggingface.co/moonbox-dev/GigaAM-Multilingual-v2-ONNX/blob/main/fp16/config.json
