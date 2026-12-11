# ELAINAy/duplex-voice-models

## Resumen

ELAINAy/duplex-voice-models es un repositorio de modelos de voz full-duplex cuantizados y compilados como binarios de contexto para el HTP (Hexagon Tensor Processor) de Qualcomm, mediante el SDK QNN (Qualcomm AI Engine Direct). No se trata de un modelo entrenado por el autor, sino de una colección de conversiones de modelos existentes (MiniCPM-o 4.5 de OpenBMB y Moshi/Moshiko de Kyutai) orientadas a su ejecución en dispositivos Snapdragon dentro de la aplicación Android Duplex. El repositorio ocupa 22,8 GB e incluye varios binarios por SoC y versión de QAIRT.

El interés técnico reside en el pipeline de despliegue: los binarios de contexto están ligados a un SoC concreto (SM8850 o SM8975) y a una versión específica de QAIRT, de modo que no cargan en otro hardware. La variante principal de MiniCPM-o 4.5 cubre la parte de voz full-duplex (chino e inglés) con Whisper-medium como encoder de audio, Qwen3-8B decidiendo cada segundo si escucha o habla, y TTS con CosyVoice2 en streaming. La variante v2 añade SigLIP para entrada de imagen.

La relevancia actual es doble: por un lado, demuestra que es viable ejecutar un modelo de conversación por voz de 9B parámetros en un móvil con cuantización LPBQ W4 para el LLM y W8 para los componentes de audio; por otro, expone las limitaciones prácticas de este tipo de artefactos (acoplamiento al SoC, licencias heredadas, ausencia de pesos en formato estándar), que condicionan su reutilización fuera de la app para la que fueron compilados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline full-duplex multimodal: Whisper-medium (encoder de audio), Qwen3-8B (LLM de decisión escuchar/hablar), DiT + HiFT (vocoder TTS), CosyVoice2 (streaming TTS); Moshi/Moshiko con codec Mimi 24 kHz |
| Parametros totales | 9B (MiniCPM-o 4.5 completo); 7B (Moshi/Moshiko) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LLM LPBQ W4; Whisper, DiT, HiFT y SigLIP W8; TTS en CPU int8; en Moshi: Temporal LPBQ W4, DepFormer W8, Mimi W8/W4 |
| Idiomas soportados | Chino e inglés (MiniCPM-o 4.5); inglés (Moshi/Moshiko, experimental) |
| Licencia | other (compilación); modelos origen: Apache-2.0 (MiniCPM-o 4.5) y CC-BY-4.0 (Moshi/Moshiko) |
| Formato de pesos | Binarios de contexto QNN HTP (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El repositorio no documenta entrenamiento propio: son conversiones de modelos publicados. MiniCPM-o 4.5 es un modelo omni de 9B parámetros de OpenBMB; la parte de voz full-duplex combina un encoder Whisper-medium que procesa el audio entrante, un LLM Qwen3-8B que cada segundo decide si escuchar o hablar, y una cadena TTS formada por DiT, HiFT y CosyVoice2 para la síntesis en streaming. La variante v2 incorpora SigLIP para procesar imágenes, habilitando entrada visual junto con la voz.

Moshi/Moshiko es un modelo de diálogo por voz full-duplex de 7B parámetros de Kyutai, basado en el codec Mimi a 24 kHz con tramas de 80 ms, que permite escuchar y hablar simultáneamente. La conversión a QNN aplica cuantización LPBQ de 4 bits al transformer temporal del LLM y mantiene en 8 bits el DepFormer y el codec Mimi. No se dispone de información sobre número de tokens de entrenamiento, composición del dataset ni etapas de RLHF/DPO en la información proporcionada.

## Capacidades

- Conversación por voz full-duplex: el modelo escucha y habla de forma simultánea, sin turnos estrictos, con decisión de escuchar/hablar cada segundo en MiniCPM-o 4.5.
- Speech-to-speech en chino e inglés (MiniCPM-o 4.5) e inglés experimental (Moshi/Moshiko).
- Síntesis de voz en streaming mediante CosyVoice2 (MiniCPM-o 4.5) y codec Mimi a 24 kHz con tramas de 80 ms (Moshi).
- Entrada de imagen en la variante `minicpmo45-v2-sm8975` gracias a SigLIP (capacidad de "ver" imágenes junto con el audio).
- Ejecución en el HTP de Snapdragon mediante binarios QNN, con componentes repartidos entre NPU y CPU (TTS en CPU int8).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Asistentes de voz conversacionales en Android: la app Duplex descarga los binarios desde `catalog.json` y los ejecuta en el HTP del dispositivo, permitiendo diálogo natural sin ida y vuelta a la nube y con baja latencia de respuesta.
- Interacción manos libres en movilidad: el modo full-duplex permite interrumpir al asistente y solapar habla, adecuado para conducción o uso con auriculares donde no se puede tocar la pantalla.
- Atención al cliente embebida en el dispositivo: al ejecutarse localmente en Snapdragon, se evita enviar audio del usuario a servidores externos, lo que simplifica el cumplimiento de privacidad en sectores regulados.
- Traducción oral chino-inglés en tiempo real: MiniCPM-o 4.5 soporta ambos idiomas en el mismo pipeline de voz, útil para interpretación conversacional en reuniones presenciales.
- Accesibilidad para usuarios con discapacidad visual: la variante v2 con SigLIP puede combinar descripción de imágenes capturadas por la cámara con respuestas habladas en streaming.
- Prototipado de agentes de voz en hardware Qualcomm: sirve como referencia para equipos que quieran medir el rendimiento real de un LLM de 9B cuantizado a W4 en un SoC móvil antes de invertir en su propio pipeline de conversión QNN.
- Investigación en diálogo full-duplex: Moshi/Moshiko permite experimentar con modelos que escuchan y hablan a la vez en un dispositivo de consumo, sin necesidad de GPUs de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: SoC Qualcomm Snapdragon SM8850 o SM8975, con QAIRT 2.45.0.260326 o 2.51.40.260930 respectivamente. Los binarios no cargan en otros SoC ni versiones de QAIRT.
- VRAM: no aplica; el modelo se ejecuta en el HTP (NPU) y la CPU del dispositivo, no en GPU.
- Tamaño en almacenamiento: 6,37 GB (`minicpmo45-v1-sm8850`), 6,41 GB (`minicpmo45-v1-sm8975`), 7,47 GB (`minicpmo45-v2-sm8975`) y 4,71 GB (`moshiko-lm-v4-lpbq4-sm8850`).
- GPU recomendadas: no disponible; no es un artefacto para GPU de escritorio ni de datacenter.
- Cabe en GPU de consumo: no aplica en el formato distribuido; los pesos originales en PyTorch de los modelos de origen requerirían GPUs de gama alta, pero no se distribuyen en este repositorio.
- Opciones de despliegue: exclusivamente QNN HTP con los binarios de contexto incluidos, a través de la app Duplex; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| ELAINAy/duplex-voice-models (MiniCPM-o 4.5) | 9B | no disponible | Voz full-duplex + imagen (v2) | other (origen Apache-2.0) | Binarios QNN HTP |
| ELAINAy/duplex-voice-models (Moshi/Moshiko) | 7B | no disponible | Voz full-duplex | other (origen CC-BY-4.0) | Binarios QNN HTP |
| openbmb/MiniCPM-o-4_5 | 9B | no disponible | Omni (texto, voz, imagen) | Apache-2.0 | safetensors |
| kyutai/moshiko-pytorch-bf16 | 7B | no disponible | Voz full-duplex | CC-BY-4.0 | PyTorch bf16 |

La diferencia principal frente a los originales es el formato: los modelos de origen se distribuyen como pesos PyTorch reutilizables, mientras que este repositorio entrega artefactos compilados y acoplados a un SoC, sin posibilidad de recompilar a partir de lo publicado.

## Limitaciones y advertencias

- Acoplamiento estricto al hardware: cada binario solo carga en el SoC y la versión de QAIRT indicados; no hay portabilidad a otros dispositivos ni a GPU.
- Licencia "other" sobre la compilación: aunque los modelos de origen son Apache-2.0 y CC-BY-4.0, la licencia del artefacto compilado no está detallada, lo que genera incertidumbre para uso comercial.
- Idiomas limitados: chino e inglés en MiniCPM-o 4.5, solo inglés (experimental) en Moshi/Moshiko; no se documenta soporte de castellano.
- Moshi/Moshiko se etiqueta explícitamente como experimental, con calidad de conversación no garantizada.
- Riesgo de alucinación inherente a los LLM subyacentes (Qwen3-8B en MiniCPM-o 4.5), no evaluado en la información disponible.
- No se publican benchmarks, métricas de latencia ni evaluaciones de sesgo, lo que impide validar el rendimiento antes de desplegar.
- Ausencia de pesos en safetensors o GGUF: no es posible inspeccionar, modificar ni reentrenar el modelo a partir de este repositorio.
- Dependencia de la app Duplex y de su `catalog.json` para la descarga y ejecución; el repositorio no incluye código de inferencia propio.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: sin validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ELAINAy/duplex-voice-models
- Modelo de origen MiniCPM-o 4.5: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Modelo de origen Moshi/Moshiko: https://huggingface.co/kyutai/moshiko-pytorch-bf16
