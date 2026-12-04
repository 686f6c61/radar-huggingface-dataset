# CertEdge/whisper-base.en-onnx

## Resumen

`CertEdge/whisper-base.en-onnx` es una conversión a formato ONNX del modelo `openai/whisper-base.en` de OpenAI, publicada por el usuario CertEdge. Whisper es un sistema de reconocimiento automático del habla (ASR) entrenado por OpenAI sobre 680.000 horas de audio supervisado multilingüe, y la variante `.en` está especializada exclusivamente en inglés. Este repositorio no aporta un modelo nuevo, sino un empaquetado listo para su uso con la librería `@huggingface/transformers` (transformers.js) en su versión 4.3.2, con los pesos en formato ONNX y dos perfiles de cuantización predefinidos.

La relevancia de esta conversión es práctica: permite ejecutar Whisper base en JavaScript/TypeScript, tanto en Node.js como en navegador, sin depender de Python ni de PyTorch. El repositorio incluye el encoder y el decoder fusionado (con caché de pasado) en fp32, q8 y q4, con nombres de entrada y salida compatibles con `onnx-community/whisper-base.en`, lo que facilita el intercambio entre ambos paquetes.

El modelo base tiene 74 millones de parámetros, ventana de contexto de audio de 30 segundos por segmento y licencia Apache-2.0. El repo ocupa 0,3 GB e incluye los ficheros de configuración, tokenizador y normalizador necesarios para la pipeline de transformers.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper de OpenAI) |
| Parametros totales | 74 millones (modelo base de Whisper) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por segmento (ventana fija de Whisper) |
| Tipos de cuantizacion | fp32, q8 (dinámica, QUInt8/QInt8), q4 (MatMulNBits, block_size 32, simétrica) |
| Idiomas soportados | inglés (variante `.en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opsets 18); config y tokenizer en JSON |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper base en su variante inglesa: un transformer encoder-decoder con atención estándar, entrenado por OpenAI para transcripción de audio a texto. El encoder procesa espectrogramas mel de 80 canales sobre ventanas de 30 segundos y el decoder genera tokens de texto de forma autorregresiva con caché de pasado. La variante `.en` se entrenó sin datos multilingües, lo que mejora su precisión en inglés a costa de no soportar otros idiomas.

Esta conversión concreta se generó con `optimum-cli` (optimum 2.1.0, optimum-onnx 0.1.0, torch 2.15.0+cpu, transformers 4.57.6) usando la tarea `automatic-speech-recognition-with-past`, que produce un encoder y un decoder fusionado con caché. La cuantización q8 replica el script `quantize.py` de transformers.js con `ONNXQuantizer` en modo dinámico IntegerOps, `per_channel=False`, `reduce_range=False`, activaciones QUInt8 y pesos QUInt8 para el encoder (por sus convoluciones) y QInt8 para el decoder fusionado. La cuantización q4 aplica `MatMulNBitsQuantizer` con 4 bits, bloque de 32 y simetría sobre el decoder fusionado, manteniendo los embeddings en fp32. Los cuatro grafos comparten nombres de entrada y salida con `onnx-community/whisper-base.en`.

## Capacidades

- Transcripción de voz a texto en inglés sobre segmentos de audio de hasta 30 segundos.
- Reconocimiento robusto a ruido moderado y a distintos acentos del inglés, gracias al entrenamiento masivo de Whisper.
- Salida con puntuación y mayúsculas (el tokenizador incluye normalizador y tokens añadidos).
- Detección de idioma implícita en la variante `.en` (siempre asume inglés).
- Ejecución en Node.js mediante onnxruntime-node y en navegador mediante onnxruntime-web (aunque el autor solo verificó Node).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es exclusivamente ASR.
- No soporta visión, audio de entrada más allá del espectrograma mel ni generación de texto libre.
- No soporta otros idiomas distintos del inglés.

## Casos de uso

- Transcripción de reuniones y notas de voz en aplicaciones web: al ejecutarse en el navegador con transformers.js y onnxruntime-web, permite transcribir audio del micrófono sin enviar datos a un servidor, lo que resulta adecuado para aplicaciones de privacidad.
- Subtitulado automático de vídeos en inglés: el modelo procesa segmentos de 30 segundos y genera texto con puntuación, integrable en pipelines de postproducción en Node.js.
- Asistentes de voz para aplicaciones de escritorio Electron: la versión q8 (encoder 23 MB + decoder 53 MB) cabe en memoria y se ejecuta en CPU sin GPU dedicada.
- Búsqueda por voz en documentación técnica en inglés: transcripción en el cliente para alimentar un índice de búsqueda sin depender de APIs externas.
- Accesibilidad en formularios y aplicaciones web: dictado por voz en inglés con latencia baja en CPU, usando el perfil q8 como predeterminado de wasm.
- Prototipado rápido de pipelines ASR en JavaScript: el paquete replica la interfaz de `onnx-community/whisper-base.en`, lo que permite sustituir uno por otro sin cambiar el código de carga.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece fp32, q8 y q4 del mismo modelo para medir el compromiso entre precisión y tamaño en un mismo entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta una verificación cualitativa: con `@huggingface/transformers` 4.3.2 en Node (onnxruntime-node, CPU, `allowRemoteModels=false`) sobre dos clips de LibriSpeech del dataset `hf-internal-testing/librispeech_asr_dummy`, tanto el perfil q8 como el de encoder fp32 + decoder q4 devolvieron transcripciones correctas de ambas frases ("Mr. Quilter is the apostle of the middle classes..." y "Nor is Mr. Quilter's manner less interesting than his matter."). No se aportan métricas de WER, latencia ni throughput, y el autor indica que la ejecución en navegador aún no se ha probado.

## Requisitos de hardware

- VRAM estimada: no aplica en la configuración verificada, que se ejecuta en CPU. En GPU, el encoder fp32 ocupa unos 82 MB y el decoder q4 unos 123 MB; el perfil q8 completo ronda los 76 MB de pesos.
- GPU recomendadas: cualquier GPU con soporte de onnxruntime (CUDA o WebGPU); no se requieren A100 ni H100 para un modelo de 74 M de parámetros.
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4090, e incluso iGPU) y en CPU moderna sin GPU dedicada.
- Opciones de despliegue: `@huggingface/transformers` 4.3.2 con onnxruntime-node (Node.js) u onnxruntime-web (navegador); también es posible cargar los `.onnx` directamente con onnxruntime en Python si se respetan los nombres de entrada/salida.
- Latencia y throughput: no disponibles en la información proporcionada. El tamaño reducido de los grafos q8 sugiere latencias de decenas a cientos de milisegundos por segmento de 30 s en CPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| CertEdge/whisper-base.en-onnx | 74 M | 30 s de audio | en | Apache-2.0 | ONNX (fp32, q8, q4) | Hugging Face, 0 descargas |
| onnx-community/whisper-base.en | 74 M | 30 s de audio | en | Apache-2.0 | ONNX | Hugging Face, comunidad activa |
| openai/whisper-base.en | 74 M | 30 s de audio | en | Apache-2.0 | PyTorch (safetensors/bin) | Hugging Face, modelo original |
| openai/whisper-small.en | 244 M | 30 s de audio | en | Apache-2.0 | PyTorch | Hugging Face, mayor precisión a mayor coste |

La diferencia principal frente a `onnx-community/whisper-base.en` es el empaquetado: este repo usa el layout de `@huggingface/transformers` 4.3.2 con pesos en `onnx/` y nombres de grafo compatibles, mientras que el paquete de la comunidad sigue su propio esquema de ficheros. Frente al modelo original de OpenAI, la ventaja es la ejecución sin PyTorch; la desventaja es que no incluye los scripts de conversión de audio (feature extractor) más allá del `preprocessor_config.json`.

## Limitaciones y advertencias

- Solo inglés: la variante `.en` no transcribe otros idiomas y puede producir texto inventado si se le pasa audio en otra lengua.
- Ventana fija de 30 segundos: los audios más largos deben segmentarse manualmente; el modelo no gestiona contexto de audio arbitrariamente largo.
- Riesgo de alucinación en audio con ruido, silencios largos o música: Whisper puede generar frases plausibles no presentes en el audio.
- Sesgos conocidos del modelo base de OpenAI: mayor error en acentos no estadounidenses, habla con ruido de fondo y vocabulario técnico poco frecuente.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el mismo día (2026-12-04): no hay evidencia de uso en producción ni de mantenimiento continuado.
- La verificación se hizo solo en Node.js; el autor no ha probado la ejecución en navegador, por lo que el soporte wasm/web no está confirmado.
- Licencia Apache-2.0 permite uso comercial, pero conviene conservar los avisos de copyright del modelo base de OpenAI.
- El paquete no incluye los ficheros de audio de prueba ni scripts de evaluación; la reproducibilidad de las verificaciones depende de terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CertEdge/whisper-base.en-onnx
- Modelo base: https://huggingface.co/openai/whisper-base.en
- Paquete ONNX de referencia de la comunidad: https://huggingface.co/onnx-community/whisper-base.en
- Librería transformers.js: https://github.com/huggingface/transformers.js
- Documentación de optimum para exportación ONNX: https://huggingface.co/docs/optimum/exporters/onnx/overview
- Dataset de verificación: https://huggingface.co/datasets/hf-internal-testing/librispeech_asr_dummy
