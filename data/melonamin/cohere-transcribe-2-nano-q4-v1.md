# melonamin/cohere-transcribe-2-nano-q4-v1

## Resumen

Cohere Transcribe 2 Nano q4 es una exportación no oficial a ONNX Runtime del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano, publicada por el usuario melonamin. El modelo original lo desarrolla Cohere Labs y se distribuye bajo licencia Apache 2.0. Esta versión concreta cuantiza a 4 bits los pesos del encoder y del decoder, con el objetivo de ejecutar transcripción en un grabador de reuniones de escritorio con recursos limitados.

La exportación incluye tres grafos ONNX separados: un encoder que consume características log-mel de 128 bins, un decoder fusionado con caché KV por capa mediante el operador GroupQueryAttention, y un tercer grafo de alineamiento que produce marcas de tiempo a nivel de palabra. El paquete se distribuye como un archivo tar.bz2 de aproximadamente 0,3 GB, verificado por SHA-256, y está pensado para integrarse en una aplicación de escritorio concreta (Earshot).

Su relevancia radica en que demuestra un flujo de despliegue práctico de ASR en local: cuantización de 4 bits, operadores contrib de ONNX Runtime y un pipeline completo de transcripción con timestamps. No obstante, es una exportación de terceros, no respaldada por Cohere, y solo declara soporte para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer para ASR (modelo base Cohere Transcribe 2.0 Nano), exportado a grafos ONNX con decoder fusionado y caché KV por capa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits asimétrica en encoder y decoder (script `quantize.py` con parámetros `4 4 32/64 asym`); los grafos de alineamiento y los ficheros auxiliares se distribuyen en el paquete |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder.onnx, decoder.onnx, align.onnx) más tokenizer.json, ctc_tokenizer.json y mel_filters.bin, empaquetados en tar.bz2 |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR encoder-decoder de Cohere Labs. La exportación divide la inferencia en tres grafos ONNX: el encoder recibe características log-mel de 128 bins (banco de filtros Slaney de 128 x 257 en float32) y emite las claves y valores de cross-attention junto con las dos entradas de las cabezas de alineamiento; el decoder está fusionado e incorpora una caché KV por capa implementada con el operador GroupQueryAttention; el grafo de alineamiento produce log-probabilidades CTC sobre las etiquetas de alineamiento y puntuaciones de frontera de palabra, lo que permite obtener marcas de tiempo a nivel de palabra.

La cuantización se realizó con los scripts de exportación de Earshot (commit 08c5645, Apache 2.0), transformers 5.26.0 y los ficheros del modelo `cohere_asr_v2` de transformers (commit 581cb5576f). Los grafos emplean operadores contrib de ONNX Runtime: MatMulNBits, GroupQueryAttention, MultiHeadAttention y SkipSimplifiedLayerNormalization. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Transcripción de voz a texto en inglés a partir de audio, con características log-mel de 128 bins como entrada.
- Generación de marcas de tiempo a nivel de palabra mediante las cabezas de alineamiento CTC y las puntuaciones de frontera de palabra.
- Decodificación con caché KV por capa, lo que permite transcripción incremental de audio.
- Ejecución en ONNX Runtime con operadores contrib, lo que facilita el despliegue en CPU y GPU sin depender de PyTorch en tiempo de inferencia.
- Segmentación de voz integrada en la aplicación de destino (el autor reporta resultados con su propio segmentador y puerta de voz).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Grabador de reuniones de escritorio: es el caso de uso declarado por el autor; el modelo se descarga por commit, se verifica su SHA-256 y se ejecuta en local para transcribir reuniones con marcas de tiempo por palabra.
- Actas y resúmenes de reuniones: la transcripción con timestamps permite alinear intervenciones con hablantes y generar actas revisables sin enviar audio a la nube.
- Subtitulado offline de contenido en inglés: el grafo de alineamiento proporciona tiempos de inicio de palabra, útiles para generar subtítulos sincronizados.
- Búsqueda sobre archivos de audio: transcribir una biblioteca de grabaciones y indexar el texto resultante para búsqueda full-text local.
- Herramientas de accesibilidad: transcripción en tiempo real o diferida de conversaciones en inglés en entornos sin conectividad.
- Prototipado de pipelines ASR en ONNX Runtime: sirve como referencia para integrar un encoder-decoder con caché KV y cabezas CTC en aplicaciones nativas.
- Evaluación de cuantización de 4 bits en ASR: permite comparar la calidad frente al modelo original en fp32 en ventanas de audio controladas.

## Benchmarks y rendimiento

El autor reporta un único resultado de precisión, medido en tres reuniones AMI (ES2004a, IS1009a, TS3003a, Mix-Headset) con el segmentador y la puerta de voz de su aplicación de escritorio:

| Modelo | Condición | WER agrupado |
|---|---|---|
| Cohere Transcribe 2 Nano q4 (esta exportación) | 3 reuniones AMI, segmentador propio | 19,8 % |
| Parakeet TDT 0.6B v2 (int8) | mismas ventanas | 23,1 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, LibriSpeech, etc.) en la información disponible. El autor indica además que las características, las etiquetas de alineamiento y los tiempos de inicio de palabra coinciden con las salidas de referencia de transformers.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el paquete completo ocupa unos 0,3 GB, por lo que la inferencia en 4 bits debería caber holgadamente en GPUs de consumo, aunque no se publican cifras de memoria en ejecución.
- GPU recomendadas: no disponibles; al ejecutarse sobre ONNX Runtime, puede usar CPU y GPU compatibles con los proveedores de ejecución de ONNX Runtime.
- GPU de consumo: previsiblemente compatible con tarjetas de gama media y baja por el tamaño del paquete, pero sin datos verificados de VRAM.
- Opciones de despliegue: ONNX Runtime con operadores contrib (MatMulNBits, GroupQueryAttention, MultiHeadAttention, SkipSimplifiedLayerNormalization); integración nativa mediante los tres grafos y los ficheros de tokenizer y filtros mel.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 2 Nano q4 (esta exportación) | no disponible | no disponible | 19,8 % (AMI, 3 reuniones) | Apache 2.0 | ONNX en Hugging Face |
| CohereLabs/cohere-transcribe-2.0-nano (original) | no disponible | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Parakeet TDT 0.6B v2 (int8) | 0,6 B (según nombre) | no disponible | 23,1 % (mismas ventanas) | no disponible en esta ficha | no disponible en esta ficha |

La comparación se limita a los datos aportados por el autor; no hay información suficiente para comparar contexto, latencia ni otros benchmarks.

## Limitaciones y advertencias

- Exportación no oficial: Cohere no respalda esta versión; los posibles fallos de la cuantización o del export son responsabilidad del autor de la exportación.
- Solo inglés: la model card declara únicamente el idioma `en`; no hay soporte multilingüe documentado.
- El WER de 19,8 % se midió en solo tres reuniones AMI con un segmentador concreto; no es representativo de otros dominios, acentos o condiciones de ruido.
- La cuantización a 4 bits puede degradar la precisión frente al modelo original en fp32; no se publica una comparación directa fp32 frente a q4.
- Riesgo de alucinación y errores en nombres propios, cifras y términos técnicos, habitual en sistemas ASR.
- Dependencia de operadores contrib de ONNX Runtime, lo que puede limitar la compatibilidad con versiones antiguas del runtime o con algunos proveedores de ejecución.
- El paquete se distribuye como archivo tar.bz2 con verificación SHA-256; conviene validar el hash antes de usarlo en producción.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y el NOTICE del proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/melonamin/cohere-transcribe-2-nano-q4-v1
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio de scripts de exportación (Earshot): https://github.com/rjwittams/earshot
