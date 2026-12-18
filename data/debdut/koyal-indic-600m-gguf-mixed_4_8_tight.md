# debdut/koyal-indic-600m-gguf-mixed_4_8_tight

## Resumen

koyal-indic-600m-gguf-mixed_4_8_tight es una version cuantizada en formato GGUF del modelo de reconocimiento automatico del habla (ASR) adalat-ai/koyal-indic-600m-1.0, publicada por el usuario debdut. Se trata de un modelo FastConformer RNNT de 24 capas con d_model=1024, orientado a la transcripcion de voz en cuatro idiomas indios: hindi, kannada, malayo y telugu, cada uno en su sistema de escritura nativo.

La relevancia de esta publicacion reside en el empaquetado para inferencia local: el archivo GGUF ocupa 531,8 MB (0,5 GB en el repositorio) y esta pensado para ejecutarse con runtimes compatibles con la arquitectura parakeet, como transcribe-cpp. Conserva caracteristicas del modelo original como el modo offline y el streaming con cache, la condicionacion por prompt de idioma y la puntuacion y numerales propios de cada escritura.

El modelo cuenta con 621.174.641 parametros segun los metadatos del Hub, pero la informacion publicada es muy escasa: no se detallan datos de entrenamiento, licencia, benchmarks ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer RNNT (24 capas, d_model=1024, 128 mels, causal dw_striding x8, prompt_kernel) |
| Parametros totales | 621.174.641 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | mixed_4_8_tight (cuantizacion mixta 4/8 bits, segun el nombre del archivo) |
| Idiomas soportados | hindi (devanagari), kannada (escritura kannada), malayo (escritura malaya), telugu (escritura telugu) |
| Licencia | no disponible |
| Formato de pesos | GGUF (arquitectura parakeet) |

## Arquitectura y entrenamiento

El modelo es un FastConformer RNNT (Recurrent Neural Network Transducer) de 24 capas con dimension de modelo 1024, extractor de caracteristicas de 128 bandas mel y un modulo causal dw_striding con factor x8, ademas de un mecanismo denominado prompt_kernel. Esta arquitectura combina bloques Conformer con atencion causal y operaciones de downsampling por profundidad, lo que permite tanto transcripcion offline como streaming con cache.

La condicionacion por prompt de idioma (--lang hi|kn|ml|te) permite seleccionar el idioma de salida en tiempo de inferencia, y el modelo conserva ortografia rica con puntuacion y numerales. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion mixed_4_8_tight se aplico sobre los pesos originales de adalat-ai/koyal-indic-600m-1.0.

## Capacidades

- Reconocimiento automatico del habla (ASR) en hindi, kannada, malayo y telugu.
- Transcripcion offline de audio completo y streaming con cache-aware processing.
- Condicionacion por prompt de idioma para forzar el idioma de transcripcion.
- Salida con ortografia rica: puntuacion y numerales en la escritura correspondiente.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.

## Casos de uso

- Subtitulado y transcripcion de reuniones en hindi, kannada, malayo o telugu: el modelo puede procesar audio offline con la condicionacion de idioma adecuada, generando texto con puntuacion y numerales.
- Transcripcion en tiempo real de llamadas o entrevistas: el soporte de streaming con cache permite alimentar fragmentos de audio de forma incremental.
- Archivado de contenido audiovisual regional: permite indexar y buscar grabaciones en los cuatro idiomas soportados sin depender de servicios en la nube.
- Aplicaciones de accesibilidad para personas con discapacidad auditiva: transcripcion local en dispositivos con recursos limitados gracias al tamano de 531,8 MB del GGUF.
- Procesamiento de voz en el borde (edge): el modelo cuantizado puede desplegarse en entornos sin GPU dedicada mediante runtimes como transcribe-cpp.
- Generacion de datos etiquetados para entrenar otros modelos: transcripcion masiva de corpus de audio en los idiomas indios cubiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el archivo GGUF ocupa 531,8 MB, por lo que la inferencia cabria en GPUs consumer con 2-4 GB de VRAM o en CPU.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer moderna (RTX 3060 o superior) seria suficiente.
- Cabe en GPU consumer: si, dado el tamano de 0,5 GB del repositorio.
- Opciones de despliegue: transcribe-cpp u otro runtime GGUF que soporte la arquitectura parakeet; el modelo card indica ejecucion con "transcribe-cpp / gguf runtime supporting parakeet architecture".
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con modelos alternativos (no hay informacion de benchmarks, licencia ni rendimiento del modelo). Alternativas de la misma categoria serian modelos ASR multilingues indios como los de la familia Whisper o IndicWhisper, pero no se han proporcionado datos comparativos en la informacion disponible.

## Limitaciones y advertencias

- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial.
- No se han publicado benchmarks ni evaluaciones de calidad (WER/CER).
- La informacion sobre datos de entrenamiento y posibles sesgos es inexistente.
- El modelo cubre solo cuatro idiomas indios; no se documenta soporte para otros idiomas.
- La cuantizacion mixed_4_8_tight puede degradar la precision respecto al modelo original en 16 bits.
- El formato GGUF requiere un runtime que soporte la arquitectura parakeet; no es compatible con llama.cpp estandar.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en 2026-12-18; se trata de una publicacion sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/debdut/koyal-indic-600m-gguf-mixed_4_8_tight
- Modelo original: https://huggingface.co/adalat-ai/koyal-indic-600m-1.0
