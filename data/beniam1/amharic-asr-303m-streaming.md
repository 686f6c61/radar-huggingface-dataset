# beniam1/amharic-asr-303m-streaming

## Resumen

`beniam1/amharic-asr-303m-streaming` es un modelo de reconocimiento automático del habla (ASR) en amárico de 303 millones de parámetros, publicado por el usuario `beniam1` como variante orientada a streaming de su modelo base `beniam1/amharic-asr-303m`. Está construido sobre la arquitectura W2v-BERT con cabeza CTC, una combinación habitual en sistemas ASR modernos que separa la extracción de representaciones auto-supervisadas del decodificador secuencial.

El modelo se distribuye en formato MLX, la librería de Apple para ejecución en silicio propio, lo que indica que su objetivo principal es la inferencia en dispositivos Apple (Mac con chips M-series) y no en GPUs de centro de datos. La etiqueta `streaming` y `on-device` refuerza esa orientación hacia transcripción continua en tiempo real con baja latencia y sin depender de la nube.

Su relevancia radica en la escasez de modelos ASR abiertos para amárico, una de las lenguas etiópicas con mayor número de hablantes y con recursos limitados en herramientas de voz. El modelo se ha entrenado o ajustado con el corpus `google/WaxalNLP`, un conjunto de datos multilingüe de lenguas africanas, y se publica bajo licencia CC-BY-SA 4.0 con acceso restringido (gated). El repositorio ocupa 3,6 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | W2v-BERT con cabeza CTC (transformer auto-supervisado para habla + clasificador CTC) |
| Parametros totales | 303 millones (según el nombre del modelo) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de audio; la ventana de entrada en streaming no está documentada) |
| Tipos de cuantizacion | Cuantización MLX (etiqueta `quantization`); niveles concretos no disponibles |
| Idiomas soportados | Amárico (`am`) |
| Licencia | CC-BY-SA 4.0 |
| Formato de pesos | MLX (librería `mlx`); no se indica disponibilidad de safetensors ni GGUF |
| Modelo base | `beniam1/amharic-asr-303m` (fine-tuning) |
| Dataset de entrenamiento | `google/WaxalNLP` |
| Tarea | Automatic speech recognition (CTC) |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |
| Tamano del repositorio | 3,6 GB |

## Arquitectura y entrenamiento

El modelo emplea W2v-BERT, una arquitectura de transformer preentrenado de forma auto-supervisada sobre audio que combina objetivos de modelado contrastivo y enmascarado de características acústicas, seguida de una cabeza CTC para la transcripción. El ajuste fino parte de `beniam1/amharic-asr-303m`, que a su vez se entrenó con datos de `google/WaxalNLP`. La variante `streaming` añade soporte para procesar audio de forma incremental, lo que permite emitir transcripciones parciales mientras el audio sigue llegando, en lugar de exigir la frase completa antes de decodificar.

No se dispone de información sobre el número de tokens o horas de audio utilizadas en el ajuste, la composición exacta del dataset, ni si se aplicaron técnicas de refinamiento como RLHF o DPO (poco habituales en ASR). Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal. La etiqueta `pytorch` junto a `mlx` sugiere que el modelo se entrenó o convirtió desde PyTorch, pero no se detalla el procedimiento.

## Capacidades

- Reconocimiento automático del habla en amárico con salida de texto mediante decodificación CTC.
- Modo streaming: transcripción incremental de audio con emisión de hipótesis parciales.
- Ejecución on-device en dispositivos Apple mediante MLX, con cuantización para reducir el consumo de memoria.
- Procesamiento de audio de un solo idioma (amárico); no se declara soporte multilingüe.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente ASR.
- No se documentan capacidades de visión, audio generativo ni modo de razonamiento explícito.

## Casos de uso

- Transcripción de reuniones y entrevistas en amárico en un Mac: el modelo puede procesar audio en streaming desde el micrófono o un archivo y generar texto en tiempo real, aprovechando MLX para evitar el envío de datos a la nube.
- Subtitulado de vídeo en amárico: la emisión incremental de hipótesis permite alinear subtítulos con el audio con latencia reducida, adecuado para contenido educativo o informativo.
- Asistentes de voz locales para hablantes de amárico: al ejecutarse on-device y con cuantización, se integra en aplicaciones de escritorio o móviles Apple sin conexión.
- Accesibilidad para personas con discapacidad auditiva: transcripción en directo de conversaciones presenciales en amárico en un portátil.
- Procesamiento de archivo de radio o podcast en amárico: transcripción por lotes de horas de audio para indexación y búsqueda textual.
- Investigación lingüística y creación de corpus: generación de transcripciones para estudios de lenguas etiópicas con recursos escasos, dado que el modelo se apoya en WaxalNLP.
- Integración en aplicaciones de notas de voz: dictado en amárico con salida de texto en el propio dispositivo, sin coste de API externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: con 303 millones de parámetros, el peso en precisión completa (FP32) ronda los 1,2 GB; en FP16/BF16 aproximadamente 0,6 GB, y con cuantización de 4-8 bits entre 0,2 y 0,4 GB. No se documentan cifras oficiales de cuantización.
- GPU recomendadas: orientado a Apple Silicon (chips M1, M2, M3, M4 y sus variantes Pro/Max/Ultra) mediante MLX. Para GPUs NVIDIA no se indica soporte directo, aunque el tag `pytorch` podría permitir conversión desde el modelo base.
- Cabe en GPU de consumo: sí, por su tamaño; en Apple Silicon cabe incluso en configuraciones de 8 GB de memoria unificada con cuantización.
- Opciones de despliegue: MLX (librería nativa declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el modo streaming sugiere baja latencia, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `beniam1/amharic-asr-303m-streaming` | 303 M | No disponible (streaming) | No disponible | CC-BY-SA 4.0 | HF, acceso restringido |
| `beniam1/amharic-asr-303m` (base) | 303 M | No disponible | No disponible | No disponible | HF |
| Whisper (large-v3) de OpenAI | 1.550 M | Ventana fija de 30 s | Multilingüe; resultados específicos en amárico no disponibles en esta ficha | MIT | Abierto |
| Wav2Vec2 / MMS de Meta para lenguas africanas | Variable | Ventana fija | No disponible | Según variante | Abierto |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated; es necesario aceptar condiciones en Hugging Face para descargar los pesos, lo que condiciona el uso en producción.
- Licencia CC-BY-SA 4.0: obliga a atribución y a compartir obras derivadas bajo la misma licencia; puede no ser compatible con productos comerciales cerrados.
- Un solo idioma (amárico): no se declara cobertura de otras lenguas etiópicas ni de code-switching.
- Sesgos y alucinaciones: no hay documentación sobre sesgos de género, dialecto o acento en la información disponible; en ASR CTC es habitual que la decodificación produzca texto plausible pero incorrecto en audio ruidoso o con acentos no vistos.
- Ejecución ligada a MLX: el formato distribuido y la librería declarada son específicos de Apple; usarlo en otros entornos requiere conversión no documentada.
- Sin benchmarks: no se han publicado métricas (WER, CER) que permitan evaluar su calidad frente a alternativas, lo que supone un riesgo para su adopción en producción.
- Comportamiento en streaming sin documentación: no se especifican el tamaño de bloque, la latencia de emisión ni la estructura de hipótesis parciales.
- Repositorio sin tracción: cero descargas y cero likes en el momento de la consulta; no se ha validado de forma comunitaria.

## Enlaces

- [Hugging Face: beniam1/amharic-asr-303m-streaming](https://huggingface.co/beniam1/amharic-asr-303m-streaming)
- [Hugging Face: modelo base beniam1/amharic-asr-303m](https://huggingface.co/beniam1/amharic-asr-303m)
- [Dataset google/WaxalNLP](https://huggingface.co/datasets/google/WaxalNLP)
