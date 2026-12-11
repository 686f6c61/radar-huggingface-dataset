# Emerald7664/sherpa-onnx-transcribepsy2-0.6b-int8

## Resumen

Emerald7664/sherpa-onnx-transcribepsy2-0.6b-int8 es una exportación a ONNX con cuantización de 8 bits del modelo de reconocimiento automático de voz TranscribePsy2-0.6B, desarrollado originalmente por Tether Data, S.A. de C.V. (bajo la marca qvac). El modelo base es a su vez una adaptación del Parakeet TDT 0.6B v3 de NVIDIA, un transductor de tiempo-dependiente (TDT) con arquitectura FastConformer orientado a transcripción de audio a texto. Esta versión concreta está empaquetada específicamente para el runtime sherpa-onnx, lo que permite su despliegue en entornos de inferencia ligera sin dependencia de PyTorch.

La relevancia de esta ficha radica en su formato: se trata de un artefacto listo para producción en CPU y dispositivos de borde, con pesos cuantizados a uint8/int8 y una estructura de tres ficheros (encoder, decoder, joiner) compatible con la configuración `OfflineTransducerModelConfig` de sherpa-onnx con `model_type = "nemo_transducer"`. El repositorio ocupa 0,7 GB, lo que refleja el peso compacto del modelo tras la cuantización.

El modelo se distribuye bajo licencia Apache 2.0, aunque el modelo original de NVIDIA está bajo CC BY 4.0, y el autor declara explícitamente que ni NVIDIA ni Tether respaldan esta exportación. No se dispone de información sobre idiomas soportados, número de parámetros exacto ni datos de entrenamiento en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductor TDT (Time-Depth Transducer) sobre FastConformer, exportado a ONNX |
| Parametros totales | 0,6B (según nombre del modelo; desglose no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Int8 dinámica (encoder uint8, decoder y joiner int8) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (modelo base NVIDIA bajo CC BY 4.0) |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.int8.onnx, joiner.int8.onnx) + tokens.txt |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Parakeet TDT, que combina un encoder FastConformer con un decoder de transductor y un joiner que predice tokens y duraciones de forma conjunta (Time-Depth Transducer). Esta variante TDT permite emitir varios tokens por paso de decodificación, reduciendo la latencia frente a transductores clásicos. El encoder está marcado en sus metadatos como `is_tdt = 1`, lo que permite que versiones antiguas de sherpa-onnx lo detecten correctamente.

La exportación se realizó con el script `scripts/nemo/parakeet-tdt-0.6b-v3/export_onnx.py` de sherpa-onnx, modificado para cargar el checkpoint mediante `transcribepsy2.load` en modo verbatim. Los pesos se cuantizaron dinámicamente a 8 bits (encoder en uint8, decoder y joiner en int8). El adaptador de modo limpio (clean-mode adapter) del modelo original no se incluye en esta exportación. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automático de voz (ASR) offline: transcripción de audio a texto sin conexión.
- Decodificación TDT con emisión múltiple de tokens por paso, lo que reduce la latencia.
- Compatible con el runtime sherpa-onnx mediante `OfflineTransducerModelConfig` y `model_type = "nemo_transducer"`.
- Ejecución en CPU y dispositivos de borde gracias a la cuantización int8.
- Modo verbatim: transcribe literalmente lo pronunciado, sin normalización agresiva.
- No se dispone de información sobre soporte de tool calling, agentes, multilingüismo, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones en local: el modelo puede procesar audio de forma offline en un portátil o servidor sin GPU, generando actas o resúmenes a partir del texto transcrito, gracias a su tamaño compacto de 0,6B y cuantización int8.
- Subtitulado automático de vídeo: integrado en pipelines de postproducción mediante sherpa-onnx, permite generar pistas de subtítulos en modo verbatim, preservando fielmente el habla original.
- Asistentes de voz en dispositivos de borde: al ejecutarse en CPU con ONNX, puede embeberse en raspberry pi, mini-PC o dispositivos IoT para comandos de voz locales sin enviar audio a la nube.
- Transcripción de notas de voz en aplicaciones móviles: el tamaño reducido del repositorio (0,7 GB) y el formato ONNX facilitan su empaquetado en apps que requieren privacidad y funcionamiento sin conexión.
- Análisis de llamadas en atención al cliente: permite transcribir grabaciones por lotes en servidores CPU, alimentando sistemas de analítica de conversaciones y control de calidad.
- Investigación en ASR: sirve como referencia reproducible para comparar el rendimiento de Parakeet TDT frente a otros modelos en entornos sherpa-onnx, al estar empaquetado con hashes SHA-256 verificables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para ejecución en CPU; en GPU, el encoder int8 ocupa aproximadamente 652 MB en disco y una fracción similar en memoria al cargarse.
- GPU recomendadas: no disponibles; el modelo está pensado para sherpa-onnx, que prioriza CPU. Cualquier GPU con soporte ONNX Runtime podría ejecutarlo, pero no hay datos de rendimiento.
- Cabe en GPU de consumo: sí, por tamaño (menos de 1 GB de pesos), aunque no se especifican requisitos mínimos.
- Opciones de despliegue: sherpa-onnx (runtime principal), ONNX Runtime. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a ASR.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Emerald7664/sherpa-onnx-transcribepsy2-0.6b-int8 | 0,6B | No disponible | Apache 2.0 | ONNX int8 | Hugging Face, 0 descargas |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6B | No disponible | CC BY 4.0 | NeMo (.nemo) | Hugging Face, ampliamente usado |
| qvac/TranscribePsy2-0.6B | 0,6B | No disponible | Apache 2.0 | No disponible | Hugging Face |

La comparativa se limita al linaje directo del modelo, ya que no se dispone de datos de benchmarks ni de otros modelos ASR comparables en la información proporcionada.

## Limitaciones y advertencias

- El adaptador de modo limpio (clean-mode adapter) del modelo original no está incluido, por lo que el comportamiento puede diferir del modelo base en audio ruidoso.
- No se especifican los idiomas soportados; se desconoce si cubre castellano u otros idiomas distintos del inglés.
- Riesgo de alucinación inherente a los modelos ASR, especialmente en audio con ruido, solapamiento de hablantes o vocabulario técnico.
- Licencia Apache 2.0 para esta exportación, pero el modelo base NVIDIA está bajo CC BY 4.0, lo que exige atribución a NVIDIA y a Tether; el autor declara que ninguna de las dos entidades respalda esta exportación.
- Sin descargas ni likes en el momento de la ficha, lo que implica ausencia de validación comunitaria.
- No hay información sobre sesgos demográficos, acentos o variedades dialectales.
- El repositorio fue creado y actualizado en la misma fecha (2026-12-11), sin historial de versiones.

## Enlaces

- Hugging Face: https://huggingface.co/Emerald7664/sherpa-onnx-transcribepsy2-0.6b-int8
- Modelo base TranscribePsy2-0.6B: https://huggingface.co/qvac/TranscribePsy2-0.6B
- Modelo original NVIDIA Parakeet TDT 0.6B v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
