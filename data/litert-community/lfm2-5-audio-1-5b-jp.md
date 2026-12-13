# litert-community/LFM2.5-Audio-1.5B-JP

## Resumen

LFM2.5-Audio-1.5B-JP es un modelo multimodal de audio y lenguaje especializado en japones, desarrollado originalmente por LiquidAI y empaquetado por la comunidad litert-community para su despliegue en dispositivos edge mediante LiteRT-LM y LiteRT (el stack de inferencia on-device de Google AI Edge). El modelo resuelve el problema de la conversacion de voz a voz (speech-to-speech) completamente en local, sin necesidad de conexion a la nube, integrando reconocimiento de audio, razonamiento textual y sintesis de voz en un unico pipeline.

La arquitectura combina tres componentes: un backbone de texto hibrido LFM2.5-1.2B de 16 capas (10 convoluciones cortas con compuerta y 6 capas de atencion global GQA, con hidden de 2048 y vocabulario de 65.536 tokens), un encoder de audio NeMo FastConformer de 17 capas que convierte PCM de 16 kHz en 256 tokens de audio por ventana de 20,48 segundos, y un decodificador TTS basado en un RQ-Transformer Depthformer de 6 capas con 8 codebooks y un vocoder neuronal ISTFT a 24 kHz.

Su relevancia actual radica en que ofrece paquetes precompilados y verificados numericamente para aceleradores concretos: CPU portable via XNNPACK, TPU Google Tensor G6, NPU Qualcomm Snapdragon SM8850 (Hexagon HTP v81) y CPU Samsung Exynos 2600. Cada subgrafo NPU se compila en una unica particion con cero operaciones en fallback a CPU, lo que habilita inferencia de voz a voz de baja latencia en telefonos moviles de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: backbone de texto LFM2.5-1.2B (convoluciones cortas + atencion global GQA) + encoder NeMo FastConformer + TTS RQ-Transformer Depthformer + vocoder ISTFT |
| Parametros totales | 1.5B (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 20,48 s por chunk; cache KV de 2.048 tokens |
| Tipos de cuantizacion | int8 (pesos externos dynamic_wi8_afp32), fp16, bfloat16 |
| Idiomas soportados | Japones (ja) |
| Licencia | lfm1.0 (other) |
| Formato de pesos | .litertlm (LiteRT-LM), .tflite (LiteRT) |

## Arquitectura y entrenamiento

El backbone de texto es un modelo hibrido de 16 capas que alterna 10 capas de convolucion corta con compuerta y 6 capas de atencion global GQA, con dimension oculta de 2048 y vocabulario de 65.536 tokens. El encoder de audio es un NeMo FastConformer de 17 capas que procesa PCM de 16 kHz y produce 256 tokens de audio por ventana de 20,48 segundos, empleando pre-enfasis 2D, una matmul de validez triangular superior estatica y log-mel de doble ganancia; se conecta al backbone mediante un adaptador MLP en fp16.

La parte de sintesis de voz se compone de un Depthformer RQ-Transformer de 6 capas con 8 codebooks que genera codigos de audio paso a paso, seguido de un vocoder neuronal ISTFT a 24 kHz que convierte 64 tramas de codigos RVQ en 122.880 muestras PCM mediante solapamiento y suma de medio salto en 8 vias, sin operaciones TRANSPOSE_CONV. El empaquetado incluye innovaciones de fidelidad numerica para el acelerador Hexagon: los productos escalares int8 se acotan a <= 65.504 mediante reescalados exactos de potencias de dos, se usan PlainRMSNorm y PlainLayerNorm, y el log-mel aplica suelos de doble ganancia >= 2^-14 para evitar NaN por flush-to-zero en fp16. No se dispone de informacion sobre el volumen de tokens de entrenamiento ni sobre el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Conversacion de voz a voz (speech-to-speech) en japones completamente on-device.
- Reconocimiento y comprension de audio de entrada (audio-to-text) mediante el encoder FastConformer.
- Sintesis de voz (text-to-speech) con vocoder neuronal a 24 kHz.
- Generacion de texto y razonamiento en japones a traves del backbone LFM2.5-1.2B.
- Procesamiento multimodal audio-lenguaje en un unico pipeline integrado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al japones (ja).
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes de voz en dispositivos moviles: el modelo permite conversacion de voz a voz en japones sin conexion a la nube, aprovechando la NPU del Snapdragon SM8850 o la TPU del Tensor G6 para baja latencia y privacidad de datos.
- Traduccion e interpretacion local de audio japones: el pipeline audio-a-audio puede integrarse en aplicaciones de transcripcion y resintesis de voz para accesibilidad o subtitulado en tiempo real en dispositivos edge.
- Interfaces de voz para automocion: con un paquete de 1,47 GB para CPU y ventanas de audio de 20,48 s, es viable embarcar comandos de voz y dialogos cortos en sistemas con recursos limitados.
- Atencion al cliente en japones en kioscos o terminales: el modelo gestiona turnos de conversacion por voz localmente, reduciendo costes de infraestructura y cumpliendo requisitos de residencia de datos.
- Aplicaciones de lectura y sintesis para personas con discapacidad visual: el componente TTS con vocoder a 24 kHz permite convertir texto japones en voz de calidad en el propio dispositivo.
- Prototipado de pipelines de audio con LiteRT-LM: los subgrafos .tflite independientes (projector, decoder, vocoder) permiten a desarrolladores integrar solo la etapa de sintesis o reconocimiento segun necesidad.
- Investigacion en modelos hibridos convolucion-atencion: el backbone LFM2.5 sirve como banco de pruebas para estudiar el equilibrio entre capas convolucionales y de atencion global en tareas de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el paquete CPU ocupa 1,47 GB, el de Qualcomm SM8850 1,61 GB y el de Google Tensor G6 2,57 GB; se requiere memoria suficiente para el paquete completo mas el estado de inferencia (cache KV de 2.048 tokens).
- GPU recomendadas: no disponible; el empaquetado esta orientado a NPU y CPU, no a GPU de escritorio.
- Aceleradores soportados: Qualcomm Snapdragon SM8850 (Hexagon HTP v81), Google Tensor G6 TPU, CPU arm64 (XNNPACK) en Android, Linux y macOS, y CPU Samsung Exynos 2600 (s5e9965).
- Cabe en hardware consumer: si, en telefonos moviles de gama alta con los SoC indicados; no se documenta soporte para GPU consumer tipo RTX 4090.
- Opciones de despliegue: LiteRT-LM (formato .litertlm) y LiteRT (.tflite) mediante los repositorios google-ai-edge/LiteRT-LM y google-ai-edge/LiteRT; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card solo confirma offload del 100% en una unica particion NPU sin operaciones en CPU para los subgrafos objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|---|
| LFM2.5-Audio-1.5B-JP (este) | 1.5B | Ventana 20,48 s / KV 2.048 | Japones | lfm1.0 | .litertlm / .tflite | Audio-audio on-device con NPU |
| LiquidAI/LFM2.5-Audio-1.5B-JP (base) | 1.5B | no disponible | Japones | lfm1.0 | safetensors (original) | Modelo original sin empaquetar |
| Alternativas de audio-audio on-device | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en japones; no se garantiza un rendimiento adecuado en otros idiomas.
- La ventana de audio es de 20,48 segundos por chunk, lo que limita conversaciones de audio continuo sin segmentacion externa.
- Los paquetes estan compilados para aceleradores concretos (SM8850, Tensor G6, Exynos 2600, CPU arm64); su uso en otro hardware puede requerir recompilacion.
- La licencia lfm1.0 (other) impone condiciones especificas; es necesario revisar el archivo LICENSE antes de un uso comercial.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en respuestas de texto generadas a partir de audio ambiguo.
- No se documentan capacidades de tool calling, agentes ni modo thinking, por lo que no deben asumirse en produccion.
- La fidelidad numerica se ha validado en los aceleradores indicados; fuera de ellos pueden aparecer diferencias por flush-to-zero en fp16.
- El repo tiene 260 descargas y 0 likes, lo que sugiere una validacion comunitaria limitada.

## Enlaces

- Hugging Face (este empaquetado): https://huggingface.co/litert-community/LFM2.5-Audio-1.5B-JP
- Modelo base original: https://huggingface.co/LiquidAI/LFM2.5-Audio-1.5B-JP
- LiteRT-LM (repositorio): https://github.com/google-ai-edge/LiteRT-LM
- LiteRT (repositorio): https://github.com/google-ai-edge/LiteRT
