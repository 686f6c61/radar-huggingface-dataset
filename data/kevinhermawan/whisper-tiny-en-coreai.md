# kevinhermawan/whisper-tiny.en-CoreAI

## Resumen

Whisper tiny.en para Core AI es una conversión del modelo de reconocimiento automático del habla (ASR) Whisper tiny.en de OpenAI al formato Core AI de Apple, orientado a la inferencia en dispositivo. El modelo original, publicado en 2022 junto con el artículo "Robust Speech Recognition via Large-Scale Weak Supervision", es un transformer encoder-decoder entrenado con supervisión débil a gran escala para transcribir audio en inglés. Esta versión concreta la mantiene Kevin Hermawan y no está afiliada ni patrocinada por Apple ni por OpenAI.

La relevancia de esta conversión es práctica: empaqueta el modelo en tres artefactos (`features.aimodel`, `encoder.aimodel`, `decoder.aimodel`) que permiten ejecutar el pipeline completo de ASR en el dispositivo, sin depender de servicios en la nube. El encoder y el decoder se almacenan en float16, mientras que el extractor de características log-mel calcula en float32. El repositorio ocupa aproximadamente 0,1 GB, lo que refleja el tamaño reducido de la variante tiny.

Al tratarse de la variante "tiny" y de la versión "en" (solo inglés), el modelo está pensado para transcripciones rápidas de audio corto en entornos con recursos limitados, no para transcripción multilingüe ni para audio de larga duración. La licencia es MIT, heredada del modelo original de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), convertido a formato Core AI |
| Parametros totales | no disponible (variante tiny de Whisper; el autor no publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 s de audio de entrada (ventana fija de Whisper); contexto de texto del decoder no disponible |
| Tipos de cuantizacion | float16 en encoder y decoder; float32 en el modelo de características log-mel |
| Idiomas soportados | ingles (en) |
| Licencia | MIT (Copyright (c) 2022 OpenAI) |
| Formato de pesos | Core AI (`features.aimodel`, `encoder.aimodel`, `decoder.aimodel`), mas `tokens.json` y `manifest.json` |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper tiny.en de OpenAI, un transformer encoder-decoder con atención estándar. El pipeline se divide en tres componentes: un modelo de características que recibe 30 segundos de audio mono a 16 kHz y produce características log-mel en float16 (calculando internamente en float32); un encoder que transforma esas características en las claves y valores de cross-attention de cada capa del decoder; y un decoder que recibe tokens y devuelve logits junto con las puntuaciones de cross-attention de las cabezas de alineación. Los archivos `tokens.json` y `manifest.json` contienen los bytes de cada token codificados en base64 y las constantes de decodificación (tokens especiales, idiomas y cabezas de alineación).

El entrenamiento original de Whisper se basa en supervisión débil a gran escala sobre pares audio-transcripción, según el artículo de Radford et al. (2022). La model card de esta conversión no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; esa información corresponde al modelo original y no se reproduce aquí. La innovación técnica de esta ficha es la conversión a Core AI: el autor verifica que, sobre la grabación de prueba `jfk.flac` de OpenAI, los tokens greedy de los modelos convertidos coinciden con los de `generate` de Transformers.

## Capacidades

- Reconocimiento automático del habla en inglés sobre ventanas de 30 segundos de audio mono a 16 kHz.
- Extracción de características log-mel integrada en el propio paquete Core AI.
- Decodificación greedy con tokens especiales y constantes de decodificación definidas en `manifest.json`.
- Salida de puntuaciones de cross-attention de las cabezas de alineación, útiles para tareas de alineación temporal.
- Inferencia en dispositivo, sin llamadas a servicios externos.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es multilingüe: solo inglés.
- No incluye visión, audio generativo ni modo de razonamiento explícito.

## Casos de uso

- Transcripción local en aplicaciones macOS/iOS: el paquete Core AI permite transcribir notas de voz o reuniones cortas directamente en el dispositivo, sin enviar audio a la nube y con la ventana de 30 segundos que impone Whisper.
- Subtitulado de clips breves: para fragmentos de audio de hasta 30 segundos, el decoder produce tokens de texto que pueden formatearse como subtítulos; la alineación por cabezas de cross-attention facilita los tiempos.
- Dictado por voz en editores de texto: integrado en una app de escritorio, el modelo convierte dictados en inglés en texto con latencia baja gracias al tamaño tiny y a la ejecución en float16.
- Preprocesado de audio en pipelines de datos: el modelo de características log-mel puede reutilizarse para extraer representaciones de audio que alimenten otros modelos o análisis, sin cargar el decoder.
- Prototipado y evaluación de ASR en dispositivo: útil para comparar la calidad de la conversión Core AI frente a Transformers usando `jfk.flac` u otras grabaciones de referencia.
- Aplicaciones de accesibilidad: transcripción en tiempo casi real de conversaciones cercanas al micrófono en inglés, con procesamiento local que preserva la privacidad del audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que los tokens greedy de los modelos convertidos coinciden con los de `generate` de Transformers sobre `jfk.flac`; no se aportan métricas de WER, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo tiny en float16 y con un repositorio de 0,1 GB, la huella de memoria es reducida, pero el autor no publica cifras.
- GPU recomendadas: no disponible; el formato Core AI está orientado a hardware Apple (SoC con Neural Engine/GPU integrada), no a GPU NVIDIA.
- Compatibilidad con GPU de consumo: no aplica en el sentido habitual; el despliegue previsto es en dispositivos Apple compatibles con Core AI.
- Opciones de despliegue: runtime Core AI de Apple con los tres archivos `.aimodel`; para el modelo original en otros entornos, Transformers, faster-whisper, whisper.cpp o llama.cpp no son equivalentes directos de este paquete.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| kevinhermawan/whisper-tiny.en-CoreAI | no disponible (tiny) | 30 s | en | MIT | Core AI |
| openai/whisper-tiny.en | no disponible (tiny) | 30 s | en | MIT | PyTorch/safetensors |
| openai/whisper-tiny | no disponible (tiny) | 30 s | multilingue | MIT | PyTorch/safetensors |
| openai/whisper-base.en | no disponible (base) | 30 s | en | MIT | PyTorch/safetensors |

La comparación se limita a variantes de la misma familia Whisper; no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Solo admite inglés; el audio en otros idiomas no se transcribirá correctamente.
- Ventana fija de 30 segundos: el audio más largo debe segmentarse antes de la inferencia.
- Al ser la variante tiny, la precisión de transcripción es inferior a la de variantes base, small o medium de Whisper; no se aportan cifras de WER.
- Riesgo de alucinación de texto en audio con ruido, silencios largos o música, comportamiento conocido de la familia Whisper.
- Sesgos heredados del entrenamiento original con supervisión débil a gran escala; la model card no documenta sesgos específicos.
- La licencia MIT permite uso comercial, pero el aviso de copyright de OpenAI debe conservarse.
- El repositorio no está afiliado, respaldado ni patrocinado por Apple ni por OpenAI; las marcas pertenecen a sus titulares.
- Depende del runtime Core AI de Apple; no es portable directamente a otros entornos sin reconversión.
- El paquete no incluye un tokenizador en formato estándar de Hugging Face, sino `tokens.json` en base64, lo que exige adaptar el pipeline de decodificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kevinhermawan/whisper-tiny.en-CoreAI
- Modelo base: https://huggingface.co/openai/whisper-tiny.en
- Articulo: https://arxiv.org/abs/2212.04356
