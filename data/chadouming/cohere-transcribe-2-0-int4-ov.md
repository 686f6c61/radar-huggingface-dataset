# chadouming/cohere-transcribe-2.0-int4-ov

## Resumen

cohere-transcribe-2.0-int4-ov es una exportación cuantizada del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0, publicada por el usuario chadouming. El artefacto no es un modelo entrenado desde cero, sino un bundle de inferencia en formato OpenVINO IR pensado para ejecutarse sobre CPU Intel y GPUs Intel Arc, con compresión de pesos INT4 en el codificador e INT8 en el decodificador mediante NNCF.

El modelo resuelve la transcripción de audio a texto con marcas de tiempo a nivel de palabra (word timestamps), una capacidad que lo hace útil para subtitulado, alineación forzada y post-procesado de transcripciones. La exportación mantiene la arquitectura original basada en un codificador Conformer y un decodificador Transformer autorregresivo, e incluye cabeceras de alineamiento CTC para la generación de timestamps.

Su relevancia actual es práctica: permite desplegar un ASR de calidad en hardware Intel sin GPU dedicada de gran tamaño, con un bundle total de aproximadamente 1,34 GiB. La licencia Apache 2.0 del modelo base facilita su uso comercial, aunque conviene validar la calidad tras la cuantización agresiva a INT4 en el codificador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador Conformer + decodificador Transformer autorregresivo con KV cache estática, cabeceras de alineamiento CTC |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Entrada de audio: hasta 3520 frames mel (buckets de 608, 1216, 2432 y 3520); MAX_ENC_LEN=448, MAX_DEC_LEN=448 |
| Tipos de cuantizacion | Codificador INT4 (excluyendo subsampler y alignment_head), decodificador INT8, capas no comprimidas en FP16, alignment_head en FP32 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (.xml + .bin), con tokenizer CTC de timestamps |

## Arquitectura y entrenamiento

La exportación parte del checkpoint CohereLabs/cohere-transcribe-2.0 (commit e317dfd3fbb332e2478a9d8f6672a5a73731ce6b). El bundle se divide en dos grafos OpenVINO: un codificador que agrupa el Conformer, el proyector multimodal, las proyecciones cross-KV del decodificador y las cabeceras de alineamiento (CTC para timestamps de palabra y detección de límites de palabra), y un decodificador autorregresivo de un solo paso con buffers estáticos de KV cache.

La conversión emplea NNCF 3.5.0 para la compresión de pesos y OpenVINO 2026.5.1 para la exportación, con almacenamiento FP16 en las capas no comprimidas (compress_to_fp16=True) y el alignment_head preservado en FP32. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, ya que la model card del export solo documenta el proceso de conversión y no el entrenamiento del modelo base.

## Capacidades

- Transcripción de voz a texto (automatic-speech-recognition) sobre audio en formato mel.
- Generación de marcas de tiempo a nivel de palabra mediante cabecera CTC y detección de límites de palabra.
- Procesamiento por buckets de longitud de audio (608, 1216, 2432 y 3520 frames) para optimizar la inferencia.
- Decodificación autorregresiva con KV cache estática preasignada.
- Ejecución en CPU Intel y GPUs Intel Arc mediante el runtime de OpenVINO.
- Soporte multilingüe: no disponible en la informacion proporcionada.
- Tool calling, agentes y razonamiento multi-paso: no aplica (modelo especializado en ASR).

## Casos de uso

- Subtitulado automático con timestamps: el modelo genera marcas de tiempo por palabra, lo que permite construir ficheros SRT o VTT alineados sin un paso posterior de alineación forzada, adecuado para vídeo y pódcast.
- Transcripción en servidores sin GPU: al ejecutarse en OpenVINO sobre CPU Intel, permite desplegar ASR en infraestructura de bajo coste sin tarjetas gráficas dedicadas.
- Procesamiento en equipos con GPU Intel Arc: el bundle INT4/INT8 reduce el peso a 1,34 GiB, lo que facilita la inferencia en estaciones de trabajo con gráficas Arc.
- Alineación de transcripciones existentes: las cabeceras de alineamiento CTC permiten asociar texto ya transcrito a intervalos de audio, útil para sincronizar guiones o locuciones.
- Indexación y búsqueda de audio: transcribir archivos de audio con timestamps para alimentar motores de búsqueda o sistemas de recuperación sobre contenido hablado.
- Pipelines de accesibilidad: generación de subtítulos en tiempo casi real para aplicaciones de accesibilidad en entornos con hardware Intel, ajustando el bucket de entrada según la duración del audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el bundle completo ocupa 1340,1 MiB (1.405.214.618 bytes); en GPU Intel Arc se recomienda al menos 2 GB de memoria gráfica libre para acomodar pesos y buffers de activación.
- GPU recomendadas: GPUs Intel Arc (familia Arc A y B) con soporte de OpenVINO; en CPU, procesadores Intel con instrucciones AVX2 o superiores.
- Cabe en GPU consumer: sí, en gráficas Intel Arc de gama media; no está pensado para GPUs NVIDIA o AMD, ya que el formato es OpenVINO IR.
- Opciones de despliegue: runtime de OpenVINO (Python o C++), OpenVINO GenAI; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI al no ser un formato GGUF ni safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependerán del bucket de entrada seleccionado y del hardware Intel concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-int4-ov | no disponible | hasta 3520 frames mel | OpenVINO IR (INT4/INT8) | Apache 2.0 | Optimizado para CPU Intel y Arc |
| CohereLabs/cohere-transcribe-2.0 | no disponible | hasta 3520 frames mel | safetensors (original) | Apache 2.0 | Modelo base sin cuantizar |
| Whisper large-v3 (referencia de categoria) | 1550 M | 30 s por ventana | safetensors, GGUF, etc. | MIT | ASR generalista ampliamente desplegado |
| Whisper small (referencia de categoria) | 244 M | 30 s por ventana | safetensors, GGUF, etc. | MIT | Alternativa ligera para CPU |

La comparación con Whisper se ofrece como referencia de categoría; no se dispone de datos de rendimiento del modelo Cohere que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- La cuantización INT4 del codificador puede degradar la precisión de transcripción frente al modelo base en FP16; conviene evaluar con un conjunto propio antes de producción.
- El modelo está empaquetado exclusivamente para OpenVINO, por lo que no se puede cargar con transformers, vLLM o llama.cpp sin reconversión.
- La longitud de audio está limitada por los buckets de entrada (máximo 3520 frames mel) y por MAX_ENC_LEN=448; audios más largos requieren segmentación.
- No se documentan los idiomas soportados en la información disponible; verificar el comportamiento multilingüe con el modelo base antes de asumirlo.
- Riesgo de alucinación inherente a los modelos ASR en segmentos con ruido, silencios o habla solapada.
- Sesgos: no disponibles en la informacion proporcionada; dependen del dataset de entrenamiento del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse la atribución correspondiente al modelo base CohereLabs/cohere-transcribe-2.0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/chadouming/cohere-transcribe-2.0-int4-ov
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- OpenVINO: https://github.com/openvinotoolkit/openvino
- NNCF: https://github.com/openvinotoolkit/nncf
