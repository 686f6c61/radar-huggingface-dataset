# milk-labs/skim-0.5_cohere-transcribe-2.0-nano

## Resumen

Skim 0.5.5 es un modelo de reconocimiento automatico del habla (ASR) en ingles desarrollado por milk-labs, obtenido mediante cuantizacion a 4 bits del modelo base CohereLabs/cohere-transcribe-2.0-nano. Con 456 millones de parametros y pesos en int4, el modelo ocupa 289 MB en formato SafeTensors (o 220 MB en formato compacto) y esta disenado para transcribir audio en CPU o CUDA devolviendo marcas de tiempo a nivel de palabra.

El modelo resuelve un problema concreto: ofrecer transcripcion de voz en ingles totalmente offline, con una huella de memoria lo suficientemente pequena como para ejecutarse en portatiles o entornos sin GPU dedicada. Su relevancia actual radica en la combinacion de tamano reducido, licencia Apache 2.0 y soporte de word timestamps, lo que lo hace apto para pipelines de subtitulado, indexacion de audio y busqueda por palabra en ficheros de voz.

La version 0.5.5 introduce mejoras de decodificacion que eliminan elipses y frases repetidas descontroladas en las transcripciones finales, reduciendo el WER medio de siete conjuntos de evaluacion a 5,0364 %. Los pesos no cambiaron respecto a versiones anteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Cohere Transcribe 2.0 Nano, cuantizado a 4 bits; capas empaquetadas con codigo personalizado `modeling_skim.py`) |
| Parametros totales | 456 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventanas de audio de 0,1 a 11 segundos por clip en modo batch; el reproductor web gestiona grabaciones de hasta 30 minutos en ventanas cortas) |
| Tipos de cuantizacion | int4 (4 bits) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (289 MB) y formato compacto (220 MB); wheel Python `milk_asr-0.5.5-py3-none-any.whl` |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Cohere Transcribe 2.0 Nano en la informacion proporcionada. Se sabe que Skim 0.5.5 es una cuantizacion int4 de ese modelo base, con capas empaquetadas que requieren codigo personalizado (`modeling_skim.py`) para ejecutarse mediante el pipeline de Transformers con `trust_remote_code=True`. El modelo se distribuye tambien como wheel Python (`milk_asr`) que incluye el cargador y verifica los ficheros contra hashes SHA-256 fijados.

No hay datos disponibles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable de la version 0.5.5 es la mejora en la decodificacion: elimina elipses y frases repetidas descontroladas en las transcripciones finales, lo que reduce el WER medio de siete splits a 5,0364 %. La version 0.5.4 anadio una cola offline de CPU con cuatro workers y una ruta FP16 para Tesla T4, reutilizando los mismos pesos.

## Capacidades

- Transcripcion de voz en ingles (speech-to-text) en CPU o CUDA.
- Generacion de marcas de tiempo a nivel de palabra (word timestamps), con inicio y fin en segundos desde el comienzo de cada grabacion.
- Procesamiento offline: el CLI procesa las grabaciones en la maquina local sin necesidad de cuenta de Hugging Face, proveedor de inferencia alojado ni GPU.
- Inferencia por lotes: cola offline de CPU con cuatro workers y ruta FP16 para Tesla T4, con 1 a 256 clips de 0,1 a 11 segundos cada uno.
- Acepta rutas locales, bytes WAV o FLAC codificados, arrays NumPy mono en punto flotante a 16 kHz, o diccionarios con `array` y `sampling_rate`; el cargador promedia canales a mono y remuestrea a 16 kHz.
- Integracion con el pipeline `automatic-speech-recognition` de Transformers, devolviendo `text` y `chunks` con cada palabra y sus tiempos.
- Demo en navegador (Hugging Face Spaces) con opcion "On device" para mantener el audio en el navegador o "Hugging Face" para enviar ventanas de audio a un servicio ZeroGPU compartido.
- No se menciona soporte de tool calling, agentes, vision, audio de salida ni modo de razonamiento.

## Casos de uso

- Subtitulado y generacion de borradores de caption: el modelo devuelve word timestamps en segundos, lo que permite construir ficheros SRT o VTT directamente a partir de las transcripciones; su tamano de 289 MB facilita ejecutarlo en la misma maquina donde se edita el video.
- Busqueda por palabra en archivos de audio: al disponer de intervalos por palabra, se puede indexar un archivo de voz y localizar el instante exacto en que se pronuncia un termino concreto, util en archivos periodisticos o grabaciones de reuniones.
- Transcripcion offline en portatiles sin GPU: el modelo corre en CPU con una huella de memoria reducida (int4), adecuado para entornos con requisitos de privacidad donde el audio no puede salir de la maquina.
- Procesamiento por lotes de clips cortos: la cola offline de CPU con cuatro workers y la ruta T4 FP16 permiten transcribir entre 1 y 256 clips de 0,1 a 11 segundos, util para conjuntos de datos de voz o encuestas telefonicas.
- Integracion en pipelines de Transformers: mediante `pipeline("automatic-speech-recognition", ...)` con `return_timestamps="word"` se puede incorporar la transcripcion en flujos existentes de Python que ya usan Transformers.
- Demo interactiva en navegador: el Space de milk-labs permite probar la transcripcion de grabaciones de hasta 30 minutos en ventanas cortas, con opcion de ejecucion en dispositivo o en servicio ZeroGPU compartido.
- Documentacion accesible de reuniones: la combinacion de transcripcion en ingles y marcas de tiempo por palabra facilita generar actas con referencias temporales a cada intervencion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WER medio (siete splits, version 0.5.5) | 5,0364 % |

La model card menciona una evaluacion emparejada de siete conjuntos de datos (`REGRESSION.md`) y un benchmark original de decodificacion, pero no se proporcionan en la informacion disponible los resultados desglosados por dataset ni comparaciones numericas con otros modelos. No se han publicado en la informacion disponible resultados de benchmarks adicionales como MMLU, HumanEval o GSM8K (no aplicables a un modelo ASR).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo pesa 289 MB en SafeTensors (220 MB en formato compacto) y esta cuantizado a int4, por lo que la huella de memoria es muy reducida.
- Ejecucion en CPU: soportada de forma nativa; la model card indica que transcribe en CPU o CUDA.
- GPU recomendadas: Tesla T4 con ruta FP16 para inferencia por lotes (requiere g++ para timestamps); CUDA en general soportado.
- Cabe en GPU consumer: si, dado el tamano de 289 MB en int4, aunque no se especifican modelos concretos de GPU consumer en la informacion disponible.
- Opciones de despliegue: wheel Python `milk_asr` (CLI `milk-asr` y API `Skim`/`SkimBatch`), pipeline de Transformers con `trust_remote_code=True`, y demo en Hugging Face Spaces. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numerica; se menciona una prueba de regresion de 256 clips en el repositorio de GitHub para throughput, WER y comparacion exacta de timestamps frente a las lineas base de cada dispositivo.
- Primera ejecucion: descarga aproximadamente 293 MB de datos del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Skim 0.5.5 (milk-labs) | 456 M (int4) | no disponible (clips de 0,1-11 s en batch) | en | Apache 2.0 | Hugging Face, wheel Python, Space |
| Cohere Transcribe 2.0 Nano (modelo base) | no disponible | no disponible | en | no disponible | Hugging Face (CohereLabs) |
| Otras alternativas ASR | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar con el modelo base Cohere Transcribe 2.0 Nano, del que Skim 0.5.5 es una cuantizacion int4. No se dispone de datos de otros modelos ASR comparables en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no se contemplan otros idiomas.
- El modelo base es Cohere Transcribe 2.0 Nano y Skim 0.5.5 es una cuantizacion int4, por lo que puede haber perdida de precision respecto al modelo original (no cuantificada en la informacion disponible).
- Riesgo de alucinacion y repeticiones: la version 0.5.5 corrige elipses y frases repetidas descontroladas, lo que sugiere que versiones anteriores presentaban ese problema; conviene validar transcripciones en produccion.
- El modo batch esta limitado a clips de 0,1 a 11 segundos y requiere un proceso Linux nuevo; el reproductor web gestiona grabaciones de hasta 30 minutos pero en ventanas cortas.
- El uso del pipeline de Transformers requiere `trust_remote_code=True` y ejecuta codigo Python del repositorio del Hub; la model card recomienda revisar `modeling_skim.py` antes de habilitarlo o usar el wheel para evitarlo.
- La ruta T4 FP16 para timestamps requiere g++.
- La opcion "Hugging Face" del Space envia ventanas de audio a un servicio ZeroGPU compartido, lo que puede no ser adecuado para audio sensible.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las obligaciones de atribucion y las condiciones del modelo base.
- El recuento de parametros no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/milk-labs/skim-0.5_cohere-transcribe-2.0-nano
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano/tree/5c711e69110b7a9759876fe2e1ad4d831ab7bdc8
- Demo en navegador (Space): https://huggingface.co/spaces/milk-labs/skim
- Notebook de demostracion: https://huggingface.co/milk-labs/skim-0.5_cohere-transcribe-2.0-nano/resolve/v0.5.3/Try-Skim.ipynb
- Evaluacion de regresion (REGRESSION.md): https://huggingface.co/milk-labs/skim-0.5_cohere-transcribe-2.0-nano/blob/main/REGRESSION.md
- Codigo de modelado: https://huggingface.co/milk-labs/skim-0.5_cohere-transcribe-2.0-nano/blob/v0.5.3/modeling_skim.py
- Script de exportacion del pipeline: https://huggingface.co/milk-labs/skim-0.5_cohere-transcribe-2.0-nano/blob/v0.5.3/export_pipeline.py
- Dependencias de prueba: https://huggingface.co/milk-labs/skim-0.5_cohere-transcribe-2.0-nano/resolve/v0.5.3/requirements.txt
- Repositorio GitHub (prueba de regresion 256 clips): https://github.com/milk-labs-ai/skim/tree/v0.5.4/benchmarks/skim-054
- Documentacion de batch: https://huggingface.co/milk-labs/skim-0.5_cohere-transcribe-2.0-nano/blob/main/docs/batch.md
- Ejemplo de audio sintetico: https://huggingface.co/milk-labs/skim-0.5_cohere-transcribe-2.0-nano/resolve/v0.5.3/milk_asr/example.flac
- Wheel Python: https://huggingface.co/milk-labs/skim-0.5_cohere-transcribe-2.0-nano/resolve/main/releases/milk_asr-0.5.5-py3-none-any.whl#sha256=4663ccd81019094b9f9c3795fb8b54111339b5d7243c0929039f94af4748ea14
