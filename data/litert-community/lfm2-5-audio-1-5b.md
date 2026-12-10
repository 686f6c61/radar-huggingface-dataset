# litert-community/LFM2.5-Audio-1.5B

## Resumen

LFM2.5-Audio-1.5B es un modelo multimodal de audio y lenguaje desarrollado originalmente por Liquid AI, orientado a tareas de voz a voz (speech-to-speech) y audio a audio. Combina un backbone de texto hibrido LFM2.5-1.2B de 16 capas con un codificador de audio NeMo FastConformer de 17 capas y un decodificador TTS basado en un RQ-Transformer Depthformer de 6 capas y 8 codebooks, seguido de un vocoder neuronal ISTFT a 24 kHz. El resultado es un modelo capaz de transcribir, comprender y generar habla de forma nativa en un unico pipeline.

La ficha que nos ocupa no es el modelo original, sino la version empaquetada por la comunidad litert-community para el runtime LiteRT-LM de Google AI Edge. Se distribuye en formato `.litertlm` y `.tflite`, con variantes compiladas AOT (ahead-of-time) para CPU portable (XNNPACK), TPU Google Tensor G6, NPU Qualcomm Snapdragon SM8850 (Hexagon HTP v81) y CPU Samsung Exynos 2600. El objetivo es el despliegue en dispositivos edge y moviles con aceleracion NPU/TPU completa.

La relevancia actual radica en que demuestra un caso real de offload total a NPU de un modelo multimodal (texto, audio y TTS) en una sola particion `DISPATCH_OP`, sin operaciones de fallback en CPU, con fidelidad numerica verificada en silicio. Esto lo convierte en una referencia practica para quien quiera llevar speech-to-speech a moviles Android de gama alta sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal audio-lenguaje: backbone de texto hibrido LFM2.5-1.2B (10 convoluciones cortas con gating, 6 capas GQA globales) + encoder de audio NeMo FastConformer (17 capas) + adaptador MLP fp16 + TTS RQ-Transformer Depthformer (6 capas, 8 codebooks) + vocoder neuronal ISTFT 24 kHz |
| Parametros totales | No disponible de forma explicita; el backbone de texto es de 1,2B y el conjunto se distribuye como paquetes de 1,47 GB (CPU), 1,61 GB (SM8850) y 2,57 GB (Tensor G6) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens de cache KV en los paquetes `.litertlm`; ventana de audio de 20,48 s por 256 tokens de audio |
| Tipos de cuantizacion | int8 (pesos externalizados `dynamic_wi8_afp32` en CPU), fp16 en encoder de audio y adaptadores, bfloat16 en TPU Tensor G6, int8 directo en embedder de tokens |
| Idiomas soportados | Ingles (`en`) |
| Licencia | lfm1.0 (marcada como `other` en Hugging Face, con `license_name: lfm1.0`) |
| Formato de pesos | `.litertlm` (paquete LiteRT-LM) y `.tflite` (subgrafos LiteRT independientes) |

## Arquitectura y entrenamiento

El modelo original es un sistema multimodal de tres componentes encadenados. El backbone de texto es un transformer hibrido LFM2.5-1.2B de 16 capas, con 10 capas de convolucion corta con gating y 6 capas de atencion global con GQA, hidden de 2.048 y vocabulario de 65.536 tokens. El encoder de audio es un NeMo FastConformer de 17 capas que procesa PCM a 16 kHz y produce 256 tokens de audio por ventana de 20,48 s, con pre-enfasis 2D, matmul de validez triangular superior estatica y log-mel de doble ganancia. La salida del encoder pasa por un adaptador MLP en fp16 hacia el backbone. La generacion de voz la realiza un RQ-Transformer Depthformer de 6 capas y 8 codebooks que predice codigos RVQ, que un vocoder neuronal ISTFT a 24 kHz convierte en waveform PCM con overlap-add de medio salto de 8 vias y sin `TRANSPOSE_CONV`.

El empaquetado de litert-community no reentrena el modelo: cuantiza y compila los subgrafos para LiteRT-LM. Destaca la estrategia de fidelidad numerica: todos los productos punto int8 pre-escala estan acotados a `<= 65.504` (maximo de fp16) mediante reescalados exactos potencia de dos en pesos y activaciones, se usan `PlainRMSNorm` y `PlainLayerNorm`, y se aplican suelos de log-mel de doble ganancia `>= 2^-14` (`6,103515625e-5`) para evitar `NaN` por flush-to-zero de fp16 en Hexagon HTP. El embedder de tokens es int8 directo (`embedder_direct.tflite`) sin `DEQUANTIZE`, y el adaptador de modalidad va en fp16. En SM8850 y Tensor G6, todos los subgrafos objetivo (`tf_lite_prefill_decode`, `tf_lite_audio_encoder_hw` y los tres `speech/*`) compilan a una unica particion `DISPATCH_OP` con cero operaciones en CPU.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Reconocimiento de voz (ASR) y comprension de audio: el encoder FastConformer procesa PCM a 16 kHz en ventanas de 20,48 s.
- Generacion de voz (TTS): sintesis a 24 kHz mediante Depthformer y vocoder neuronal ISTFT.
- Conversacion speech-to-speech: pipeline completo de audio de entrada a audio de salida.
- Generacion de texto y razonamiento: heredados del backbone LFM2.5-1.2B.
- Procesamiento multimodal audio-lenguaje: el adaptador MLP alinea embeddings de audio con el espacio del backbone de texto.
- Ejecucion on-device con aceleracion NPU/TPU: offload del 100% en Qualcomm SM8850 HTP v81 y Google Tensor G6 TPU.
- Soporte de CPU portable via XNNPACK en arm64 (Android, Linux, macOS).
- No se documenta soporte de tool calling, function calling ni modo thinking en la informacion disponible.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Asistentes de voz on-device en Android de gama alta: el paquete `LFM2.5-Audio-1.5B_Qualcomm_SM8850.litertlm` permite conversacion speech-to-speech completamente en NPU, sin enviar audio a la nube, adecuado para asistentes personales con requisitos de privacidad.
- Subtitulado y transcripcion en tiempo casi real: el encoder FastConformer procesa ventanas de 20,48 s y genera 256 tokens de audio, lo que permite transcribir fragmentos de audio en streaming sobre el dispositivo.
- Lectura de texto a voz para accesibilidad: el subgrafo TTS (Depthformer + vocoder a 24 kHz) puede integrarse en aplicaciones de lectura de pantalla o audiolibros con baja latencia y sin conexion.
- Interfaces conversacionales en automocion o wearables: el empaquetado para Tensor G6 TPU (2,57 GB) encaja en dispositivos con ese SoC, habilitando dialogos por voz con contexto de 2.048 tokens.
- Prototipado de pipelines de voz en edge: los subgrafos `.tflite` independientes (`tts_projector`, `tts_decoder`, `audio_vocoder`) permiten reutilizar solo la parte TTS o solo el encoder en aplicaciones que no necesiten el pipeline completo.
- Investigacion en despliegue NPU: sirve como referencia reproducible de offload total a Hexagon HTP v81 y Tensor G6 TPU con fidelidad numerica verificada, util para estudiar tecnicas de cuantizacion int8/fp16 en silicio movil.
- Traduccion o dictado por voz en ingles: al estar limitado al ingles, encaja en herramientas de dictado y comandos de voz para ese idioma en entornos sin conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta verificacion de compilacion (offload del 100% en una particion `DISPATCH_OP` con cero operaciones en CPU en SM8850 y Tensor G6) y cotas de fidelidad numerica (productos punto int8 `<= 65.504`, suelos log-mel `>= 2^-14`), pero no cifras de calidad como WER, MMLU o MOS.

## Requisitos de hardware

- VRAM/almacenamiento: los paquetes ocupan 1,47 GB (CPU int8), 1,61 GB (Qualcomm SM8850) y 2,57 GB (Google Tensor G6). El repo completo pesa 12,2 GB.
- CPU portable: arm64 en Android, Linux y macOS con XNNPACK y pesos int8 externalizados `dynamic_wi8_afp32`; cache KV de 2.048.
- NPU Qualcomm: Snapdragon SM8850 con Hexagon HTP v81, `vtcm_size=4`, encoder de audio nativo en fp16.
- TPU Google: Tensor G6 (`SocModel.TENSOR_G6`), texto y audio en `half`/`bfloat16`.
- CPU Samsung: Exynos 2600 (`s5e9965`) verificado con el paquete CPU.
- No se documenta soporte para GPU de escritorio (A100, H100, RTX 4090) ni para CUDA; el objetivo es edge/movil.
- Despliegue: runtime LiteRT-LM (`.litertlm`) y LiteRT (`.tflite`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Despliegue edge |
|---|---|---|---|---|---|
| LFM2.5-Audio-1.5B (litert-community) | Backbone 1,2B + encoder 17 capas + TTS | 2.048 tokens KV; ventana audio 20,48 s | Audio a audio, speech-to-speech, texto | lfm1.0 | LiteRT-LM, NPU/TPU movil |
| LiquidAI/LFM2.5-Audio-1.5B (original) | Mismo modelo base | No disponible | Audio a audio | lfm1.0 | Formatos originales del autor |
| Otros modelos speech-to-speech on-device | No disponible | No disponible | Audio | No disponible | No disponible |

La informacion proporcionada no incluye datos de rendimiento de alternativas que permitan una comparacion cuantitativa; la comparativa se limita al empaquetado y la plataforma de despliegue.

## Limitaciones y advertencias

- Idioma: solo ingles (`en`); no se garantiza calidad en castellano ni en otros idiomas.
- Licencia lfm1.0: es necesario revisar el archivo `LICENSE` para confirmar las condiciones de uso comercial, ya que la licencia se marca como `other`.
- Contexto limitado: cache KV de 2.048 tokens y ventanas de audio de 20,48 s; conversaciones o audios mas largos requieren troceado y gestion externa.
- Riesgo de alucinacion: como modelo generativo de lenguaje y audio, puede producir transcripciones o respuestas incorrectas, especialmente con audio ruidoso o acentos no vistos en entrenamiento.
- Dependencia de hardware especifico: los paquetes AOT estan compilados para SM8850 y Tensor G6; en otros SoC hay que usar la variante CPU o recompilar.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible.
- Produccion: la verificacion reportada es de compilacion y fidelidad numerica, no de calidad de transcripcion o sintesis; faltan metricas como WER y MOS.
- El repositorio tiene pocas descargas (222) y 0 likes en el momento de la consulta, lo que sugiere adopcion temprana.

## Enlaces

- Hugging Face (este empaquetado): https://huggingface.co/litert-community/LFM2.5-Audio-1.5B
- Modelo base original: https://huggingface.co/LiquidAI/LFM2.5-Audio-1.5B
- LiteRT-LM (runtime): https://github.com/google-ai-edge/LiteRT-LM
- LiteRT (runtime): https://github.com/google-ai-edge/LiteRT
- Licencia: archivo `LICENSE` dentro del repositorio de Hugging Face
