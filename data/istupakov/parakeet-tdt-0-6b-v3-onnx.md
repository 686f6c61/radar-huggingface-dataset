# istupakov/parakeet-tdt-0.6b-v3-onnx

## Resumen

Parakeet TDT 0.6B v3 ONNX es la exportacion a formato ONNX del modelo NVIDIA Parakeet TDT 0.6B v3, realizada por el desarrollador istupakov para su uso con la libreria onnx-asr. Se trata de un modelo de reconocimiento automatico del habla (ASR) basado en NeMo Conformer con decodificacion TDT (Token-and-Duration Transducer), disenado para transcribir audio en 25 idiomas europeos con puntuacion y capitalizacion automaticas.

El modelo resuelve el problema de la transcripcion multilingue de audio en entornos de produccion donde se requiere un despliegue ligero y portable: al estar exportado a ONNX, puede ejecutarse en CPU, CUDA, TensorRT, WebGPU o MLX sin depender del stack completo de NeMo. Con 0.6B de parametros y variantes de cuantizacion FP32, FP16 e INT8, ofrece un equilibrio entre precision y coste computacional adecuado para servidores modestos y dispositivos edge.

Su relevancia actual radica en que cubre 25 idiomas europeos (incluido el espanol) con un unico modelo sin seleccion manual de idioma, y en que la version de diciembre de 2026 mejoro la precision de transcripcion e introdujo cuantizacion INT8 y soporte mixto FP16. El repositorio acumula mas de 105.000 descargas, lo que indica una adopcion significativa en la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer TDT (Token-and-Duration Transducer) |
| Parametros totales | 0,6B (600 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Segmentos de audio de hasta 399 segundos |
| Tipos de cuantizacion | FP32 (por defecto), FP16 (mixto), INT8 |
| Idiomas soportados | 25: en, es, fr, de, bg, hr, cs, da, nl, et, fi, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, sv, ru, uk |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo subyacente es NVIDIA Parakeet TDT 0.6B v3, un modelo de reconocimiento automatico del habla basado en la arquitectura NeMo Conformer con decodificacion TDT (Token-and-Duration Transducer). La decodificacion TDT predice conjuntamente tokens y duraciones, lo que permite emitir varios tokens por paso de decodificacion y mejora la eficiencia frente a transductores clasicos. El modelo tiene 0,6B de parametros y procesa segmentos de audio de hasta 399 segundos de duracion.

La exportacion a ONNX realizada por istupakov convierte el checkpoint original de NeMo a un grafo ONNX ejecutable mediante la libreria onnx-asr. La version actualizada en diciembre de 2026 incorpora mejoras en la precision de transcripcion, cuantizacion INT8 y soporte mixto FP16 (que mantiene las entradas y salidas en sus tipos originales). No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Transcripcion automatica del habla en 25 idiomas europeos, con deteccion automatica de idioma (no admite seleccion manual).
- Puntuacion y capitalizacion automaticas en la salida.
- Procesamiento de grabaciones largas mediante segmentacion: cada segmento puede alcanzar hasta 399 segundos.
- Integracion con VAD (Voice Activity Detection) mediante Silero VAD para transcribir segmentos de habla y obtener marcas temporales de inicio y fin en segundos.
- Ejecucion en multiples backends: CPU, CUDA, TensorRT, WebGPU y MLX, segun la variante de exportacion.
- Cuantizacion INT8 recomendada para inferencia en CPU y FP16 mixto para CUDA.
- No es un modelo generativo de texto ni soporta tool calling, agentes o razonamiento multi-paso; su unica tarea es ASR.

## Casos de uso

- Transcripcion de reuniones y llamadas: el modelo puede transcribir audio de hasta 399 segundos por segmento con puntuacion automatica, y combinado con Silero VAD permite procesar reuniones largas obteniendo marcas temporales por intervencion.
- Subtitulado y generacion de actas: al soportar 25 idiomas europeos sin seleccion manual, es adecuado para generar transcripciones y actas en entornos multilingues con un unico despliegue.
- Atencion al cliente y analitica de llamadas: la transcripcion en CPU con INT8 permite procesar grabaciones de call centers en servidores sin GPU, alimentando sistemas de analisis de calidad y sentimiento.
- Despliegue en dispositivos edge y navegador: la exportacion ONNX con soporte WebGPU y MLX facilita la transcripcion local en navegadores o equipos Apple sin enviar audio a la nube, relevante por privacidad.
- Pipeline de accesibilidad: generacion de subtitulos en directo o diferidos para contenido audiovisual en multiples idiomas europeos, con marcas temporales via VAD.
- Investigacion en ASR multilingue: como baseline reproducible en ONNX para comparar tecnicas de cuantizacion (FP32 vs FP16 vs INT8) y backends de ejecucion (CPU, CUDA, TensorRT).
- Archivado y busqueda de audio: transcripcion masiva de archivos de audio historicos para indexacion y busqueda textual, aprovechando el bajo coste de la variante INT8 en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 0,6B de parametros, la variante FP32 ocupa aproximadamente 2,4 GB de pesos, FP16 alrededor de 1,2 GB e INT8 en torno a 0,6 GB (estimacion a partir del numero de parametros, no confirmada en la documentacion).
- GPU recomendadas: no se especifican modelos concretos; la model card menciona soporte CUDA y TensorRT, por lo que cualquier GPU NVIDIA compatible con CUDA es apta.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer moderna con al menos 2-4 GB de VRAM en FP16/INT8 (estimacion, no confirmada).
- Opciones de despliegue: onnx-asr (libreria principal), con proveedores CPU, CUDA, TensorRT, WebGPU y MLX; instalacion via `pip install "onnx-asr[cpu,hub]"` para CPU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Memoria: la memoria disponible puede requerir segmentos de audio mas cortos que el maximo de 399 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Parakeet TDT 0.6B v3 ONNX (este) | 0,6B | Segmentos de hasta 399 s | 25 europeos | CC-BY-4.0 | ONNX |
| NVIDIA Parakeet TDT 0.6B v3 | 0,6B | Segmentos de hasta 399 s | 25 europeos | no disponible en la informacion | NeMo (checkpoint original) |
| Whisper large-v3 | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion |

La comparativa se limita al modelo original de NVIDIA, del que esta ficha es una exportacion ONNX con cuantizacion adicional. No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones verificadas de alternativas como Whisper, por lo que no se incluyen cifras comparativas.

## Limitaciones y advertencias

- No admite seleccion manual de idioma: la deteccion es automatica, lo que puede ser una limitacion en audio con mezcla de idiomas o ruido.
- La duracion maxima por segmento es de 399 segundos; grabaciones mas largas requieren segmentacion y, en funcion de la memoria disponible, segmentos mas cortos.
- El modelo solo realiza ASR; no genera texto libre, no soporta tool calling ni razonamiento multi-paso.
- Riesgo de alucinacion y errores de transcripcion en audio ruidoso, con acentos marcados o con vocabulario tecnico no visto en entrenamiento; no se dispone de tasas de error (WER) en la informacion proporcionada.
- La licencia CC-BY-4.0 permite uso comercial con atribucion; es necesario cumplir los terminos de atribucion al distribuir el modelo o sus derivados.
- La cuantizacion INT8 puede degradar la precision frente a FP32; se recomienda validar en el dominio concreto antes de produccion.
- No se dispone de informacion sobre sesgos especificos del modelo en la documentacion proporcionada.
- El soporte de aceleracion por hardware depende de la variante de exportacion y del proveedor ONNX Runtime disponible.

## Enlaces

- Hugging Face: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx
- Modelo base NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Repositorio onnx-asr: https://github.com/istupakov/onnx-asr
- Documentacion de onnx-asr: https://istupakov.github.io/onnx-asr/
- Guia de instalacion y aceleracion por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Guia de uso y VAD: https://istupakov.github.io/onnx-asr/usage/
- Guia de conversion a ONNX: https://istupakov.github.io/onnx-asr/conversion/#nvidia-nemo-conformerfastconformerparakeet
- Version anterior del export: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx/tree/onnx-asr-v0.13
