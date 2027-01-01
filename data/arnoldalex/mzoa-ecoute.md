# Arnoldalex/mzoa-ecoute

## Resumen

`mzoa-ecoute` es una copia sin modificaciones del export ONNX cuantizado en int8 del modelo Omnilingual ASR CTC 300M v2 de Meta, un sistema de reconocimiento automático del habla (ASR) de tipo CTC con cobertura declarada de más de 1.600 idiomas y alrededor de 300 millones de parámetros. La ficha pertenece al usuario Arnoldalex (cuenta Arnoldalex) y, según la propia model card, el único motivo de su publicación es servir de espejo para que la aplicación PansEcho pueda seguir descargando el archivo, que emplea para alinear las líneas de la letra de una canción con la parte cantada.

El modelo original es un sistema de reconocimiento del habla de Meta Platforms, exportado a ONNX por el proyecto sherpa-onnx y cuantizado dinámicamente a int8 por el usuario clairemcw. Admite además el uso para alineación forzada (forced alignment), que es precisamente el caso de uso que motiva la copia: obtener marcas temporales de fragmentos de texto dentro de un audio. El repositorio ocupa aproximadamente 0,3 GB y contiene un único archivo `model.int8.onnx` de 328.094.351 bytes y el vocabulario `tokens.txt`.

Es relevante por tres motivos: es un modelo multilingüe de cobertura muy amplia con licencia Apache 2.0 (permisiva para uso comercial), funciona en entornos de inferencia ligeros basados en ONNX Runtime y sherpa-onnx sin GPU de gran tamaño, y su salida es directamente explotable tanto para transcripción como para alineación temporal con resolución de 20 ms por fotograma.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal CTC para ASR (arquitectura interna no disponible; el export es un grafo ONNX) |
| Parametros totales | ~300 millones (según la denominación 300M del modelo original) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (la salida es por fotogramas de 20 ms; no hay ventana de contexto documentada) |
| Tipos de cuantizacion | Int8 (cuantización dinámica de ONNX Runtime con `QuantType.QUInt8` sobre los pesos); procede del export original en float |
| Idiomas soportados | Más de 1.600 idiomas según la model card del modelo original; no se detalla la lista ni la calidad por idioma |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.int8.onnx`) más `tokens.txt` (10.288 caracteres, con `<s>` como blank CTC en el índice 0 y el espacio en el índice 4) |

## Arquitectura y entrenamiento

El modelo es un sistema de reconocimiento del habla basado en Connectionist Temporal Classification (CTC), la cabecera de decisión típica que permite alinear secuencias de audio con secuencias de texto sin necesidad de segmentaciones previas a nivel de carácter. La arquitectura interna concreta (tipo de codificador, número de capas, atención, etc.) no se describe en la información disponible; solo se indica la familia `omnilingual-asr`, el tamaño de 300M y la versión v2. La salida del grafo tiene forma (N, fotogramas, 10288), lo que confirma un espacio de vocabulario de 10.288 símbolos y una resolución temporal de un fotograma cada 20 ms.

La entrada `x` es un tensor (N, muestras) de audio mono a 16 kHz normalizado a media cero y varianza unitaria. No se dispone de detalles sobre el corpus de entrenamiento, el número de tokens, la composición del dataset, el idioma de los datos, ni sobre si se aplicó RLHF, DPO u otras técnicas de ajuste. Tampoco se documenta ninguna innovación técnica adicional más allá de la propia cobertura multilingüe declarada y la exportación a ONNX para despliegue en sherpa-onnx. El archivo publicado es una copia literal: el ONNX procede del repositorio `csukuangfj2/sherpa-onnx-omnilingual-asr-1600-languages-300M-ctc-v2-2026-02-05` y la cuantización int8 dinámica fue realizada por clairemcw.

## Capacidades

- Reconocimiento automático del habla en más de 1.600 idiomas declarados, con salida de logits CTC por fotograma de 20 ms.
- Alineación forzada (forced alignment): al ser CTC, permite localizar en el tiempo fragmentos de una transcripción dentro del audio, lo que corresponde al uso declarado por PansEcho para sincronizar letras de canciones con la voz cantada.
- Transcripción de audio a texto en streaming o fichero completo mediante el grafo ONNX y sherpa-onnx.
- Entrada de audio mono a 16 kHz normalizado; no se documenta soporte de múltiples canales ni de otras frecuencias de muestreo sin remuestreo previo.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso ni agentes.
- No se documentan capacidades de visión, audio de salida ni modos de pensamiento (etiquetas think).

## Casos de uso

- Sincronización de letras de canciones: el modelo procesa el audio y los logits CTC permiten alinear cada línea de la letra con su intervalo temporal en la grabación, uso declarado explícitamente por la aplicación PansEcho que motivó esta copia.
- Subtitulado automático multilingüe: transcripción de grabaciones en idiomas con pocos recursos y generación de pistas SRT si se combina con los fotogramas de 20 ms y el forzado de alineación con texto guionizado.
- Alineación de transcripciones existentes con audio: dado un texto de referencia (por ejemplo, un guion de podcast o una conferencia), el modelo permite obtener marcas de tiempo precisas por palabra o por segmento sin reentrenamiento.
- Transcripción offline en dispositivos sin GPU: el formato ONNX int8 y el soporte de sherpa-onnx permiten ejecutar la inferencia en CPU, lo que encaja en aplicaciones de escritorio o servidores con recursos limitados.
- Indexación y búsqueda de archivos de audio: convertir podcasts, entrevistas o archivos de reuniones a texto para construir un índice consultable, con la ventaja de la cobertura multilingüe del modelo.
- Preetiquetado de datos para entrenamiento de modelos ASR específicos: el modelo sirve como generador de transcripciones y de marcas temporales para crear datasets con la estructura de fotogramas de 20 ms.
- Investigación sobre cobertura lingüística: evaluación comparada de un mismo sistema sobre un gran abanico de idiomas con la misma arquitectura y pesos, útil para experimentos de evaluación multilingüe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa ~0,3 GB con un único ONNX int8 de 328.094.351 bytes; la memoria de inferencia será por tanto del orden de unos pocos cientos de MB a ~1 GB según el backend (cifra no documentada, estimación a partir del tamaño del archivo).
- Al ser un modelo de 300M en int8 y orientado a sherpa-onnx/ONNX Runtime, es ejecutable en CPU sin necesidad de GPU dedicada; no hay cifras de latencia ni throughput publicadas.
- Cabe en GPU de consumo como RTX 3090 o RTX 4090 si se ejecuta con ONNX Runtime en CUDA, aunque no es un requisito y no hay datos medidos.
- Backends compatibles de forma documentada: ONNX Runtime y sherpa-onnx. No se documentan despliegues con vLLM, TGI, llama.cpp ni Ollama (no aplicables a un modelo CTC).
- Latencia y throughput: no disponibles. La granularidad temporal de la salida es de un fotograma cada 20 ms por cada tramo de audio procesado, lo que marca el margen mínimo de resolución temporal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / cobertura | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mzoa-ecoute (esta copia) | ~300M | Salida CTC con fotogramas de 20 ms; sin ventana de contexto documentada | >1.600 declarados | ONNX int8 + tokens.txt | Apache 2.0 | Hugging Face (Arnoldalex/mzoa-ecoute) |
| Omnilingual ASR CTC 300M v2 (original de Meta) | ~300M | Igual que la copia (es el mismo peso) | >1.600 | No disponible en la información; el export sherpa-onnx de referencia existe en csukuangfj2 | Apache 2.0 | GitHub facebookresearch/omnilingual-asr y Hugging Face (csukuangfj2) |
| clairemcw/omnilingual-asr-300M-ctc-v2-int8 | ~300M | Igual que la copia | >1.600 | ONNX int8 | Apache 2.0 | Hugging Face |
| Whisper large-v3 (OpenAI) | ~1.550M | Chunks de 30 s; encoder-decoder con ventana de contexto | ~100 idiomas | Safetensors, GGUF, ONNX | MIT (pesos) | Hugging Face y openai/whisper |

Las diferencias principales con Whisper son el tamaño (~300M frente a ~1.550M), el formato nativo ONNX int8 y la cobertura lingüística declarada, mucho mayor en el modelo de Meta; en cambio, para Whisper hay más datos públicos de benchmarks, aunque no se dispone de comparaciones de rendimiento entre ambos en la información proporcionada.

## Limitaciones y advertencias

- El modelo interno y los datos de entrenamiento no se detallan, por lo que su comportamiento por idioma no está documentado y deberá evaluarse empíricamente.
- La cuantización int8 dinámica puede degradar la precisión respecto al modelo en float; no hay métricas publicadas para esta cuantización concreta.
- Riesgo de alucinación y de errores en segmentos de audio con ruido, superposición de voces o música, especialmente relevante en el caso de uso de letras cantadas, donde el modelo no está específicamente entrenado para voz cantada.
- No hay soporte documentado de tool calling, agentes ni razonamiento; es un modelo puramente ASR.
- Licencia Apache 2.0 permisiva para uso comercial, con la obligación de mantener avisos de copyright y la licencia, y sin garantías; el autor de la copia no añade soporte ni cambios.
- El repositorio tiene 0 descargas y 0 likes y una única revisión en la fecha de consulta, por lo que no hay verificación de la comunidad; conviene contrastar el sha256 publicado antes de usar el archivo en producción.
- La copia es literal y no recibe mantenimiento; cualquier corrección deberá buscarse en el repositorio original de Meta o en el export de sherpa-onnx.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arnoldalex/mzoa-ecoute
- Repositorio original del modelo (Meta): https://github.com/facebookresearch/omnilingual-asr
- Export Sherpa-ONNX de referencia: https://huggingface.co/csukuangfj2/sherpa-onnx-omnilingual-asr-1600-languages-300M-ctc-v2-2026-02-05
- Versión int8 previa: https://huggingface.co/clairemcw/omnilingual-asr-300M-ctc-v2-int8
- Aplicación PansEcho: https://pansecho.com
