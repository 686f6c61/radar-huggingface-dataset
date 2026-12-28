# mohammed/fastconformer-quran-onnx

## Resumen

FastConformer Quran Arabic ASR (ONNX, INT4) es una version cuantizada y empaquetada para sherpa-onnx de `mohammed/fastconformer-quran-ar`, un modelo de reconocimiento automatico del habla especializado en recitacion del Coran en arabe. Lo publica el usuario mohammed en Hugging Face y deriva del modelo base `nvidia/stt_ar_fastconformer_hybrid_large_pcd_v1.0`, ajustado con el corpus `tarteel-ai/everyayah`. El modelo recibe audio mono de 16 kHz y devuelve texto arabe completamente diacritizado.

Su relevancia radica en el despliegue en dispositivo: frente a la referencia FP32 de 461 MB, esta build ocupa 79 MB (encoder en INT4 de 73,9 MB, decoder y joiner en INT8 de 4,0 MB y 1,4 MB) con una degradacion minima de WER (0,10 % frente a 0,06 % en el split de test de everyayah). Es un modelo offline con arquitectura transducer (encoder FastConformer, decoder y joiner) pensado para Android, iOS y escritorio mediante la libreria sherpa-onnx.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer transducer (encoder-decoder-joiner, tipo `nemo_transducer`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; segmentos de hasta 30 s recomendados, audio mayor de ~80 s rechazado |
| Tipos de cuantizacion | INT4 (encoder), INT8 (decoder y joiner); referencia FP32 disponible en el modelo base |
| Idiomas soportados | arabe (recitacion coranica) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (encoder.int4.onnx, decoder.int8.onnx, joiner.int8.onnx) + tokens.txt |

## Arquitectura y entrenamiento

El modelo es un transducer offline basado en FastConformer: un encoder conformer que procesa espectrogramas mel, un decoder de prediccion y un joiner que combina ambos para emitir tokens. La build distribuida aqui cuantiza el encoder a INT4 y el decoder y joiner a INT8, con un total de 79 MB frente a los 461 MB de la referencia FP32. El encoder aplica un limite de banda que ignora los bins mel por encima de 5,85 kHz, porque el audio de entrenamiento no contiene contenido por encima de ~5,8 kHz; sin ese paso, grabaciones de banda completa pueden producir salidas vacias o sin diacriticos.

El entrenamiento parte de `nvidia/stt_ar_fastconformer_hybrid_large_pcd_v1.0` y se ajusta con el dataset `tarteel-ai/everyayah`. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO; al ser un modelo ASR, no aplica el ajuste por preferencias. El WER se mide con diacriticos en sherpa-onnx: 0,06 % (FP32) y 0,10 % (INT4) en el split de test de everyayah (260 clips, 12 recitadores) y 2,54 % / 2,66 % en un conjunto de 45 recitadores (174 clips). El autor advierte que el split de test comparte recitadores y aleyas con el entrenamiento, por lo que 0,10 % no es una estimacion para voces nuevas.

## Capacidades

- Reconocimiento automatico del habla en arabe para recitacion coranica, con salida de texto completamente diacritizado.
- Funcionamiento offline (API `OfflineRecognizer`, no streaming); el autor sugiere re-decodificar el buffer creciente aproximadamente una vez por segundo para feedback en vivo.
- Integracion nativa con sherpa-onnx en Python, Android (Kotlin) y escritorio.
- Limite de banda integrado en el encoder para tolerar grabaciones de banda completa sin preprocesado adicional.
- No dispone de tool calling, capacidades de agente, vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Aplicaciones moviles de seguimiento de recitacion: integrar el reconocedor en Android o iOS con 79 MB de pesos para transcribir la recitacion del usuario en tiempo casi real y comparar con el texto esperado.
- Feedback en vivo en apps de memorizacion del Coran: re-decodificar el buffer cada segundo y finalizar cuando el recitador hace una pausa, mostrando errores de pronunciacion o palabras omitidas.
- Transcripcion offline de clases y sesiones de recitacion: procesar grabaciones de 16 kHz mono en escritorio sin conexion a internet, con un coste de ~0,06 s por segundo de audio en CPU.
- Indexacion y busqueda de archivos de audio coranico: transcribir lotes de grabaciones para generar metadatos buscables por aleya o fragmento.
- Herramientas de accesibilidad para personas sordas o con dificultades auditivas en entornos de estudio coranico.
- Validacion automatica de contenido en plataformas de audio: detectar si un clip corresponde a recitacion coranica y transcribirlo para moderacion o catalogacion.
- Sistemas embebidos y dispositivos de bajo consumo: el modelo cabe en 79 MB y usa unos 450 MB de memoria pico en CPU con dos hilos, lo que permite despliegue en hardware sin GPU.

## Benchmarks y rendimiento

WER con diacriticos medido en sherpa-onnx por el autor:

| Build | Tamano | everyayah test (260 clips, 12 recitadores) | 45 recitadores (174 clips) |
|---|---|---|---|
| FP32 referencia | 461 MB | 0,06 % | 2,54 % |
| INT4 (este repo) | 79 MB | 0,10 % | 2,66 % |

Velocidad: aproximadamente 0,06 s por segundo de audio en CPU portatil (Intel i7-10510U, 2 hilos), con ~450 MB de memoria pico. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el despliegue de referencia es en CPU con ~450 MB de memoria pico para 2 hilos.
- GPU recomendadas: no disponibles; el modelo no necesita GPU para funcionar.
- Cabe en cualquier dispositivo con 79 MB de almacenamiento y ~450-500 MB de RAM libre, incluidos telefonos moviles.
- Opciones de despliegue: sherpa-onnx (Python, Android/Kotlin, iOS, escritorio) con la API `OfflineRecognizer.from_transducer` y `model_type="nemo_transducer"`.
- Latencia y throughput: ~0,06 s por segundo de audio en un Intel i7-10510U con 2 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / enfoque | Rendimiento | Licencia |
|---|---|---|---|---|
| FastConformer Quran ONNX INT4 (este) | no disponible (79 MB en disco) | Transducer offline, arabe coranico | WER 0,10 % test everyayah; 2,66 % 45 recitadores | CC-BY-4.0 |
| Base FP32 `mohammed/fastconformer-quran-ar` | no disponible (461 MB en disco) | Transducer offline, arabe coranico | WER 0,06 % / 2,54 % | no disponible en la informacion |
| `nvidia/stt_ar_fastconformer_hybrid_large_pcd_v1.0` | no disponible | Híbrido AR en arabe general | no disponible | no disponible en la informacion |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otros modelos ASR arabes o de recitacion coranica.

## Limitaciones y advertencias

- No esta probado en telefono, con microfono en vivo ni con recitadores no profesionales.
- Mantener segmentos de 30 s o menos; el audio de mas de ~80 s se rechaza.
- Entrenado solo con recitacion coranica: se esperan resultados pobres con otro tipo de habla arabe.
- Grabaciones muy ruidosas pueden producir salidas erroneas o vacias.
- El WER de 0,10 % corresponde a un split que comparte recitadores y aleyas con el entrenamiento; no es representativo de voces nuevas.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; verificar los terminos del modelo base y del dataset antes de redistribuir.
- La model card no detalla los parametros del modelo, los datos exactos de entrenamiento ni la licencia del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/mohammed/fastconformer-quran-onnx
- Modelo base: https://huggingface.co/mohammed/fastconformer-quran-ar
- Modelo NVIDIA de partida: https://huggingface.co/nvidia/stt_ar_fastconformer_hybrid_large_pcd_v1.0
- Dataset: https://huggingface.co/datasets/tarteel-ai/everyayah
- Libreria sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
