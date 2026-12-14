# byte24/parakeet-tdt-0.6b-v3-uk-int8-sherpa

## Resumen

Parakeet TDT 0.6B v3 UK int8 sherpa es una versión cuantizada a int8 y exportada a formato ONNX del modelo de reconocimiento automático del habla (ASR) en ucraniano de Yurii Ihnatov, que a su vez es un ajuste fino del modelo base de NVIDIA Parakeet TDT 0.6B v3. El autor de esta conversión es byte24, y su propósito es hacer el modelo desplegable en entornos de inferencia ligeros mediante sherpa-onnx, en concreto a través del tipo de grafo `nemo_transducer`. La model card indica que esta variante se utiliza en la aplicación Android VoiceBubble.

Se trata de un modelo de arquitectura transducer (RNN-T con decodificación TDT, token-and-duration transducer) con aproximadamente 0,6 mil millones de parámetros, especializado exclusivamente en transcripción de voz en ucraniano. La conversión a ONNX con cuantización int8 de los pesos MatMul y convoluciones pointwise reduce el tamaño del encoder a 622 MB, lo que facilita su integración en aplicaciones móviles y despliegues con recursos limitados.

La relevancia de esta ficha radica en que ofrece una alternativa práctica para ASR en ucraniano fuera del ecosistema NeMo original, empaquetada con los cuatro artefactos necesarios (encoder, decoder, joiner y tokens.txt) y con sumas de verificación SHA-256 publicadas. No obstante, la información disponible sobre entrenamiento, benchmarks y rendimiento es muy limitada, ya que la model card se centra en el proceso de conversión y no en las capacidades del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transducer (RNN-T con decodificacion TDT, token-and-duration transducer) |
| Parametros totales | Aproximadamente 0,6 mil millones (segun el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Int8 (pesos MatMul y convoluciones pointwise, por canal de salida); convoluciones depthwise en fp32 |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.int8.onnx, joiner.int8.onnx) y tokens.txt |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transducer de NVIDIA Parakeet, en su variante TDT (token-and-duration transducer), que predice conjuntamente tokens y duraciones para mejorar la eficiencia de decodificación frente a un RNN-T clásico. Consta de tres componentes exportados por separado a ONNX: encoder, decoder y joiner, más el vocabulario en tokens.txt. La cuantización aplicada convierte a int8 los pesos de las multiplicaciones matriciales y de las convoluciones pointwise con granularidad por canal de salida, mientras que las convoluciones depthwise se mantienen en fp32, una decisión habitual para preservar precisión en capas sensibles.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del corpus en ucraniano ni si se aplicaron técnicas de ajuste como RLHF o aumentación de datos en el fine-tune de Ihnatov. La model card de esta conversión no documenta el proceso de entrenamiento original, solo el de exportación y cuantización. Tampoco se detalla la técnica de decodificación especulativa ni otras optimizaciones de inferencia más allá del propio formato ONNX para sherpa-onnx.

## Capacidades

- Reconocimiento automático del habla (ASR) en ucraniano, con salida de transcripción textual.
- Decodificación transducer con predicción conjunta de tokens y duraciones (TDT).
- Inferencia mediante sherpa-onnx con el tipo de grafo `nemo_transducer`.
- Ejecución en entornos con recursos limitados gracias a la cuantización int8 y al formato ONNX.
- Integración en aplicaciones móviles; la model card cita su uso en la app Android VoiceBubble.
- No se documentan capacidades de traducción, diarización, puntuación automática, tool calling ni agentes.
- No se documentan capacidades multimodales (visión, audio más allá del ASR) ni modo de razonamiento.

## Casos de uso

- Transcripción de audio en ucraniano en aplicaciones Android: el modelo está empaquetado en ONNX int8 y pensado para sherpa-onnx, lo que permite integrarlo en apps móviles con un encoder de 622 MB y sin dependencia de frameworks pesados.
- Subtitulado automático de vídeo o pódcast en ucraniano: se puede procesar el audio por segmentos y generar transcripciones con el decoder y joiner exportados, adecuado para pipelines por lotes.
- Asistentes de voz en ucraniano: la salida de transcripción puede alimentar un módulo de comprensión del lenguaje o un sistema de comandos, usando el modelo como capa ASR dentro de un pipeline mayor.
- Indexación y búsqueda de contenido hablado: transcribir archivos de audio para generar índices de texto que permitan búsqueda posterior, aprovechando el bajo coste de inferencia del modelo cuantizado.
- Accesibilidad para personas con discapacidad auditiva: generación de transcripciones en tiempo casi real en dispositivos de gama media, dado el reducido tamaño del modelo.
- Procesamiento en el borde (edge computing): despliegue en dispositivos sin GPU dedicada o con memoria limitada, ya que la variante int8 reduce los requisitos frente al modelo original en fp32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el encoder int8 ocupa 622 MB y el repositorio completo 0,7 GB, por lo que la huella en memoria es reducida.
- GPU recomendadas: no especificadas; al ser ONNX int8, puede ejecutarse en CPU y en GPU de gama baja, aunque no se documentan modelos concretos.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo, pero no hay confirmación oficial en la información disponible.
- Opciones de despliegue: sherpa-onnx (tipo `nemo_transducer`), con los ficheros encoder.int8.onnx, decoder.int8.onnx, joiner.int8.onnx y tokens.txt.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| byte24/parakeet-tdt-0.6b-v3-uk-int8-sherpa | ~0,6 B | no disponible | uk | CC-BY-4.0 | ONNX int8 |
| ihnatov-yuri/parakeet-tdt-0.6b-v3-uk | ~0,6 B | no disponible | uk | CC-BY-4.0 | no disponible |
| nvidia/parakeet-tdt-0.6b-v3 | ~0,6 B | no disponible | no disponible | CC-BY-4.0 | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado únicamente en ucraniano; no se documenta soporte para otros idiomas.
- No se han publicado métricas de precisión (WER/CER) ni benchmarks, por lo que el rendimiento real es desconocido.
- La cuantización int8 puede introducir una degradación de precisión respecto al modelo en fp32, no cuantificada en la model card.
- Riesgo de alucinación o transcripciones erróneas en audio con ruido, acentos o vocabulario técnico, sin datos que lo cuantifiquen.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es necesario citar a los autores originales (NVIDIA, Ihnatov y byte24).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.
- No se documentan sesgos específicos ni limitaciones de contexto, al tratarse de un modelo ASR y no de un modelo generativo de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/byte24/parakeet-tdt-0.6b-v3-uk-int8-sherpa
- Modelo base (NVIDIA): https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Ajuste fino en ucraniano: https://huggingface.co/ihnatov-yuri/parakeet-tdt-0.6b-v3-uk
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
