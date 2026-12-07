# nativ-community/cohere-transcribe-2.0-bf16

## Resumen

Cohere Transcribe 2.0 es un modelo de reconocimiento automático del habla (ASR) desarrollado originalmente por CohereLabs. Esta ficha describe la conversión a formato MLX en precisión BF16 publicada por la comunidad nativ-community, pensada para ejecutar la transcripción de audio de forma local en ordenadores Apple Silicon. El modelo resuelve el problema de la transcripción multilingüe con marcas de tiempo a nivel de palabra y dos modos de salida: verbatim (texto literal, con muletillas y repeticiones) y clean (texto editado que elimina esos elementos).

La arquitectura es la Cohere ASR v2, un transformer de 2.147.268.983 parámetros (2,15B) que procesa audio a 16 kHz y cubre 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino. La selección de idioma puede ser automática o forzada mediante un código ISO. Los pesos principales están en BF16, mientras que las dos cabezas de alineación se mantienen en FP32 y quedan excluidas de cualquier cuantización.

Su relevancia actual radica en que permite transcripción con marcas de tiempo de palabra en hardware de consumo Apple sin depender de servicios en la nube, con licencia Apache 2.0 y un tamaño de pesos de 4,337 GB. La conversión está validada mediante pruebas funcionales de humo (recarga con `strict=True`, transcripción verbatim y clean en inglés, muestra larga y selección automática de español), pero no constituye un benchmark completo de precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cohere ASR v2 (transformer para reconocimiento del habla) |
| Parametros totales | 2.147.268.983 (2,15B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el audio largo se divide en ventanas de 35 segundos cerca de puntos de silencio |
| Tipos de cuantizacion | BF16 en pesos principales; cabezas de alineacion en FP32 (excluidas de cuantizacion) |
| Idiomas soportados | arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), libreria MLX |
| Frecuencia de muestreo de entrada | 16 kHz (remuestreo automatico) |
| Tamano de pesos | 4,337 GB (4.337.240.748 bytes) |
| Marca de tiempo | a nivel de palabra, en segundos respecto a la grabacion original |
| Modos de transcripcion | verbatim y clean |

## Arquitectura y entrenamiento

El modelo se basa en la implementacion Cohere ASR v2, cuyo codigo de referencia publico esta en el repositorio de Transformers de Hugging Face. Se trata de un transformer orientado a la transcripcion de audio que combina la representacion acustica con las cabezas de alineacion para producir marcas de tiempo por palabra. La inferencia es voraz (greedy) y secuencial. El audio largo se segmenta en ventanas de 35 segundos, cortando cerca de puntos de baja energia para minimizar la perdida de contexto en las fronteras.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal. El unico detalle tecnico especifico del port es la preservacion exacta de las dos cabezas de alineacion en FP32, lo que garantiza la fidelidad de las marcas de tiempo aunque se cuantice el resto del modelo.

## Capacidades

- Transcripcion de voz a texto en 14 idiomas, con seleccion automatica o forzada mediante codigo de idioma.
- Dos modos de salida: verbatim (texto literal con muletillas y repeticiones) y clean (texto editado que las elimina).
- Marcas de tiempo a nivel de palabra, devueltas en segundos respecto a la grabacion original.
- Procesamiento de audio a 16 kHz con remuestreo automatico de los archivos de entrada.
- Manejo de audio largo mediante segmentacion en ventanas de 35 segundos cerca de puntos de silencio.
- Ejecucion local en Apple Silicon mediante MLX y la libreria mlx-audio.
- Interfaz de linea de comandos con salida en JSON y paso de parametros de generacion.
- No implementa decodificacion por lotes, beam search ni API independiente de alineacion forzada.

## Casos de uso

- Transcripcion de reuniones y entrevistas: el modelo genera actas con marcas de tiempo por palabra, utiles para saltar a un punto concreto de la grabacion. El modo clean elimina muletillas y repeticiones, lo que facilita la lectura del acta final.
- Subtitulado de video: las marcas de tiempo de palabra permiten construir subtitulos sincronizados sin un alineador externo. La ventana de 35 segundos se adapta bien a clips cortos y a la segmentacion por silencios.
- Notas de voz en movil o portatil Apple: al ejecutarse en local con MLX, permite transcribir grabaciones sin enviar audio a la nube, lo que resulta adecuado para contenido sensible.
- Investigacion cualitativa: transcripcion de entrevistas en varios idiomas (espanol, ingles, aleman, etc.) con salida verbatim para preservar el habla original del informante y marcas de tiempo para citar fragmentos.
- Accesibilidad: generacion de transcripciones en directo o diferidas de contenido audiovisual para personas con discapacidad auditiva, con soporte de 14 idiomas.
- Archivado y busqueda de audio: transcripcion de un corpus de grabaciones para indexarlas y permitir busqueda por texto, aprovechando la salida JSON y las marcas temporales.
- Pipelines de documentacion tecnica: transcripcion de tutoriales o demos grabadas en ingles o espanol para generar documentacion textual con referencias temporales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las pruebas realizadas son comprobaciones funcionales de humo (recarga con `strict=True`, transcripcion verbatim y clean en ingles, muestra larga en ingles y seleccion automatica de espanol, todas con marcas de tiempo) y no un benchmark completo de precision. Tampoco se ofrecen cifras de latencia ni de throughput.

## Requisitos de hardware

- VRAM o memoria unificada estimada: los pesos ocupan 4,337 GB en BF16. La memoria pico es superior al tamano del archivo de pesos (la model card advierte que el tamano del archivo no es una estimacion de memoria pico), por lo que conviene reservar margen adicional para activaciones y cabezas de alineacion en FP32.
- Hardware objetivo: Apple Silicon (Mac con chip M1, M2, M3 o M4 y memoria unificada suficiente). El formato MLX no esta pensado para GPU NVIDIA.
- GPU recomendadas: no aplica en el sentido tradicional; el requisito es un Mac Apple Silicon con memoria unificada holgada. Para el modelo original en Transformers se requeriria una GPU con al menos ~5-6 GB de VRAM en BF16, aunque este dato no se confirma en la informacion disponible.
- Cabe en GPU de consumo: si, en el ecosistema Apple Silicon; en GPU NVIDIA de consumo no se ha validado este port.
- Opciones de despliegue: MLX con mlx-audio (version validada `mlx==0.32.4` y revision concreta de mlx-audio con soporte Cohere ASR v2), interfaz Python (`mlx_audio.stt.load`) y CLI (`python -m mlx_audio.stt.generate`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La inferencia es greedy y secuencial, sin decodificacion por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 (este port MLX) | 2,15B | ventanas de 35 s | 14 | Apache 2.0 | safetensors BF16, MLX |
| CohereLabs/cohere-transcribe-2.0 (original) | 2,15B | no disponible | 14 | Apache 2.0 | Transformers (Cohere ASR v2) |
| Whisper large-v3 (referencia de categoria) | ~1,55B | 30 s | ~99 | MIT | safetensors, multiples runtimes |
| Otros modelos ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion con Whisper large-v3 se incluye como referencia de categoria por tamano y tarea, pero no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado benchmarks de precision; las validaciones son pruebas funcionales de humo y no garantizan calidad equivalente al modelo original.
- La seleccion automatica de idioma no devuelve una etiqueta con el idioma detectado, lo que complica la trazabilidad en produccion.
- No implementa decodificacion por lotes, beam search ni API independiente de alineacion forzada, lo que limita el throughput en cargas masivas.
- La inferencia es greedy y secuencial; el audio largo se corta en ventanas de 35 segundos, con posible perdida de contexto en las fronteras pese al corte por silencios.
- El formato MLX restringe el despliegue a Apple Silicon; no es portable a GPU NVIDIA sin reconversion.
- Las cabezas de alineacion en FP32 quedan excluidas de cuantizacion; cuantizar el resto puede degradar la fidelidad de las marcas de tiempo.
- Riesgo de alucinacion y de errores en audio con ruido, acentos marcados o solapamiento de hablantes; no se documentan sesgos especificos.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card del modelo original para las condiciones de uso previstas.
- El modelo no realiza diarizacion de hablantes ni traduccion; solo transcripcion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/cohere-transcribe-2.0-bf16
- Modelo original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Coleccion de variantes: https://huggingface.co/collections/nativ-community/cohere-transcribe-2-6b16d7aef6acfa8e2e3e6e85
- Nativ: https://runnativ.ai
- MLX Audio (repositorio): https://github.com/Neywa-Labs/mlx-audio
- MLX Audio PR #1281 (soporte Cohere ASR v2): https://github.com/Neywa-Labs/mlx-audio/pull/1281
- Implementacion de referencia en Transformers: https://github.com/huggingface/transformers/tree/main/src/transformers/models/cohere_asr_v2
- Licencia: https://huggingface.co/nativ-community/cohere-transcribe-2.0-bf16/blob/main/LICENSE
