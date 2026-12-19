# diarizeapp/wav2vec2-aligner-ja

## Resumen

`diarizeapp/wav2vec2-aligner-ja` es una exportación ONNX Runtime del modelo `reazon-research/japanese-wav2vec2-base-rs35kh`, preparada específicamente para tareas de forced alignment (alineamiento forzado) sobre audio en japonés mediante cabecera CTC. El modelo lo publica el usuario `diarizeapp` como parte de su herramienta `diarize`, y su propósito es obtener marcas temporales precisas a nivel de token o palabra dado un audio y una transcripción conocida.

La pieza fundamental del repositorio es `wav2vec2_aligner_int8.onnx`, un grafo cuantizado en INT8 (solo las operaciones MatMul) de 132,3 MB, acompañado de un vocabulario de 3004 tokens (`blank_id=0`, `word_sep_id=3003`) y un `metadata.json` con el contrato de ejecución. La model card reporta una paridad casi exacta frente a la referencia en PyTorch FP32 (coseno de logits 0,99961 y 100 % de coincidencia en argmax) y una mejora de latencia en CPU ARM64 (826,2 ms frente a 983,4 ms en una sonda de 5,0 segundos).

Es relevante porque ofrece un artefacto listo para producción, ligero y portable, que evita la dependencia de PyTorch en pipelines de diarización y subtitulado, con licencia Apache 2.0 y sin necesidad de GPU para inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 (encoder convolucional + transformer, cabecera CTC) |
| Parametros totales | no disponible (variante base del modelo original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio; la sonda de referencia usa 5,0 s) |
| Tipos de cuantizacion | INT8 (solo operaciones MatMul) y FP32 de referencia |
| Idiomas soportados | japones (implícito por el modelo base `japanese-wav2vec2-base-rs35kh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`wav2vec2_aligner_int8.onnx`, 132,3 MB) |
| Tamaño del repositorio | 1,3 GB |
| Vocabulario | 3004 tokens (`blank_id=0`, `word_sep_id=3003`) |
| Pipeline declarado | no disponible |

## Arquitectura y entrenamiento

El modelo subyacente es `reazon-research/japanese-wav2vec2-base-rs35kh`, un Wav2Vec2 de tamaño base entrenado por Reazon Research sobre audio en japonés (la nomenclatura "rs35kh" sugiere aproximadamente 35 000 horas de audio, aunque este dato no se confirma en la información disponible). Wav2Vec2 combina un extractor de características convolucional con un encoder transformer y se utiliza aquí con una cabecera CTC para alinear transcripciones con audio.

La exportación realizada por `diarizeapp` aplica cuantización INT8 únicamente a las operaciones MatMul del grafo, manteniendo el resto en precisión original. La model card reporta métricas de paridad frente a la referencia PyTorch FP32: coseno de logits de 0,99961 y coincidencia de argmax del 100,00 %. No se detallan en la información disponible los datos exactos de entrenamiento, el uso de RLHF/DPO (no aplica en un modelo CTC de alineamiento) ni innovaciones adicionales más allá de la propia cuantización y exportación a ONNX Runtime.

## Capacidades

- Forced alignment (alineamiento forzado) de audio en japonés contra una transcripción dada, con marcas temporales a nivel de token.
- Reconocimiento de voz basado en CTC (la cabecera CTC permite decodificación greedy o con beam search).
- Ejecución en CPU sin GPU mediante ONNX Runtime, con cuantización INT8 para reducir tamaño y latencia.
- Portabilidad multiplataforma gracias al formato ONNX (incluye soporte nativo en ARM64).
- Separación de palabras mediante el token especial `word_sep_id=3003`.
- No dispone de tool calling, capacidades de agente, visión, audio generativo ni modo de razonamiento; es un modelo puramente acústico de alineamiento/reconocimiento.

## Casos de uso

- **Diarización de hablantes con marcas temporales**: integrar el modelo en un pipeline de diarización para alinear cada segmento de habla con su transcripción y obtener timestamps por palabra, aprovechando que el artefacto está pensado para la herramienta `diarize`.
- **Generación de subtítulos SRT/VTT en japonés**: dado un audio y su transcripción, el modelo produce los tiempos de inicio y fin de cada palabra o token, que se agrupan en líneas de subtítulo.
- **Búsqueda y indexación de audio**: alinear transcripciones permite construir índices con timestamps para localizar fragmentos concretos en archivos largos de audio.
- **Evaluación de sistemas ASR**: usar el alineador como referencia para medir errores de temporización o para forzar la salida de un ASR a una transcripción conocida.
- **Análisis de locución y ritmo**: los timestamps por token permiten medir pausas, velocidad de habla y duración de sílabas en estudios de prosodia o calidad de locución.
- **Despliegue en dispositivos con recursos limitados**: al ser un ONNX INT8 de 132,3 MB y ejecutarse en CPU ARM64 (826,2 ms para 5,0 s de audio), es apto para servidores sin GPU o dispositivos edge.
- **Procesamiento por lotes en backend**: con ONNX Runtime se puede servir el modelo en un microservicio ligero para alinear grandes volúmenes de audio sin depender de PyTorch.

## Benchmarks y rendimiento

La model card incluye métricas de paridad y latencia en una sonda de 5,0 segundos sobre CPU ARM64:

| Build | Coseno de logits vs PyTorch FP32 | Coincidencia de argmax | p50 en CPU ARM64 | Tamaño |
|---|---:|---:|---:|---:|
| Referencia FP32 | 1,0 | 100,00 % | 983,4 ms | no disponible |
| INT8 MatMul-only (`wav2vec2_aligner_int8.onnx`) | 0,99961 | 100,00 % | 826,2 ms | 132,3 MB |

No se han publicado resultados de benchmarks estándar (WER, MMLU, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM**: no requiere GPU; el artefacto está diseñado para ejecución en CPU mediante ONNX Runtime. En caso de ejecutarse en GPU, el tamaño del grafo INT8 (132,3 MB) implicaría un consumo de VRAM muy reducido (por debajo de 1 GB), aunque no se proporcionan cifras oficiales.
- **GPU recomendadas**: no aplica; cualquier GPU con soporte ONNX Runtime podría usarse, pero no es el escenario objetivo.
- **CPU**: probado en ARM64 con una latencia p50 de 826,2 ms para 5,0 s de audio (INT8), lo que equivale a un factor de tiempo real aproximado de 0,165 (unas 6 veces más rápido que tiempo real en esa sonda).
- **Opciones de despliegue**: ONNX Runtime (Python, C++, C#, Java, etc.), con soporte de ejecución en CPU y ARM64. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- **Latencia y throughput**: 826,2 ms p50 en ARM64 para 5,0 s de audio con INT8; no se reportan cifras para otras plataformas.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `diarizeapp/wav2vec2-aligner-ja` | Wav2Vec2 CTC ONNX INT8 | 132,3 MB (INT8) | no disponible (sonda de 5,0 s) | Apache 2.0 | Hugging Face (ONNX) |
| `reazon-research/japanese-wav2vec2-base-rs35kh` | Wav2Vec2 base (PyTorch) | no disponible | no disponible | no disponible | Hugging Face |
| Otros alineadores Wav2Vec2 en japonés | Wav2Vec2 CTC | no disponible | no disponible | variable | Hugging Face |

No se dispone de datos suficientes en la información proporcionada para comparar rendimiento (WER, precisión de alineamiento) con alternativas concretas.

## Limitaciones y advertencias

- **Idioma**: el modelo está especializado en japonés; su uso con otros idiomas no está soportado ni validado.
- **Tarea restringida**: está diseñado para forced alignment y reconocimiento CTC; no es un modelo generativo ni conversacional.
- **Datos de entrenamiento no documentados**: no se especifican en la información disponible el número exacto de horas, la composición del dataset ni posibles sesgos acústicos (dialectos, ruido, género).
- **Riesgo de alucinación**: bajo en el sentido generativo (no produce texto libre), pero la decodificación CTC puede introducir errores de tokenización o temporización en audio ruidoso.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `reazon-research/japanese-wav2vec2-base-rs35kh`, que no se detalla en la información disponible.
- **Metadatos incompletos**: el repositorio no declara pipeline ni idiomas en Hugging Face, y la model card es breve; faltan detalles sobre el contrato de ejecución completo y sobre el preprocesado de audio esperado (frecuencia de muestreo, normalización).
- **Repositorio sin descargas ni likes**: el modelo es reciente y no tiene validación comunitaria; conviene probarlo en el caso de uso concreto antes de llevarlo a producción.

## Enlaces

- Hugging Face: https://huggingface.co/diarizeapp/wav2vec2-aligner-ja
- Modelo base: https://huggingface.co/reazon-research/japanese-wav2vec2-base-rs35kh
- Herramienta `diarize` (referenciada en la model card): no disponible
- Paper de Wav2Vec2 (referencia general): no disponible en la información proporcionada
- Repositorio o demo adicionales: no disponible
