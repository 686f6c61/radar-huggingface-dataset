# ai-babai/gigaam-multilingual-v2-onnx

## Resumen

GigaAM Multilingual-v2 ONNX es una conversión a formato ONNX del modelo de reconocimiento automático del habla (ASR) ai-sage/GigaAM-Multilingual-v2, publicada por el usuario ai-babai. Su propósito es ofrecer transcripción de voz totalmente offline en 21 idiomas sobre CPU, sin necesidad de GPU ni de servicios en la nube. El paquete principal (INT8) ocupa 811 MB y combina un codificador cuantizado a INT8, un decodificador RNN-T en coma flotante y tokenizadores para texto plano y texto formateado.

El modelo cubre un conjunto de idiomas poco habitual en ASR: además de ruso, inglés, francés, español, alemán, italiano, neerlandés, polaco y portugués, incluye lenguas túrquicas y del Cáucaso como kazajo, kirguís, uzbeko, tártaro, bashkir, azerbaiyano, turcomano, así como bielorruso, georgiano, armenio, rumano y tayiko. Esta cobertura lo hace relevante para aplicaciones de transcripción en mercados de Asia Central y Europa del Este, donde los modelos ASR convencionales tienen poca presencia.

La conversión está pensada para despliegue práctico: se distribuye en cuatro precisiones (INT8, INT4, FP32 y FP16 storage) y se ha verificado su funcionamiento con ONNX Runtime en macOS (Apple Silicon) y Ubuntu y Windows (x86-64). Existe además una vista previa experimental de Core ML para Apple Silicon. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (encoder + decodificador RNN-T), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible como ventana de tokens; entradas de audio de hasta 30 segundos por utterance |
| Tipos de cuantizacion | INT8, INT4 (bloque de 32, accuracy_level=4), FP32, FP16 storage |
| Idiomas soportados | 21: ru, en, kk, ky, uz, be, fr, es, ba, ka, hy, ro, tk, az, tg, de, it, nl, pl, pt, tt |
| Licencia | MIT |
| Formato de pesos | ONNX (con fichero de pesos externos en los paquetes de coma flotante) |

## Arquitectura y entrenamiento

El modelo base es GigaAM-Multilingual-v2, de ai-sage, un sistema ASR de tipo RNN-T (transducer). La exportación a ONNX separa el grafo en dos componentes: un codificador (`multilingual_v2_rnnt_encoder`) que procesa las características mel y un grafo de avance (`multilingual_v2_rnnt_advance`) que ejecuta el decodificador RNN-T. Se incluyen dos tokenizadores: uno para texto plano (`raw`) y otro para texto formateado (`e2e`), de modo que el cliente devuelve ambas variantes en JSON.

La conversión la firma ai-babai, no el autor original del modelo, y se distribuye en cuatro precisiones: el paquete raíz INT8, un paquete INT4 con codificador cuantizado en bloques de 32 y `accuracy_level=4`, un paquete FP32 que preserva la línea base de coma flotante del modelo original y un paquete FP16 storage que almacena valores exactamente representables en FP16 y los expande a FP32 en inferencia. Los detalles de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF) no están disponibles en la información proporcionada; la model card cita el dataset google/fleurs como referencia de evaluación.

## Capacidades

- Transcripción de voz a texto offline en 21 idiomas, con detección automática de idioma (`--language auto`) o indicación explícita del idioma.
- Salida dual: transcripción en texto plano (`raw`) y transcripción formateada (`e2e`), devueltas conjuntamente en JSON.
- Procesamiento de utterances de hasta 30 segundos, con recomendación de dividir en pausas largas.
- Ejecución en CPU sin GPU, con huella de memoria contenida (1.048 MB de pico en INT8 y 750 MB en INT4 en prueba de un solo hilo).
- Compatibilidad verificada con ONNX Runtime 1.23.2 en macOS 15.8.1 (Apple Silicon), Ubuntu 26.04.1 (x86-64) y Windows 11 x64.
- Vista previa experimental de Core ML para Apple Silicon, con codificador FP16 Core ML y features mel y grafo de avance ONNX en CPU, limitada a 1.600 frames mel.
- Soporte de los cargadores de la API GigaAM (probado en Mac con alias de nombre de fichero) y de la vista previa de Sherpa; los cargadores integrados de onnx-asr 0.12.0 no soportan el RNN-T de Multilingual-v2.

## Casos de uso

- Transcripción de reuniones y notas de voz en local: el modelo procesa utterances de hasta 30 segundos en CPU con un pico de memoria en torno a 1 GB en INT8, lo que permite integrarlo en aplicaciones de escritorio sin depender de la nube ni de GPU.
- Subtitulado y archivado de audio en lenguas de Asia Central: la cobertura de kazajo, kirguís, uzbeko, tártaro, bashkir, turcomano y tayiko lo hace adecuado para digitalizar contenido audiovisual en estos idiomas, donde hay pocas alternativas ASR.
- Atención al cliente en centros de contacto multilingües: la detección automática de idioma y la salida formateada permiten transcribir llamadas en ruso, inglés, español, francés o alemán y volcar el texto a sistemas de gestión de tickets.
- Investigación lingüística y corpus de habla: la licencia MIT y la posibilidad de ejecutar en CPU facilitan generar transcripciones a escala para estudios de fonética o construcción de datasets en idiomas minorizados.
- Despliegue en dispositivos edge y entornos sin conectividad: el paquete INT4 (519,4 MB) con pico de 1,36 GiB permite ejecutar ASR en equipos modestos o en entornos aislados donde no se puede usar un servicio en la nube.
- Prototipado rápido con Python: el cliente `multi_client.py` y los requisitos fijados en `requirements.txt` permiten tener una tubería funcional en pocos pasos, útil para validar la calidad de transcripción antes de invertir en infraestructura.
- Aplicaciones de accesibilidad: transcripción en tiempo casi real de conversaciones presenciales en dispositivos Apple Silicon mediante la vista previa Core ML, con limitación de 1.600 frames mel por pasada.

## Benchmarks y rendimiento

La model card no publica resultados de WER por idioma en la información disponible; remite a la página de benchmarks de precisión del repositorio. Los únicos datos numéricos de rendimiento proporcionados son de memoria y velocidad:

| Metrica | INT8 | INT4 |
|---|---|---|
| Tamano del paquete | 811 MB | 519,4 MB |
| Memoria pico (M4 Pro) | 1,81 GiB | 1,36 GiB |
| Throughput (benchmark M4 Pro) | 16,34× tiempo real | 12,46× tiempo real |
| Memoria pico proceso (Windows, 1 hilo) | 1.048 MB | 750 MB |
| Salidas no vacias (RU, EN, KK, UZ, KY) | 20/20 | 20/20 |

No se han publicado resultados de benchmarks de precisión (WER, MMLU u otros) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; la inferencia verificada es en CPU. Memoria de proceso pico de 1.048 MB (INT8) y 750 MB (INT4) en Windows con un hilo.
- GPU: no se documenta soporte GPU en la información proporcionada; el despliegue verificado es CPU con ONNX Runtime.
- Consumer GPU: no disponible; el diseño apunta a ejecución en CPU.
- Apple Silicon: ejecución nativa verificada en macOS 15.8.1; vista previa Core ML experimental para el codificador FP16.
- Opciones de despliegue: ONNX Runtime 1.23.2 (verificado), vista previa de Sherpa, API GigaAM; los cargadores de onnx-asr 0.12.0 no soportan este modelo.
- Latencia y throughput: 16,34× tiempo real en INT8 y 12,46× en INT4 según el benchmark en M4 Pro; no se proporcionan cifras para otras plataformas.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto de audio | Licencia | Formato |
|---|---|---|---|---|---|
| GigaAM Multilingual-v2 ONNX (este) | RNN-T | 21 | 30 s por utterance | MIT | ONNX (INT8/INT4/FP32/FP16) |
| Whisper (variantes de OpenAI) | Encoder-decoder transformer | ~99 | 30 s por ventana | MIT | safetensors, GGUF, ONNX |
| Vosk | Kaldi/DNN-HMM | decenas | variable | Apache 2.0 | modelos Kaldi |

No se dispone de datos de benchmarks comparativos en la información proporcionada para establecer una comparación cuantitativa de WER con Whisper o Vosk. La ventaja diferencial de este modelo es la cobertura de lenguas túrquicas y caucásicas y su ejecución en CPU con memoria contenida; Whisper ofrece mayor cobertura idiomática y Vosk un ecosistema más maduro de despliegue ligero, pero ninguno de los dos cubre con garantías el conjunto de idiomas de GigaAM.

## Limitaciones y advertencias

- El modelo procesa utterances de hasta 30 segundos; para audio más largo hay que segmentar en pausas, lo que puede degradar la coherencia en transcripciones de discurso continuo.
- La cuantización INT4 reduce el tamaño y la memoria, pero también el throughput (12,46× frente a 16,34× en tiempo real); conviene validar la precisión en el dominio concreto antes de adoptarla en producción.
- Los cargadores integrados de onnx-asr 0.12.0 no soportan el RNN-T de Multilingual-v2; hay que usar ONNX Runtime directamente o la vista previa de Sherpa.
- La vista previa Core ML es experimental, está limitada a 1.600 frames mel y solo se ha probado en Apple Silicon.
- No se han publicado métricas de WER por idioma en la información disponible, por lo que la calidad relativa entre los 21 idiomas es desconocida.
- Riesgo de alucinación y errores en audio con ruido, acentos marcados o solapamiento de hablantes, inherente a los sistemas ASR; no se documentan sesgos específicos.
- La licencia MIT permite uso comercial, pero el modelo base es de ai-sage y la conversión de ai-babai; conviene revisar las condiciones del modelo original antes de redistribuir.
- El repo ocupa 7,5 GB en total por incluir los cuatro paquetes de precisión; la descarga selectiva de ficheros es necesaria para evitar transferencias innecesarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-babai/gigaam-multilingual-v2-onnx
- Modelo base original: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Cliente de inferencia en GitHub: https://github.com/ai-babai/gigaam-onnx/blob/v0.2.2/clients/multi_client.py
- Ficheros del modelo: https://huggingface.co/ai-babai/gigaam-multilingual-v2-onnx/tree/main
- Paquete INT4: https://huggingface.co/ai-babai/gigaam-multilingual-v2-onnx/tree/main/int4
- Paquete FP32: https://huggingface.co/ai-babai/gigaam-multilingual-v2-onnx/tree/main/fp32
- Paquete FP16 storage: https://huggingface.co/ai-babai/gigaam-multilingual-v2-onnx/tree/main/fp16
- GigaAM-v4 streaming: https://huggingface.co/ai-babai/gigaam-v4-onnx
- Colección de Hugging Face: https://huggingface.co/collections/ai-babai/gigaam-onnx-offline-and-streaming-speech-recognition-6b0973ce369990a8a4c53c43
- Código original de GigaAM: https://github.com/salute-developers/GigaAM
- Comprobaciones de calidad de la release: https://github.com/ai-babai/gigaam-onnx/blob/main/quality/README.md
- Guía para agentes y comandos: https://github.com/ai-babai/gigaam-onnx/blob/main/AGENTS.md
- Benchmarks de precisión: https://github.com/ai-babai/gigaam-onnx/blob/main/benchmarks/precision/README.md
- Matriz modelo × runtime: https://github.com/ai-babai/gigaam-onnx/blob/main/benchmarks/compatibility/README.md
- Resultados en Windows: https://github.com/ai-babai/gigaam-onnx/blob/main/benchmarks/compatibility/windows-cpu.json
- Vista previa Sherpa: https://github.com/ai-babai/gigaam-onnx/blob/main/benchmarks/compatibility/sherpa-preview.md
- Guía del paquete Core ML: coreml-experimental/mil-fp16/README.md (dentro del repositorio de Hugging Face)
- Sherpa preview fijado: https://github.com/ai-babai/sherpa-onnx/tree/d83bc72e344bf8458ecec8b98d02b251187309c4
- Checksums de la release: https://huggingface.co/ai-babai/gigaam-multilingual-v2-onnx/blob/main/SHA256SUMS
