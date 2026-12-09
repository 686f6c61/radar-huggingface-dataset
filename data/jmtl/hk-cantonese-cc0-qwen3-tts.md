# jmtl/hk-cantonese-cc0-qwen3-tts

## Resumen

hk-cantonese-cc0-qwen3-tts es un adaptador LoRA de rango 64 para el modelo de síntesis de voz Qwen3-TTS 12Hz 1.7B, desarrollado por el usuario jmtl. Proporciona una voz femenina en cantonés de Hong Kong (yue) y chino (zh) partiendo del modelo base Qwen/Qwen3-TTS-12Hz-1.7B-Base. El adaptador se ha entrenado exclusivamente con datos CC-0 de Common Voice (yue 22.0 y zh-HK 27.0) y se distribuye bajo licencia Apache-2.0, lo que lo hace atractivo para uso comercial en un dominio donde escasean las voces TTS con licencias permisivas.

La relevancia del proyecto reside en dos factores: por un lado, la escasez de voces TTS de calidad para cantonés con licencia comercial clara; por otro, el enfoque reproducible del autor, que publica la receta de entrenamiento completa (repositorio qwen3-tts-cantonese-recipe) y garantiza que el modelo se puede reconstruir bit a bit con semilla fija. La versión actual es la v0.0.5 (25 de octubre de 2026), con mejoras medibles frente a la v0.0.1 en segmentación de texto largo, restauración de audio y preferencia en escucha ciega por parte de oyentes nativos.

El adaptador ocupa 139,5 MB (fp16) y modifica 196 proyecciones del "talker" del modelo base. Incluye además un embedding de hablante horneado (16 KB) con índice de códec 3000, identificado como `hk_voice_343`. Existe un paquete complementario de guiado emocional (emotion steering) que transfiere parte del control emocional de Qwen3-TTS CustomVoice a este modelo, y variantes GGUF para despliegue con ggtts.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (rank 64) sobre Qwen3-TTS 12Hz 1.7B (modelo TTS basado en transformer con códec de 12 Hz) |
| Parámetros totales | No disponible (el adaptador LoRA pesa 139,5 MB en fp16; el modelo base declara 1.7B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (segmentación de texto de hasta 45 caracteres por fragmento, cortada por puntuación) |
| Tipos de cuantización | No disponible en la información del adaptador; existe una variante GGUF publicada aparte |
| Idiomas soportados | yue (cantonés), zh (chino) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, extra_tensors.safetensors); existe variante GGUF |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 aplicado sobre 196 proyecciones del componente "talker" del modelo Qwen3-TTS 12Hz 1.7B. El modelo base es un sistema TTS de los autores de Qwen, entrenado según su informe técnico (arXiv:2601.15621) con más de 5 millones de horas de datos cuyas fuentes no se han divulgado. El adaptador en sí se ha entrenado únicamente con datos CC-0 de Common Voice: el conjunto yue 22.0 y, en la fase lingüística, zh-HK 27.0. Cada clip se restauró con la herramienta Sidon, recuperando dinámica y recortando los extremos.

El entrenamiento es reproducible con semilla fija: la receta pública, ejecutada con semilla 2, reconstruye el modelo bit a bit. La v0.0.5 introduce segmentación de hasta 45 caracteres por fragmento (frente a unos 23 en la v0.0.1), cortando por puntuación, y renombra el hablante a `hk_voice_343` manteniendo el mismo vector de hablante. Frente a la v0.0.1, en prosa larga no vista se midieron 56 caracteres perdidos frente a 63, y en escucha ciega un oyente nativo prefirió la v0.0.5 en 15 párrafos frente a 8; el rango de sonoridad es 1,4 dB más estrecho. El paquete incluye un informe de reconstrucción SVD por tensor (recovery_report.json).

## Capacidades

- Síntesis de voz (text-to-speech) en cantonés de Hong Kong con voz femenina.
- Síntesis en chino (zh) gracias a la incorporación de Common Voice zh-HK en la fase lingüística.
- Segmentación automática de texto largo por puntuación, con fragmentos de hasta 45 caracteres.
- Voz de hablante fija (`hk_voice_343`) horneada en el adaptador mediante embedding de hablante.
- Control emocional opcional mediante el paquete complementario de emotion steering (ira, miedo, tristeza), que transfiere parte de las capacidades de Qwen3-TTS CustomVoice.
- Compatibilidad con PyTorch (script `torch/steer.py` para el guiado emocional) y con el runtime ggtts para la variante GGUF.
- No se documentan capacidades de clonación de voz, tool calling ni razonamiento multi-paso: es un modelo exclusivamente TTS.

## Casos de uso

- Locución para audios de atención al cliente en cantonés: el modelo genera voz femenina natural para mensajes de IVR y respuestas pregrabadas, con licencia Apache-2.0 que permite uso comercial sin restricciones de atribución más allá del NOTICE.
- Audiolibros y contenido editorial en cantonés: la segmentación por puntuación de hasta 45 caracteres permite procesar párrafos largos de forma estable, con una tasa de caracteres perdidos medida de 56 en prosa no vista.
- Doblaje y subtitulado accesible: conversión de guiones escritos en yue o zh a audio para vídeos divulgativos, cursos o documentales, usando la variante GGUF para despliegue ligero.
- Asistentes de voz embebidos: integración en dispositivos con recursos limitados mediante la variante GGUF y el runtime ggtts, sin necesidad de GPU de datacenter.
- Prototipado de interfaces conversacionales en Hong Kong: generación rápida de prompts de voz para pruebas de usabilidad y maquetas de producto, con la ventaja de una licencia limpia para entornos corporativos.
- Investigación en TTS multilingüe: el par yue/zh y la receta reproducible con semilla fija permiten estudios comparativos de adaptación LoRA sobre modelos base propietarios.
- Contenido de accesibilidad: lectura de textos en cantonés para personas con discapacidad visual, con control emocional opcional para narrativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MOS, WER, MCD) en la información disponible. El autor reporta métricas internas comparativas entre v0.0.5 y v0.0.1:

| Métrica | v0.0.5 | v0.0.1 |
|---|---|---|
| Caracteres perdidos en prosa larga no vista | 56 | 63 |
| Preferencia en escucha ciega (oyente nativo) | 15 párrafos | 8 párrafos |
| Rango de sonoridad | 1,4 dB más estrecho | referencia |
| Longitud máxima de fragmento | 45 caracteres | ~23 caracteres |

## Requisitos de hardware

- El adaptador LoRA pesa 139,5 MB en fp16; el modelo base Qwen3-TTS 12Hz 1.7B requiere cargar sus pesos completos, cuyo tamaño exacto no se detalla en la información disponible.
- VRAM estimada para inferencia: no disponible de forma explícita; un modelo de 1.7B en fp16 requiere aproximadamente 3,4 GB solo para pesos, más overhead de activaciones y códec.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una RTX 4090 o RTX 3090 debería ser suficiente para el modelo base en fp16; para despliegue en producción se recomendarían A100 o H100 si se necesita throughput alto.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño de 1.7B, aunque no se confirma en la documentación.
- Opciones de despliegue: PyTorch con el script `scripts/apply_adapter.py` (fusión del adaptador), y ggtts para la variante GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hk-cantonese-cc0-qwen3-tts (este) | LoRA sobre 1.7B | No disponible | yue, zh | Apache-2.0 | Hugging Face |
| Qwen3-TTS 12Hz 1.7B Base | 1.7B | No disponible | No disponible | No disponible | Hugging Face (Qwen) |
| Kitten-TTS 2 Cantonese QAT (jmtl) | No disponible | No disponible | yue | No disponible | Hugging Face |
| Qwen3-TTS CustomVoice | No disponible | No disponible | No disponible | No disponible | Hugging Face (Qwen) |

La comparativa se limita a variantes del mismo autor y al modelo base, ya que no se dispone de datos de benchmarks ni especificaciones completas de alternativas TTS en cantonés en la información proporcionada.

## Limitaciones y advertencias

- El modelo base Qwen3-TTS fue entrenado con más de 5 millones de horas de datos de fuentes no divulgadas; el autor no reclama pureza de datos para el conjunto del modelo, solo para el adaptador (CC-0).
- Voz única: solo proporciona una voz femenina (`hk_voice_343`); no hay clonación ni selección de hablante.
- El control emocional no está integrado en este adaptador; requiere el paquete separado de emotion steering.
- Riesgo de alucinación en la pronunciación: no se documentan métricas de inteligibilidad (WER) ni de naturalidad (MOS) publicadas.
- Limitación de longitud: los fragmentos se cortan a 45 caracteres por puntuación, lo que puede afectar a la prosodia en textos sin puntuación clara.
- La licencia Apache-2.0 cubre el adaptador, pero el modelo base subyacente tiene sus propias condiciones que deben verificarse antes de uso comercial.
- No se documentan sesgos específicos de género, edad o acento dentro del cantonés; la voz es única y puede no representar la diversidad dialectal de Hong Kong.
- El archivo README contiene una nota interna de laboratorio no renderizada que menciona rutas de build; no afecta al uso del modelo pero indica que la documentación está pensada para el paquete distribuido, no para el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jmtl/hk-cantonese-cc0-qwen3-tts
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Paquete de guiado emocional: https://huggingface.co/jmtl/hk-cantonese-cc0-qwen3-tts-emotion-steering
- Variante GGUF: https://huggingface.co/jmtl/hk-cantonese-cc0-qwen3-tts-GGUF
- Kitten-TTS 2 Cantonese QAT: https://huggingface.co/jmtl/hk-cantonese-cc0-kitten-tts-2-qat
- Kitten-TTS 2 Cantonese QAT GGUF: https://huggingface.co/jmtl/hk-cantonese-cc0-kitten-tts-2-qat-GGUF
- Receta de entrenamiento: https://github.com/dandelion-love/qwen3-tts-cantonese-recipe
- Runtime ggtts: https://github.com/dandelion-love/ggtts
- Informe técnico de Qwen3-TTS: https://arxiv.org/abs/2601.15621
- Dataset Common Voice yue: https://huggingface.co/datasets/JackyHoCL/common_voice_22_yue
