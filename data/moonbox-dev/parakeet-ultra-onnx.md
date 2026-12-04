# moonbox-dev/parakeet-ultra-ONNX

## Resumen

Parakeet Ultra ONNX es una compilación en formato ONNX del modelo de reconocimiento automático del habla (ASR) Parakeet Ultra, desarrollado originalmente por Moondream como un ajuste posterior (post-training) sobre NVIDIA Parakeet TDT 0.6B v3. Esta versión la publica moonbox-dev y está pensada para inferencia en dispositivo mediante ONNX Runtime, con soporte para CPU, CUDA y DirectML. El paquete incluye tres grafos ONNX (encoder, decoder y joint) más un pequeño runtime en Python (`pipeline.py`) que gestiona la extracción de características y la decodificación TDT voraz.

El modelo conserva la arquitectura FastConformer-TDT, el tokenizador y los 0,6 mil millones de parámetros del modelo base, y añade soporte para 25 idiomas europeos con puntuación y mayúsculas incluidas. La entrada es audio mono a 16 kHz y la salida es texto transcrito. Su relevancia actual radica en que ofrece una alternativa cuantizada y portable (fp16, int8, int4) para desplegar ASR multilingüe en entornos sin GPU dedicada o con requisitos estrictos de latencia y tamaño.

El repositorio ocupa 2,4 GB e incluye las tres precisiones empaquetadas en carpetas separadas. Es un modelo derivado (quantized) del original de Moondream, con licencia CC-BY-4.0, lo que permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-TDT (transducer con decodificación TDT) |
| Parametros totales | 0,6 mil millones (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio dependiente de la longitud de entrada; frames de 10 ms) |
| Tipos de cuantizacion | fp16, int8, int4 |
| Idiomas soportados | 25 idiomas europeos (según model card del modelo base) |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (encoder.onnx, decoder.onnx, joint.onnx) + tokenizer.json + mel_filters.npy + pipeline.py |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura FastConformer-TDT, un transducer que combina un encoder convolucional-aumentado tipo Conformer con un decoder LSTM (red de predicción) y una red joint que produce la distribución sobre tokens. La decodificación es TDT (Token-and-Duration Transducer), que predice conjuntamente tokens y duraciones, lo que acelera la inferencia frente a transducers clásicos. La entrada son log-mel normalizados de 128 bandas con frames de 10 ms; el encoder devuelve una secuencia de 640 dimensiones tras la proyección al ancho del joint.

Parakeet Ultra es un ajuste posterior de NVIDIA Parakeet TDT 0.6B v3 realizado por Moondream, que añade multilingüismo (25 idiomas europeos), puntuación y mayúsculas. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. Esta compilación ONNX no reentrena el modelo: solo convierte los pesos a fp16, int8 e int4 y proporciona los grafos y el runtime de decodificación. La innovación destacable es la portabilidad a ONNX Runtime con precisiones reducidas y un pipeline en numpy que evita dependencias pesadas.

## Capacidades

- Reconocimiento automático del habla (ASR) sobre audio mono a 16 kHz.
- Transcripción multilingüe en 25 idiomas europeos.
- Generación de puntuación y mayúsculas en la salida.
- Decodificación TDT voraz integrada en `pipeline.py`.
- Ejecución en CPU, CUDA y DirectML mediante ONNX Runtime.
- Tres precisiones (fp16, int8, int4) para equilibrar tamaño y calidad.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo ASR).
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Transcripción de reuniones en local: el modelo procesa audio mono a 16 kHz y devuelve texto con puntuación y mayúsculas, adecuado para actas automáticas sin enviar datos a la nube gracias a su ejecución con ONNX Runtime en CPU.
- Subtitulado de vídeo multilingüe: con 25 idiomas europeos, se puede usar para generar subtítulos en pipelines de postproducción, eligiendo int8 para reducir el tamaño del encoder a 613,8 MB.
- Asistentes de voz en dispositivos embebidos: la versión int4 (encoder de 420,3 MB) permite desplegar ASR en hardware con recursos limitados usando DirectML o CPU.
- Dictado en aplicaciones de escritorio: integración mediante ONNX Runtime y `pipeline.py` para transcripción en tiempo real con latencia baja (RTF 0,025 en fp16 con CUDA).
- Análisis de llamadas de atención al cliente: transcripción por lotes de grabaciones para extraer texto y aplicar posteriormente análisis de sentimiento o búsqueda.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en entornos sin conectividad, usando la precisión int8 o int4 según el hardware.
- Investigación en ASR: comparación de precisiones cuantizadas frente al modelo PyTorch original, con métricas de WER y de coincidencia de transcripciones ya publicadas.

## Benchmarks y rendimiento

Resultados sobre el conjunto de evaluación de Moonbox (400 utterances de LibriSpeech test-clean de los 40 hablantes, más 200 utterances de AISHELL-1 para modelos que hablan chino), ejecutados en CUDA:

| Precision | WER | Transcripciones idénticas al original | Palabras leídas distinto | RTF (CUDA) |
|---|---|---|---|---|
| fp16 | 1,83 % | 400 de 400 | 0 % | 0,025 |
| int8 | 1,83 % | 381 de 400 | 0,09 % | 0,042 |
| int4 | 2,08 % | 309 de 400 | 0,47 % | 0,040 |

El modelo original en PyTorch obtiene un WER de 1,83 % en el mismo conjunto. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) por tratarse de un modelo ASR.

## Requisitos de hardware

- VRAM estimada: fp16 requiere aproximadamente 1,3 GB para el encoder más el decoder y joint (unos 1,26 GB en total de pesos); int8 alrededor de 650 MB; int4 alrededor de 450 MB.
- GPU recomendadas: cualquier GPU con soporte CUDA o DirectML; A100, H100, RTX 4090, RTX 3090 o superiores para máximo throughput. En fp16 con CUDA se observa RTF 0,025.
- Cabe en GPU de consumo: sí, en tarjetas con 2 GB o más de VRAM para fp16, y en 1 GB para int8/int4.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML) con el `pipeline.py` incluido; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a ASR).
- Latencia y throughput: RTF de 0,025 (fp16), 0,042 (int8) y 0,040 (int4) en CUDA, según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Contexto/entrada |
|---|---|---|---|---|---|
| Parakeet Ultra ONNX (este) | 0,6 B | 25 europeos | ONNX (fp16/int8/int4) | cc-by-4.0 | audio 16 kHz mono |
| NVIDIA Parakeet TDT 0.6B v3 | 0,6 B | multilingüe (inglés y europeos) | PyTorch | cc-by-4.0 | audio 16 kHz mono |
| Whisper large-v3 | 1,55 B | multilingüe amplio | PyTorch, ONNX, GGML | MIT | audio 16 kHz |
| Whisper small | 244 M | multilingüe | PyTorch, ONNX, GGML | MIT | audio 16 kHz |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada; los valores de WER solo están disponibles para Parakeet Ultra ONNX en el conjunto de Moonbox.

## Limitaciones y advertencias

- Es un modelo exclusivamente ASR: no genera texto libre, no razona ni soporta tool calling.
- Solo acepta audio mono a 16 kHz; otras frecuencias o canales requieren preprocesado.
- Los idiomas soportados son 25 europeos según el modelo base; no se garantiza cobertura fuera de ese conjunto.
- La cuantización int4 degrada la calidad: WER sube a 2,08 % y solo 309 de 400 transcripciones coinciden con el original.
- Riesgo de errores en audio con ruido, acentos no representados o solapamiento de hablantes (no se documenta mitigación).
- Licencia CC-BY-4.0: permite uso comercial con atribución; no se especifican restricciones adicionales.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria independiente.
- No se documentan sesgos específicos ni evaluación de robustez más allá del conjunto de Moonbox.

## Enlaces

- Hugging Face: https://huggingface.co/moonbox-dev/parakeet-ultra-ONNX
- Modelo base: https://huggingface.co/moondream/parakeet-ultra
- Repositorio de referencia de grafos y pipeline: https://huggingface.co/moonbox-dev/parakeet-tdt-0.6b-v3-ONNX
- NVIDIA Parakeet TDT 0.6B v3 (modelo original de NVIDIA): no disponible en la información proporcionada.
