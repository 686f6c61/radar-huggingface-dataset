# darkem0/whisperturbo-fp-mlx-4bit

## Resumen

WhisperTurbo-FP MLX 4-bit es una conversión cuantizada del checkpoint WhisperTurbo-FP V48-MB (autor darkem0), un modelo de reconocimiento automático del habla (ASR) basado en la arquitectura Whisper de OpenAI y ajustado para turco. El artefacto está empaquetado en formato MLX con cuantización afín de 4 bits y tamaño de grupo 64, pensado para ejecutarse en Apple Silicon mediante la librería `mlx-whisper`.

El modelo resuelve la transcripción de audio en turco en entornos locales de Apple (Mac con chips M-series), reduciendo el peso del checkpoint a aproximadamente 0,5 GB en el repositorio. Su relevancia es acotada: se trata de una conversión derivada de un modelo base, no de un entrenamiento nuevo, y el propio autor advierte de que la precisión del artefacto convertido y el rendimiento en tiempo de ejecución no están verificados.

No se dispone de información sobre el número de parámetros, la longitud de contexto de audio ni los datos de entrenamiento del modelo base en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para ASR), convertido a MLX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper, valor no especificado en la model card) |
| Tipos de cuantizacion | MLX affine 4-bit, group size 64 |
| Idiomas soportados | turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (repo de 0,5 GB); el modelo padre está en Safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Whisper de OpenAI, un transformer encoder-decoder diseñado para transcripción y traducción de voz, en este caso especializado en turco mediante fine-tuning sobre el checkpoint WhisperTurbo-FP V48-MB. La conversión a MLX aplica cuantización afín de 4 bits con tamaño de grupo 64, una técnica estándar de `mlx-examples` para reducir el peso y habilitar inferencia en memoria unificada de Apple Silicon.

No se han publicado en la información disponible datos sobre el número de tokens de audio utilizados en el entrenamiento, la composición del dataset turco, ni si hubo etapas de RLHF o DPO. El autor indica que la conversión se realizó con `mlx-examples` (commit `796f5b53`) y que se verificaron la configuración y la estructura Safetensors del artefacto resultante, pero no la precisión de transcripción ni el rendimiento en runtime.

## Capacidades

- Transcripción de voz a texto en turco (`automatic-speech-recognition`).
- Ejecución local en Apple Silicon mediante `mlx-whisper`.
- Inferencia con pesos cuantizados a 4 bits para reducir huella de memoria.
- No se documentan capacidades de traducción, diarización de hablantes, tool calling, agentes ni modo de razonamiento.
- No se documenta soporte multilingüe más allá del turco.

## Casos de uso

- Transcripción de reuniones y notas de voz en turco en un Mac: el modelo puede procesar archivos de audio locales con `mlx_whisper recording.wav --model darkem0/whisperturbo-fp-mlx-4bit --language tr`, sin enviar datos a la nube.
- Subtitulado de vídeo en turco en flujos de edición locales: al ejecutarse en Apple Silicon con un checkpoint de ~0,5 GB, es viable generar subtítulos por lotes en un portátil.
- Prototipado de asistentes de voz en turco: integrable en pipelines de Python que usen `mlx-whisper` para convertir audio en texto antes de pasarlo a un LLM.
- Investigación en ASR turco de bajo consumo: útil como baseline cuantizado para comparar latencia y precisión frente al modelo padre en Safetensors.
- Aplicaciones de accesibilidad en macOS: dictado y transcripción offline para usuarios turcófonos sin conexión.
- Evaluación de cuantización: caso de estudio para medir el impacto de MLX 4-bit frente al checkpoint original en tareas de transcripción turca.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor señala explícitamente que las puntuaciones del modelo padre corresponden a su configuración original en Transformers y que la precisión del artefacto convertido y el rendimiento en Apple Silicon no están verificados.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 0,5 GB en disco; la memoria en inferencia depende del tamaño real del modelo padre (no disponible) y de la ventana de audio procesada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada; no está pensado para GPUs NVIDIA.
- Cabe en consumer GPU: sí, en equipos Apple con memoria unificada suficiente; no aplica a GPUs discretas convencionales por el formato MLX.
- Opciones de despliegue: `mlx-whisper` (librería oficial para ejecutar Whisper en MLX); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor no ha publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| darkem0/whisperturbo-fp-mlx-4bit | no disponible | no disponible | tr | Apache-2.0 | MLX 4-bit |
| darkem0/whisperturbo-fp (padre) | no disponible | no disponible | tr | Apache-2.0 | Safetensors |
| Whisper small/medium de OpenAI | 244M / 769M (referencia pública) | ventana de audio estándar de Whisper | multilingüe | MIT (referencia pública) | Safetensors, GGUF, MLX |

La comparación con Whisper de OpenAI se ofrece solo como referencia de categoría; no se dispone de datos de rendimiento del modelo de darkem0 para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- La precisión de transcripción del artefacto cuantizado no está verificada; puede degradarse respecto al checkpoint padre en Safetensors.
- El rendimiento en runtime de Apple Silicon no ha sido medido ni publicado.
- Solo soporta turco; no hay evidencia de capacidades multilingües.
- La cuantización a 4 bits introduce pérdida de precisión potencial en ASR, especialmente en audio ruidoso o con acentos.
- Riesgo de alucinación típico de Whisper en segmentos silenciosos o audio de baja calidad.
- Licencia Apache-2.0: permite uso comercial, pero el usuario debe verificar el cumplimiento de las obligaciones de atribución y las condiciones del modelo padre.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria.
- No se documentan sesgos específicos del ajuste en turco.

## Enlaces

- Hugging Face: https://huggingface.co/darkem0/whisperturbo-fp-mlx-4bit
- Modelo padre: https://huggingface.co/darkem0/whisperturbo-fp
- Checkpoint V48-MB: https://huggingface.co/darkem0/whisperturbo-fp/tree/74046a0428a094f5d4e7277f554da154ed7b2506
- Repositorio mlx-examples (conversión Whisper): https://github.com/ml-explore/mlx-examples/tree/796f5b53cab69a3d48a44233ce21aae889e94a08/whisper
