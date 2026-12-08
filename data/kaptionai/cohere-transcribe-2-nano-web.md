# kaptionai/cohere-transcribe-2-nano-web

## Resumen

Cohere Transcribe 2.0 Nano Web es una exportación ONNX del modelo de reconocimiento automático del habla Cohere Transcribe 2.0 Nano, desarrollado originalmente por Cohere y Cohere Labs, y convertido por Kaption para su ejecución en el navegador mediante ONNX Runtime Web con backend WebAssembly o WebGPU, así como en CPU con ONNX Runtime. El modelo resuelve la transcripción de audio multilingüe directamente en el dispositivo del usuario, sin necesidad de enviar el audio a un servidor, lo que resulta relevante para aplicaciones de privacidad, latencia baja y despliegue en entornos web.

La conversión incluye dos precisiones de pesos: q8 (8 bits) y q4 (4 bits), con un tamaño total del repositorio de 0,9 GB. El modelo base es un transformer encoder-decoder con 4 capas de decoder, 4 cabezas de clave/valor y dimensión de cabeza 128, con un vocabulario de 16.384 tokens. Soporta 14 idiomas y una ventana de audio de hasta 35 segundos por pasada.

Esta ficha se centra en la exportación de Kaption, que es la que se distribuye en el repositorio, e indica explícitamente cuando un dato no está disponible en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (exportación ONNX del modelo base Cohere Transcribe 2.0 Nano) |
| Parametros totales | no disponible (el repositorio no publica el recuento de parámetros) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible como ventana de tokens; audio de hasta 35 segundos por pasada |
| Tipos de cuantizacion | q8 (pesos de 8 bits) y q4 (pesos de 4 bits); exportación fp32 no alojada |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder.onnx y decoder.onnx por precisión), tokenizer.json, cohere.json, processor_config.json |
| Libreria de ejecucion | onnxruntime (onnxruntime-web 1.31 para navegador; ONNX Runtime 1.32 en CPU para las mediciones) |
| Tamano del repositorio | 0,9 GB |
| Modelo base | CohereLabs/cohere-transcribe-2.0-nano (revision 5c711e69110b7a9759876fe2e1ad4d831ab7bdc8) |

## Arquitectura y entrenamiento

La exportación mantiene la arquitectura encoder-decoder del modelo base. El encoder recibe características log-mel (16 kHz, 128 bins mel, n_fft 512, hop 160, preénfasis 0.97, normalización por banda) y devuelve, para cada una de las 4 capas del decoder, las claves y valores de atención cruzada (cross_key.{0..3} y cross_value.{0..3}, con forma [1, 8, posiciones, 128]). El decoder es de un solo paso con caché de clave/valor: recibe input_ids, los ocho tensores cross_* y las claves/valores pasados (past_key.{0..3}, past_value.{0..3}, con 4 cabezas y dimensión 128), y devuelve logits [1, tokens, 16384] junto con las claves/valores presentes para realimentar en el siguiente paso.

La decodificación es greedy: se parte de un prompt fijo definido en cohere.json ([13764, 7, 4, 5, 221 para modo verbatim o 222 para modo clean, más un token de idioma o 21 para idioma desconocido]), se toma el argmax de la última posición hasta el token eos (id 3) con un máximo de 512 tokens, y se decodifican los ids con tokenizer.json omitiendo tokens especiales. Kaption eliminó las cabezas de marcas de tiempo por palabra respecto al modelo base. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Dos modos de transcripción: verbatim (token 221) y clean (token 222), que eliminan o conservan disfluencias y puntuación según el modo.
- Detección automática de idioma (token 21 para idioma desconocido) o selección explícita del idioma mediante token.
- Procesamiento de audio de hasta 35 segundos por pasada.
- Ejecución en el navegador con ONNX Runtime Web sobre WebAssembly o WebGPU, y en CPU con ONNX Runtime.
- Decodificación greedy con caché de clave/valor, adecuada para inferencia de un solo paso por token.
- No incluye cabezas de marcas de tiempo por palabra (fueron eliminadas en la exportación).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción en el navegador con privacidad: el audio se procesa localmente con WebGPU o WebAssembly, sin enviar datos a un servidor, adecuado para aplicaciones de dictado o notas de voz en entornos con requisitos de privacidad.
- Subtitulado de clips cortos: con una ventana de 35 segundos por pasada, el modelo puede transcribir fragmentos de audio en inglés, español, portugués y otros idiomas para generar subtítulos en herramientas web.
- Evaluación de calidad ASR en el dispositivo: Kaption usa esta exportación para su evaluación de habla on-device, comparando precisiones q8 y q4 con el modelo fp32 original.
- Aplicaciones web sin backend de inferencia: al ejecutarse con onnxruntime-web, permite desplegar transcripción en páginas estáticas o aplicaciones Electron sin infraestructura de GPU en servidor.
- Procesamiento por lotes en CPU: con ONNX Runtime en CPU (4 hilos en las mediciones de Kaption), puede integrarse en pipelines de transcripción de bajo coste para volúmenes moderados.
- Prototipado de funciones de voz en productos multilingües: la selección explícita de idioma y los modos verbatim/clean facilitan ajustar la salida a distintos requisitos de producto.
- Investigación en cuantización para ASR: la disponibilidad de q4 y q8 con métricas de WER permite estudiar el impacto de la cuantización en la transcripción.

## Benchmarks y rendimiento

Kaption publica mediciones propias con ONNX Runtime 1.32 en CPU (4 hilos), decodificación greedy, modo verbatim, idioma automático, sobre 61 clips (36 de FLEURS y 24 adicionales en inglés, español y portugués; WER con números normalizados) y 36 clips sin habla:

| Archivos | Tamano | WER | Mismo texto que el modelo transformers fp32 | Clips sin habla con texto |
|---|---:|---:|---:|---:|
| Exportacion fp32 (no alojada) | 1.838 MB | 5,36 | 100 % | 0 |
| q8/ | 568 MB | 5,36 | 100 % (tras normalizar mayusculas y puntuacion) | 0 |
| q4/ | 347 MB | 4,98 | 90 % (normalizado) | 0 |

El ruido en estas 61 clips es de aproximadamente ±0,4 puntos. Un clip limpio de 13 segundos en portugués de Brasil devuelve texto vacío en todas las precisiones, incluido el modelo original. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que se trata de un modelo ASR.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: q4 ocupa 347 MB en disco (encoder 232,7 MB + decoder 114,5 MB); q8 ocupa 568 MB (encoder 415,8 MB + decoder 152,2 MB). La exportación fp32 no alojada ocupa 1.838 MB.
- GPU recomendadas: no se especifican modelos concretos; en navegador se usa WebGPU cuando está disponible y WebAssembly como alternativa. En CPU se midió con ONNX Runtime 1.32 y 4 hilos.
- Cabe en GPU de consumo: por tamaño (menos de 1 GB en q4 y q8) es viable en GPU de consumo, aunque la información no detalla modelos concretos ni requisitos mínimos de VRAM.
- Opciones de despliegue: onnxruntime-web 1.31 (WebGPU o WebAssembly) en el navegador; ONNX Runtime en CPU para servidor o escritorio.
- Latencia y throughput: no disponibles en la información proporcionada; solo se documenta el WER y el tamaño de los archivos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano Web (esta ficha) | no disponible | 35 s por pasada | 14 | Apache 2.0 | ONNX (q4, q8) |
| CohereLabs/cohere-transcribe-2.0-nano (base) | no disponible | no disponible | no disponible | Apache 2.0 | transformers |
| Exportacion fp32 de Kaption (no alojada) | no disponible | 35 s por pasada | 14 | Apache 2.0 | ONNX fp32 |

No se dispone de datos de benchmarks comparativos con otros modelos ASR en la información proporcionada, por lo que no es posible comparar rendimiento con alternativas.

## Limitaciones y advertencias

- Ventana de audio limitada a 35 segundos por pasada; audios más largos requieren segmentación.
- Un clip limpio de 13 segundos en portugués de Brasil devuelve texto vacío en todas las precisiones, incluido el modelo original, lo que indica posibles fallos en casos concretos.
- El WER medido (5,36 en q8, 4,98 en q4) procede de solo 61 clips con un ruido de ±0,4 puntos; no es una evaluación exhaustiva.
- La cuantización q4 produce el mismo texto que fp32 solo en el 90 % de los casos (tras normalización), frente al 100 % de q8.
- Se eliminaron las cabezas de marcas de tiempo por palabra, por lo que no se pueden obtener timestamps a nivel de palabra.
- No está respaldado por Cohere ni Cohere Labs; la responsabilidad de la conversión es de Kaption.
- El repositorio es de investigación: ninguna versión de Kaption descarga estos archivos todavía.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni restricciones adicionales de licencia más allá de Apache 2.0.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso NOTICE con las modificaciones realizadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kaptionai/cohere-transcribe-2-nano-web
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Revisión del modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano/tree/5c711e69110b7a9759876fe2e1ad4d831ab7bdc8
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
