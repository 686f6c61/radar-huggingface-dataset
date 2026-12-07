# litert-community/LFM2.5-Audio-1.5B-JP

## Resumen

LFM2.5-Audio-1.5B-JP es un modelo multimodal de audio a audio especializado en japones, desarrollado originalmente por LiquidAI y empaquetado por la comunidad litert-community para su despliegue en dispositivos de borde mediante LiteRT y LiteRT-LM. El modelo combina un backbone de texto hibrido LFM2.5-1.2B con un codificador de audio NeMo FastConformer y un decodificador TTS basado en RQ-Transformer, lo que le permite procesar voz de entrada y generar voz de salida de forma nativa.

La relevancia de este paquete reside en su orientacion a la inferencia totalmente local: los artefactos incluidos compilan el modelo para CPU (XNNPACK), la TPU de Google Tensor G6, la NPU Hexagon HTP v81 de Qualcomm Snapdragon SM8850 y la CPU del Samsung Exynos 2600. Segun la model card, todos los subgrafos orientados a NPU se compilan en una unica particion `DISPATCH_OP` sin operaciones de fallback en CPU, lo que es un hito tecnico para modelos de audio en silicio movil.

El modelo esta pensado para aplicaciones de voz en japones en tiempo real sobre hardware de consumo, sin depender de la nube. Su tamano de aproximadamente 1.5B parametros y su ventana de contexto de audio de 20.48 segundos por ventana lo sitúan en la categoria de modelos de voz en el dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida multimodal: backbone de texto LFM2.5-1.2B (10 convoluciones cortas con compuerta + 6 capas GQA globales) + codificador de audio NeMo FastConformer (17 capas) + adaptador MLP fp16 + TTS RQ-Transformer Depthformer (6 capas, 8 codebooks) + vocoder neuronal ISTFT a 24 kHz |
| Parametros totales | No disponible (backbone de texto 1.2B; tamano total del paquete ~1.5B segun denominacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens de cache KV; ventana de audio de 20,48 s (256 tokens de audio por ventana) |
| Tipos de cuantizacion | int8 (pesos externalizados `dynamic_wi8_afp32` en CPU; int8 en NPU), fp16 (adaptador de modalidad, codificador de audio nativo), bfloat16 (audio en Tensor G6) |
| Idiomas soportados | Japones (ja) |
| Licencia | lfm1.0 (licencia personalizada de LiquidAI, etiquetada como "other") |
| Formato de pesos | `.litertlm` (LiteRT-LM) y `.tflite` (LiteRT) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura multimodal en tres etapas. El backbone de texto es un LFM2.5-1.2B hibrido con 16 capas: 10 capas de convolucion corta con compuerta y 6 capas de atencion global con GQA, con dimension oculta de 2048 y vocabulario de 65.536 tokens. El codificador de audio es un NeMo FastConformer de 17 capas que procesa PCM a 16 kHz y produce 256 tokens de audio por ventana de 20,48 segundos, con pre-enfasis 2D, matmul estatico de validez triangular superior y log-mel de doble ganancia. Un adaptador MLP en fp16 conecta ambas modalidades.

La generacion de voz se realiza mediante un TTS RQ-Transformer Depthformer de 6 capas y 8 codebooks, seguido de un vocoder neuronal ISTFT a 24 kHz que convierte 64 tramas de codigos RVQ en una forma de onda PCM de 122.880 muestras mediante solapamiento y suma de medio salto en 8 vias, sin operaciones `TRANSPOSE_CONV`. El paquete incluye subgrafos separados para proyector TTS, decodificador TTS y vocoder, cada uno optimizado por backend (CPU, Qualcomm SM8850, Google Tensor G6).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. La model card destaca innovaciones de fidelidad numerica: todos los productos escalares int8 estan acotados a `<= 65.504` (maximo fp16) mediante reescalados potencia de dos, y se emplean `PlainRMSNorm`/`PlainLayerNorm` y suelos log-mel de doble ganancia `>= 2^-14` para evitar `NaN` por flush-to-zero en la HTP de Hexagon.

## Capacidades

- Conversion de voz a voz (speech-to-speech) en japones de forma nativa.
- Conversion de audio a audio (audio-to-audio) como pipeline principal.
- Reconocimiento y comprension de audio de entrada mediante el codificador FastConformer.
- Generacion de voz sintetica a 24 kHz mediante TTS con vocoder neuronal.
- Procesamiento multimodal audio-texto: el backbone de texto permite razonamiento sobre la representacion de audio.
- Ejecucion 100% en dispositivo con offload completo a NPU en Qualcomm SM8850 y Google Tensor G6.
- Soporte de cuantizacion int8 con fidelidad numerica verificada en silicio.
- No se ha documentado soporte explicito de tool calling, function calling ni modo de razonamiento multi-paso en la informacion disponible.
- Capacidad multilingue limitada al japones.

## Casos de uso

- Asistentes de voz locales en japones: el modelo puede gestionar conversaciones habladas de extremo a extremo en el dispositivo, sin enviar audio a la nube, gracias a su pipeline audio-to-audio y a su ventana de 20,48 s por turno.
- Subtitulacion y doblaje en tiempo real en movil: el codificador FastConformer transcribe audio de entrada y el TTS genera voz sintetica, adecuado para aplicaciones de accesibilidad en dispositivos Android con Snapdragon o Tensor.
- Interfaces de voz para automocion: el despliegue en NPU Hexagon HTP v81 permite integrar el modelo en sistemas embebidos del automovil con latencia baja y sin conectividad.
- Atencion al cliente telefónica automatizada en japones: el modelo puede gestionar turnos de voz multi-turno con contexto de 2.048 tokens KV, adecuado para centralitas IP con hardware de borde.
- Traduccion oral japones-ingles en el dispositivo: combinando el reconocimiento de audio con el backbone de texto, se puede construir un pipeline de traduccion local sin dependencia de servicios externos.
- Aplicaciones de lectura en voz alta y audiolibros: el TTS con vocoder ISTFT a 24 kHz genera voz de calidad para narracion de textos en japones en dispositivos de consumo.
- Prototipado de investigación en procesamiento de voz: los subgrafos `.tflite` independientes permiten experimentar con cada componente (codificador, proyector TTS, decodificador, vocoder) por separado en CPU o NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el paquete CPU ocupa 1,45 GB; el de Qualcomm SM8850, 1,60 GB; el de Google Tensor G6, 2,57 GB. La memoria de trabajo adicional depende del backend y del cache KV de 2.048 tokens.
- GPU recomendadas: no se documentan GPU de escritorio; el modelo esta orientado a CPU arm64, TPU Tensor G6 y NPU Hexagon HTP v81.
- Cabe en hardware de consumo: si, en dispositivos moviles con Snapdragon SM8850, Google Tensor G6 o Samsung Exynos 2600, y en CPU arm64 (Android, Linux, macOS) mediante XNNPACK.
- Opciones de despliegue: LiteRT-LM (`.litertlm`) y LiteRT (`.tflite`) con XNNPACK para CPU; compilacion AOT para NPU Qualcomm y TPU Google. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card indica offload del 100% en una unica particion para NPU, lo que sugiere latencia reducida, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Despliegue en dispositivo |
|---|---|---|---|---|---|
| LFM2.5-Audio-1.5B-JP (este) | ~1.5B | 2.048 tokens KV; 20,48 s audio | Japones | lfm1.0 | LiteRT-LM, LiteRT, NPU Qualcomm/Tensor |
| LiquidAI/LFM2.5-Audio-1.5B-JP (base) | ~1.5B | No disponible | Japones | lfm1.0 | Pesos originales, no empaquetados para LiteRT |
| Modelos de audio-audio comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre benchmarks ni sobre modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta japones; no es adecuado para otros idiomas sin un modelo especifico.
- La ventana de audio es de 20,48 segundos por procesamiento; conversaciones mas largas requieren segmentacion.
- El cache KV esta limitado a 2.048 tokens, lo que restringe el contexto de texto en conversaciones multi-turno.
- La licencia lfm1.0 es personalizada y puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE antes de desplegar en produccion.
- Riesgo de alucinacion inherente a los modelos generativos de texto y audio; en dominios especializados se recomienda validacion humana.
- No se documentan sesgos especificos, pero al estar entrenado principalmente en japones puede reflejar sesgos culturales y linguisticos de ese corpus.
- El rendimiento depende del backend: las versiones para NPU estan compiladas AOT para silicio concreto (SM8850, Tensor G6) y no son portables a otros chips.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su uso en flujos de automatizacion complejos.
- La fecha de creacion del repositorio (2026-12-07) y la ausencia de descargas y likes sugieren que el paquete es reciente y puede carecer de validacion comunitaria extensa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/LFM2.5-Audio-1.5B-JP
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-Audio-1.5B-JP
- LiteRT-LM (Google AI Edge): https://github.com/google-ai-edge/LiteRT-LM
- LiteRT (Google AI Edge): https://github.com/google-ai-edge/LiteRT
- Licencia: https://huggingface.co/litert-community/LFM2.5-Audio-1.5B-JP/blob/main/LICENSE
