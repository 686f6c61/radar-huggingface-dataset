# Kamo23/cohere-transcribe-2.0-nano-wren-onnx

## Resumen

Cohere Transcribe 2.0 Nano Wren ONNX es una exportación optimizada del decodificador del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano, publicada por el usuario Kamo23. No se trata de un modelo nuevo entrenado desde cero, sino de una reescritura del grafo ONNX del decodificador para que ONNX Runtime pueda capturarlo como CUDA graph. El objetivo es reducir la latencia de decodificación en GPUs NVIDIA dentro de Wren, una aplicación de dictado para Windows.

El problema que resuelve es concreto: el decodificador original de Masterx/cohere-transcribe-2.0-nano-ONNX hace crecer la caché K/V de autoatención en cada paso, de modo que las formas de los tensores cambian continuamente y ONNX Runtime no puede capturar el grafo como CUDA graph. Esta versión fija la caché en buffers estáticos de 512 posiciones y reescribe la concatenación como una operación `Where` indexada por posición, manteniendo todos los pesos y operaciones originales.

El resultado medido en una RTX 3060 Ti es una reducción de latencia de 565,1 ms a 100,5 ms (mediana) para un clip de 10 segundos, con paridad de salida prácticamente total respecto al decodificador FP32 de referencia. El repositorio pesa 0,2 GB y se distribuye bajo licencia Apache-2.0. Está pensado para inglés y para despliegue en producción con ONNX Runtime y GPUs NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador transformer con atención cruzada sobre codificador (arquitectura base Cohere Transcribe 2.0 Nano); grafo ONNX estático para CUDA graphs |
| Parametros totales | No disponible (el repo solo contiene el decodificador: 184.584.192 bytes en `decoder_static_fp16.onnx_data` más 137.493 bytes de grafo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Caché K/V fija de 512 posiciones (buffers de forma (1, 4, 512, 128)); eje de frames del codificador dinámico en atención cruzada |
| Tipos de cuantizacion | FP16 (decodificador); el codificador FP16 se toma de otro repo |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`decoder_static_fp16.onnx` + `decoder_static_fp16.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es un decodificador transformer con autoatención y atención cruzada sobre las representaciones del codificador de Cohere Transcribe 2.0 Nano. La modificación de Kamo23 no altera pesos ni operaciones: cambia únicamente la forma de direccionar la caché. `input_ids` y `position_ids` quedan fijos en forma (1, 1); las cachés `past_key_values.*` y `present.*` pasan a ser buffers estáticos de 512 ranuras con forma (1, 4, 512, 128); la concatenación `Concat(past, new)` se sustituye por `Where(slot == position_ids, new, past)`; y la máscara causal se implementa como `Where(slot <= position_ids, 0, -1e4)` sobre las 512 ranuras. La atención cruzada conserva el eje dinámico de frames del codificador.

La copia FP16 proviene del pase `make_fp16` del script `quantize.py` de Masterx. La decodificación es greedy, token a token, y produce los mismos tokens que el grafo original. Dos compilaciones consecutivas generaron ficheros idénticos byte a byte, lo que indica reproducibilidad del proceso de exportación. No se aportan datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO); esa información correspondería a la model card de CohereLabs/cohere-transcribe-2.0-nano, no a este repositorio.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés a partir de audio, con decodificación greedy token a token.
- Dos modos de salida: `verbatim` (transcripción literal) y `clean` (transcripción normalizada).
- Integración con detección de actividad de voz (Silero VAD) en el pipeline de Wren.
- Sesgo de glosario (glossary biasing) para favorecer términos concretos durante la decodificación.
- Ejecución acelerada mediante CUDA graphs en ONNX Runtime sobre GPUs NVIDIA.
- No soporta tool calling, function calling, agentes, visión ni audio más allá de la transcripción; es un modelo específico de ASR.
- Capacidad multilingüe limitada al inglés según los metadatos del repositorio.

## Casos de uso

- Dictado en escritorio Windows: Wren emplea este decodificador para transcribir voz a texto en tiempo real sobre GPUs NVIDIA consumer, gracias a la latencia de ~100 ms por clip de 10 s medida en una RTX 3060 Ti.
- Transcripción por lotes de reuniones: el pipeline con Silero VAD segmenta el audio y el decodificador procesa cada segmento con caché estática de 512 posiciones, adecuado para clips de duración moderada.
- Subtitulado y notas de voz: los modos `verbatim` y `clean` permiten elegir entre fidelidad literal y texto legible para publicación.
- Sesgo de vocabulario técnico: el glossary biasing permite forzar nombres de producto, acrónimos o jerga interna en la transcripción, útil en entornos de soporte o documentación.
- Despliegue en estaciones de trabajo con GPU única: al requerir solo ~185 MB de pesos del decodificador en FP16, cabe en GPUs de gama media y puede convivir con otras cargas.
- Integración en aplicaciones de accesibilidad: entrada por voz para usuarios con dificultades motoras, con baja latencia gracias a la captura CUDA graph.
- Prototipado de ASR en producción con ONNX Runtime: sirve como referencia de cómo convertir un decodificador con caché dinámica en uno compatible con CUDA graphs sin reentrenar.

## Benchmarks y rendimiento

Latencia medida en una RTX 3060 Ti, clip de 10 s, mediana en caliente, con Silero VAD y glossary biasing activos:

| Decodificador | Mediana | p90 |
|---|---|---|
| Masterx `decoder_model_merged.onnx`, FP32, CUDA IO binding | 565,1 ms | 706,4 ms |
| Este decodificador, FP16, CUDA graphs | 100,5 ms | 107,2 ms |

Paridad y precisión:

| Métrica | Resultado |
|---|---|
| CER en los dos clips de referencia en inglés (modos `verbatim` y `clean`) | 0,0000 % |
| Coincidencia con el decodificador FP32 de Masterx sobre 321 clips del corpus | 320 de 321 |
| WER en el conjunto de dictado de 200 clips de Wren, modo `clean` | 9,99 % |
| WER en el conjunto de dictado de 200 clips de Wren, modo `verbatim` | 10,11 % |

No se han publicado resultados de benchmarks estándar (LibriSpeech, Common Voice, MMLU, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el decodificador FP16 ocupa ~185 MB de pesos; sumando el codificador FP16 y el resto del pipeline, el consumo total no se especifica, pero es compatible con GPUs consumer.
- GPU validadas: RTX 3060 Ti (mediciones publicadas). Se espera funcionamiento en cualquier GPU NVIDIA compatible con CUDA graphs y ONNX Runtime con EP CUDA.
- Cabe en GPUs consumer de gama media; no se requieren A100 ni H100 para esta carga.
- Despliegue: ONNX Runtime con execution provider CUDA y captura de CUDA graphs; requiere emparejar con el codificador FP16, `config.json` y `tokenizer.json` de Masterx/cohere-transcribe-2.0-nano-ONNX en la revisión `631c0c4e359270fa367d66941638e028265efdc4`.
- Latencia: ~100,5 ms de mediana y ~107,2 ms de p90 por clip de 10 s en RTX 3060 Ti.
- Throughput: no disponible de forma agregada; se puede estimar a partir de la latencia por clip.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / caché | Latencia (clip 10 s, RTX 3060 Ti) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kamo23/cohere-transcribe-2.0-nano-wren-onnx (este) | Decodificador ONNX FP16 con CUDA graphs | Caché K/V estática de 512 posiciones | 100,5 ms mediana | Apache-2.0 | Hugging Face, ONNX Runtime |
| Masterx/cohere-transcribe-2.0-nano-ONNX (FP32) | Decodificador ONNX FP32 con caché dinámica | Caché K/V dinámica | 565,1 ms mediana | Apache-2.0 | Hugging Face, ONNX Runtime |
| CohereLabs/cohere-transcribe-2.0-nano (base) | Modelo ASR completo | No disponible | No disponible | Apache-2.0 (según repo derivado) | Hugging Face |

No se dispone de datos comparativos con otros modelos ASR (Whisper, etc.) en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: los metadatos declaran `language: en`; no se soportan otros idiomas.
- WER de ~10 % en el conjunto de dictado de Wren, lo que limita su uso en dominios donde se exija alta precisión sin revisión humana.
- Caché K/V fija de 512 posiciones: clips o transcripciones que excedan esa longitud podrían requerir segmentación previa mediante VAD u otro mecanismo.
- No es un modelo completo: requiere el codificador FP16, `config.json` y `tokenizer.json` de otro repositorio en una revisión concreta; un cambio de revisión puede romper la compatibilidad.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.
- Dependencia de CUDA graphs y ONNX Runtime con EP CUDA: no funciona igual en CPU ni en otros backends sin adaptación.
- Riesgo de alucinación en ASR: el sesgo de glosario y la decodificación greedy pueden producir sustituciones plausibles en audio ruidoso.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda conservar los avisos de copyright y verificar la licencia del modelo base y del export de Masterx.
- No se aportan análisis de sesgos demográficos ni de acentos; el rendimiento puede variar fuera del conjunto de evaluación de Wren.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kamo23/cohere-transcribe-2.0-nano-wren-onnx
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Export ONNX de referencia (Masterx): https://huggingface.co/Masterx/cohere-transcribe-2.0-nano-ONNX
- Revisión requerida del export de Masterx: `631c0c4e359270fa367d66941638e028265efdc4`
- Script de conversión incluido en el repo: `make_static_decoder.py`
- Script de cuantización de referencia: `quantize.py` (del repo de Masterx)
