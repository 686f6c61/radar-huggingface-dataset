# istupakov/cohere-transcribe-2.0-onnx

## Resumen

Cohere Transcribe 2.0 ONNX es la exportacion a ONNX del modelo de reconocimiento automatico del habla (ASR) Cohere Transcribe 2.0, desarrollado originalmente por Cohere Labs y convertido por el usuario istupakov para la libreria `onnx-asr`. El modelo transcribe audio en 14 idiomas e incluye deteccion automatica de idioma, marcas de tiempo a nivel de token y la posibilidad de generar transcripciones literales (verbatim) o limpias (sin hesitaciones ni repeticiones).

La relevancia de esta version radica en su formato de despliegue: al estar exportada a ONNX, puede ejecutarse en CPU, CUDA, TensorRT, WebGPU y otros backends sin depender del stack de PyTorch, y admite cuantizacion INT8 y FP16 para reducir el consumo de recursos. El repositorio ocupa 15,1 GB e incluye las variantes de precision FP32, FP16 e INT8.

La arquitectura base no se detalla en la informacion disponible, aunque el modelo base es CohereLabs/cohere-transcribe-2.0, por lo que las especificaciones de arquitectura, parametros y datos de entrenamiento deben consultarse en la model card original del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se trata de una exportacion ONNX del modelo base CohereLabs/cohere-transcribe-2.0; la arquitectura del modelo base no se detalla en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (se recomienda procesar segmentos de audio de hasta 35 segundos; el modelo puede omitir audio en segmentos mas largos) |
| Tipos de cuantizacion | FP32 (por defecto), INT8 (recomendado para CPU), FP16 (mixed: FP16 para embeddings del encoder y KV cache del decoder, para GPU) |
| Idiomas soportados | 14: arabe (ar), chino (zh), holandes (nl), ingles (en), frances (fr), aleman (de), griego (el), italiano (it), japones (ja), coreano (ko), polaco (pl), portugues (pt), espanol (es), vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Libreria | onnx-asr (>= 0.14.0) |
| Pipeline | automatic-speech-recognition |
| Tamano del repositorio | 15,1 GB |
| Modelo base | CohereLabs/cohere-transcribe-2.0 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna, el numero de parametros, los datos de entrenamiento, el numero de tokens o las tecnicas de ajuste (RLHF, DPO, etc.) en la informacion proporcionada. La model card de esta exportacion se limita a documentar el proceso de conversion a ONNX y el uso de la libreria `onnx-asr`.

El unico detalle tecnico relevante sobre la exportacion es que existe una variante mixta FP16 que utiliza FP16 en los embeddings del encoder y en la KV cache del decoder, pensada para inferencia en GPU con execution providers compatibles. Para detalles de arquitectura y entrenamiento del modelo base, es necesario consultar la model card de CohereLabs/cohere-transcribe-2.0, que no forma parte de la informacion disponible.

## Capacidades

- Transcripcion automatica del habla en 14 idiomas: arabe, chino, holandes, ingles, frances, aleman, griego, italiano, japones, coreano, polaco, portugues, espanol y vietnamita.
- Deteccion automatica de idioma cuando no se especifica manualmente.
- Transcripcion literal (verbatim), que preserva hesitaciones y repeticiones, o transcripcion limpia (cleaned) cuando se solicita `verbatim=False` junto con el idioma.
- Marcas de tiempo a nivel de token (`with_timestamps()`), con inicio y fin en segundos; los tokens de una misma palabra comparten el intervalo. Para chino y japones el modelo alinea tokens individuales. Si la alineacion falla, ambos campos de marca de tiempo son `None`.
- Integracion con VAD (Voice Activity Detection), en concreto con `silero-vad`, para segmentar grabaciones largas y obtener inicio y fin de cada segmento en segundos.
- Soporte de aceleracion por hardware via execution providers: CPU, CUDA, TensorRT, WebGPU, MLX y otros, segun el modelo y la variante de exportacion.
- Seleccion de precision mediante el parametro `quantization`: FP32 por defecto, INT8 e FP16.

## Casos de uso

- Transcripcion de reuniones y llamadas multi-participante: el modelo puede procesar segmentos de hasta 35 segundos y, combinado con un VAD como silero-vad, segmentar grabaciones largas para transcribir reuniones completas con marcas de tiempo por segmento.
- Subtitulado y generacion de subtitulos con marcas de tiempo: `with_timestamps()` devuelve inicio y fin por token, lo que permite construir subtitulos alineados temporalmente en los 14 idiomas soportados.
- Atencion al cliente y analitica de llamadas: la transcripcion literal con hesitaciones preserva informacion de la conversacion, mientras que la version limpia es adecuada para alimentar indices de busqueda o resumenes posteriores.
- Despliegue en entornos sin GPU: la cuantizacion INT8 y el formato ONNX permiten ejecutar inferencia en CPU, lo que facilita el despliegue en servidores modestos o en el borde.
- Despliegue en navegador o dispositivos ligeros: el soporte de WebGPU y MLX (cuando la variante de exportacion lo permite) habilita ejecucion en entornos cliente que no disponen de stack de PyTorch.
- Pipelines de transcripcion multilingue: con deteccion automatica de idioma, el modelo puede procesar contenido en varios idiomas sin configuracion previa; para chino, japones, arabe, coreano, griego y vietnamita se cubren idiomas que a menudo faltan en modelos ASR de nicho.
- Segmentacion y analisis de audio con VAD: la integracion con silero-vad permite obtener intervalos de voz y descartar silencios antes de la transcripcion, reduciendo coste de computo en grabaciones de larga duracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 15,1 GB, pero no se detalla el tamano de cada variante de precision (FP32, FP16, INT8). La variante INT8 es la recomendada para CPU y reduce el tamano del modelo frente a FP32.
- GPU recomendadas: no disponible; la model card menciona ejecucion en CUDA y TensorRT para GPU, pero no especifica modelos de GPU concretos.
- Cabida en GPU de consumo: no disponible; dado el tamano del repositorio y las variantes disponibles, no se puede confirmar que variante cabe en GPU de consumo sin datos de tamano por variante.
- Opciones de despliegue: `onnx-asr` (>= 0.14.0) con execution providers CPU, CUDA, TensorRT, WebGPU, MLX y otros; instalacion via `pip install "onnx-asr[cpu,hub]"`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de parametros, contexto ni rendimiento del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa con numeros.

| Modelo | Parametros | Contexto | Idioma/asr | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Cohere Transcribe 2.0 ONNX | no disponible | no disponible (segmentos recomendados de hasta 35 s) | 14 idiomas | Apache 2.0 | ONNX | Hugging Face |
| CohereLabs/cohere-transcribe-2.0 (base) | no disponible | no disponible | 14 idiomas (segun esta exportacion) | Apache 2.0 | no disponible | Hugging Face |
| Alternativas de ASR | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Segmentos largos: la model card recomienda segmentos de audio de hasta 35 segundos; en segmentos mas largos el modelo puede omitir audio. Para grabaciones largas es necesario usar un VAD para segmentar.
- Alineacion de marcas de tiempo: para chino y japones el modelo alinea tokens individuales; si la alineacion falla, los campos `start_timestamps` y `end_timestamps` son `None`, por lo que el consumidor debe manejar esa posibilidad.
- Transcripcion limpia: la transcripcion limpia se documenta con el ejemplo de ingles (`language="en"`, `verbatim=False`); no se detalla su comportamiento en el resto de idiomas.
- Cobertura linguistica: 14 idiomas; no cubre otros idiomas, por lo que audios en lenguas no soportadas no se transcribiran correctamente.
- Sesgos conocidos y riesgo de alucinacion: no disponible en la informacion proporcionada.
- Licencia: Apache 2.0, lo que permite uso comercial con las obligaciones de atribucion y avisos de la licencia; no obstante, debe verificarse la licencia del modelo base CohereLabs/cohere-transcribe-2.0, que no se detalla en la informacion proporcionada.
- Dependencia de version: requiere `onnx-asr >= 0.14.0`; versiones anteriores no son compatibles.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 2026-12-31, lo que indica una publicacion muy reciente sin validacion comunitaria extensa.
- Aceleracion por hardware: la disponibilidad de CUDA, TensorRT, WebGPU y MLX depende del modelo y de la variante de exportacion; no todas las combinaciones estan garantizadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/istupakov/cohere-transcribe-2.0-onnx
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Libreria onnx-asr: https://github.com/istupakov/onnx-asr
- Guia de instalacion y aceleracion por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Guia de uso: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Guia de conversion a ONNX: https://istupakov.github.io/onnx-asr/conversion/#cohere-transcribe-2
