# chadouming/cohere-transcribe-2.0-int8-ov

## Resumen

cohere-transcribe-2.0-int8-ov es una exportación cuantizada a INT8 en formato OpenVINO IR del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0, desarrollado originalmente por Cohere Labs y convertido por el usuario chadouming. El objetivo de esta versión es permitir la inferencia eficiente del modelo ASR sobre hardware Intel, tanto en CPU como en GPUs Intel Arc, mediante compresión de pesos con NNCF. El paquete completo ocupa aproximadamente 2,1 GiB.

El modelo sigue una arquitectura de tipo Conformer para el codificador (encoder) y un decodificador Transformer autorregresivo de un solo paso con caché KV estática, lo que lo sitúa en la familia de modelos ASR encoder-decoder con atención. Incluye además cabezas de alineamiento para la generación de marcas de tiempo a nivel de palabra (word timestamps) mediante CTC, una capacidad muy útil para subtitulado y transcripción sincronizada.

La relevancia de esta ficha radica en que ofrece una vía práctica para desplegar un modelo ASR moderno en infraestructura Intel sin necesidad de GPUs NVIDIA, con licencia Apache 2.0 y soporte de marcas de tiempo. No obstante, la información publicada es escasa: no se detallan idiomas soportados, datos de entrenamiento ni resultados de benchmarks, por lo que muchos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (encoder) + Transformer decoder autorregresivo con KV cache estatica |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Entrada de encoder hasta 3520 frames mel (buckets 608, 1216, 2432, 3520); decoder MAX_ENC_LEN=448, MAX_DEC_LEN=448 |
| Tipos de cuantizacion | INT8 (NNCF weight compression) en encoder y decoder; FP16 para capas no comprimidas; alignment_head en FP32 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | OpenVINO IR (.xml/.bin) |

## Arquitectura y entrenamiento

La arquitectura combina un codificador Conformer, que procesa representaciones mel espectrograma de entrada con forma `[1, 1..3520, 128]`, con un decodificador Transformer autorregresivo de un solo paso que emplea buffers de caché KV estática (`MAX_ENC_LEN=448`, `MAX_DEC_LEN=448`). El bundle incluye además un proyector multimodal, proyecciones cross-KV del decodificador y cabezas de alineamiento (CTC para marcas de tiempo de palabra y detección de límites de palabra). El tokenizador de alineamiento se distribuye en el directorio `alignment_tokenizer/`.

En cuanto al entrenamiento, la model card de esta exportación no proporciona información sobre el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO. La conversión se realizó con `openvino==2026.5.1`, `nncf==3.5.0` y `transformers==5.27.1`, aplicando compresión de pesos INT8 con NNCF excluyendo el subsampler y la alignment_head de la cuantización. Las capas no comprimidas se almacenan en FP16 (`compress_to_fp16=True`), mientras que la alignment_head se mantiene en FP32 para preservar la precisión de las marcas de tiempo.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto).
- Generación de marcas de tiempo a nivel de palabra (word timestamps) mediante cabezas CTC de alineamiento.
- Detección de límites de palabra (word boundary).
- Procesamiento por buckets de longitud variable en el encoder (608, 1216, 2432, 3520 frames mel), lo que permite adaptar el coste computacional a la duración del audio.
- Inferencia optimizada en CPU Intel y GPUs Intel Arc mediante OpenVINO.
- Soporte multilingüe: no disponible en la información publicada.
- Tool calling / function calling: no disponible (no es una capacidad propia de un modelo ASR).
- Modo thinking, visión o audio de entrada más allá del propio audio ASR: no disponible.

## Casos de uso

- Subtitulado automático con sincronización: gracias a las cabezas de alineamiento CTC, el modelo puede generar transcripciones con marcas de tiempo por palabra, adecuadas para generar ficheros de subtítulos (SRT/VTT) alineados con el audio.
- Transcripción de reuniones y notas de voz: el encoder admite audios de hasta 3520 frames mel, lo que permite procesar segmentos largos en una sola pasada y reducir la fragmentación.
- Despliegue en servidores sin GPU NVIDIA: al estar exportado a OpenVINO INT8, puede ejecutarse en CPUs Intel y GPUs Intel Arc, lo que lo hace idóneo para entornos con hardware Intel ya existente.
- Procesamiento por lotes en pipelines de datos: la forma de entrada estática por buckets permite agrupar audios de duración similar para maximizar el throughput en tareas de transcripción masiva.
- Búsqueda y análisis de contenido audiovisual: las marcas de tiempo por palabra facilitan indexar y localizar fragmentos concretos dentro de grabaciones largas.
- Asistentes de voz en el borde (edge): al reducir el tamaño a ~2,1 GiB en INT8 y soportar CPU Intel, puede integrarse en estaciones de trabajo o dispositivos con aceleración Intel para transcripción local sin depender de la nube.
- Accesibilidad: generación de transcripciones en tiempo casi real para personas con discapacidad auditiva, aprovechando la inferencia optimizada en hardware Intel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el bundle completo ocupa 2143,4 MiB (~2,1 GiB); en la práctica se requiere algo más de memoria para buffers de activación y caché KV estática (448×448).
- GPU recomendadas: GPUs Intel Arc (soporte explícito en los tags del modelo); no se indica soporte para GPUs NVIDIA en esta exportación.
- CPU: procesadores Intel con soporte OpenVINO; el modelo está pensado para ejecutarse también en CPU.
- ¿Cabe en consumer GPU? Sí, en GPUs Intel Arc de consumo; el tamaño de ~2,1 GiB lo hace asequible en hardware de gama media.
- Opciones de despliegue: OpenVINO Runtime (obligatorio para este formato IR); no se distribuye en GGUF ni safetensors. Para otros runtimes habría que usar el modelo base CohereLabs/cohere-transcribe-2.0.
- Latencia y throughput: no disponibles en la información publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-int8-ov | no disponible | Hasta 3520 frames mel | apache-2.0 | OpenVINO IR INT8 | Optimizado para Intel CPU/Arc |
| CohereLabs/cohere-transcribe-2.0 (base) | no disponible | no disponible | apache-2.0 | safetensors (presumible) | Modelo original sin cuantizar |
| Whisper (variantes) | no disponible en esta ficha | no disponible | varía | múltiples | Referencia ASR ampliamente usada; datos no verificados aquí |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparativa se limita a aspectos de formato y licencia.

## Limitaciones y advertencias

- No se especifican los idiomas soportados; no se puede asumir cobertura multilingüe sin verificar el modelo base.
- No hay información sobre sesgos del modelo ni sobre la composición del dataset de entrenamiento.
- Riesgo de alucinación inherente a modelos ASR: posibles transcripciones erróneas en audio con ruido, acentos o solapamiento de hablantes.
- La cuantización INT8 puede degradar ligeramente la precisión respecto al modelo base en FP16/FP32, especialmente en las marcas de tiempo.
- La alignment_head se mantiene en FP32 y el subsampler excluido de la cuantización, lo que añade complejidad pero preserva precisión en esas partes.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia y condiciones del modelo base CohereLabs/cohere-transcribe-2.0.
- El formato OpenVINO IR limita el despliegue a runtimes OpenVINO; no es directamente compatible con vLLM, llama.cpp u Ollama.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: poca validación comunitaria; conviene probar exhaustivamente antes de producción.
- Las dimensiones estáticas del decoder (448) limitan la longitud máxima de transcripción por pasada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chadouming/cohere-transcribe-2.0-int8-ov
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- OpenVINO: https://docs.openvino.ai
- NNCF: https://github.com/openvinotoolkit/nncf
- Repositorio de Transformers: https://github.com/huggingface/transformers
