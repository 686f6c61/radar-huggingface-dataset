# debdut/sensevoice-small-gguf-bf16

## Resumen

SenseVoiceSmall en formato GGUF BF16 es una conversión del modelo de reconocimiento automático de voz (ASR) SenseVoiceSmall, desarrollado por FunAudioLLM (grupo de investigación de Alibaba). El modelo original es un sistema de transcripción de voz basado en arquitectura SAN-M (Self-Attention with Memory) con CTC (Connectionist Temporal Classification), diseñado para transcribir audio en cinco idiomas: chino mandarín, inglés, japonés, coreano y cantonés.

Esta ficha correspone a la conversión a formato GGUF en precisión BF16 publicada por el usuario debdut en Hugging Face. El repositorio contiene un único archivo de 470,3 MB con 919 tensores, verificado mediante `gguf.GGUFReader`. El modelo cuenta con 234.000.287 parámetros totales y está pensado para su uso en herramientas de inferencia local compatibles con GGUF, aunque la model card advierte de que `transcribe-cpp` todavía no soporta la arquitectura `sensevoice`.

La relevancia de esta conversión radica en facilitar el despliegue de un modelo ASR multilingüe en entornos locales con formatos estandarizados, si bien la ausencia de licencia explícita, de datos de benchmarks propios y de soporte confirmado en motores de inferencia GGUF limita su uso en producción sin verificación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAN-M (Self-Attention with Memory) con CTC, arquitectura `sensevoice` en GGUF |
| Parametros totales | 234.000.287 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (única variante en este repositorio) |
| Idiomas soportados | Chino (zh), inglés (en), japonés (ja), coreano (ko), cantonés (yue) |
| Licencia | No disponible |
| Formato de pesos | GGUF (BF16) |

## Arquitectura y entrenamiento

El modelo subyacente, SenseVoiceSmall de FunAudioLLM, emplea una arquitectura SAN-M (Self-Attention with Memory) combinada con CTC para la transcripción de voz. La conversión a GGUF mantiene la arquitectura `sensevoice` y ha sido verificada mediante `gguf.GGUFReader`, que confirma la presencia de 919 tensores y un tamaño en disco de 470,3 MB. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original.

La model card de esta conversión no documenta innovaciones técnicas adicionales más allá del formato GGUF y la verificación de integridad del archivo. Se menciona explícitamente que `transcribe-cpp` no soporta todavía la arquitectura `sensevoice`, lo que implica que la compatibilidad con motores de inferencia GGUF está limitada por el momento.

## Capacidades

- Reconocimiento automático de voz (ASR) en cinco idiomas: chino mandarín, inglés, japonés, coreano y cantonés.
- Transcripción de audio a texto mediante arquitectura SAN-M con CTC.
- Soporte multilingüe nativo en los cinco idiomas indicados.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo de razonamiento explícito.
- No se documentan capacidades de traducción, diarización de hablantes ni puntuación automática en la información disponible.

## Casos de uso

- Transcripción de reuniones y notas de voz en entornos locales: el modelo puede procesar audio en chino, inglés, japonés, coreano o cantonés sin depender de servicios en la nube, gracias a su formato GGUF y tamaño reducido (470,3 MB).
- Subtitulado automático de vídeo en múltiples idiomas: al soportar cinco idiomas, puede integrarse en pipelines de generación de subtítulos para contenido audiovisual en esas lenguas.
- Asistentes de voz offline para aplicaciones de escritorio: el tamaño del modelo permite ejecutarlo en equipos con recursos moderados, aunque la compatibilidad con motores GGUF debe verificarse.
- Procesamiento de audio en entornos con restricciones de privacidad: al ejecutarse localmente, evita el envío de audio a servicios externos, lo que resulta adecuado para datos sensibles.
- Investigación en ASR multilingüe: el formato GGUF facilita la experimentación con herramientas de inferencia locales y la comparación con otros modelos ASR.
- Integración en aplicaciones de transcripción para atención al cliente: puede transcribir conversaciones grabadas en los idiomas soportados para su posterior análisis o archivado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de tamaño en disco (470,3 MB) y verificación de tensores (919 tensores verificados mediante `gguf.GGUFReader`), sin datos de precisión (WER, CER) ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 234 millones de parámetros en BF16 (470,3 MB en disco), la inferencia requeriría aproximadamente 0,5-1 GB de VRAM, aunque no se dispone de datos oficiales.
- GPU recomendadas: no disponible. Por el tamaño del modelo, cabría en GPUs consumer como RTX 3060, RTX 4060 o superiores, pero no hay confirmación oficial.
- Cabe en GPU consumer: sí, por tamaño (menos de 1 GB de pesos), aunque la compatibilidad de software con la arquitectura `sensevoice` en GGUF no está confirmada.
- Opciones de despliegue: GGUF es compatible con llama.cpp y derivados, pero la model card advierte de que `transcribe-cpp` no soporta todavía la arquitectura `sensevoice`. No se documentan opciones como vLLM, TGI u Ollama para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| SenseVoiceSmall (GGUF BF16, debdut) | 234 M | No disponible | zh, en, ja, ko, yue | No disponible | GGUF | Hugging Face |
| Whisper Small (OpenAI) | ~244 M | 30 s de audio | ~99 idiomas | MIT | PyTorch, GGUF (conversiones) | Hugging Face, OpenAI |
| Whisper Medium (OpenAI) | ~769 M | 30 s de audio | ~99 idiomas | MIT | PyTorch, GGUF (conversiones) | Hugging Face, OpenAI |

La comparativa se basa en el tamaño de parámetros y la categoría (ASR). SenseVoiceSmall tiene un tamaño similar a Whisper Small (~244 M), pero soporta menos idiomas (5 frente a ~99) y no se dispone de datos de rendimiento (WER) para comparar. La licencia de SenseVoiceSmall no está disponible en esta ficha, mientras que Whisper se distribuye bajo licencia MIT.

## Limitaciones y advertencias

- La licencia no está disponible en la información proporcionada, lo que impide confirmar si el uso comercial está permitido.
- No se han publicado benchmarks de precisión (WER, CER) en esta conversión, por lo que el rendimiento real es desconocido.
- La model card advierte de que `transcribe-cpp` no soporta todavía la arquitectura `sensevoice`, lo que limita la compatibilidad con motores de inferencia GGUF.
- El modelo solo soporta cinco idiomas (zh, en, ja, ko, yue), lo que restringe su uso en entornos multilingües más amplios.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado principalmente con datos de Asia Oriental, podría presentar sesgos en acentos o variantes dialectales no representadas.
- Riesgo de alucinación en transcripciones: no se documenta, pero es un riesgo inherente a los modelos ASR en audio con ruido o baja calidad.
- No se dispone de información sobre la longitud máxima de audio procesable ni sobre el contexto de entrada.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face (conversión GGUF): https://huggingface.co/debdut/sensevoice-small-gguf-bf16
- Modelo original upstream: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Repositorio FunAudioLLM: no disponible en la información proporcionada
- Paper o blog: no disponible en la información proporcionada
