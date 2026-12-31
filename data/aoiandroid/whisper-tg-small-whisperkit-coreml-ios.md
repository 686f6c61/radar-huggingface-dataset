# aoiandroid/whisper-tg-small-whisperkit-coreml-ios

## Resumen

`whisper-tg-small-whisperkit-coreml-ios` es una conversión a Core ML, con cuantización mixta de 6 bits y paletizado, del modelo de reconocimiento automático del habla (ASR) `abduaziz/whisper-small-tajik`. Lo publica el usuario `aoiandroid` con el objetivo de ejecutar ASR en tayiko (`tg`) directamente en dispositivos iOS y macOS mediante WhisperKit, el runtime de Argmax para modelos Whisper en Apple Silicon.

El modelo parte de Whisper Small, la variante de aproximadamente 244 millones de parámetros de la familia Whisper de OpenAI, ajustada al tayiko por `abduaziz`. La relevancia de esta conversión es de despliegue: empaqueta los pesos en formato Core ML optimizado para inferencia en el Neural Engine y la GPU de Apple, con un tamaño de repositorio de 0,2 GB, lo que permite transcripción offline en iPhone, iPad y Mac sin depender de servicios en la nube.

El autor reporta una evaluación sobre 40 clips de test de FLEURS `tg_tj` con `whisperkit-cli`: CER del 5,88 % (IC 95 %: 4,78 %-6,94 %), WER del 23,07 %, 0,0 % de clips descartados y un RTF de 0,166, frente a un CER baseline del 14,74 % (-8,86 puntos porcentuales). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small), convertido a Core ML con cuantizacion mixta de 6 bits y paletizado |
| Parametros totales | No disponible de forma explicita; el modelo base es Whisper Small (aproximadamente 244 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s propia de Whisper, no confirmada en la model card) |
| Tipos de cuantizacion | 6-bit mixed-bit palettized (Core ML) |
| Idiomas soportados | Tayiko (`tg`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (WhisperKit) |
| Tamano del repositorio | 0,2 GB |
| Modelo base | `abduaziz/whisper-small-tajik` (commit `0eb96f51e8a31bb70be54cfad1d6f7c7b1fbe8ff`) |
| Libreria | whisperkit |

## Arquitectura y entrenamiento

La arquitectura subyacente es Whisper Small, un transformer encoder-decoder diseñado para transcripción de audio y traducción, con entrada de espectrograma log-Mel. Sobre el checkpoint ajustado al tayiko de `abduaziz/whisper-small-tajik` se ha aplicado una conversión a Core ML con cuantización mixta de 6 bits y paletizado, orientada a reducir el tamaño y acelerar la inferencia en el hardware de Apple.

No se dispone de información sobre los datos de entrenamiento del fine-tuning en tayiko, el número de tokens o horas de audio empleados, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card tampoco documenta innovaciones de decodificación específicas más allá del propio pipeline de WhisperKit.

## Capacidades

- Reconocimiento automático del habla en tayiko (`tg`), con salida de transcripción en texto.
- Ejecución en dispositivo (on-device) en iOS y macOS a través de WhisperKit y Core ML.
- Inferencia offline sin conexión a servicios externos.
- Compatibilidad con WhisperKit CLI para evaluación y pruebas por línea de comandos.
- No se documentan capacidades de traducción, diarización, tool calling ni modo de razonamiento.

## Casos de uso

- Transcripción offline en apps de notas de iOS: el modelo se integra en una app nativa mediante WhisperKit y transcribe grabaciones de voz en tayiko sin enviar audio a la nube, lo que es adecuado para escenarios de privacidad y conectividad intermitente.
- Subtitulado de vídeo en tayiko en macOS: un pipeline local puede generar archivos de subtítulos a partir de audio usando `whisperkit-cli` o la API de WhisperKit, con un RTF de 0,166 que permite procesar audio más rápido que en tiempo real.
- Dictado por voz en aplicaciones de productividad: el tamaño de 0,2 GB y la cuantización de 6 bits permiten incluir el modelo en el bundle de una app iOS sin un coste excesivo de almacenamiento.
- Investigación lingüística sobre el tayiko: investigadores pueden transcribir corpus de audio en tayiko en un Mac portátil y obtener métricas reproducibles con FLEURS `tg_tj`.
- Accesibilidad en dispositivos Apple: transcripción en directo de conversaciones para usuarios con discapacidad auditiva en entornos sin red.
- Pruebas de calidad de ASR en pipelines de CI: el repositorio permite ejecutar evaluaciones automáticas con `whisperkit-cli` sobre un conjunto fijo de clips y comparar CER y WER entre versiones.

## Benchmarks y rendimiento

Evaluación reportada por el autor sobre 40 clips de test de FLEURS `tg_tj` mediante `whisperkit-cli`:

| Metrica | Valor |
|---|---|
| CER | 5,88 % (IC 95 %: 4,78 %-6,94 %) |
| WER | 23,07 % |
| Clips descartados | 0,0 % |
| RTF | 0,166 |
| CER baseline | 14,74 % |
| Mejora frente a baseline | -8,86 pp |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR) en la informacion disponible.

## Requisitos de hardware

- VRAM/hardware: orientado a Apple Silicon; el repositorio ocupa 0,2 GB en disco, por lo que la huella de memoria es reducida y apta para iPhone, iPad y Mac con Neural Engine.
- GPU recomendadas: no disponible; el destino es el Neural Engine y la GPU integrada de los chips de la serie Apple M y A.
- Compatibilidad con GPU de consumo NVIDIA/AMD: no disponible; el formato Core ML no está pensado para CUDA.
- Opciones de despliegue: WhisperKit (iOS/macOS) y `whisperkit-cli`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo Core ML de ASR.
- Latencia y throughput: RTF de 0,166 en la plataforma de prueba del autor (no se especifica el dispositivo exacto), lo que implica aproximadamente 6 veces más rápido que tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `whisper-tg-small-whisperkit-coreml-ios` | Whisper Small (aprox. 244 M, no confirmado) | No disponible | CER 5,88 %, WER 23,07 %, RTF 0,166 en FLEURS `tg_tj` | Apache 2.0 | Hugging Face, solo Core ML |
| `abduaziz/whisper-small-tajik` | Whisper Small (aprox. 244 M, no confirmado) | No disponible | CER baseline 14,74 % segun el autor | Apache 2.0 | Hugging Face, pesos PyTorch/Safetensors (no confirmado) |
| Whisper Small original de OpenAI | Aproximadamente 244 M | Ventana de audio de 30 s | No disponible para tayiko | MIT | OpenAI, Hugging Face |

No se dispone de datos verificados de otros modelos ASR en tayiko comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo está evaluado y orientado al tayiko; no se documenta rendimiento en otros idiomas.
- La evaluación se limita a 40 clips de FLEURS `tg_tj`, una muestra pequeña, con un WER del 23,07 % que implica un volumen apreciable de errores en palabras.
- Riesgo de alucinación y de transcripciones incorrectas en audio ruidoso o con acentos no representados en el entrenamiento, comportamiento típico de Whisper.
- No se documentan sesgos específicos, pero el fine-tuning en tayiko puede heredar sesgos de los datos empleados.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación del aviso de licencia; no obstante, el autor no detalla términos adicionales del modelo base.
- El formato Core ML restringe el despliegue a plataformas Apple; para servidores Linux o Windows no es directamente utilizable sin reconversión.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni de validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/aoiandroid/whisper-tg-small-whisperkit-coreml-ios
- Modelo base: https://huggingface.co/abduaziz/whisper-small-tajik
- WhisperKit (repositorio de Argmax): https://github.com/argmaxinc/WhisperKit (enlace de referencia no incluido en la información proporcionada)
