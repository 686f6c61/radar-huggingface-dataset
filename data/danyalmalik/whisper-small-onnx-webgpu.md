# danyalmalik/Whisper-Small-ONNX-WebGPU

## Resumen

Whisper-Small-ONNX-WebGPU es una exportación del modelo de reconocimiento automático del habla openai/whisper-small a grafos ONNX, diseñada específicamente para ejecutarse en el navegador mediante el backend WebGPU de ONNX Runtime Web. Lo publica el desarrollador danyalmalik como parte del proyecto Quick Inference, un runtime de inferencia web. El modelo resuelve el problema de ejecutar transcripción de audio multilingüe (16 kHz de entrada, texto de salida, 99 idiomas) íntegramente en el cliente, sin enviar audio a servidores externos.

La exportación no es una conversión directa: el autor ha reestructurado el modelo en dos grafos. El encoder procesa el log-mel de 30 segundos y calcula además las claves y valores de atención cruzada de todas las capas del decoder. El decoder opera paso a paso con caché key-value, sin depender de las clases de caché de transformers. Los pesos de las capas lineales y del embedding de tokens están cuantizados a 4 bits en bloques simétricos de 32, sin calibración.

Es relevante porque demuestra que un modelo ASR de tamaño pequeño (whisper-small, 244 millones de parámetros) puede cuantizarse agresivamente a 4 bits y ejecutarse en WebGPU manteniendo una precisión equivalente o ligeramente superior a la del modelo original en float32 sobre un conjunto de validación de LibriSpeech. El repositorio ocupa 0,2 GB, lo que lo hace viable para distribución web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), exportado como dos grafos ONNX separados (encoder + decoder con KV cache) |
| Parametros totales | no disponible (hereda de openai/whisper-small, 244 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de audio de 30 s (1500 posiciones de decoder, 3000 frames de mel) |
| Tipos de cuantizacion | 4 bits en capas lineales, embedding de tokens y las dos convoluciones de entrada del encoder; round-to-nearest, simetrica, bloques de 32; sin calibracion. Tensores de atencion (cross keys/values, past/present) en float32 |
| Idiomas soportados | 99 (heredados de Whisper); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder.onnx, decoder.onnx) mas tokenizer.json, tokenizer_config.json, generation_config.json, config.json, preprocessor_config.json |

## Arquitectura y entrenamiento

La arquitectura subyacente es el transformer encoder-decoder de Whisper Small de OpenAI, con 244 millones de parámetros. La modificación del autor consiste en dividir el modelo en dos grafos ONNX. El encoder recibe `input_features` float32 de forma `[1, mels, 3000]` (log-mel de 30 s, según WhisperFeatureExtractor) y produce, además de la representación del encoder, las claves y valores de atención cruzada `cross_key.{i}` y `cross_value.{i}` de forma `[1, heads, 1500, 64]` para cada capa del decoder. El decoder recibe `input_ids` int64 `[1, T]`, las claves y valores cruzados y el caché `past_key.{i}` / `past_value.{i}` float32 `[1, heads, P, 64]`, y devuelve `logits` float32 `[1, T, vocab]` junto con `present_key.{i}` y `present_value.{i}` de forma `[1, heads, P + T, 64]`. Las posiciones comienzan en P.

El autor no ha reentrenado el modelo: parte de los pesos de openai/whisper-small y los cuantiza sin calibración (round to nearest, simétrico, bloques de 32), aplicando 4 bits a las capas lineales, al embedding de tokens y a las dos convoluciones de entrada del encoder. Los tensores de atención se mantienen en float32. El decoder usa decodificación greedy equivalente a la de transformers: token `<|startoftranscript|>` (cuyos logits dan el idioma y la probabilidad de no-habla), después `<|language|><|transcribe|><|notimestamps|>` y un token por paso hasta `<|endoftext|>`, aplicando `suppress_tokens` y `begin_suppress_tokens` del generation_config.json. La exportación se realizó con `tools/export/export_whisper.py` del repositorio qi-runtime.

## Capacidades

- Reconocimiento automático del habla (ASR) sobre audio de 16 kHz, con salida de texto.
- Transcripción multilingüe: soporta 99 idiomas según la model card, con detección automática del idioma en el primer token generado.
- Detección de no-habla mediante la probabilidad asociada al token de inicio.
- Decodificación greedy con supresión de tokens configurada, equivalente a la de transformers.
- Inferencia en navegador mediante ONNX Runtime Web con backend WebGPU y también en CPU.
- Ejecución con caché key-value incremental en el decoder, lo que evita recalcular la atención pasada en cada paso.
- No soporta tool calling, function calling, razonamiento multi-paso ni visión; es un modelo exclusivamente ASR.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Transcripción en el navegador con privacidad por diseño: el audio se procesa en el cliente mediante WebGPU, sin enviar datos a un servidor, adecuado para aplicaciones de dictado o notas de voz en entornos con requisitos de privacidad.
- Subtitulado de reuniones o clases en tiempo casi real: procesando ventanas de 30 s de audio y encadenando el decoder con KV cache, se pueden generar transcripciones localizadas en la propia aplicación web.
- Herramientas de accesibilidad: transcripción de audio a texto en páginas web para usuarios con discapacidad auditiva, sin infraestructura de backend.
- Aplicaciones offline o de baja conectividad: al distribuirse como 0,2 GB de ONNX, puede cachearse en el navegador y funcionar tras la primera carga.
- Prototipado rápido de pipelines ASR: el formato ONNX permite integrar el modelo en aplicaciones de escritorio o servidores con ONNX Runtime, no solo en web.
- Análisis de audio en el borde (edge): procesamiento de grabaciones en dispositivos con GPU integrada compatible con WebGPU, reduciendo costes de cómputo en la nube.
- Evaluación comparativa de cuantización: sirve como referencia para estudiar el impacto de la cuantización 4 bits sin calibración en tareas ASR frente al modelo original en float32.

## Benchmarks y rendimiento

El autor reporta una evaluación sobre 73 clips de validación de LibriSpeech con decodificación greedy y el normalizador de texto inglés de Whisper:

| Modelo | Runtime | Precisión | Word error rate (WER) |
|---|---|---|---|
| openai/whisper-small original | transformers, float32 | float32 | 6,2 % |
| Whisper-Small-ONNX-WebGPU | ONNX Runtime, CPU | 4 bits (lineales, embedding, convoluciones) | 5,9 % |
| Whisper-Small-ONNX-WebGPU | Chrome con WebGPU | 4 bits | 5,9 % |

No se han publicado resultados de benchmarks estándar adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que es un modelo ASR y no de lenguaje general.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 0,2 GB; con los tensores de atención en float32 y el caché key-value, la huella en memoria durante la inferencia es del orden de varios cientos de MB, aunque no se especifica una cifra exacta.
- GPU recomendadas: cualquier GPU con soporte de WebGPU en el navegador (Chrome). En servidor, GPU compatibles con ONNX Runtime (por ejemplo, series A100, H100 o RTX 4090) no están documentadas específicamente para esta exportación.
- Cabe en GPU de consumo: sí, por el tamaño reducido del modelo y su cuantización a 4 bits; se ha validado en CPU y en Chrome con WebGPU.
- Opciones de despliegue: ONNX Runtime Web con backend WebGPU (caso principal), ONNX Runtime en CPU, y el runtime qi-runtime / Quick Inference del autor. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles; el autor solo indica que la velocidad es adecuada para "quick inference" sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper-Small-ONNX-WebGPU | 244 M (heredados) | ventanas de 30 s | ONNX (4 bits) | Apache 2.0 | Hugging Face, 0 descargas |
| openai/whisper-small | 244 M | ventanas de 30 s | PyTorch (safetensors/bin) | Apache 2.0 | Hugging Face, ampliamente usado |
| openai/whisper-base | 74 M | ventanas de 30 s | PyTorch | Apache 2.0 | Hugging Face |
| openai/whisper-medium | 769 M | ventanas de 30 s | PyTorch | Apache 2.0 | Hugging Face |

La comparativa se limita a la familia Whisper porque no se dispone de información sobre otras exportaciones ONNX/WebGPU comparables en los datos proporcionados. Frente a whisper-small original, la diferencia principal es el formato ONNX cuantizado a 4 bits y la orientación a navegador; el WER reportado es ligeramente inferior (5,9 % frente a 6,2 %) en la muestra evaluada.

## Limitaciones y advertencias

- Los archivos son modificados respecto al original: sus salidas son cercanas pero no idénticas a las de openai/whisper-small, según advierte el propio autor.
- La cuantización se realizó sin calibración, lo que puede degradar la precisión en dominios de audio distintos de LibriSpeech (ruido, acentos, audio telefónico).
- La evaluación reportada se limita a 73 clips de LibriSpeech en inglés; no hay validación publicada en los 99 idiomas declarados.
- Riesgo de alucinación inherente a Whisper: puede generar texto plausible en segmentos sin habla o con ruido, aunque el token de inicio aporta una probabilidad de no-habla.
- La decodificación es únicamente greedy; no se documentan beam search ni otras estrategias.
- El rendimiento depende del soporte de WebGPU del navegador; en navegadores sin WebGPU se recurre a CPU, con latencia presumiblemente mayor (no cuantificada).
- Licencia Apache 2.0, que permite uso comercial, pero al derivar de openai/whisper-small se mantienen las condiciones de la licencia original.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni mantenimiento comunitario.
- No es un modelo de lenguaje general: no sirve para generación de texto libre, código, matemáticas ni razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/danyalmalik/Whisper-Small-ONNX-WebGPU
- Modelo base: https://huggingface.co/openai/whisper-small
- Repositorio del runtime qi-runtime: https://github.com/mdanyalmalik/qi-runtime
- Proyecto Quick Inference: https://github.com/mdanyalmalik/quick-inf
