# MichaaAI/gigaam-v4-ctc-litert-g4

## Resumen

GigaAM-v4 CTC E2E para Tensor G4 es una exportación LiteRT (antes TensorFlow Lite) del modelo de reconocimiento automático del habla GigaAM-v4 CTC E2E, desarrollado originalmente por el equipo de Salute Developers (Sber). El autor de esta conversión es el usuario MichaaAI, que publica una versión ahead-of-time (AOT) compilada específicamente para el acelerador TPU del SoC Google Tensor G4, presente en dispositivos Pixel 9 y Pixel 9 Pro.

El modelo resuelve la transcripción de voz a texto en streaming para ruso e inglés, incluyendo el front-end log-mel dentro del propio grafo, de forma que la entrada es PCM mono a 16 kHz y la salida son 550 frames CTC con 146 clases. La relevancia de esta ficha radica en que demuestra el despliegue on-device de un sistema ASR de extremo a extremo sobre hardware móvil con aceleración TPU real, sin operaciones de fallback a CPU.

La arquitectura subyacente es un modelo CTC de extremo a extremo (el checkpoint original GigaAM-v4), exportado a formato TFLite con compilación AOT para Tensor G4. El repositorio ocupa 1 GB e incluye además dos variantes adicionales: una build portable con cuantización INT8 dinámica para CPU y una exportación GPU experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC end-to-end (GigaAM-v4), exportado a LiteRT/TFLite con front-end log-mel integrado |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio fija de 352.000 muestras PCM, ~22 s a 16 kHz) |
| Tipos de cuantizacion | INT8 dinamica (build CPU portable); grafo Tensor G4 sin cuantizacion especificada |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | MIT |
| Formato de pesos | TFLite (litert): `gigaam-v4-g4.tflite`, `gigaam-v4-cpu-int8.tflite`, `gigaam-v4-gpu-experimental.tflite` |

## Arquitectura y entrenamiento

El modelo original es GigaAM-v4 CTC E2E, un sistema de reconocimiento del habla de extremo a extremo basado en CTC (Connectionist Temporal Classification). La exportación LiteRT integra el front-end de extracción de características log-mel dentro del grafo, de modo que la interfaz de entrada es directamente PCM mono a 16 kHz rellenado (padded) hasta 352.000 muestras, junto con un contador INT32 de frames mel válidos. La salida son 550 frames CTC con 146 clases; los frames posteriores a la longitud válida deben descartarse y el último token de `tokens.txt` corresponde al blank de CTC.

La build para Tensor G4 se ha compilado ahead-of-time para la TPU del SoC. Según el benchmark del autor, el grafo produce una única partición TPU sin operaciones de fallback a CPU, con una media de 156,72 ms en seis invocaciones cronometradas sobre un Pixel 9 Pro con LiteRT 2.4.1. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (RLHF/DPO) del checkpoint original en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla (ASR) en ruso e inglés sobre audio PCM mono a 16 kHz.
- Extracción de características log-mel integrada en el propio grafo, sin necesidad de preprocesado externo.
- Salida CTC con 146 clases y 550 frames por ventana de audio de hasta ~22 segundos.
- Ejecución on-device acelerada por TPU en dispositivos con Google Tensor G4 (Pixel 9 / Pixel 9 Pro).
- Variante CPU portable con cuantización INT8 dinámica para Android.
- Variante GPU experimental (OpenCL delegate) que, según el autor, produce logits idénticos a la build INT8 en CPU, aunque el delegate no llegó a inicializar sus kernels en el dispositivo de prueba.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del propio ASR.

## Casos de uso

- Transcripción de voz en tiempo real en aplicaciones Android para Pixel 9: el grafo TPU procesa una ventana de ~22 s en 156,72 ms de media, lo que permite transcripciones interactivas con baja latencia en el propio dispositivo.
- Dictado por voz offline: al ejecutarse íntegramente on-device, no requiere conectividad ni envío de audio a servidores, lo que resulta adecuado para aplicaciones de privacidad sensible.
- Subtitulado de notas de voz y reuniones en ruso o inglés: la ventana de 352.000 muestras cubre segmentos de audio habituales en grabaciones cortas.
- Asistentes de voz integrados en apps móviles: la interfaz PCM directa simplifica la integración con el micrófono del dispositivo sin pipeline de features adicional.
- Procesamiento por lotes en dispositivos de gama Pixel con CPU: la build INT8 portable (1,52 s por invocación en Pixel 9 Pro con cuatro hilos) sirve para transcripciones diferidas cuando la TPU no está disponible.
- Investigación y evaluación de despliegues LiteRT: el repositorio sirve como referencia de exportación AOT con front-end integrado y particionado TPU verificado para estudiar optimizaciones de ASR en hardware móvil.

## Benchmarks y rendimiento

| Metrica | Tensor G4 (TPU) | CPU INT8 (4 hilos) |
|---|---|---|
| Latencia media por invocacion | 156,72 ms (6 invocaciones) | 1,52 s |
| Particiones TPU | 1 | no aplica |
| Operaciones con fallback a CPU | 0 | no aplica |
| Dispositivo de prueba | Pixel 9 Pro, LiteRT 2.4.1 | Pixel 9 Pro |

No se han publicado resultados de benchmarks de calidad (WER, MMLU u otros) en la información disponible.

## Requisitos de hardware

- Dispositivos con Google Tensor G4 (Pixel 9, Pixel 9 Pro) para la build TPU AOT.
- Cualquier dispositivo Android compatible con LiteRT CPU para la build INT8 portable; el autor reporta 1,52 s por invocación con cuatro hilos en Pixel 9 Pro.
- VRAM/RAM estimada: no disponible; el repositorio ocupa 1 GB e incluye tres grafos.
- GPU: la exportación OpenCL es experimental; en Pixel 9 Pro el delegate aceptó 1.732 de 1.841 operaciones para particionado pero falló al inicializar los kernels, por lo que no se recomienda para producción.
- Opciones de despliegue: LiteRT (TFLite) en Android; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este formato).
- Throughput: no disponible más allá de las latencias por invocación reportadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| GigaAM-v4 CTC E2E (LiteRT Tensor G4) | no disponible | ventana de ~22 s de audio | ru, en | MIT | TFLite |
| GigaAM-v4 original (Salute Developers) | no disponible | no disponible | ru, en | MIT | checkpoint PyTorch |
| Whisper (variantes pequenas) | no disponible en esta ficha | no disponible | multilingue | MIT | multiples |

No se dispone de datos comparativos de calidad (WER) entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre ruso e inglés; no se documenta soporte multilingüe adicional.
- La ventana de audio está fijada a 352.000 muestras (~22 s); audios más largos requieren segmentación externa.
- Es necesario descartar los frames CTC posteriores a la longitud válida de salida; ignorar este paso produce transcripciones incorrectas.
- La build GPU es experimental y no funciona como backend en la app Android según el propio autor.
- No se han publicado métricas de calidad (WER) ni detalles de sesgos del checkpoint original en la información disponible.
- El modelo base procede de GigaAM (Sber); la licencia MIT se hereda del proyecto upstream, pero conviene verificar las condiciones del checkpoint original para uso comercial.
- Riesgo de alucinación y errores en audio con ruido, acentos no cubiertos o solapamiento de hablantes: no cuantificado en la información disponible.
- Solo 31 descargas y 0 likes en el momento de la consulta; se trata de una conversión reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/MichaaAI/gigaam-v4-ctc-litert-g4
- Repositorio upstream GigaAM (Salute Developers): https://github.com/salute-developers/GigaAM/tree/e9bbf2e773eedd217c6f0d3b89b9728c41332b7d
