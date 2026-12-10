# litert-community/LFM2.5-Audio-1.5B-JP

## Resumen

LFM2.5-Audio-1.5B-JP es un modelo multimodal de audio y lenguaje especializado en japones, desarrollado originalmente por LiquidAI y empaquetado por la comunidad litert-community para su ejecucion en dispositivos edge mediante LiteRT y LiteRT-LM. El modelo combina un backbone de texto hibrido LFM2.5-1.2B, un codificador de audio NeMo FastConformer y un decodificador TTS basado en RQ-Transformer con vocoder neuronal, lo que le permite realizar tareas de speech-to-speech y audio-to-audio directamente en hardware movil sin conexion a la nube.

La relevancia de este empaquetado reside en su optimizacion para aceleradores de hardware especificos: incluye variantes compiladas AOT para la NPU Hexagon HTP v81 del Qualcomm Snapdragon SM8850 y para la TPU del Google Tensor G6, con un 100% de offload en una unica particion NPU y cero operaciones de fallback en CPU. Ademas, ofrece una version portable para CPU via XNNPACK, lo que lo convierte en una opcion practica para aplicaciones de asistente de voz en japones en telefonos Android de gama alta.

El modelo tiene aproximadamente 1.500 millones de parametros en su configuracion completa, con una ventana de contexto de 2.048 tokens en la cache KV, y se distribuye bajo licencia LFM1.0 con pesos en formato `.litertlm` y `.tflite`. Su enfoque en el idioma japones y su pipeline audio-to-audio lo posicionan como una pieza clave para interfaces conversacionales por voz en el mercado japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal audio-lenguaje: backbone de texto hibrido LFM2.5-1.2B (16 capas: 10 convoluciones cortas con compuerta, 6 capas GQA globales) + codificador de audio NeMo FastConformer (17 capas) + adaptador MLP fp16 + decodificador TTS RQ-Transformer Depthformer (6 capas, 8 codebooks) + vocoder neuronal ISTFT a 24 kHz |
| Parametros totales | Aproximadamente 1.500 millones (1.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens de cache KV (ekv2048) |
| Tipos de cuantizacion | int8 (pesos externalizados `dynamic_wi8_afp32`), fp16 para adaptadores y encoder de audio en NPU; variantes bfloat16 en TPU Tensor G6 |
| Idiomas soportados | Japones (ja) |
| Licencia | LFM1.0 (licencia personalizada de LiquidAI, etiquetada como "other") |
| Formato de pesos | `.litertlm` (LiteRT-LM) y `.tflite` (LiteRT) |

## Arquitectura y entrenamiento

La arquitectura se compone de tres modulos diferenciados. El backbone de texto es un modelo hibrido LFM2.5-1.2B de 16 capas que alterna 10 capas de convoluciones cortas con compuerta y 6 capas de atencion global con GQA (Grouped Query Attention), con una dimension oculta de 2.048 y un vocabulario de 65.536 tokens. El codificador de audio es un NeMo FastConformer de 17 capas que procesa PCM a 16 kHz y genera 256 tokens de audio por ventana de 20,48 segundos, empleando pre-enfasis 2D, una matmul de validez triangular superior estatica y log-mel de doble ganancia. La salida del codificador pasa por un adaptador MLP en fp16 antes de integrarse en el backbone de texto.

Para la sintesis de voz, el modelo emplea un decodificador TTS de 6 capas y 8 pasos basado en RQ-Transformer Depthformer, que genera logits de codebook `[1, 1, 2049]` y actualiza la cache KV en cada paso. Un vocoder neuronal ISTFT a 24 kHz convierte los codigos RVQ `[1, 8, 64]` en una forma de onda PCM de 122.880 muestras mediante overlap-add de medio salto en 8 vias, sin usar `TRANSPOSE_CONV`. El empaquetado de litert-community anade optimizaciones criticas para hardware: todas las subgrafias NPU se compilan en una unica particion `DISPATCH_OP` sin fallback a CPU, los productos punto int8 estan acotados a `<= 65.504` (maximo fp16) mediante reescalados potencia de dos, y se emplean `PlainRMSNorm`/`PlainLayerNorm` y suelos log-mel de doble ganancia `>= 2^-14` para evitar NaN por flush-to-zero en Hexagon HTP. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de voz a voz (speech-to-speech) en japones: entrada de audio PCM 16 kHz y salida de audio PCM 24 kHz.
- Comprension de audio y generacion de texto: transcripcion y respuesta textual a partir de entrada de voz.
- Generacion de texto en japones: el backbone LFM2.5-1.2B soporta generacion de texto autoregresiva.
- Sintesis de voz (TTS): decodificador RQ-Transformer con vocoder ISTFT integrado para producir audio natural.
- Procesamiento multimodal audio-lenguaje: combinacion de tokens de audio y texto en una unica secuencia.
- Ejecucion on-device: disenado para inferencia local en dispositivos moviles sin conexion.
- Aceleracion por hardware: soporte para NPU Hexagon HTP v81 (Snapdragon SM8850) y TPU Tensor G6, ademas de CPU via XNNPACK.
- No se menciona soporte explicito de tool calling, function calling ni modo de razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Asistente de voz conversacional en japones para Android: el modelo puede gestionar dialogos de voz a voz en tiempo real en dispositivos con Snapdragon SM8850 o Tensor G6, gracias al offload completo en NPU/TPU y a su cache KV de 2.048 tokens que permite mantener contexto de conversacion multi-turno.
- Traduccion oral japones-ingles en el dispositivo: combinando la comprension de audio y la generacion de texto/voz, se puede integrar en aplicaciones de traduccion simultanea sin enviar datos a la nube, lo que protege la privacidad del usuario.
- Lectura de textos en voz alta (TTS) para accesibilidad: el decodificador TTS con vocoder a 24 kHz permite convertir texto en japones a voz natural en tiempo real, util para aplicaciones de lectura para personas con discapacidad visual en telefonos de gama alta.
- Transcripcion y resumen de reuniones en japones: el codificador FastConformer procesa ventanas de 20,48 segundos y el backbone de texto puede generar resumenes o actas directamente en el dispositivo, sin necesidad de conexion.
- Interfaces de voz para automocion: al ejecutarse en NPU de bajo consumo, el modelo puede integrarse en sistemas de infoentretenimiento de vehiculos para comandos de voz en japones con latencia baja y sin dependencia de red.
- Atencion al cliente automatizada por voz en japones: el modelo puede gestionar conversaciones multi-turno con contexto de 2.048 tokens y generar respuestas habladas, adecuado para quioscos o terminales de atencion en tiendas y oficinas.
- Aplicaciones de aprendizaje de idiomas: el modelo puede actuar como companero de conversacion en japones, escuchando al usuario y respondiendo con voz sintetizada, todo localmente en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete portable para CPU ocupa 1,47 GB; la variante para Qualcomm SM8850 ocupa 1,61 GB; la variante para Google Tensor G6 ocupa 2,57 GB. Estas cifras corresponden al tamano de los ficheros `.litertlm`, no a VRAM de GPU dedicada.
- GPU recomendadas: no aplica; el modelo esta disenado para CPU, NPU Hexagon HTP v81 (Snapdragon SM8850) y TPU Tensor G6, no para GPU de escritorio.
- Compatibilidad con GPU de consumo: no; el modelo no esta orientado a GPUs consumer como RTX 4090, sino a aceleradores integrados en SoC moviles.
- Opciones de despliegue: LiteRT-LM (`.litertlm`) y LiteRT (`.tflite`) para Android, Linux y macOS en CPU arm64; compilacion AOT para NPU Qualcomm SM8850 y TPU Google Tensor G6. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|---|
| LFM2.5-Audio-1.5B-JP (este) | ~1.5B | 2.048 tokens | Japones | LFM1.0 | `.litertlm`, `.tflite` | Audio-lenguaje on-device, NPU/TPU |
| LiquidAI/LFM2.5-Audio-1.5B-JP (base) | ~1.5B | no disponible | Japones | LFM1.0 | safetensors (probable) | Modelo original sin empaquetar para edge |
| Modelos de audio-lenguaje genericos | no disponible | no disponible | Multiples | no disponible | no disponible | No se dispone de datos comparativos en la informacion |

No se dispone de informacion sobre benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Especializado exclusivamente en japones: no soporta otros idiomas de forma nativa, lo que limita su uso en entornos multilingues.
- Ventana de contexto limitada a 2.048 tokens de cache KV, insuficiente para conversaciones muy largas o documentos extensos.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en la generacion de texto y en la sintesis de voz cuando la entrada es ambigua.
- Licencia LFM1.0: es una licencia personalizada de LiquidAI que puede imponer restricciones al uso comercial; es necesario revisar los terminos exactos antes de desplegar en produccion.
- Dependencia de hardware especifico: las variantes optimizadas para NPU y TPU solo funcionan en Snapdragon SM8850 y Tensor G6; en otros dispositivos se debe usar la version portable para CPU, con posible menor rendimiento.
- El empaquetado es una cuantizacion int8/fp16 del modelo base, lo que puede introducir una ligera perdida de fidelidad numerica respecto al modelo original en safetensors.
- No se dispone de informacion sobre sesgos especificos del modelo en la documentacion proporcionada.
- El modelo esta disenado para inferencia on-device; no se recomienda su uso en servidores de alto rendimiento sin las adaptaciones oportunas.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/LFM2.5-Audio-1.5B-JP
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-Audio-1.5B-JP
- LiteRT-LM (GitHub): https://github.com/google-ai-edge/LiteRT-LM
- LiteRT (GitHub): https://github.com/google-ai-edge/LiteRT
- Licencia LFM1.0: https://huggingface.co/litert-community/LFM2.5-Audio-1.5B-JP/blob/main/LICENSE
