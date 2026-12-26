# litert-community/LFM3-Audio-2B-LiteRT

## Resumen

LFM3-Audio-2B-LiteRT es la conversión al formato LiteRT-LM de LFM3-Audio-2B, el modelo de audio de Liquid AI que acepta texto o voz como entrada y produce texto, voz o ambos. El paquete lo publica la comunidad litert-community y está pensado para inferencia totalmente local en dispositivos de borde: teléfonos Android (GPU y NPU), ordenadores con CPU y equipos Mac con GPU vía WebGPU. La versión convertida está cuantizada (decodificador int4 o int8, embedder int8, codificador de audio fp16) y ofrece una ventana de contexto reducida de 2.048 tokens en el paquete principal.

El problema que resuelve es llevar reconocimiento de voz, síntesis de voz, chat por voz y llamadas a herramientas a dispositivos sin conectividad, algo que hoy requiere o bien APIs en la nube o bien pilas de modelos separadas. Según la model card, en un Galaxy S26 (Snapdragon SM8850) el decodificador llega a 40,61 tokens/s en GPU y la síntesis de voz se genera a 0,40 s por segundo de audio (factor de tiempo real 0,44), con la primera muestra de audio a los 0,71 s. El modelo base declara 18 idiomas para transcripción, síntesis y traducción, mientras que el modo de conversación por voz solo está validado en inglés; esta conversión se ha verificado únicamente en inglés.

Es relevante ahora porque demuestra un flujo "any-to-any" de 2.000 millones de parámetros ejecutándose íntegramente en un móvil con pesos de 1,53 GB (GPU) o 2,03 GB (CPU), y porque incluye paquetes AOT precompilados para NPU de Qualcomm SM8850 y Google Tensor G6.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador tipo transformer de LFM3-Audio-2B (modelo base) con codificador de audio integrado y decodificador de profundidad para códecs de voz; empaquetado en LiteRT-LM |
| Parametros totales | No disponible en la información proporcionada (el nombre del modelo indica 2B) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE en esta ficha) |
| Longitud de contexto | 2.048 tokens (paquete principal `.litertlm`) |
| Tipos de cuantizacion | int4 (decodificador GPU, b128/c2048), int8 (decodificador CPU y embedder), fp16 (pesos lineales del codificador de audio), int8/fp32 en subgrafos de síntesis; paquetes de caché dividida y AOT NPU |
| Idiomas soportados | Verificado en inglés en esta conversión; el modelo base declara 18 idiomas (transcripción, síntesis y traducción) y conversación por voz solo en inglés |
| Licencia | lfm1.0 (licencia "other" del modelo base, archivo LICENSE incluido sin cambios) |
| Formato de pesos | `.litertlm` (LiteRT-LM), `.tflite` (subgrafos de audio, depth decoder, embedder y códec) |

## Arquitectura y entrenamiento

El modelo base, LFM3-Audio-2B de Liquid AI, es un modelo "any-to-any" que consume texto o audio y emite texto, audio o ambos. La conversión a LiteRT empaqueta en un único archivo `.litertlm` el decodificador cuantizado, el embedder, el codificador de audio, el tokenizador y la plantilla de chat; el tokenizador embebido es idéntico byte a byte al `tokenizer.json` del repositorio de origen. La generación de voz no se resuelve con LiteRT-LM, porque el siguiente token en modo voz es una suma de embeddings de 12 códecs, y por eso el repositorio distribuye cuatro grafos `.tflite` adicionales (proyección depth, pasada depth, embedder de fotograma y decodificador de códecs) que la aplicación debe encadenar en un bucle propio.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (RLHF/DPO) del modelo base en la información proporcionada. La conversión se realizó con `litert-torch` y `litert-lm-builder` 0.18.1 y se ejecuta con LiteRT 2.3.0 y LiteRT-LM 0.18.1; las mediciones publicadas corresponden al 29 y 31 de octubre de 2026. El repositorio ocupa 32,0 GB e incluye, además del paquete principal, versiones AOT optimizadas para la NPU del Snapdragon SM8850 (Galaxy S26) y del Google Tensor G6, y variantes portables de CPU con int8 dinámico.

## Capacidades

- Reconocimiento de voz (ASR): transcripción de audio a texto en ventanas de 30 s procesadas por el codificador de audio.
- Síntesis de voz (TTS): generación de voz por códecs (12 códecs por fotograma de 80 ms, salida a 24 kHz) mediante el bucle de subgrafos.
- Chat por voz: entrada de voz y respuesta en texto o voz (modo validado solo en inglés).
- Preguntas sobre grabaciones: razonamiento sobre el contenido de un archivo de audio.
- Traducción con el modelo base (18 idiomas declarados), aunque esta conversión solo se ha verificado en inglés.
- Llamadas a herramientas y función (tool calling), según la model card del modelo base.
- Procesamiento multimodal de entrada mixta texto/audio en el mismo prompt.
- Ejecución totalmente local y sin red en Android, CPU de PC y Mac con WebGPU.

## Casos de uso

- Transcripción local en móvil: grabar una reunión o nota de voz y transcribirla en el propio teléfono sin enviar audio a la nube, usando el `.litertlm` con LiteRT-LM 0.18.1 sobre GPU (94,4 ms por ventana de 30 s en Galaxy S26).
- Asistente de voz sin conexión: integrar el modelo en una aplicación Android que escucha y responde por voz con un bucle de síntesis que genera audio a 0,40 s por segundo de habla (RTF 0,44), adecuado para conducción o zonas sin cobertura.
- Accesibilidad en dispositivos de gama media: leer en voz alta texto o descripciones de imagen en un Pixel 8a combinando CPU para decodificador y NPU/GPU para códecs, con los paquetes AOT de Tensor G6.
- Preguntas sobre grabaciones: subir un audio de hasta 30 s por ventana y pedir resúmenes o datos concretos, aprovechando la ventana de contexto de 2.048 tokens para mantener varios turnos.
- Automatización de agentes en el dispositivo: usar tool calling para lanzar acciones locales (calendario, mensajería) a partir de comandos de voz, evitando latencia de red.
- Evaluación y prototipado de aplicaciones de voz: emplear los subgrafos `.tflite` y el manifiesto JSON para medir calidad y latencia de síntesis antes de portar el modelo a producción.
- Despliegue en hardware NPU: compilar y ejecutar el modelo en el Snapdragon SM8850 o en el Tensor G6 con los paquetes AOT incluidos en el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, WER) en la información disponible. Los únicos datos de rendimiento publicados son mediciones de inferencia en dispositivo:

| Tarea | Plataforma | Resultado |
|---|---|---|
| Texto: prefill 1.024 tokens + decodificación de 256 | Galaxy S26 (GPU) | Prefill 1.295,4 tok/s, decode 40,61 tok/s, primer token 0,81-0,82 s |
| Entrada de audio, ventana de 30 s | Galaxy S26 (GPU) | 94,4 ms por ventana (3,1 ms por segundo de audio) |
| Salida de voz | Galaxy S26 (decodificador CPU, depth NPU, códec GPU) | 0,40 s por segundo de voz (RTF 0,44), primer audio a 0,71 s |
| Texto corto | Pixel 8a (Tensor G3, GPU) | Respuesta correcta; codificador de audio funcional |
| Texto: prefill 1.024 + 256 | Mac (Apple M4 Max, GPU WebGPU) | Dato de prefill y decodificación no disponible (la tabla está truncada en la información proporcionada) |

## Requisitos de hardware

- VRAM/RAM: el archivo int4 para GPU pesa 1,53 GB y el int8 para CPU 2,03 GB; a esos pesos hay que sumar la caché KV de 2.048 tokens y los subgrafos de síntesis (entre 84,5 MB y 334 MB cada uno).
- GPU recomendadas: GPU del Snapdragon SM8850 (Galaxy S26), GPU del Tensor G3 (Pixel 8a) y GPU Apple de la serie M (validado en M4 Max con WebGPU). No se mencionan A100, H100 ni RTX 4090 en la información proporcionada.
- NPU: paquete AOT para Snapdragon SM8850 y Google Tensor G6.
- ¿Cabe en GPU de consumo? Si, en la iGPU de móviles de gama alta y en Apple Silicon; no hay datos para GPU de escritorio dedicadas.
- Opciones de despliegue: LiteRT-LM 0.18.1 sobre LiteRT 2.3.0 para el `.litertlm`; bucle de aplicación propio para la síntesis de voz con los `.tflite`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (el formato `.litertlm`/`.tflite` no es compatible con ellos).
- Latencia y throughput: 40,61 tok/s en decode y 1.295,4 tok/s en prefill en Galaxy S26 GPU; síntesis de voz a 0,40 s por segundo de audio con RTF 0,44.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| LFM3-Audio-2B-LiteRT | 2B (según nombre; totales no disponibles) | 2.048 tokens | Inglés verificado; 18 declarados en el base | lfm1.0 | LiteRT-LM (Android, CPU, Mac WebGPU) |
| LiquidAI/LFM3-Audio-2B (base) | 2B | No disponible | 18 idiomas declarados; chat por voz en inglés | lfm1.0 | Transformers / servidor |
| Otras alternativas de audio en borde | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de otros paquetes comparables en la información proporcionada.

## Limitaciones y advertencias

- Esta conversión solo se ha verificado en inglés; el resto de los 18 idiomas declarados del modelo base no están probados en la versión LiteRT.
- La ventana de contexto se reduce a 2.048 tokens en el paquete principal, lo que limita conversaciones y audios largos.
- La síntesis de voz requiere que la aplicación implemente su propio bucle con cuatro grafos `.tflite`; LiteRT-LM por sí solo no genera audio.
- Algunas combinaciones de paquetes están restringidas por hardware: los paquetes AOT NPU solo funcionan en Snapdragon SM8850 y Tensor G6.
- Licencia lfm1.0 ("other"): el uso comercial puede estar sujeto a condiciones; consúltese el archivo LICENSE antes de producción.
- Riesgo de alucinación y sesgos del modelo base: no se han publicado evaluaciones al respecto en la información proporcionada.
- El repositorio ocupa 32,0 GB por la acumulación de paquetes; conviene descargar solo el archivo necesario.
- La tabla de rendimiento en Mac está truncada en la información disponible; no hay cifras de decodificación en M4 Max.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litert-community/LFM3-Audio-2B-LiteRT
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Audio-2B
- Licencia: https://huggingface.co/litert-community/LFM3-Audio-2B-LiteRT/blob/main/LICENSE
- Archivo principal GPU (int4): https://huggingface.co/litert-community/LFM3-Audio-2B-LiteRT/blob/main/lfm3-audio-2b_int4_b128_c2048_h30.litertlm
- Archivo principal CPU (int8): https://huggingface.co/litert-community/LFM3-Audio-2B-LiteRT/blob/main/LFM3-Audio-2B_int8_ekv2048.litertlm
