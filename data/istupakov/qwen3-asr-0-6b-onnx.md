# istupakov/qwen3-asr-0.6b-onnx

## Resumen

Qwen3-ASR-0.6B ONNX es una exportacion al formato ONNX del modelo de reconocimiento automatico del habla Qwen3-ASR-0.6B, publicada por el desarrollador istupakov para su uso con la libreria onnx-asr. El modelo original lo desarrolla el equipo Qwen (Alibaba), y esta version empaqueta los pesos en ONNX para permitir inferencia en CPU, CUDA, TensorRT, WebGPU o MLX sin depender de un framework de aprendizaje profundo completo.

Con 0,6 mil millones de parametros, el modelo transcribe voz en 30 idiomas, detecta el idioma de forma automatica, admite la seleccion explicita del idioma y ofrece marcas de tiempo por token mediante el emparejamiento con Qwen3-ForcedAligner-0.6B, un segundo modelo de 0,6B. Es relevante porque lleva el reconocimiento multilingue de alta cobertura a entornos de despliegue ligeros: el repositorio pesa 12,0 GB e incluye variantes de precision FP32, INT8 y FP16, lo que permite ejecutarlo en portatiles o en servidores sin GPU dedicada.

La ficha se centra en esta exportacion ONNX y en lo que documenta la model card; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Exportacion ONNX de Qwen3-ASR-0.6B (codificador y decodificador transformer; arquitectura interna del modelo base no detallada en la informacion disponible) |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-ASR-0.6B); el repositorio incluye tambien Qwen3-ForcedAligner-0.6B para marcas de tiempo |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en tokens; la transcripcion admite segmentos de hasta 1200 segundos y la alineacion hasta 400 segundos |
| Tipos de cuantizacion | FP32 (por defecto), INT8 (recomendado para CPU), FP16 mixto (encoder en FP16 y KV cache del decodificador en FP16) |
| Idiomas soportados | 30: ar, cs, da, de, el, en, es, fa, fi, fil, fr, hi, hu, id, it, ja, ko, mk, ms, nl, pl, pt, ro, ru, sv, th, tr, vi, yue, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (repositorio de 12,0 GB con variantes FP32, INT8 y FP16) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento del modelo base. Se trata de una exportacion ONNX de Qwen3-ASR-0.6B, orientada a la libreria onnx-asr (requiere version 0.14.0 o superior), con variantes de precision FP32, INT8 y FP16. La variante FP16 usa FP16 para las embeddings del codificador y para la KV cache del decodificador, lo que esta pensado para inferencia en GPU con ejecution providers compatibles.

Junto al modelo ASR se puede cargar Qwen3-ForcedAligner-0.6B, que produce marcas de tiempo de inicio y fin por token en segundos; los tokens de una misma palabra comparten su intervalo. Para grabaciones largas, la model card fija un limite de 400 segundos por segmento con alineacion y de 1200 segundos solo para transcripcion, y recomienda segmentar con un modelo VAD (por ejemplo silero-vad) para obtener inicios, finales y texto por segmento. No hay datos sobre numero de tokens de entrenamiento, composicion del dataset, RLHF o DPO en la informacion disponible.

## Capacidades

- Reconocimiento automatico del habla en 30 idiomas, incluido chino cantonés (yue) y filipino (fil).
- Deteccion automatica del idioma por defecto, con acceso al codigo detectado mediante `with_timestamps()`.
- Seleccion explicita del idioma pasando el codigo a `recognize()`; `model.supported_languages` lista los codigos.
- Transcripcion con marcas de tiempo por token (inicio y fin en segundos) usando Qwen3-ForcedAligner-0.6B mediante `qwen3-asr-timestamps`.
- Segmentacion de audio largo con VAD integrada (`with_vad`) para transcripciones con marcas de inicio y fin por segmento.
- Ejecucion en multiples hardware: CPU, CUDA, TensorRT, WebGPU y MLX, segun la variante de exportacion y el provider.
- Soporte de cuantizacion INT8 para CPU y FP16 para GPU.
- No se documentan otras capacidades (traduccion, musica, audio no vocal, tool calling ni agentes).

## Casos de uso

- Transcripcion de reuniones y entrevistas multilingues: el modelo detecta el idioma automaticamente y, con Qwen3-ForcedAligner, entrega marcas de tiempo por token utiles para generar subtitulos y actas sincronizadas.
- Subtitulado y transcripcion de video en 30 idiomas: los segmentos de hasta 1200 segundos permiten procesar cortos y videos de duracion media sin trocear manualmente, y con VAD se obtienen intervalos por hablante o pausa.
- Transcripcion en portatil sin GPU: la variante INT8 reduce el tamano y se ejecuta en CPU con onnx-asr, adecuada para procesar grabaciones en local sin servidor dedicado.
- Servicio de atencion al cliente con analisis de llamadas: la libreria permite transcribir y detectar el idioma de forma automatica, lo que simplifica el enrutamiento de llamadas y la generacion de registros textuales.
- Investigacion acoustica y archivos orales: las marcas de tiempo por token facilitan la busqueda de palabras clave y la alineacion de transcripciones con audio de archivo en varios idiomas.
- Despliegue en navegador o GPU integrada: las variantes para WebGPU y MLX habilitan generacion de subtitulos en cliente sin envio de audio a servidores, relevante por privacidad.
- Integracion en pipelines de datos: con la API de onnx-asr se pueden procesar lotes de audios y exportar texto, idioma y tiempos en formato estructurado para sistemas de analitica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma numerica; con 0,6B parametros, la variante INT8 se ejecuta en CPU y la FP16 mixto esta pensada para GPU con ejecution provider compatible (CUDA, TensorRT, WebGPU, MLX).
- GPU recomendadas: CUDA y TensorRT son las opciones documentadas para aceleracion en GPU; no se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si es ejecutable en CPU y en WebGPU/MLX, lo que implica que cabe en equipos de consumo, aunque no se dan cifras de rendimiento por ese hardware.
- Opciones de despliegue: libreria onnx-asr (`pip install "onnx-asr[cpu,hub]"`), con ejecution providers CUDA, TensorRT, WebGPU y MLX; VAD opcional con silero-vad.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/duracion | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| istupakov/qwen3-asr-0.6b-onnx | 0,6B (+0,6B forzador para tiempos) | 1200 s transcripcion, 400 s alineacion | 30 | Apache 2.0 | ONNX, onnx-asr |
| Qwen/Qwen3-ASR-0.6B-hf (base) | 0,6B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-ForcedAligner-0.6B-hf (complemento) | 0,6B | 400 s alineacion | No disponible | Apache 2.0 | Hugging Face |
| Otros modelos ASR ONNX ligeros | No disponible | No disponible | No disponible | No disponible | - |

No se dispone en la informacion de modelos comparables de la misma categoria con sus datos de parametros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- No hay datos publicados sobre sesgos, alucinaciones ni evaluacion de calidad por idioma para esta exportacion.
- La transcripcion de audio largo debe segmentarse: maximo 400 segundos por segmento con alineacion y 1200 segundos solo para transcripcion.
- Las marcas de tiempo por token requieren cargar Qwen3-ForcedAligner-0.6B y el modelo `qwen3-asr-timestamps`.
- Los tokens de una misma palabra comparten el intervalo de palabra, por lo que no hay alineacion fina dentro de palabra.
- El idioma se detecta por defecto; en audios cortos o mezclados conviene pasar el idioma explicitamente.
- La disponibilidad de aceleracion (CUDA, TensorRT, WebGPU, MLX) depende de la variante y del ejecution provider, segun la model card.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero no constan las condiciones del modelo base Qwen3-ASR-0.6B-hf mas alla de los metadatos.
- Los datos de rendimiento, VRAM y latencia no estan documentados en el repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/istupakov/qwen3-asr-0.6b-onnx
- Modelo base Qwen3-ASR-0.6B: https://huggingface.co/Qwen/Qwen3-ASR-0.6B-hf
- Forzador Qwen3-ForcedAligner-0.6B: https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B-hf
- Libreria onnx-asr: https://github.com/istupakov/onnx-asr
- Guia de instalacion y aceleracion: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Guia de uso y VAD: https://istupakov.github.io/onnx-asr/usage/
- Guia de conversion Qwen3-ASR: https://istupakov.github.io/onnx-asr/conversion/#qwen3-asr
