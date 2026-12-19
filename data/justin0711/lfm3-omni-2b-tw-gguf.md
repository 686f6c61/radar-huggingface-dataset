# justin0711/LFM3-Omni-2B-TW-GGUF

## Resumen

LFM3-Omni-2B-TW-GGUF es la distribución cuantizada en formato GGUF de LFM3-Omni-2B-TW, un modelo multimodal "any-to-any" de 2.000 millones de parámetros derivado de LiquidAI/LFM3-Omni-2B y ajustado por el usuario justin0711 para mandarín tradicional con acento de Taiwán (zh-TW). El modelo cubre entrada y salida de texto, imagen y audio: reconocimiento automático de voz (ASR), síntesis de voz (TTS a 24 kHz) con dos voces (femenina y masculina) y comprensión de imágenes mediante un proyector multimodal (`mmproj`).

El repositorio publica 19 archivos GGUF (12 cuantizaciones del modelo principal y 7 del proyector multimodal) para ejecución local en CPU o GPU con `llama.cpp`, lo que permite desplegar un asistente de voz y visión completamente offline en equipos de consumo. Su relevancia radica en ser una de las pocas opciones abiertas con cadena completa de voz a voz y visión en un tamaño manejable (entre 1,2 y 2,2 GB en las combinaciones recomendadas) y con soporte específico de mandarín taiwanés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3-Omni-2B de LiquidAI; arquitectura LFM3 no detallada en la model card) |
| Parametros totales | 2B (según nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q5_0, Q4_K_M, Q4_K_S, Q4_0, Q3_K_M, Q2_K (modelo principal); BF16, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0 (mmproj) |
| Idiomas soportados | zh (mandarín tradicional, acento de Taiwán), en |
| Licencia | lfm1.0 (etiquetada como "other" en Hugging Face, con enlace a LICENSE) |
| Formato de pesos | GGUF (llama.cpp; requiere versión b11960 / v0.8.0 o superior) |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM3-Omni-2B, un modelo omni de la familia LFM3 de LiquidAI. La model card no detalla la arquitectura interna (tipo de transformer, mecanismos de atención ni longitud de contexto) ni el volumen o composición del dataset de preentrenamiento, por lo que esos datos figuran como no disponibles.

El ajuste de LFM3-Omni-2B-TW, del que esta versión GGUF es la cuantización, se realizó sobre el modelo base para especializarlo en mandarín tradicional y acento taiwanés, tanto en ASR como en TTS de dos voces. Los datasets citados son justin0711/taiwan-mandarin-tts-24k (síntesis de voz a 24 kHz) y JacobLinCool/common_voice_25_zh-TW_taiwan_accent (reconocimiento de voz con acento taiwanés). No se indica si hubo RLHF, DPO u otras etapas de alineación.

La parte multimodal se distribuye en archivos `mmproj` que encapsulan el codificador visual, el codificador de audio, el Depthformer y el vocoder de 24 kHz. La versión GGUF requiere `llama.cpp` b11960 (v0.8.0) o posterior, donde se integró la tubería de inferencia de Depthformer y codec de audio de LFM3-Omni. El modelo es explícitamente no razonador: la model card recomienda ejecutar con `--reasoning off` y `--temp 0` para texto y servidor, y los parámetros de audio (`audio_temperature=0.4`, `audio_repetition_penalty=1.2`) están embebidos en los metadatos GGUF.

## Capacidades

- Generación de texto conversacional en mandarín tradicional (zh-TW) e inglés.
- Reconocimiento automático de voz (ASR) en mandarín con acento taiwanés; requiere el prompt de sistema "Perform ASR in Chinese.".
- Síntesis de voz (TTS) a 24 kHz con dos voces seleccionables: femenina (`--tts-voice female`) y masculina (`--tts-voice male`).
- Comprensión de imágenes (vision) mediante el proyector multimodal `mmproj`.
- Modalidad any-to-any: combinaciones de entrada y salida de texto, audio e imagen.
- Conversación de voz a voz en tiempo real a través de `llama-server` con los endpoints `/tts` (HTTP) y `/v1/realtime` (WebSocket), incluido soporte de tool calling en ese flujo.
- Soporte de tool calling / function calling en el servidor (`llama-server`).
- Modelo no razonador: no dispone de modo de pensamiento extendido; se recomienda `--reasoning off`.

## Casos de uso

- Asistente de voz offline en dispositivo: con la combinación Q4_K_M + mmproj Q8_0 (unos 1,5 GB), el modelo puede ejecutar conversaciones de voz a voz en un portátil sin conexión usando `llama-server` y el endpoint `/v1/realtime`, adecuado para entornos con requisitos de privacidad.
- Reconocimiento de voz en mandarín taiwanés: transcripción de audio (por ejemplo, llamadas o notas de voz) mediante `llama-cli --audio` con el prompt de sistema de ASR, aprovechando el ajuste específico sobre Common Voice zh-TW con acento taiwanés.
- Síntesis de voz para audiolibros o avisos: generación de WAV a 24 kHz con voz masculina o femenina mediante `llama-tts`, útil para locuciones en mandarín tradicional con acento local.
- Atención al cliente en mandarín taiwanés: el modelo puede atender conversaciones multi-turno en texto o voz y, en `llama-server`, invocar herramientas (por ejemplo, consulta de pedidos) mediante tool calling.
- Accesibilidad para personas con discapacidad visual: descripción de imágenes en mandarín tradicional mediante `llama-cli --image`, combinando el codificador visual del `mmproj` con la generación de texto o voz.
- Automatización de dispositivos móviles o de bajo consumo: con la combinación Q4_0 + mmproj Q4_0 (unos 1,2 GB) el modelo cabe en teléfonos o placas ARM y puede ejecutarse en CPU pura para dictado y respuestas de voz.
- Transcripción y resumen de reuniones en taiwanés: entrada de audio con ASR y salida de texto resumido en una sola tubería local, sin enviar datos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona "試聽對比與微調基準表現" (comparación de muestras de audio y rendimiento de referencia del ajuste) sobre los pesos BF16 originales, pero la información proporcionada se corta antes de incluir dichos datos.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (modelo principal + mmproj):
  - Combinación recomendada para portátil/escritorio: Q4_K_M (1,02 GiB) + mmproj Q8_0 (0,47 GiB) ≈ 1,5 GB.
  - Máxima calidad: Q8_0 (1,72 GiB) + mmproj Q8_0 (0,47 GiB) ≈ 2,2 GB.
  - Móvil/CPU de bajo consumo: Q4_0 (0,98 GiB) + mmproj Q4_0 (0,25 GiB) ≈ 1,2 GB.
  - Referencia sin cuantizar: BF16/F16 (3,23 GiB) + mmproj BF16/F16 (0,88 GiB) ≈ 4,1 GB.
- GPU recomendadas: no se especifican en la model card. Por el tamaño de los pesos (1,2-2,2 GB en las combinaciones recomendadas), el modelo cabe en GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090, así como en A100/H100 para despliegues de mayor concurrencia, aunque no hay datos publicados de rendimiento por GPU.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2-3 GB de VRAM libre para las cuantizaciones Q4/Q5; también en CPU pura (la model card indica que se probó en CPU con `llama.cpp` b13358).
- Opciones de despliegue: `llama.cpp` b11960 (v0.8.0) o superior con `llama-server` (web, `/tts`, `/v1/realtime`), `llama-cli` (texto, ASR, visión) y `llama-tts` (TTS). LM Studio, Ollama y versiones antiguas de `llama.cpp` (< b11960) solo soportan texto y, según el motor, entrada de imagen/audio, pero no salida de voz extremo a extremo.
- Latencia y throughput: no disponibles. La model card solo indica que la generación de WAV a 24 kHz se probó en CPU local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-Omni-2B-TW-GGUF | 2B | no disponible | texto, audio (ASR/TTS), visión | lfm1.0 | GGUF en Hugging Face |
| LFM3-Omni-2B (LiquidAI) | 2B | no disponible | texto, audio, visión | lfm1.0 | pesos originales en Hugging Face |
| LFM3-Omni-2B-TW | 2B | no disponible | texto, audio, visión | lfm1.0 | pesos originales en Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría en la información proporcionada, por lo que la comparación se limita a variantes de la misma familia.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos; el ajuste se centra en mandarín tradicional con acento taiwanés, lo que puede degradar el rendimiento en otros dialectos del chino (por ejemplo, mandarín continental) o en cantonés.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de 2B parámetros, se espera una fiabilidad inferior a modelos de mayor tamaño en tareas complejas.
- Limitaciones de idioma: solo se declaran zh y en; no hay soporte documentado de castellano.
- Restricciones de licencia: licencia lfm1.0 (etiquetada como "other"), con enlace a LICENSE; es necesario revisar sus términos antes de uso comercial.
- Compatibilidad estricta: requiere `llama.cpp` b11960 (v0.8.0) o superior; LM Studio, Ollama y versiones anteriores no soportan la salida de voz extremo a extremo.
- El modelo es no razonador; se recomienda `--reasoning off` y `--temp 0` para texto y servidor.
- Para ASR es obligatorio el prompt de sistema "Perform ASR in Chinese.".
- En `llama-cli`, la opción `--image` separa rutas por comas, por lo que los nombres de archivo no deben contener comas.
- Las cuantizaciones Q3_K_M y Q2_K degradan la calidad del mandarín tradicional; la model card desaconseja Q2_K para conversación diaria.
- El recuento de parámetros (2B) no está verificado y no debe usarse para inferir tamaño de pesos o VRAM.

## Enlaces

- Repositorio GGUF: https://huggingface.co/justin0711/LFM3-Omni-2B-TW-GGUF
- Modelo base (ajustado): https://huggingface.co/justin0711/LFM3-Omni-2B-TW
- Modelo original de LiquidAI: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset TTS: https://huggingface.co/datasets/justin0711/taiwan-mandarin-tts-24k
- Dataset ASR (Common Voice zh-TW): https://huggingface.co/datasets/JacobLinCool/common_voice_25_zh-TW_taiwan_accent
- Checksums SHA256: https://huggingface.co/justin0711/LFM3-Omni-2B-TW-GGUF/blob/main/SHA256SUMS.txt
- Licencia: https://huggingface.co/justin0711/LFM3-Omni-2B-TW-GGUF/blob/main/LICENSE
